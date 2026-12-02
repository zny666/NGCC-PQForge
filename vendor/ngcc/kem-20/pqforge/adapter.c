/* External, pinned Frost reference implementation; no upstream code is vendored. */
#include "internal.h"
#include PQF_FROST_HEADER
#include "fips202.h"
#include <openssl/evp.h>
#include <pthread.h>
#include <string.h>
#define CAT_(a,b) a##b
#define CAT(a,b) CAT_(a,b)
#define TEXT_(x) #x
#define TEXT(x) TEXT_(x)
#define KEYGEN CAT(crypto_kem_keypair_Frost,PQF_FROST_LEVEL)
#define ENCAPS CAT(crypto_kem_enc_Frost,PQF_FROST_LEVEL)
#define DECAPS CAT(crypto_kem_dec_Frost,PQF_FROST_LEVEL)
#define PK_OFFSET (CRYPTO_SECRETKEYBYTES - CRYPTO_PUBLICKEYBYTES - 32 - CRYPTO_BYTES)

static _Thread_local PQF_RANDOM_FN active_rng;
static _Thread_local void *active_user;
static _Thread_local int rng_failed;
static _Thread_local int primitive_failed;
/* The submitted software AES uses a global state pointer; serialize core calls.
 * Separate parameter DSOs have separate locks. A future reentrant AES adapter
 * can remove this limitation after its own KAT and performance validation. */
static pthread_mutex_t core_lock = PTHREAD_MUTEX_INITIALIZER;
/* API_PKC byte-aligned pseudoXOF: SM3(input || counter_be32), counter starts at 1.
 * OpenSSL supplies SM3; this adapter avoids the submitted auxiliary C's UB. */
int pseudoXOF(unsigned long long out_bits, const unsigned char *in,
              unsigned long long in_bits, unsigned char *out)
{
    if ((out_bits | in_bits) & 7u || out_bits/8 > SIZE_MAX || in_bits/8 > SIZE_MAX) {
        primitive_failed = 1; return -1;
    }
    size_t remaining = (size_t)(out_bits/8), input_len = (size_t)(in_bits/8);
    EVP_MD_CTX *ctx = EVP_MD_CTX_new();
    if (!ctx) { primitive_failed = 1; return -1; }
    int rc = 0;
    for (uint32_t counter = 1; remaining; ++counter) {
        uint8_t c[4] = {(uint8_t)(counter >> 24), (uint8_t)(counter >> 16),
                        (uint8_t)(counter >> 8), (uint8_t)counter}, digest[32];
        unsigned n = 0;
        if (!counter || !EVP_DigestInit_ex(ctx, EVP_sm3(), NULL) ||
            !EVP_DigestUpdate(ctx, in, input_len) || !EVP_DigestUpdate(ctx, c, sizeof(c)) ||
            !EVP_DigestFinal_ex(ctx, digest, &n) || n != sizeof(digest)) {
            primitive_failed = 1; rc = -1; break;
        }
        size_t take = remaining < sizeof(digest) ? remaining : sizeof(digest);
        memcpy(out, digest, take); out += take; remaining -= take;
        volatile uint8_t *p = digest;
        for (size_t j = 0; j < sizeof(digest); ++j) p[j] = 0;
    }
    EVP_MD_CTX_free(ctx); return rc;
}
int randombytes(unsigned char *out, unsigned long long len)
{
    int rc = !active_rng || len > SIZE_MAX ? -1 : active_rng(active_user, out, (size_t)len);
    if (rc) rng_failed = 1;
    return rc;
}
static int keygen(PQF_RANDOM_FN rng, void *user, uint8_t *pk, uint8_t *sk)
{
    PQF_RANDOM_FN old = active_rng; void *old_user = active_user; int old_failed = rng_failed;
    int old_primitive = primitive_failed;
    active_rng = rng; active_user = user; rng_failed = 0; primitive_failed = 0;
    pthread_mutex_lock(&core_lock);
    int rc = KEYGEN(pk, sk);
    pthread_mutex_unlock(&core_lock);
    int status = rc || primitive_failed ? (rng_failed ? PQF_ERR_RANDOM : PQF_ERR_INTERNAL) : PQF_OK;
    active_rng = old; active_user = old_user; rng_failed = old_failed;
    primitive_failed = old_primitive; return status;
}
static int encaps(PQF_RANDOM_FN rng, void *user, const uint8_t *pk, uint8_t *ct, uint8_t *ss)
{
    PQF_RANDOM_FN old = active_rng; void *old_user = active_user; int old_failed = rng_failed;
    int old_primitive = primitive_failed;
    active_rng = rng; active_user = user; rng_failed = 0; primitive_failed = 0;
    pthread_mutex_lock(&core_lock);
    int rc = ENCAPS(ct, ss, pk);
    pthread_mutex_unlock(&core_lock);
    int status = rc || primitive_failed ? (rng_failed ? PQF_ERR_RANDOM : PQF_ERR_INTERNAL) : PQF_OK;
    active_rng = old; active_user = old_user; rng_failed = old_failed;
    primitive_failed = old_primitive; return status;
}
static int decaps(const uint8_t *sk, const uint8_t *ct, uint8_t *ss)
{
    int old = primitive_failed; primitive_failed = 0;
    pthread_mutex_lock(&core_lock);
    int rc = DECAPS(ss, ct, sk);
    pthread_mutex_unlock(&core_lock);
    int status = rc || primitive_failed ? PQF_ERR_INTERNAL : PQF_OK;
    primitive_failed = old; return status;
}
static int validate_private(const uint8_t *sk)
{
    uint8_t hash[32];
    int old = primitive_failed; primitive_failed = 0;
#if PQF_FROST_LEVEL == 128
    shake128(hash, sizeof(hash), sk + PK_OFFSET, CRYPTO_PUBLICKEYBYTES);
    const unsigned bits = 3, eta = 2;
#else
    shake256(hash, sizeof(hash), sk + PK_OFFSET, CRYPTO_PUBLICKEYBYTES);
    const unsigned bits = 2, eta = 1;
#endif
    unsigned invalid = (unsigned)primitive_failed;
    primitive_failed = old;
    /* Upstream packs each signed coefficient MSB first, in its low 2/3 bits. */
    for (size_t bit = 0; bit < (size_t)PK_OFFSET * 8; bit += bits) {
        unsigned value = 0;
        for (unsigned j = 0; j < bits; ++j)
            value = (value << 1) | ((sk[(bit+j)/8] >> (7-(bit+j)%8)) & 1u);
        invalid |= value > eta && value < (1u << bits) - eta;
    }
    for (size_t i = 0; i < sizeof(hash); ++i)
        invalid |= hash[i] ^ sk[PK_OFFSET + CRYPTO_PUBLICKEYBYTES + i];
    volatile uint8_t *p = hash;
    for (size_t i = 0; i < sizeof(hash); ++i) p[i] = 0;
    return invalid ? -1 : 0;
}
PQF_API const PQF_IMPL *PQF_IMPL_ID(void)
{
    static const PQF_IMPL impl = {
        { "mamba-frost-ngcc2026-" TEXT(PQF_FROST_LEVEL) "-aes-apipkc", "scalar",
          PQF_UPSTREAM_COMMIT, PQF_FROST_LEVEL, CRYPTO_PUBLICKEYBYTES,
          CRYPTO_SECRETKEYBYTES, CRYPTO_CIPHERTEXTBYTES, CRYPTO_BYTES, 1, 0 },
        keygen, encaps, decaps, validate_private, PK_OFFSET
    };
    return &impl;
}
