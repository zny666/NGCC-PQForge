#define CryptHash pqf_reference_CryptHash
#include "CryptHash_AlgorithmInstance.c"
#undef CryptHash

extern void pqf_uhash_nibbleperm(const unsigned char *, unsigned char *,
                               const unsigned char *);
extern void pqf_uhash_cipher(unsigned char *, unsigned char *, const unsigned char *);

static void cipher(unsigned char *p, unsigned char *c, const unsigned char *key)
{
    unsigned char rk[52][32], m[8][16], k[8][16];
    static const unsigned order[8] = {2,5,1,0,3,6,7,4};
    memcpy(rk, key, 128);
    memcpy(m, key, 128);
    for (unsigned s = 1; s < 13; ++s) {
        for (unsigned r = 0; r < 8; ++r) memcpy(k[r], m[order[r]], 16);
        for (unsigned i = 0; i < 16; ++i) k[0][i] ^= RC[s][i];
        for (unsigned r = 0; r < 8; ++r)
            pqf_uhash_nibbleperm(k[r], m[r], r % 2 ? G : F);
        memcpy(rk[4 * s], m, 128);
    }
    pqf_uhash_cipher(p, c, &rk[0][0]);
}

int CryptHash(int bits, const unsigned char *msg, unsigned long long len,
              unsigned char *digest)
{
    if (bits != 512 && bits != 768 && bits != 1024) return 0;
    unsigned branches = bits / 256, a = 5 - branches;
    size_t bytes = (size_t)((int)(len / (a * 256)) + 1) * a * 32;
    unsigned char *m = calloc(bytes, 1);
    unsigned char p[4][32] = {{0}}, c[4][32], u[3][32] = {{0}};
    unsigned char fb[32], key[128];
    /* Keep the reference's partial-byte addition (including unused low bits). */
    Padding(msg, m, len, a);
    p[0][30] = branches;
    for (unsigned b = 1; b < branches; ++b) {
        u[b - 1][30 - 8 * b] = branches;
        memcpy(p[b], p[0], 32);
    }
    memcpy(fb, p[0], 32);
    size_t count = bytes / (a * 32);
    for (size_t i = 0; i < count; ++i) {
        for (unsigned b = 1; b < branches; ++b) p[b][31] ^= b;
        memcpy(key, u, (branches - 1) * 32);
        memcpy(key + (branches - 1) * 32, m + i * a * 32, a * 32);
        int final = i + 1 == count;
        if (final) key[127] ^= 15;
        for (unsigned b = 0; b < branches; ++b) {
            if (final && b) key[127] ^= b == 1 ? 31 : b == 3 ? 3 : 1;
            cipher(p[b], c[b], key);
        }
        if (final) {
            for (unsigned b = 0; b < branches; ++b)
                for (unsigned j = 0; j < 32; ++j)
                    digest[32 * b + j] = c[b][j] ^ fb[j];
        } else {
            for (unsigned b = 1; b < branches; ++b)
                for (unsigned j = 0; j < 32; ++j) u[b - 1][j] = c[b][j] ^ fb[j];
            for (unsigned j = 0; j < 32; ++j) p[0][j] = c[0][j] ^ fb[j];
            memcpy(fb, p[0], 32);
            for (unsigned b = 1; b < branches; ++b) memcpy(p[b], p[0], 32);
        }
    }
    free(m);
    return 0;
}
