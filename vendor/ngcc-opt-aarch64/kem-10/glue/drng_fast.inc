/*
 * PQForge kem-10: SM3-DRBG output generation with the two independent
 * compressions per request (the hashgen block(s) and the 0x03||V state-update
 * hash) evaluated in one four-lane SM3 call.  The bytes produced, the V
 * evolution and the reseed counter are byte-identical to the ICCS helper.
 */
static void pqf_drng_pad_v(unsigned char block[64], const unsigned char v[SEEDLEN])
{
    memset(block, 0, 64);
    memcpy(block, v, SEEDLEN);
    block[55] = 0x80;
    block[62] = 0x01;
    block[63] = 0xb8;
}

static void pqf_drng_pad_h(unsigned char block[64], const unsigned char v[SEEDLEN])
{
    memset(block, 0, 64);
    block[0] = 0x03;
    memcpy(block + 1, v, SEEDLEN);
    block[56] = 0x80;
}

/* Second block of the 448-bit 0x03||V hash: 448-bit length, no 0x80 byte. */
static void pqf_drng_pad_h_tail(unsigned char block[64])
{
    memset(block, 0, 64);
    block[62] = 0x01;
    block[63] = 0xc0;
}

static void pqf_drng_lane_words(uint32_t words[16][4], int lane,
                                const unsigned char block[64])
{
    for (int k = 0; k < 16; ++k) {
        const unsigned char *p = block + 4 * k;
        words[k][lane] = (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16 |
                         (uint32_t)p[2] << 8 | (uint32_t)p[3];
    }
}

int get_random_number(DRNG_ctx *drng, unsigned char *random_number,
                      unsigned long long random_number_len_bits)
{
    static const uint32_t iv[8] = {0x7380166f, 0x4914b2b9, 0x172442d7,
                                   0xda8a0600, 0xa96f30bc, 0x163138aa,
                                   0xe38dee4d, 0xb0fb0e4e};
    const unsigned long long bits = random_number_len_bits;
    const unsigned long long m = (bits + 255) / 256;
    const unsigned long long bytes = (bits + 7) / 8;
    unsigned char data[SEEDLEN];
    unsigned char block[64];
    uint32_t st[8][4];
    uint32_t words[16][4];

    /* Rare long requests keep the reference multi-block path. */
    if (m > 3) {
        return pqf_drng_generate_ref(drng, random_number,
                                     random_number_len_bits);
    }

    for (int k = 0; k < 8; ++k) {
        for (int lane = 0; lane < 4; ++lane) {
            st[k][lane] = iv[k];
        }
    }

    /* Lanes 0..m-1: hashgen blocks V, V+1, ...; lane m: 0x03||V update hash. */
    memcpy(data, drng->V, SEEDLEN);
    for (unsigned long long lane = 0; lane < m; ++lane) {
        pqf_drng_pad_v(block, data);
        pqf_drng_lane_words(words, (int)lane, block);
        for (int k = SEEDLEN; k; --k) {
            if (++data[k - 1]) {
                break;
            }
        }
    }
    pqf_drng_pad_h(block, drng->V);
    pqf_drng_lane_words(words, (int)m, block);
    for (int k = 0; k < 16; ++k) {
        for (int lane = (int)m + 1; lane < 4; ++lane) {
            words[k][lane] = 0;
        }
    }

    pqf_sm3_compress4(st, words);

    /* 0x03||V is 56 bytes, so its SM3 padding spans a second block. */
    {
        uint32_t hstate[8];
        for (int k = 0; k < 8; ++k) {
            hstate[k] = st[k][m];
        }
        pqf_drng_pad_h_tail(block);
        pqf_sm3_compress(hstate, block, 1);
        for (int k = 0; k < 8; ++k) {
            st[k][m] = hstate[k];
        }
    }

    for (unsigned long long lane = 0; lane < m; ++lane) {
        const unsigned long long offset = lane * 32;
        if (offset >= bytes) {
            break;
        }
        const unsigned long long len = bytes - offset < 32 ? bytes - offset : 32;
        for (unsigned long long j = 0; j < len; ++j) {
            random_number[offset + j] =
                (unsigned char)(st[j >> 2][lane] >> (24 - 8 * (j & 3)));
        }
    }
    if (bytes >= 1) {
        const unsigned excess = (unsigned)(8 * bytes - bits);
        random_number[bytes - 1] &= (unsigned char)((~0u) << excess);
    }

    unsigned char H[SEEDLEN];
    memset(H, 0, SEEDLEN);
    for (int k = 0; k < 8; ++k) {
        for (int byte = 0; byte < 4; ++byte) {
            H[SEEDLEN - 32 + 4 * k + byte] =
                (unsigned char)(st[k][m] >> (24 - 8 * byte));
        }
    }

    plus_Big_Number(drng->V, H, drng->C, drng->reseed_counter, SEEDLEN);
    inc_Big_Number(drng->reseed_counter, SEEDLEN);
    return DRNG_SUCCESS;
}
