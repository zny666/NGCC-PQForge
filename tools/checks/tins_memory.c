#include TINS_API
#include "drng.h"
#include <assert.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

DRNG_ctx drng_algorithm;

int main(void)
{
    unsigned char seed[48], message[56];
    for (unsigned i = 0; i < sizeof(seed); ++i) seed[i] = (unsigned char)i;
    for (unsigned i = 0; i < sizeof(message); ++i) message[i] = (unsigned char)i;
    unsigned long long pl = sig_get_pk_len_bytes(), sl = sig_get_sk_len_bytes();
    unsigned long long cap = sig_get_sn_len_bytes(), pn = 0, sn = 0, n = 0;
    unsigned char *pk = calloc(pl, 1), *sk = calloc(sl, 1);
    unsigned char *signature = calloc(cap, 1), *saved = calloc(cap, 1);
    assert(pk && sk && signature && saved);
    assert(init_random_number(&drng_algorithm, seed, sizeof(seed)) == 0);
    assert(sig_keygen(pk, &pn, sk, &sn) == 0 && pn == pl && sn == sl);
    assert(sig_sign(sk, sl, message, sizeof(message), signature, &n) == 0 && n <= cap);
    memcpy(saved, signature, cap);
    assert(sig_verify(pk, pl, signature, n, message, sizeof(message)) == 0);
    assert(memcmp(saved, signature, cap) == 0);
    message[0] ^= 1;
    assert(sig_verify(pk, pl, signature, n, message, sizeof(message)) != 0);
    message[0] ^= 1;
    unsigned char tiny = 0;
    assert(sig_verify(pk, pl, &tiny, 0, message, sizeof(message)) == -2);
    assert(sig_verify(pk, pl, &tiny, n - 1, message, sizeof(message)) == -2);
    assert(sig_verify(pk, pl, &tiny, cap + 1, message, sizeof(message)) == -2);
    assert(sig_sign(sk, sl, &tiny, ULLONG_MAX, signature, &n) == -2);
    free(pk); free(sk); free(signature); free(saved);
    printf("RESULT Tins memory controls PASS\n");
    return 0;
}
