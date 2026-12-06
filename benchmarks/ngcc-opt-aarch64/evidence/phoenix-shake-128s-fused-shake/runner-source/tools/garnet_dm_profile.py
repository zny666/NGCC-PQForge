"""Independent portable Garnet-1024 absorbing profile for the KAT oracle.

AES/GF primitives and the IV are supplied from the pinned author archive.
This baseline transcribes the published implementation's capacity/message
feed-forward, so it can be checked against that implementation's vectors.
The generator separately replaces dm_absorb with the specified full-state DM.
"""

DM_PROFILE = r"""
static const garnet_u128_t dm_iv[16] = {
@IV@
};
static const unsigned int dm_rate[7] = {0, 3, 5, 6, 9, 10, 15};
static const unsigned int dm_capacity[9] = {1, 2, 4, 7, 8, 11, 12, 13, 14};
static const unsigned int dm_output[8] = {0, 2, 5, 7, 9, 11, 12, 14};

static void dm_absorb(garnet_u128_t state[16], const uint8_t block[112]) {
    garnet_u128_t msg[7], capacity[9];
    memcpy(msg, block, sizeof(msg));
    for (unsigned int i = 0; i < 9; ++i)
        capacity[i] = state[dm_capacity[i]];
    for (unsigned int i = 0; i < 7; ++i)
        state[dm_rate[i]] = xor128(state[dm_rate[i]], msg[i]);
    garnet_u128_t key = {{0, 0}};
    for (int round = 0; round < 12; ++round)
        permutation_p_4x4(state, key, round);
    for (unsigned int i = 0; i < 7; ++i)
        state[dm_rate[i]] = xor128(state[dm_rate[i]], msg[i]);
    for (unsigned int i = 0; i < 9; ++i)
        state[dm_capacity[i]] = xor128(state[dm_capacity[i]], capacity[i]);
}

int CryptHash(int digest_len_bits, const unsigned char *message,
              unsigned long long bits, unsigned char *digest) {
    if (digest_len_bits != 1024 || !digest || (!message && bits))
        return -1;
    garnet_u128_t state[16];
    memcpy(state, dm_iv, sizeof(state));
    uint64_t bytes = bits / 8;
    unsigned int tail_bits = (unsigned int)(bits % 8);
    uint64_t offset = 0;
    /* A partial final byte occupies a byte just as in the published driver. */
    uint64_t ceil_bytes = bytes + (tail_bits != 0);
    while (ceil_bytes - offset >= 112) {
        uint8_t block[112];
        memcpy(block, message + offset, sizeof(block));
        if (tail_bits && ceil_bytes - offset == 112) {
            block[111] &= (uint8_t)(0xffU << (8U - tail_bits));
            block[111] |= (uint8_t)(0x80U >> tail_bits);
        }
        dm_absorb(state, block);
        offset += 112;
    }
    uint8_t final[112] = {0};
    size_t remaining = (size_t)(ceil_bytes - offset);
    if (remaining)
        memcpy(final, message + offset, remaining);
    if (tail_bits && remaining) {
        final[remaining - 1] &= (uint8_t)(0xffU << (8U - tail_bits));
        final[remaining - 1] |= (uint8_t)(0x80U >> tail_bits);
    } else if (!tail_bits) {
        final[remaining] = 0x80;
    }
    dm_absorb(state, final);
    garnet_u128_t length = {{bits, 0}};
    absorb_message_4x4(state, length);
    garnet_u128_t key = {{7, 0}};
    for (int round = 0; round < 16; ++round)
        permutation_p_4x4(state, key, round);
    key.v[0] = 8;
    for (int round = 0; round < 12; ++round)
        permutation_p_4x4(state, key, round);
    for (unsigned int i = 0; i < 8; ++i)
        memcpy(digest + i * 16, &state[dm_output[i]], 16);
    return 0;
}
"""
