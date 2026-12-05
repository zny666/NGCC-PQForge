#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <openssl/evp.h>
#include "link_kem.h"
#include "drng.h"
#include "params.h"

#define CHECK(x) do { if (!(x)) { fprintf(stderr, "FAIL line %d case %u\n", __LINE__, case_id); exit(1); } } while (0)
static unsigned int case_id, rejection_cases, cross_cases, length_cases;
static FILE *evidence;
typedef unsigned long long ull;
typedef struct {
    ngcc_kem_api_t api;
    int (*seed)(const unsigned char *, ull);
    int (*random)(unsigned char *, ull);
    DRNG_ctx *state;
} module;
typedef struct {
    unsigned char raw[WEAVER_SECRETKEYBYTES + 64];
    size_t off, n;
} guarded;
static guarded allocbuf(size_t n, unsigned int off)
{
    guarded b;
    memset(&b, 0, sizeof(b));
    memset(b.raw, 0xa5, sizeof(b.raw));
    b.off = 16 + off;
    b.n = n;
    return b;
}
static unsigned char *ptr(guarded *b) { return b->raw + b->off; }
static void guard(guarded *b)
{
    for (size_t i = 0; i < sizeof(b->raw); ++i)
        if (i < b->off || i >= b->off + b->n) CHECK(b->raw[i] == 0xa5);
}
static void record(const void *p, size_t n) { CHECK(fwrite(p, 1, n, evidence) == n); }
static void equal(guarded *a, guarded *b)
{
    guard(a); guard(b);
    CHECK(a->n == b->n && memcmp(ptr(a), ptr(b), a->n) == 0);
    record(ptr(a), a->n);
}
static module load(const char *path)
{
    module m;
    void *h = dlopen(path, RTLD_NOW | RTLD_LOCAL);
    CHECK(h != NULL);
#define X(field, symbol) m.api.field = (void *)dlsym(h, symbol); CHECK(m.api.field != NULL);
    NGCC_KEM_SYMBOLS
#undef X
    m.seed = (void *)dlsym(h, "ngcc_seed");
    m.random = (void *)dlsym(h, "ngcc_random");
    m.state = dlsym(h, "drng_algorithm");
    CHECK(m.seed && m.random && m.state);
    return m;
}
static void states(module *a, module *b)
{
    CHECK(memcmp(a->state, b->state, sizeof(DRNG_ctx)) == 0);
    record(a->state, sizeof(DRNG_ctx));
}
static void fallback(unsigned char out[16], unsigned char *sk, unsigned char *ct)
{
    unsigned char in[WEAVER_SYMBYTES + WEAVER_CIPHERTEXTBYTES + 4], digest[32];
    unsigned int len = 0;
    memcpy(in, sk + WEAVER_SK_Z_OFFSET, WEAVER_SYMBYTES);
    memcpy(in + WEAVER_SYMBYTES, ct, WEAVER_CIPHERTEXTBYTES);
    memset(in + sizeof(in) - 4, 0, 4);
    in[sizeof(in) - 1] = 1;
    CHECK(EVP_Digest(in, sizeof(in), digest, &len, EVP_sm3(), NULL) == 1 && len == 32);
    memcpy(out, digest, 16);
}
int main(int argc, char **argv)
{
    CHECK(argc == 4);
    evidence = fopen(argv[3], "wb");
    CHECK(evidence != NULL);
    module m[2] = {load(argv[1]), load(argv[2])};
    for (unsigned int s = 0; s < 2; ++s) {
        CHECK(m[s].api.get_pk_len_bytes() == WEAVER_PUBLICKEYBYTES);
        CHECK(m[s].api.get_sk_len_bytes() == WEAVER_SECRETKEYBYTES);
        CHECK(m[s].api.get_ct_len_bytes() == WEAVER_CIPHERTEXTBYTES);
        CHECK(m[s].api.get_ss_len_bytes() == WEAVER_SSBYTES);
    }
    for (case_id = 0; case_id < 8; ++case_id) {
        guarded pk[2], sk[2], ct[2], ss[2], dec[2];
        unsigned char seed[48];
        for (unsigned int j = 0; j < 48; ++j) seed[j] = j + 19 * case_id;
        record(seed, sizeof(seed));
        for (unsigned int s = 0; s < 2; ++s) {
            pk[s] = allocbuf(WEAVER_PUBLICKEYBYTES, case_id);
            sk[s] = allocbuf(WEAVER_SECRETKEYBYTES, case_id);
            ct[s] = allocbuf(WEAVER_CIPHERTEXTBYTES, case_id);
            ss[s] = allocbuf(WEAVER_SSBYTES, case_id);
            dec[s] = allocbuf(WEAVER_SSBYTES, case_id);
            CHECK(m[s].seed(seed, sizeof(seed)) == 0);
            ull pl = 999, sl = 999;
            CHECK(m[s].api.keygen(ptr(&pk[s]), &pl, ptr(&sk[s]), &sl) == 0);
            CHECK(pl == WEAVER_PUBLICKEYBYTES && sl == WEAVER_SECRETKEYBYTES);
        }
        equal(&pk[0], &pk[1]); equal(&sk[0], &sk[1]); states(&m[0], &m[1]);
        for (unsigned int s = 0; s < 2; ++s) {
            ull sl = 999, cl = 999;
            CHECK(m[s].api.enc(ptr(&pk[s]), WEAVER_PUBLICKEYBYTES,
                  ptr(&ss[s]), &sl, ptr(&ct[s]), &cl) == 0);
            CHECK(sl == WEAVER_SSBYTES && cl == WEAVER_CIPHERTEXTBYTES);
        }
        equal(&ct[0], &ct[1]); equal(&ss[0], &ss[1]); states(&m[0], &m[1]);
        DRNG_ctx before[2] = {*m[0].state, *m[1].state};
        for (unsigned int s = 0; s < 2; ++s) {
            for (unsigned int other = 0; other < 2; ++other) {
                ull sl = 999;
                CHECK(m[s].api.dec(ptr(&sk[other]), WEAVER_SECRETKEYBYTES,
                      ptr(&ct[other]), WEAVER_CIPHERTEXTBYTES, ptr(&dec[s]), &sl) == 0);
                CHECK(sl == WEAVER_SSBYTES && memcmp(ptr(&dec[s]), ptr(&ss[other]), 16) == 0);
                guard(&dec[s]); record(ptr(&dec[s]), 16);
                if (s != other) ++cross_cases;
            }
            CHECK(memcmp(m[s].state, &before[s], sizeof(DRNG_ctx)) == 0);
        }
        /* Real contract: ignored lengths, fully allocated inputs, success. */
        const ull badlens[] = {0, 1, WEAVER_CIPHERTEXTBYTES - 1, WEAVER_CIPHERTEXTBYTES + 1, ~0ULL};
        for (unsigned int q = 0; q < 5; ++q) {
            for (unsigned int s = 0; s < 2; ++s) {
                ull sl = 999;
                CHECK(m[s].api.dec(ptr(&sk[s]), badlens[q], ptr(&ct[s]), badlens[q],
                      ptr(&dec[s]), &sl) == 0 && sl == 16);
                CHECK(memcmp(ptr(&dec[s]), ptr(&ss[s]), 16) == 0);
                guard(&dec[s]); ++length_cases;
            }
        }
        /* Bit flips in both ciphertext components, dense and wrong-key inputs. */
        for (unsigned int q = 0; q < 8; ++q) {
            guarded bad = ct[0], key = sk[0];
            if (q < 4) {
                const unsigned int pos[] = {0, 719, 720, 815};
                ptr(&bad)[pos[q]] ^= (unsigned char)(1U << (case_id % 8));
            } else if (q < 6) memset(ptr(&bad), q == 4 ? 0 : 255, bad.n);
            else if (q == 6) ptr(&key)[WEAVER_SK_HPK_OFFSET] ^= 1;
            else {
                unsigned char other_seed[48];
                memcpy(other_seed, seed, 48); other_seed[0] ^= 0x80;
                ull pl, sl;
                guarded otherpk = allocbuf(WEAVER_PUBLICKEYBYTES, case_id);
                CHECK(m[0].seed(other_seed, 48) == 0);
                CHECK(m[0].api.keygen(ptr(&otherpk), &pl, ptr(&key), &sl) == 0);
                *m[0].state = before[0];
                guard(&otherpk);
            }
            record(ptr(&key), key.n); record(ptr(&bad), bad.n);
            unsigned char expected[16];
            fallback(expected, ptr(&key), ptr(&bad));
            for (unsigned int s = 0; s < 2; ++s) {
                ull sl = 999;
                CHECK(m[s].api.dec(ptr(&key), key.n, ptr(&bad), bad.n, ptr(&dec[s]), &sl) == 0);
                CHECK(sl == 16 && memcmp(ptr(&dec[s]), expected, 16) == 0);
                CHECK(memcmp(m[s].state, &before[s], sizeof(DRNG_ctx)) == 0);
                ++rejection_cases;
            }
            equal(&dec[0], &dec[1]); guard(&key); guard(&bad); states(&m[0], &m[1]);
        }
        /* Encapsulation length parameter is also ignored by this installed API. */
        for (unsigned int q = 0; q < 3; ++q) {
            for (unsigned int s = 0; s < 2; ++s) {
                *m[s].state = before[s];
                ull sl = 999, cl = 999;
                CHECK(m[s].api.enc(ptr(&pk[s]), badlens[q], ptr(&ss[s]), &sl,
                      ptr(&ct[s]), &cl) == 0);
                CHECK(sl == 16 && cl == WEAVER_CIPHERTEXTBYTES);
                ++length_cases;
            }
            equal(&ct[0], &ct[1]); equal(&ss[0], &ss[1]); states(&m[0], &m[1]);
        }
        unsigned char tail[2][64];
        for (unsigned int s = 0; s < 2; ++s) CHECK(m[s].random(tail[s], 512) == 0);
        CHECK(memcmp(tail[0], tail[1], 64) == 0); record(tail[0], 64); states(&m[0], &m[1]);
        equal(&pk[0], &pk[1]); equal(&sk[0], &sk[1]);
    }
    CHECK(fclose(evidence) == 0);
    printf("PASS 8 exact pk/sk/ct/ss cases, %u cross-decaps, %u malformed implicit-rejection calls independently checked with OpenSSL SM3, %u ignored-length calls; guards offsets0..7 and post-rejection DRNG equality\n",
        cross_cases, rejection_cases, length_cases);
    return 0;
}
