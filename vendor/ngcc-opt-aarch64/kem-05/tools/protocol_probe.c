/* Build separately against reference and candidate; compare complete transcripts. */
#include <stdio.h>
#include "guard.h"
#include "kem.h"
#include "KEM_AlgorithmInstance.h"
#include "drng.h"
#include "hash_wrapper.h"
#include <openssl/evp.h>
#include <openssl/hmac.h>

DRNG_ctx drng_algorithm;
extern AES256_CTR_DRBG_struct DRBG_ctx;

_Static_assert(sizeof(sk_t) == 2 * R_SIZE + ELL_SIZE, "SK ABI");
_Static_assert(sizeof(pk_t) == R_SIZE, "PK ABI");
_Static_assert(sizeof(ct_t) == R_SIZE + ELL_SIZE, "CT ABI");
_Static_assert(sizeof(ss_t) == ELL_SIZE, "SS ABI");
_Static_assert(offsetof(sk_t, sigma) == 2 * R_SIZE, "sigma ABI");
_Static_assert(sizeof(DRNG_ctx) == 165, "official DRNG ABI");
_Static_assert(_Alignof(sk_t) == 1 && _Alignof(pk_t) == 1 &&
               _Alignof(ct_t) == 1 && _Alignof(ss_t) == 1, "packing ABI");

static void record(const void *p, size_t n)
{
    require(fwrite(p, 1, n, stdout) == n);
}

static void state(void)
{
    record(drng_algorithm.V, SEEDLEN);
    record(drng_algorithm.C, SEEDLEN);
    record(drng_algorithm.reseed_counter, SEEDLEN);
    record(DRBG_ctx.Key, sizeof(DRBG_ctx.Key));
    record(DRBG_ctx.V, sizeof(DRBG_ctx.V));
    record(&DRBG_ctx.reseed_counter, sizeof(DRBG_ctx.reseed_counter));
}

static void result(int rc, unsigned long long n)
{
    record(&rc, sizeof(rc)); record(&n, sizeof(n)); state();
}

static void random_continuation(void)
{
    uint8_t bytes[79] = {0};
    int rc = get_random_number(&drng_algorithm, bytes, 631);
    require(rc == 0);
    result(rc, 631); record(bytes, sizeof(bytes));
    rc = randombytes(bytes, sizeof(bytes));
    require(rc == 0);
    result(rc, sizeof(bytes)); record(bytes, sizeof(bytes));
}

/* Independent byte-aligned functionK, using OpenSSL rather than BIKE helpers.
 * 512-bit pseudohash follows reference auxfunc.c:pseudohash_512 exactly. */
static void openssl_sm3(uint8_t out[32], const uint8_t *in, size_t n)
{
    unsigned len = 0;
    require(EVP_Digest(in, n, out, &len, EVP_sm3(), NULL) == 1 && len == 32);
}

static void fallback(uint8_t out[ELL_SIZE], const uint8_t *sk, const uint8_t *ct)
{
    const size_t n = 2 * ELL_SIZE + R_SIZE;
    uint8_t *msg = malloc(n + 2);
    require(msg != NULL);
    memcpy(msg, sk + 2 * R_SIZE, ELL_SIZE);
    memcpy(msg + ELL_SIZE, ct, R_SIZE + ELL_SIZE);
    if (ELL_SIZE == 32) {
        openssl_sm3(out, msg, n);
    } else {
        static const uint8_t key[64] = {
            0x53,0x07,0xf6,0xd5,0xeb,0x6a,0x3c,0xed,
            0x3d,0x24,0xc5,0x3c,0xc9,0xc8,0x2c,0xce,
            0x2f,0x89,0x36,0x39,0x70,0x23,0xf0,0x69,
            0x5c,0x26,0xc8,0x0c,0x1a,0xb1,0x82,0xa7,
            0x1d,0xb0,0x2b,0xa9,0x2f,0x54,0x40,0x18,
            0x11,0x5a,0x96,0xe7,0x19,0x66,0x2c,0xa3,
            0x2b,0x7c,0x7e,0xfc,0x0a,0x6d,0x24,0x82,
            0x15,0x07,0x66,0xba,0x6f,0x65,0x5b,0x8e
        };
        uint8_t pair[64];
        unsigned len = 0;
        msg[n] = 2; msg[n + 1] = 0;
        openssl_sm3(out, msg, n + 2);
        memmove(msg + 2, msg, n);
        msg[0] = 2; msg[1] = 0;
        require(HMAC(EVP_sm3(), key, sizeof(key), msg, n + 2,
                     pair, &len) != NULL && len == 32);
        memcpy(pair + 32, out, 32);
        openssl_sm3(out + 32, pair, sizeof(pair));
    }
    free(msg);
}

