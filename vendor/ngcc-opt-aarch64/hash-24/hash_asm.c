/*
 * QuantaSylva Hash (QSH) -- ISO C99 reference implementation (core).
 *
 * Implements the official interface
 *     int CryptHash(int digest_len_bits, const unsigned char *msg,
 *                   unsigned long long msg_len_bits, unsigned char *digest);
 * for QSH-512 (digest_len_bits == 512), QSH-768 (768) and QSH-1024 (1024).
 *
 * Conventions:
 *   - message bits are MSB-first within each byte;
 *   - w-bit words and the 128-bit length field are little-endian;
 *   - digest is the root chaining value serialized little-endian, truncated.
 */
#include <stdint.h>
#include <string.h>
#include <stdlib.h>

#include "CryptHash_AlgorithmInstance.h"

#define U 64u        /* words per state value (4^d, d=3)            */
#define V 32u        /* words per message block (u/2)               */
#define RHO 16u      /* blocks per chunk                            */

#define FLAG_CHUNK_START 1u
#define FLAG_CHUNK_END   2u
#define FLAG_PARENT      4u
#define FLAG_ROOT        8u

/* ----- per-variant parameters ------------------------------------------- */
typedef struct {
    int      w;        /* word width in bits (32 or 64)             */
    int      rounds;   /* n_r full R-rounds (= d*3w/32)             */
    int      n;        /* digest length in bits                     */
    uint64_t iv0;      /* H^{-1}_0 variant constant                 */
    uint64_t mask;     /* (1<<w)-1                                  */
    int      m;        /* message block size in bits (= h/2)        */
} qsh_params;

static int select_params(int digest_len_bits, qsh_params *P)
{
    switch (digest_len_bits) {
    case 512:  P->w = 32; P->rounds = 9;  P->n = 512;  P->iv0 = 17; break;
    case 768:  P->w = 64; P->rounds = 18; P->n = 768;  P->iv0 = 1;  break;
    case 1024: P->w = 64; P->rounds = 18; P->n = 1024; P->iv0 = 7;  break;
    default: return -1;
    }
    P->mask = (P->w == 64) ? ~(uint64_t)0 : (uint64_t)0xFFFFFFFFu;
    P->m = P->w * 32; /* h/2 = (4^3*w)/2 = 32w */
    return 0;
}

/* ----- word primitives -------------------------------------------------- */
static inline uint64_t rotl(uint64_t x, int r, int w, uint64_t mask)
{
    r %= w;
    x &= mask;
    if (r == 0) return x;
    return ((x << r) | (x >> (w - r))) & mask;
}

/* G : quadruple-word transformation (Section 3.1) */
static void Gfunc(uint64_t q[4], const qsh_params *P)
{
    const int w = P->w; const uint64_t mk = P->mask;
    const int s1 = 1, s2 = w / 2 - 1, s3 = 0, s4 = w / 4;
    const int t1 = w / 2, t2 = w / 2 - 4, t3 = w / 4, t4 = w / 4 - 1;
    uint64_t a = q[0], b = q[1], c = q[2], d = q[3];

    a = (a + rotl(b, s1, w, mk)) & mk; d = rotl(d ^ a, t1, w, mk);
    c = (c + rotl(d, s2, w, mk)) & mk; b = rotl(b ^ c, t2, w, mk);
    a = (a + rotl(b, s3, w, mk)) & mk; d = rotl(d ^ a, t3, w, mk);
    c = (c + rotl(d, s4, w, mk)) & mk; b = rotl(b ^ c, t4, w, mk);

    q[0] = a; q[1] = b; q[2] = c; q[3] = d;
}

/* linear index i = 16*x0 + 4*x2 + x1  (Section 3.3) */
static inline unsigned idx(unsigned x0, unsigned x1, unsigned x2)
{
    return 16u * x0 + 4u * x2 + x1;
}

