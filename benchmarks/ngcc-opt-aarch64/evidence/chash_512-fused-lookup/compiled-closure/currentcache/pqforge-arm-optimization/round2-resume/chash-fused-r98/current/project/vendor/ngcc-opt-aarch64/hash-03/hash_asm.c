#define CryptHash pqf_reference_CryptHash
#define C_HASH_LDXOF pqf_reference_LDXOF
#include "CryptHash_AlgorithmInstance.c"
#undef CryptHash
#undef C_HASH_LDXOF

extern void pqf_chash_permute(uint8_t *, const uint8_t *);

static void permute(uint8_t *s)
{
    uint8_t constants[28][16] = {{0}};
    for (unsigned r = 0; r < 28; ++r)
        for (unsigned k = 0; k < 8; ++k)
            constants[r][k] = (RC_U32[r] >> (28 - 4 * k)) & 15;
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
