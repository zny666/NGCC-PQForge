#include "SIG_AlgorithmInstance.h"
#include "drng.h"
#include <assert.h>
#include <openssl/evp.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

DRNG_ctx drng_algorithm;

static void digest_output(const unsigned char *pk, size_t pn,
                          const unsigned char *sig, size_t sn)
{
    unsigned char hash[32];
    unsigned int size = 0;
    EVP_MD_CTX *ctx = EVP_MD_CTX_new();
    assert(ctx && EVP_DigestInit_ex(ctx, EVP_sha256(), NULL));
    assert(EVP_DigestUpdate(ctx, pk, pn) && EVP_DigestUpdate(ctx, sig, sn));
    assert(EVP_DigestFinal_ex(ctx, hash, &size) && size == 32);
    EVP_MD_CTX_free(ctx);
    printf("GOLDEN ");
    for (unsigned i = 0; i < size; ++i) printf("%02x", hash[i]);
    printf(" pk=%zu signature=%zu\n", pn, sn);
}

int main(void)
{
    unsigned char seed[48], message[73];
    for (unsigned i = 0; i < sizeof(seed); ++i) seed[i] = (unsigned char)(i + 17);
    for (unsigned i = 0; i < sizeof(message); ++i) message[i] = (unsigned char)(i * 7 + 5);
    unsigned long long pl = sig_get_pk_len_bytes(), sl = sig_get_sk_len_bytes();
    unsigned long long capacity = sig_get_sn_len_bytes(), pn = 0, sn = 0, n = 0;
    unsigned char *pk = calloc(pl, 1), *sk = calloc(sl, 1);
    unsigned char *sig = calloc(capacity, 1), *saved = calloc(capacity, 1);
    assert(pk && sk && sig && saved);
    assert(init_random_number(&drng_algorithm, seed, sizeof(seed)) == 0);
    assert(sig_keygen(pk, &pn, sk, &sn) == 0 && pn == pl && sn == sl);
    puts("KEYGEN PASS"); fflush(stdout);
    assert(init_random_number(&drng_algorithm, seed, sizeof(seed)) == 0);
    assert(sig_sign(sk, sl, message, sizeof(message), sig, &n) == 0 && n <= capacity);
    memcpy(saved, sig, capacity);
    assert(sig_verify(pk, pl, sig, n, message, sizeof(message)) == 0);
    assert(!memcmp(saved, sig, capacity));
    digest_output(pk, pn, sig, n); fflush(stdout);
    assert(init_random_number(&drng_algorithm, seed, sizeof(seed)) == 0);
    unsigned long long repeat = 0;
    assert(sig_sign(sk, sl, message, sizeof(message), sig, &repeat) == 0);
    assert(repeat == n && !memcmp(saved, sig, n));
    message[0] ^= 1;
    assert(sig_verify(pk, pl, sig, n, message, sizeof(message)) != 0);
    message[0] ^= 1;
    sig[0] ^= 1;
    assert(sig_verify(pk, pl, sig, n, message, sizeof(message)) != 0);
    assert(sig_verify(pk, pl, sig, 0, message, sizeof(message)) != 0);
    assert(sig_verify(pk, pl - 1, sig, n, message, sizeof(message)) != 0);
    assert(sig_sign(sk, sl - 1, message, sizeof(message), sig, &repeat) != 0);
    memset(sig, 0, capacity);
    assert(sig_verify(pk, pl, sig, capacity, message, sizeof(message)) != 0);
    free(pk); free(sk); free(sig); free(saved);
    puts("RESULT Phoenix experimental deterministic and memory controls PASS");
    return 0;
}