/* apply G to every 4-tuple along axis 0 (vary x0) or axis 1 (vary x1) */
static void G_along(uint64_t *s, int axis, const qsh_params *P)
{
    uint64_t q[4];
    unsigned a, b, k;
    if (axis == 0) {
        for (a = 0; a < 4; a++)        /* a = x1 */
            for (b = 0; b < 4; b++) {  /* b = x2 */
                for (k = 0; k < 4; k++) q[k] = s[idx(k, a, b)];
                Gfunc(q, P);
                for (k = 0; k < 4; k++) s[idx(k, a, b)] = q[k];
            }
    } else { /* axis == 1, vary x1 */
        for (a = 0; a < 4; a++)        /* a = x0 */
            for (b = 0; b < 4; b++) {  /* b = x2 */
                for (k = 0; k < 4; k++) q[k] = s[idx(a, k, b)];
                Gfunc(q, P);
                for (k = 0; k < 4; k++) s[idx(a, k, b)] = q[k];
            }
    }
}

/* P16 plane shuffle (dir=+1) or inverse (dir=-1).
 * plane 0: rows=x0, cols=x1, per x2 ; plane 1: rows=x1, cols=x2, per x0 */
static void apply_plane(uint64_t *s, int dir, int plane)
{
    uint64_t tmp[U];
    unsigned r, c, f, src;
    memcpy(tmp, s, sizeof(tmp));
    if (plane == 0) {
        for (f = 0; f < 4; f++)            /* f = x2 */
            for (r = 0; r < 4; r++)        /* r = x0 */
                for (c = 0; c < 4; c++) {  /* c = x1 */
                    src = (dir == 1) ? (c + r) % 4 : (c + 4 - r % 4) % 4;
                    s[idx(r, c, f)] = tmp[idx(r, src, f)];
                }
    } else {
        for (f = 0; f < 4; f++)            /* f = x0 */
            for (r = 0; r < 4; r++)        /* r = x1 */
                for (c = 0; c < 4; c++) {  /* c = x2 */
                    src = (dir == 1) ? (c + r) % 4 : (c + 4 - r % 4) % 4;
                    s[idx(f, r, c)] = tmp[idx(f, r, src)];
                }
    }
}

/* round function R_{3,w} (Algorithm 1, d=3) */
static void R3(uint64_t *s, const qsh_params *P)
{
    G_along(s, 0, P);                      /* column layer            */
    apply_plane(s, +1, 0); G_along(s, 0, P); apply_plane(s, -1, 0); /* (x0,x1) diag */
    apply_plane(s, +1, 1); G_along(s, 1, P); apply_plane(s, -1, 1); /* (x1,x2) diag */
}

/* permutation E_{3,w} = ChaCha-Bahru (Algorithm 2) */

void pqf_qsh32(uint32_t *, int);
void pqf_qsh64(uint64_t *, int);
static void E3(uint64_t *s, const qsh_params *P)
{
    if (P->w == 32) {
        uint32_t packed[U];
        for (unsigned i=0;i<U;i++) packed[i]=(uint32_t)s[i];
        pqf_qsh32(packed,P->rounds);
        for (unsigned i=0;i<U;i++) s[i]=packed[i];
    } else pqf_qsh64(s,P->rounds);
}


/* compression F_{3,w} (Algorithm 3): H,M -> H'  (all arrays of words) */
static void F3(const uint64_t *H, const uint64_t *M, uint64_t flag,
               uint64_t *Hout, const qsh_params *P)
{
    uint64_t S[U];
    unsigned j;
    for (j = 0; j < V; j++) {
        S[j]     = H[j];
        S[V + j] = (H[V + j] + M[j]) & P->mask;
    }
    S[0] = (S[0] ^ flag) & P->mask;
    E3(S, P);
    for (j = 0; j < V; j++) {
        Hout[j]     = (S[j] + M[j]) & P->mask;
        Hout[V + j] = S[V + j];
    }
}

