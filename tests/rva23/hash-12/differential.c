/* Bit-exact differential: baseline reference lib vs RVA23 overlay lib.
 * Covers byte-aligned and non-byte-aligned message bit lengths, multi-block
 * messages, the two-padding-block boundary, and empty input. */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef int (*crypt_hash_t)(int, const unsigned char *, unsigned long long, unsigned char *);

static uint64_t rs = 0x9e3779b97f4a7c15ULL;
static uint64_t rnd(void)
{
    rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs;
}

int main(int argc, char **argv)
{
    if (argc != 5) {
        fprintf(stderr, "usage: %s baseline.so optimized.so digest_bits trials\n", argv[0]);
        return 2;
    }
    int digest_bits = atoi(argv[3]);
    int trials = atoi(argv[4]);
    void *hb = dlopen(argv[1], RTLD_NOW), *ho = dlopen(argv[2], RTLD_NOW);
    if (!hb || !ho) { fprintf(stderr, "dlopen: %s\n", dlerror()); return 2; }
    crypt_hash_t fb = (crypt_hash_t)dlsym(hb, "CryptHash");
    crypt_hash_t fo = (crypt_hash_t)dlsym(ho, "CryptHash");
    if (!fb || !fo) { fprintf(stderr, "dlsym CryptHash missing\n"); return 2; }

    unsigned rate_bits = 2048U - (unsigned)digest_bits - 64U;
    size_t maxmsg = (size_t)rate_bits * 4 / 8 + 64;
    unsigned char *msg = malloc(maxmsg);
    unsigned char db[256], dopt[256];
    int fail = 0, t;
    unsigned long long lens[64];
    int nl = 0;

    /* Boundary lengths: empty, sub-byte, byte edges, rate edges, multi-block. */
    lens[nl++] = 0; lens[nl++] = 1; lens[nl++] = 7; lens[nl++] = 8; lens[nl++] = 9;
    lens[nl++] = 63; lens[nl++] = 64; lens[nl++] = 65;
    lens[nl++] = rate_bits - 2; lens[nl++] = rate_bits - 1; lens[nl++] = rate_bits;
    lens[nl++] = rate_bits + 1; lens[nl++] = 2 * rate_bits - 1;
    lens[nl++] = 2 * rate_bits; lens[nl++] = 2 * rate_bits + 1;
    lens[nl++] = 3 * rate_bits + 7; lens[nl++] = 448; lens[nl++] = 56 * 8;
    for (t = 0; t < trials; t++) {
        unsigned long long bits;
        if (t < nl) bits = lens[t];
        else bits = rnd() % (rate_bits * 3ULL + 13);
        size_t bytes = (size_t)((bits + 7) / 8);
        size_t i;
        for (i = 0; i < bytes; i++) msg[i] = (unsigned char)rnd();
        /* Trailing unused low bits must not influence the digest. */
        if (bits % 8) msg[bytes - 1] &= (unsigned char)(0xffU << (8 - bits % 8));
        memset(db, 0xa5, sizeof db); memset(dopt, 0x5a, sizeof dopt);
        int rb = fb(digest_bits, msg, bits, db);
        int ro = fo(digest_bits, msg, bits, dopt);
        if (rb != ro || memcmp(db, dopt, (size_t)digest_bits / 8)) {
            printf("FAIL bits=%llu rb=%d ro=%d\n", bits, rb, ro);
            if (++fail > 8) break;
        }
        /* Same message with junk in the unused low bits must give same digest. */
        if (bits % 8) {
            msg[bytes - 1] |= (unsigned char)(rnd() & ((1U << (8 - bits % 8)) - 1));
            memset(dopt, 0, sizeof dopt);
            fo(digest_bits, msg, bits, dopt);
            if (memcmp(db, dopt, (size_t)digest_bits / 8)) {
                printf("FAIL pad-bit-leak bits=%llu\n", bits);
                if (++fail > 8) break;
            }
        }
    }
    printf("DIFFERENTIAL %s: trials=%d digest_bits=%d failures=%d\n",
           fail ? "FAIL" : "OK", t, digest_bits, fail);
    free(msg);
    return fail ? 1 : 0;
}
