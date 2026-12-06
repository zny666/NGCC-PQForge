#define CryptHash pqf_reference_CryptHash
#define C_HASH_LDXOF pqf_reference_LDXOF
#include "CryptHash_AlgorithmInstance.c"
#undef CryptHash
#undef C_HASH_LDXOF

extern void pqf_chash_permute(uint8_t *, const uint8_t *);

static void permute(uint8_t *s)
{
    static const uint8_t constants[28][16] = {
        {2,4,3,15,6,10,8,8,0,0,0,0,0,0,0,0},
        {8,5,10,3,0,8,13,3,0,0,0,0,0,0,0,0},
        {1,3,1,9,8,10,2,14,0,0,0,0,0,0,0,0},
        {0,3,7,0,7,3,4,4,0,0,0,0,0,0,0,0},
        {10,4,0,9,3,8,2,2,0,0,0,0,0,0,0,0},
        {2,9,9,15,3,1,13,0,0,0,0,0,0,0,0,0},
        {0,8,2,14,15,10,9,8,0,0,0,0,0,0,0,0},
        {14,12,4,14,6,12,8,9,0,0,0,0,0,0,0,0},
        {4,5,2,8,2,1,14,6,0,0,0,0,0,0,0,0},
        {3,8,13,0,1,3,7,7,0,0,0,0,0,0,0,0},
        {11,14,5,4,6,6,12,15,0,0,0,0,0,0,0,0},
        {3,4,14,9,0,12,6,12,0,0,0,0,0,0,0,0},
        {12,0,10,12,2,9,11,7,0,0,0,0,0,0,0,0},
        {12,9,7,12,5,0,13,13,0,0,0,0,0,0,0,0},
        {3,15,8,4,13,5,11,5,0,0,0,0,0,0,0,0},
        {11,5,4,7,0,9,1,7,0,0,0,0,0,0,0,0},
        {9,2,1,6,13,5,13,9,0,0,0,0,0,0,0,0},
        {8,9,7,9,15,11,1,11,0,0,0,0,0,0,0,0},
        {13,1,3,1,0,11,10,6,0,0,0,0,0,0,0,0},
        {9,8,13,15,11,5,10,12,0,0,0,0,0,0,0,0},
        {2,15,15,13,7,2,13,11,0,0,0,0,0,0,0,0},
        {13,0,1,10,13,15,11,7,0,0,0,0,0,0,0,0},
        {11,8,14,1,10,15,14,13,0,0,0,0,0,0,0,0},
        {6,10,2,6,7,14,9,6,0,0,0,0,0,0,0,0},
        {11,10,7,12,9,0,4,5,0,0,0,0,0,0,0,0},
        {15,1,2,12,7,15,9,9,0,0,0,0,0,0,0,0},
        {2,4,10,1,9,9,4,7,0,0,0,0,0,0,0,0},
        {11,3,9,1,6,12,15,7,0,0,0,0,0,0,0,0},
    };
    pqf_chash_permute(s, &constants[0][0]);
}

static void apply(const CHashVariant *v, const uint8_t *x,
                  const uint8_t *ctr, uint8_t *y, int force_perm)
{
    uint8_t s[192];
    pack_state(x, ctr, s);
    permute(s);
    memcpy(y, s, 184);
    if (!force_perm && v->mode == CH_CTR_FUNC) xor_inplace(y, x, 184);
}

int CryptHash(int bits, const unsigned char *msg, unsigned long long len,
              unsigned char *digest)
{
    CHashVariant v;
    uint8_t x[184] = {0}, y[184], z[184], ctr[8];
    if (!digest) return -2;
    if (!msg && len) return -3;
    if (!make_variant(bits, &v)) return -1;
    if (len < 1472) {
        size_t bytes = len / 8;
        if (bytes) memcpy(x, msg, bytes);
        if (len % 8) x[bytes] = msg[bytes] & (0xffu << (8 - len % 8));
        x[bytes] |= 0x80u >> (len % 8);
        make_CTR_bytes(v.lane_ldrh, 1, ctr);
        apply(&v, x, ctr, y, 1);
        make_CTR_bytes(v.lane_ldrh, 2, ctr);
        apply(&v, x, ctr, z, 1);
        xor_inplace(y, z, bits / 8);
    } else {
        uint8_t *blocks;
        memcpy(x, v.iv, 92);
        make_CTR_bytes(v.lane_inject, 0, ctr);
        apply(&v, x, ctr, y, 0);
        xor_inplace(y + 92, v.iv, 92);
        size_t count = pad_message(msg, len, &blocks);
        for (size_t i = 0; i < count; ++i) {
            memcpy(x, y, 184);
            xor_inplace(x, blocks + 92 * i, 92);
            make_CTR_bytes(v.lane_inject, i + 1, ctr);
            apply(&v, x, ctr, y, 0);
            xor_inplace(y + 92, blocks + 92 * i, 92);
        }
        free(blocks);
        memcpy(x, y, 184);
        make_CTR_bytes(v.lane_gen, 1, ctr);
        apply(&v, x, ctr, y, 0);
    }
    memcpy(digest, y, bits / 8);
    return 0;
}

size_t C_HASH_LDXOF(int variant, const uint8_t *msg, uint64_t len,
                   uint32_t bytes, uint8_t *out)
{
    CHashVariant v;
    uint8_t x[184] = {0}, y[184], z[184], ctr[8];
    if (len >= 1472 || bytes >= (1u << 24) || !make_variant(variant, &v))
        return (size_t)-1;
    if (len / 8) memcpy(x, msg, len / 8);
    if (len % 8) x[len / 8] = msg[len / 8] & (0xffu << (8 - len % 8));
    x[len / 8] |= 0x80u >> (len % 8);
    uint8_t lane = variant == 512 ? 4 : 0x84;
    make_ldxof_counter(lane, bytes, 0, ctr);
    apply(&v, x, ctr, y, 1);
    for (size_t written = 0, i = 1; written < bytes; ++i) {
        make_ldxof_counter(lane, bytes, i, ctr);
        apply(&v, x, ctr, z, 1);
        xor_inplace(z, y, 184);
        size_t n = bytes - written < 184 ? bytes - written : 184;
        memcpy(out + written, z, n);
        written += n;
    }
    return bytes;
}