/* initial state value H^{(0)} = F(0^m, H^{-1}) */
/* Immutable variant states; see independent model in validation evidence. */
static const uint64_t pqf_qsh_initial_512[U] = {
    UINT64_C(0x0000000007499a01), UINT64_C(0x0000000028746253), UINT64_C(0x00000000ec9be175), UINT64_C(0x0000000029c5e753),
    UINT64_C(0x000000005f065f76), UINT64_C(0x0000000095566f10), UINT64_C(0x0000000032363d9c), UINT64_C(0x00000000c083cb7e),
    UINT64_C(0x0000000071ba5034), UINT64_C(0x00000000273fe3ed), UINT64_C(0x000000003ef08910), UINT64_C(0x00000000ef403f0d),
    UINT64_C(0x00000000baa9ee95), UINT64_C(0x00000000ab16ac7a), UINT64_C(0x00000000c0e1f853), UINT64_C(0x0000000007d483f5),
    UINT64_C(0x00000000e851d482), UINT64_C(0x000000003066224c), UINT64_C(0x00000000e31345b1), UINT64_C(0x0000000098929133),
    UINT64_C(0x000000003da6d626), UINT64_C(0x000000001fea4a5a), UINT64_C(0x000000004a2a9612), UINT64_C(0x0000000020036ca0),
    UINT64_C(0x00000000bfd93dba), UINT64_C(0x00000000ffb71434), UINT64_C(0x00000000136bb97d), UINT64_C(0x00000000704a78a3),
    UINT64_C(0x0000000063915722), UINT64_C(0x00000000c9e507d8), UINT64_C(0x0000000073696945), UINT64_C(0x0000000029da7516),
    UINT64_C(0x00000000e99f34aa), UINT64_C(0x00000000715beea6), UINT64_C(0x00000000c1771d45), UINT64_C(0x000000009c1bb1ea),
    UINT64_C(0x00000000ba767c7f), UINT64_C(0x0000000063242a92), UINT64_C(0x000000008963e450), UINT64_C(0x00000000012ec042),
    UINT64_C(0x000000004a71f1bd), UINT64_C(0x00000000de680cd3), UINT64_C(0x00000000358659f7), UINT64_C(0x00000000709f5edf),
    UINT64_C(0x000000003d1fea68), UINT64_C(0x00000000dc8f7c6c), UINT64_C(0x0000000062e1e479), UINT64_C(0x00000000dbc59ee1),
    UINT64_C(0x000000009de969b8), UINT64_C(0x0000000017b2be2f), UINT64_C(0x000000000e6f5437), UINT64_C(0x00000000a2ea29f9),
    UINT64_C(0x000000007f696c63), UINT64_C(0x000000000259d217), UINT64_C(0x000000002bc788cf), UINT64_C(0x000000007e63e73f),
    UINT64_C(0x000000007564d669), UINT64_C(0x000000003c4b2bef), UINT64_C(0x000000009b5cde7d), UINT64_C(0x0000000025d22d2d),
    UINT64_C(0x0000000091751019), UINT64_C(0x000000006dd4e47a), UINT64_C(0x00000000dd99806f), UINT64_C(0x000000007a4f3e1a),
};
static const uint64_t pqf_qsh_initial_768[U] = {
    UINT64_C(0xefff9fecc1ecc495), UINT64_C(0xcd2aec670a91dfef), UINT64_C(0x7d5b0a07ba56336b), UINT64_C(0xfa8054dcd08e0741),
    UINT64_C(0x34e2e3dc742233bd), UINT64_C(0xf02bc7e19f0b6962), UINT64_C(0x48af3a75acb7c5b5), UINT64_C(0xb59bf623dbdeff5d),
    UINT64_C(0xf11b1a41072478ff), UINT64_C(0x6a466260d2f99e59), UINT64_C(0xd55cdbf74ce5975f), UINT64_C(0x12e29535c968a558),
    UINT64_C(0x248be0fa563db080), UINT64_C(0x7907a73fa6c6bb92), UINT64_C(0x389c37ff35f07448), UINT64_C(0xd72852dd9463bb69),
    UINT64_C(0x6ecbe430d7bfa876), UINT64_C(0x00f86ee90bf74b89), UINT64_C(0xda192346c407f3b5), UINT64_C(0x1f87ec34ec7b9401),
    UINT64_C(0x351a7170edda6f41), UINT64_C(0x6a32c6670c96fd62), UINT64_C(0x45a08c6d51275512), UINT64_C(0x0c6774f2a3476c7f),
    UINT64_C(0xcde2bea163ed6d86), UINT64_C(0xea1da0f47f946af2), UINT64_C(0x47937bc661a549d3), UINT64_C(0x6c6a8bbeb1ebd7a1),
    UINT64_C(0x5796e6906355154c), UINT64_C(0xd65cf7dd8c39b51c), UINT64_C(0x5b669afed56024bb), UINT64_C(0x18c44120821f71ad),
    UINT64_C(0x7196c81e418f29c8), UINT64_C(0x6dbcddf4342d5cfa), UINT64_C(0x2577aac7b0c88423), UINT64_C(0x2b7dbc9d943646e6),
    UINT64_C(0x5b169c1f837bdb76), UINT64_C(0xd213634269b0d2bd), UINT64_C(0xbf47e0e88d06f9bb), UINT64_C(0xcd6a07b0f2c54cf5),
    UINT64_C(0x7c2c870659ede14f), UINT64_C(0x5d47d0d5c971d7fb), UINT64_C(0xa364ef6de39187c5), UINT64_C(0xbdc2db5804f31b05),
    UINT64_C(0x349c7e380f1cf1f7), UINT64_C(0xcab63e2d7280eb9a), UINT64_C(0x7e64c89d0d98cc78), UINT64_C(0x1f242944ad66a250),
    UINT64_C(0x7fd497a4f8034eeb), UINT64_C(0x3ffcbad2953273fb), UINT64_C(0x41c05fa96e18a88f), UINT64_C(0x922587c14e767659),
    UINT64_C(0xf86ed849af0c3a6f), UINT64_C(0xf3730714eba5ab7c), UINT64_C(0x81e4845cd4129113), UINT64_C(0x58e651a96ebdb5d1),
    UINT64_C(0x6903175ae7801895), UINT64_C(0xcccaaacc505fbde1), UINT64_C(0xfe5aa2cdd34b6ff0), UINT64_C(0x80692e7501af749d),
    UINT64_C(0xc403004f07afead2), UINT64_C(0x39a4ee29a0e48427), UINT64_C(0xb9fb4bbdd192944a), UINT64_C(0x20e15af064677a95),
};
static const uint64_t pqf_qsh_initial_1024[U] = {
    UINT64_C(0xade288ae275b9709), UINT64_C(0x3c1836f1bf4fe859), UINT64_C(0x22dae4f0febdf98a), UINT64_C(0x132d144e72f7de56),
    UINT64_C(0xd1ce8d5e7656ba34), UINT64_C(0x527128a1cb34cbc9), UINT64_C(0x895703c738183174), UINT64_C(0xa6a39bf1d232446c),
    UINT64_C(0x9e43e594ec4bdf5f), UINT64_C(0x15b65338129764f3), UINT64_C(0x51cd401afbed8c62), UINT64_C(0x3366bef907b39379),
    UINT64_C(0xfba27ab4c6b84714), UINT64_C(0x9d5d79cb6e3f0829), UINT64_C(0xa67d0bf3e7df0916), UINT64_C(0x816126f23752bdc9),
    UINT64_C(0x358befb3a7af4eab), UINT64_C(0x4cbb82b5f9ad4937), UINT64_C(0xf5a7fb1454401118), UINT64_C(0xa7b7a11d2126a68e),
    UINT64_C(0xa6f96c97653ccaed), UINT64_C(0xc4206508a19b3dae), UINT64_C(0xcee436e9615ae41e), UINT64_C(0x2082c51de0d8c9fb),
    UINT64_C(0x2ab892bd781dfe0e), UINT64_C(0x889c7d7afd19c93a), UINT64_C(0xa8f68bee3fa5b27f), UINT64_C(0x157e42b9317c97ce),
    UINT64_C(0x674fbf0a522de44a), UINT64_C(0x825933bb8219f38a), UINT64_C(0x5c4497f950344f82), UINT64_C(0x518116af0f1cfafb),
    UINT64_C(0x7fa243448f13a2e4), UINT64_C(0x114d929240596e86), UINT64_C(0xf45c4b94ca52155c), UINT64_C(0x8cad611cfcfbe3b0),
    UINT64_C(0x913955c2fa634d0f), UINT64_C(0x4dfe2edacdbbc2b2), UINT64_C(0x628e563f3d9a61e0), UINT64_C(0x50e7e111f60640df),
    UINT64_C(0xf8e109ddb674a14d), UINT64_C(0x48ef6f273528c2e2), UINT64_C(0xcd652f9ecba65bce), UINT64_C(0x843c6cd2e27e7f1b),
    UINT64_C(0x15b0b137ef7afea4), UINT64_C(0x02b3becc163852aa), UINT64_C(0x6773a26b25405f7c), UINT64_C(0xc8b694b41dfae741),
    UINT64_C(0xd0afcdb238b2c406), UINT64_C(0x6c1c56c6f926700a), UINT64_C(0xa158c1ecda551aac), UINT64_C(0x57cb72b48bc94e44),
    UINT64_C(0x182df1a84e93bc91), UINT64_C(0x4f04c7ed4fab754a), UINT64_C(0x2c8c2cff95c15d7f), UINT64_C(0x88cf38ae8d89a171),
    UINT64_C(0xde1fb2886c484702), UINT64_C(0xb1b265cbe51c57d1), UINT64_C(0x28e64cdf8b996c44), UINT64_C(0x8fc58f5c0b5bab1f),
    UINT64_C(0x798c5c6eeed3052b), UINT64_C(0xd3593f63c706d85f), UINT64_C(0xb59313aa5fbacf06), UINT64_C(0x94e725d325bf1ace),
};
static void initial_state(uint64_t *H0, const qsh_params *P)
{
#ifdef PQF_QSH_DYNAMIC_INITIAL_STATE
uint64_t Hm1[U], zero[V];
    memset(Hm1, 0, sizeof(Hm1));
    memset(zero, 0, sizeof(zero));
    Hm1[0] = P->iv0 & P->mask;
    F3(Hm1, zero, 0, H0, P);
#else
    const uint64_t *initial = P->n == 512 ? pqf_qsh_initial_512 :
                              P->n == 768 ? pqf_qsh_initial_768 : pqf_qsh_initial_1024;
    memcpy(H0, initial, U * sizeof(uint64_t));
#endif
}

