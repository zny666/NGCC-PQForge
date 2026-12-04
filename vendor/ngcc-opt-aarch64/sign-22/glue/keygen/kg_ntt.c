/* AArch64 keygen NTT: Barrett reduction replaces per-butterfly 64-bit % p,
 * twiddle tables replace the per-butterfly w update, and the forward tables
 * are cached per prime so stage-2 resultants (one NTT per prime per minor)
 * do not rebuild them.  Identical residues to the reference NTT. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include "kg_ntt.h"

extern const unsigned rhyme_kg_nprimes;
extern const uint32_t rhyme_kg_primes[];
extern const uint32_t rhyme_kg_roots[];   /* primitive 2048-th roots */

#define KG_MAX_N 1024
#define KG_MAX_PRIMES 2560

uint32_t kg_prime(unsigned idx) { return rhyme_kg_primes[idx]; }
unsigned kg_nprimes(void) { return rhyme_kg_nprimes; }

/* mu = floor(2^64 / p); p < 2^31, inputs < p => product < 2^62. */
static uint32_t g_mu_p;
static uint64_t g_mu_val;
static inline uint64_t kg_mu(uint32_t p) {
    if (p != g_mu_p) { g_mu_p = p; g_mu_val = UINT64_MAX / p; }
    return g_mu_val;
}
static inline uint32_t redmul(uint32_t a, uint32_t b, uint32_t p, uint64_t mu) {
    uint64_t x = (uint64_t)a * b;
    uint64_t q = (uint64_t)(((unsigned __int128)x * mu) >> 64);
    uint64_t r = x - q * (uint64_t)p;
    if (r >= p) r -= p;                 /* Barrett: r < 2p */
    return (uint32_t)r;
}

uint32_t kg_powmod(uint32_t a, uint32_t e, uint32_t p) {
    uint64_t mu = kg_mu(p);
    uint32_t base = (uint32_t)(a % p);
    uint32_t r = (uint32_t)(1u % p);
    while (e) {
        if (e & 1) r = redmul(r, base, p, mu);
        base = redmul(base, base, p, mu);
        e >>= 1;
    }
    return r;
}

static uint32_t kg_psi_raw(unsigned pidx, unsigned n) {
    uint32_t p = rhyme_kg_primes[pidx];
    uint32_t w = rhyme_kg_roots[pidx];
    unsigned e = 2048 / (2 * n);
    return kg_powmod(w, e, p);
}

/* psi = primitive 2n-th root mod p */
uint32_t kg_psi(unsigned pidx, unsigned n) { return kg_psi_raw(pidx, n); }

/* table layout: [0,n) twist psi^i, [n,2n) per-level twiddles */
static void build_fwd(uint32_t *tab, unsigned pidx, unsigned n) {
    uint32_t p = rhyme_kg_primes[pidx];
    uint64_t mu = kg_mu(p);
    uint32_t psi = kg_psi_raw(pidx, n);
    uint32_t wn = redmul(psi, psi, p, mu);
    uint32_t cur = 1;
    for (unsigned i = 0; i < n; i++) {
        tab[i] = cur;
        cur = redmul(cur, psi, p, mu);
    }
    unsigned off = n;
    for (unsigned len = 2; len <= n; len <<= 1) {
        unsigned half = len >> 1;
        uint32_t wl = kg_powmod(wn, n / len, p);
        uint32_t w = 1;
        for (unsigned j = 0; j < half; j++) {
            tab[off + j] = w;
            w = redmul(w, wl, p, mu);
        }
        off += half;
    }
}

