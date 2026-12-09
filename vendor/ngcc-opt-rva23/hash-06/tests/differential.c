/* Bit-exact differential for Cuishen: baseline reference vs RVA23 overlay.
 * rate_bits is passed in because Cuishen's block size differs from other hashes. */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef int (*crypt_hash_t)(int, const unsigned char *, unsigned long long, unsigned char *);

static uint64_t rs = 0x9e3779b97f4a7c15ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

int main(int argc, char **argv)
{
    if (argc != 6) {
        fprintf(stderr, "usage: %s base.so opt.so digest_bits rate_bits trials\n", argv[0]);
        return 2;
    }
    int digest_bits = atoi(argv[3]);
    unsigned rate_bits = (unsigned)atoi(argv[4]);
    int trials = atoi(argv[5]);
    void *hb = dlopen(argv[1], RTLD_NOW), *ho = dlopen(argv[2], RTLD_NOW);
    if (!hb || !ho) { fprintf(stderr, "dlopen: %s\n", dlerror()); return 2; }
    crypt_hash_t fb = (crypt_hash_t)dlsym(hb, "CryptHash");
    crypt_hash_t fo = (crypt_hash_t)dlsym(ho, "CryptHash");
    if (!fb || !fo) { fprintf(stderr, "dlsym CryptHash missing\n"); return 2; }

    size_t maxmsg = (size_t)rate_bits * 4 / 8 + 64;
    unsigned char *msg = malloc(maxmsg);
    unsigned char db[256], dopt[256];
    int fail = 0, t;
    unsigned long long lens[64];
    int nl = 0;
    lens[nl++] = 0; lens[nl++] = 1; lens[nl++] = 7; lens[nl++] = 8; lens[nl++] = 9;
    lens[nl++] = 63; lens[nl++] = 64; lens[nl++] = 65;
    lens[nl++] = rate_bits - 2; lens[nl++] = rate_bits - 1; lens[nl++] = rate_bits;
    lens[nl++] = rate_bits + 1; lens[nl++] = 2 * rate_bits - 1;
    lens[nl++] = 2 * rate_bits; lens[nl++] = 2 * rate_bits + 1;
    lens[nl++] = 3 * rate_bits + 7; lens[nl++] = 448; lens[nl++] = 56 * 8;

    for (t = 0; t < trials; t++) {
        unsigned long long bits = t < nl ? lens[t] : rnd() % (rate_bits * 3ULL + 13);
        size_t bytes = (size_t)((bits + 7) / 8), i;
        for (i = 0; i < bytes; i++) msg[i] = (unsigned char)rnd();
        if (bits % 8) msg[bytes - 1] &= (unsigned char)(0xffU << (8 - bits % 8));
        memset(db, 0xa5, sizeof db); memset(dopt, 0x5a, sizeof dopt);
        int rb = fb(digest_bits, msg, bits, db);
        int ro = fo(digest_bits, msg, bits, dopt);
        if (rb != ro || memcmp(db, dopt, (size_t)digest_bits / 8)) {
            printf("FAIL bits=%llu rb=%d ro=%d\n", bits, rb, ro);
            if (++fail > 8) break;
        }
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
    printf("DIFFERENTIAL %s: trials=%d digest_bits=%d rate_bits=%u failures=%d\n",
           fail ? "FAIL" : "OK", t, digest_bits, rate_bits, fail);
    free(msg);
    return fail ? 1 : 0;
}