/* ----- padded-message byte access (no full padded buffer) --------------- */
static inline unsigned char high_n_mask(int n) /* keep high n bits */
{
    return (unsigned char)((0xFFu << (8 - n)) & 0xFF);
}

/* return byte i of the padded message */
static unsigned char padded_byte(const unsigned char *msg,
                                 unsigned long long L,        /* bits */
                                 unsigned long long tot_bytes,
                                 unsigned long long i)
{
    unsigned long long full = L >> 3;          /* full message bytes */
    int rem = (int)(L & 7u);                    /* trailing bits      */
    if (i < full) return msg[i];
    if (i == full) {                            /* '1' bit / partial  */
        unsigned char b = 0;
        if (rem) b = (unsigned char)(msg[i] & high_n_mask(rem));
        b |= (unsigned char)(0x80u >> rem);     /* append single 1    */
        return b;
    }
    if (i >= tot_bytes - 16) {                   /* 128-bit length, LE */
        unsigned shift = (unsigned)(i - (tot_bytes - 16)) * 8u;
        if (shift >= 64) return 0;               /* high 64 bits are 0 */
        return (unsigned char)((L >> shift) & 0xFFu);
    }
    return 0;
}

/* build block t into V words (little-endian) */
static void build_block(const unsigned char *msg, unsigned long long L,
                        unsigned long long tot_bytes, unsigned long long t,
                        uint64_t *blk, const qsh_params *P)
{
#if defined(__BYTE_ORDER__) && __BYTE_ORDER__ == __ORDER_LITTLE_ENDIAN__
    unsigned char bytes[256] = {0};
    unsigned block_bytes = (unsigned)(P->m / 8);
    unsigned long long base = t * block_bytes;
    unsigned long long full = L >> 3;
    if (base < full) {
        unsigned long long available = full - base;
        unsigned count = available < block_bytes ? (unsigned)available : block_bytes;
        memcpy(bytes, msg + base, count);
    }
    if (full >= base && full - base < block_bytes) {
        unsigned rem = (unsigned)(L & 7u);
        unsigned char tail = rem ? (unsigned char)(msg[full] & high_n_mask(rem)) : 0;
        bytes[full - base] = (unsigned char)(tail | (0x80u >> rem));
    }
    unsigned long long length_base = tot_bytes - 16;
    if (length_base >= base && length_base - base <= block_bytes - 16)
        memcpy(bytes + (length_base - base), &L, sizeof(L));
    if (P->w == 64) {
        memcpy(blk, bytes, V * sizeof(uint64_t));
    } else {
        for (unsigned j = 0; j < V; j++) {
            uint32_t word;
            memcpy(&word, bytes + j * sizeof(word), sizeof(word));
            blk[j] = word;
        }
    }
#else

    unsigned wb = (unsigned)(P->w / 8);
    unsigned long long base = t * (unsigned long long)(P->m / 8);
    unsigned j, b;
    for (j = 0; j < V; j++) {
        uint64_t word = 0;
        for (b = 0; b < wb; b++)
            word |= (uint64_t)padded_byte(msg, L, tot_bytes, base + j * wb + b) << (8 * b);
        blk[j] = word;
    }

#endif
}