int main(void)
{
    require(kem_get_pk_len_bytes() == sizeof(pk_t));
    require(kem_get_sk_len_bytes() == sizeof(sk_t));
    require(kem_get_ct_len_bytes() == sizeof(ct_t));
    require(kem_get_ss_len_bytes() == sizeof(ss_t));
    for (int end = 0; end < 2; ++end)
    for (unsigned trial = 0; trial < 4; ++trial) {
        guard_t pk = guarded(sizeof(pk_t), end), sk = guarded(sizeof(sk_t), end);
        guard_t ct = guarded(sizeof(ct_t), end), ss = guarded(sizeof(ss_t), end);
        uint8_t seed[64];
        for (size_t i = 0; i < sizeof(seed); ++i) seed[i] = (uint8_t)(i + trial * 31);
        require(init_random_number(&drng_algorithm, seed, sizeof(seed)) == 0);
        unsigned long long pn = 0, sn = 0, cn = 0, kn = 0;
        int rc = kem_keygen(pk.p, &pn, sk.p, &sn);
        result(rc, pn); record(&sn, sizeof(sn));
        require(rc == 0 && pn == pk.len && sn == sk.len);
        record(pk.p, pk.len); record(sk.p, sk.len);
        rc = kem_enc(pk.p, pn, ss.p, &kn, ct.p, &cn);
        result(rc, kn); record(&cn, sizeof(cn));
        require(rc == 0 && cn == ct.len && kn == ss.len);
        record(pk.p, pk.len); record(sk.p, sk.len);
        record(ct.p, ct.len); record(ss.p, ss.len);
        guard_check(&pk); guard_check(&sk); guard_check(&ct); guard_check(&ss);
        uint8_t shared[ELL_SIZE];
        memcpy(shared, ss.p, sizeof(shared));
        uint8_t *original = malloc(ct.len);
        require(original != NULL); memcpy(original, ct.p, ct.len);
        /* Intact, single-bit corruption, tail padding, c1 corruption, zero, ff. */
        for (unsigned bad = 0; bad < 6; ++bad) {
            memcpy(ct.p, original, ct.len);
            if (bad == 1) ct.p[0] ^= 1;
            if (bad == 2) ct.p[R_SIZE - 1] ^= 0x80;
            if (bad == 3) ct.p[R_SIZE] ^= 1;
            if (bad == 4) memset(ct.p, 0, ct.len);
            if (bad == 5) memset(ct.p, 0xff, ct.len);
            memset(ss.p, 0xc5, ss.len); kn = UINT64_MAX;
            uint8_t rejected[ELL_SIZE];
            fallback(rejected, sk.p, ct.p);
            rc = kem_dec(sk.p, sn, ct.p, cn, ss.p, &kn);
            result(rc, kn);
            if (bad == 0)
                require(rc == 0 && kn == sizeof(shared) &&
                        memcmp(shared, ss.p, sizeof(shared)) == 0);
            /* Zero c0 decodes to zero error; H has nonzero fixed weight T1,
             * so this case must take the sigma fallback. */
            if (bad == 4)
                require(rc == 0 && kn == ELL_SIZE &&
                        memcmp(rejected, ss.p, ELL_SIZE) == 0);
            record(rejected, sizeof(rejected));
            record(ss.p, ss.len); record(ct.p, ct.len); record(sk.p, sk.len);
            guard_check(&pk); guard_check(&sk); guard_check(&ct); guard_check(&ss);
            /* No hard-coded "failure means nonzero": reference is the oracle. */
        }
        /* Bad lengths must return before consuming randomness or writing SS. */
        for (unsigned bad = 0; bad < 3; ++bad) {
            memset(ss.p, 0xc5, ss.len); kn = UINT64_MAX;
            DRNG_ctx before = drng_algorithm;
            AES256_CTR_DRBG_struct aes_before = DRBG_ctx;
            unsigned long long cn_before = cn;
            rc = bad == 0 ?
                kem_enc(pk.p, pn - 1, ss.p, &kn, ct.p, &cn) :
                kem_dec(sk.p, sn - (bad == 1), ct.p,
                        ct.len - (bad == 2), ss.p, &kn);
            require(rc == -1 && kn == UINT64_MAX);
            require(memcmp(&before, &drng_algorithm, sizeof(before)) == 0);
            require(memcmp(aes_before.Key, DRBG_ctx.Key, sizeof(aes_before.Key)) == 0);
            require(memcmp(aes_before.V, DRBG_ctx.V, sizeof(aes_before.V)) == 0);
            require(aes_before.reseed_counter == DRBG_ctx.reseed_counter);
            require(cn == cn_before);
            for (size_t i = 0; i < ss.len; ++i) require(ss.p[i] == 0xc5);
            result(rc, kn); record(ss.p, ss.len); record(ct.p, ct.len);
            record(pk.p, pk.len); record(sk.p, sk.len);
            guard_check(&pk); guard_check(&sk); guard_check(&ct); guard_check(&ss);
        }
        /* Exact decapsulation SS/CT alias, compared byte-for-byte with reference. */
        memcpy(ct.p, original, ct.len); kn = 0;
        rc = kem_dec(sk.p, sn, ct.p, ct.len, ct.p, &kn);
        result(rc, kn); record(ct.p, ct.len); record(sk.p, sk.len);
        random_continuation();
        free(original);
        guard_free(pk); guard_free(sk); guard_free(ct); guard_free(ss);
    }
    require(fflush(stdout) == 0);
    return 0;
}