static void build_inv(uint32_t *tab, unsigned pidx, unsigned n) {
    uint32_t p = rhyme_kg_primes[pidx];
    uint64_t mu = kg_mu(p);
    uint32_t psi = kg_psi_raw(pidx, n);
    uint32_t wn = redmul(psi, psi, p, mu);
    uint32_t psi_inv = kg_powmod(psi, p - 2, p);
    uint32_t wn_inv = kg_powmod(wn, p - 2, p);
    uint32_t n_inv = kg_powmod((uint32_t)n, p - 2, p);
    uint32_t cur = n_inv;
    for (unsigned i = 0; i < n; i++) {
        tab[i] = cur;
        cur = redmul(cur, psi_inv, p, mu);
    }
    unsigned off = n;
    for (unsigned len = 2; len <= n; len <<= 1) {
        unsigned half = len >> 1;
        uint32_t wl = kg_powmod(wn_inv, n / len, p);
        uint32_t w = 1;
        for (unsigned j = 0; j < half; j++) {
            tab[off + j] = w;
            w = redmul(w, wl, p, mu);
        }
        off += half;
    }
}

typedef struct {
    uint32_t n;
    uint32_t *tab;
} kg_fwd_slot;

static kg_fwd_slot g_fwd_slots[KG_MAX_PRIMES];
/* inverse tables only ever use the few small stage-1 primes: one slot */
static uint32_t g_inv_tab[2 * KG_MAX_N];
static uint32_t g_inv_n;
static uint32_t g_inv_pidx;
static int g_inv_valid;

static void ntt_cyclic(uint32_t *a, unsigned n, const uint32_t *level_tw,
                       uint32_t p, uint64_t mu) {
    for (unsigned i = 1, j = 0; i < n; i++) {
        unsigned bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j |= bit;
        if (i < j) { uint32_t t = a[i]; a[i] = a[j]; a[j] = t; }
    }
    unsigned off = 0;
    for (unsigned len = 2; len <= n; len <<= 1) {
        unsigned half = len >> 1;
        const uint32_t *tw = level_tw + off;
        for (unsigned i = 0; i < n; i += len) {
            for (unsigned k = 0; k < half; k++) {
                uint32_t u = a[i + k];
                uint32_t v = redmul(a[i + k + half], tw[k], p, mu);
                uint32_t s = u + v;              /* < 2p < 2^32 */
                if (s >= p) s -= p;
                a[i + k] = s;
                a[i + k + half] = u >= v ? u - v : u + p - v;
            }
        }
        off += half;
    }
}

void kg_ntt_fwd(uint32_t *a, unsigned n, unsigned pidx) {
    uint32_t p = rhyme_kg_primes[pidx];
    uint64_t mu = kg_mu(p);
    uint32_t *tab;
    if (pidx < KG_MAX_PRIMES) {
        kg_fwd_slot *sl = &g_fwd_slots[pidx];
        if (!sl->tab || sl->n != n) {
            free(sl->tab);
            sl->tab = malloc((size_t)2 * n * 4);
            if (!sl->tab) { sl->n = 0; return; }
            sl->n = n;
            build_fwd(sl->tab, pidx, n);
        }
        tab = sl->tab;
    } else {
        /* out of table: build a temporary one (never hit with current tables) */
        tab = malloc((size_t)2 * n * 4);
        if (!tab) return;
        build_fwd(tab, pidx, n);
    }
    for (unsigned i = 0; i < n; i++)
        a[i] = redmul(a[i], tab[i], p, mu);
    ntt_cyclic(a, n, tab + n, p, mu);
    if (pidx >= KG_MAX_PRIMES) free(tab);
}

void kg_ntt_inv(uint32_t *a, unsigned n, unsigned pidx) {
    uint32_t p = rhyme_kg_primes[pidx];
    uint64_t mu = kg_mu(p);
    if (!g_inv_valid || g_inv_pidx != pidx || g_inv_n != n) {
        build_inv(g_inv_tab, pidx, n);
        g_inv_pidx = pidx;
        g_inv_n = n;
        g_inv_valid = 1;
    }
    ntt_cyclic(a, n, g_inv_tab + n, p, mu);
    for (unsigned i = 0; i < n; i++)
        a[i] = redmul(a[i], g_inv_tab[i], p, mu);
}