static unsigned long long largest_pow2_lt(unsigned long long n)
{
    unsigned long long p = 1;
    while (p * 2 < n) p *= 2;
    return p;
}

/* recursive tree over cv array; each cv is V/2 words.
 * writes the resulting (V/2)-word chaining value into out. */
static void tree(const uint64_t *cvs, unsigned long long lo, unsigned long long hi,
                 int is_root, uint64_t *out, const qsh_params *P, const uint64_t *H0)
{
    const unsigned half = V / 2;
    if (hi - lo == 1) {
        memcpy(out, cvs + lo * half, half * sizeof(uint64_t));
        return;
    }
    unsigned long long llen = largest_pow2_lt(hi - lo);
    uint64_t left[V / 2], right[V / 2];
    tree(cvs, lo, lo + llen, 0, left, P, H0);
    tree(cvs, lo + llen, hi, 0, right, P, H0);

    uint64_t Mblk[V], I1[U];
    memcpy(Mblk, left, half * sizeof(uint64_t));
    memcpy(Mblk + half, right, half * sizeof(uint64_t));
    uint64_t flag = FLAG_PARENT | (is_root ? FLAG_ROOT : 0);
    F3(H0, Mblk, flag, I1, P);
    memcpy(out, I1, half * sizeof(uint64_t));
}

/* ----- public interface ------------------------------------------------- */
int CryptHash(int digest_len_bits, const unsigned char *msg,
              unsigned long long msg_len_bits, unsigned char *digest)
{
    qsh_params P;
    if (select_params(digest_len_bits, &P)) return -1;

    const unsigned half = V / 2;
    unsigned long long L = msg_len_bits;
    unsigned long long m = (unsigned long long)P.m;
    /* padded length in bits = L + 2m - (L mod m); a multiple of m */
    unsigned long long tot_bits = L + 2ull * m - (L % m);
    unsigned long long tot_bytes = tot_bits / 8ull;
    unsigned long long N = tot_bits / m;                 /* blocks            */
    unsigned long long Pi = (N + RHO - 1) / RHO;         /* chunks            */
    int is_only = (Pi == 1);

    uint64_t one_cv[V/2];
    uint64_t *cvs = Pi==1 ? one_cv :
        (uint64_t *)malloc((size_t)Pi * half * sizeof(uint64_t));
    if (!cvs) return -2;

    uint64_t H0[U];
    initial_state(H0, &P);

    unsigned long long t;
    for (t = 0; t < Pi; t++) {
        unsigned long long start = t * RHO;
        unsigned long long Lc = (start + RHO <= N) ? RHO : (N - start);
        uint64_t H[U];
        memcpy(H, H0, sizeof(H));
        unsigned long long i;
        for (i = 1; i <= Lc; i++) {
            uint64_t blk[V], Hn[U], flag = 0;
            build_block(msg, L, tot_bytes, start + (i - 1), blk, &P);
            if (i == 1)             flag |= FLAG_CHUNK_START;
            if (i == Lc)            flag |= FLAG_CHUNK_END;
            if (i == Lc && is_only) flag |= FLAG_ROOT;
            F3(H, blk, flag, Hn, &P);
            memcpy(H, Hn, sizeof(H));
        }
        memcpy(cvs + t * half, H, half * sizeof(uint64_t));
    }

    uint64_t root[V / 2];
    if (Pi == 1) memcpy(root, cvs, half * sizeof(uint64_t));
    else         tree(cvs, 0, Pi, 1, root, &P, H0);
    if (cvs!=one_cv) free(cvs);

    /* serialize root little-endian, truncate to n bits */
    unsigned wb = (unsigned)(P.w / 8);
    int out_bytes = P.n / 8, produced = 0, j, b;
    for (j = 0; j < (int)half && produced < out_bytes; j++)
        for (b = 0; b < (int)wb && produced < out_bytes; b++)
            digest[produced++] = (unsigned char)((root[j] >> (8 * b)) & 0xFF);
    return 0;
}
