#include "parameters.h"
#include "xof.h"
#define DKE_gen_matrix pqf_reference_gen_matrix
#define DKE_getsecretA pqf_reference_getsecretA
#define DKE_getsecretB pqf_reference_getsecretB
#define DKE_geterrorA pqf_reference_geterrorA
#define DKE_geterrorB pqf_reference_geterrorB
#if DKE_MODE == 128
#include "../../../ngcc/kex-01/Implementations/Reference_Implementation/ADKEX-128/random_sampling.c"
#elif DKE_MODE == 256
#include "../../../ngcc/kex-01/Implementations/Reference_Implementation/ADKEX-256/random_sampling.c"
#else
#include "../../../ngcc/kex-01/Implementations/Reference_Implementation/ADKEX-512/random_sampling.c"
#endif
#undef DKE_gen_matrix
#undef DKE_getsecretA
#undef DKE_getsecretB
#undef DKE_geterrorA
#undef DKE_geterrorB

void DKE_getsecretA(poly *r, const unsigned char *seed, uint8_t nonce) {
    uint32_t prefix[8] = {0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,
                         0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e};
    unsigned char tails[8][128] = {{0}}, digests[8][32];
    unsigned char coins[DKE_CBD_BYTES];
    const unsigned rem = DKE_SEEDBYTES % 64;
    const unsigned bits = (DKE_SEEDBYTES + 5) * 8;
    const unsigned hashes = (DKE_CBD_BYTES + 31) / 32;
#if DKE_SEEDBYTES == 64
    pqf_sm3_compress(prefix, seed, 1);
#endif
    for (unsigned base = 0; base < hashes;) {
        unsigned width = hashes-base > 4 ? 8 : 4;
        unsigned active = hashes-base < width ? hashes-base : width;
        for (unsigned lane = 0; lane < (width == 8 ? 1 : width); ++lane) {
#if DKE_SEEDBYTES == 32
            memcpy(tails[lane], seed, 32);
#endif
            tails[lane][rem] = nonce;
            unsigned counter = base + lane + 1;
            for (unsigned byte = 0; byte < 4; ++byte)
                tails[lane][rem+1+byte] = counter >> (24-8*byte);
            tails[lane][rem+5] = 0x80;
            tails[lane][62] = bits >> 8;
            tails[lane][63] = bits;
        }
        if (width == 8)
            pqf_counter_hash8(tails[0], rem+1, prefix, base+1, digests);
        else
            pqf_tail_hash4(tails, 1, prefix, digests);
        unsigned take = DKE_CBD_BYTES - base*32;
        if (take > active*32) take = active*32;
        memcpy(coins+base*32, digests, take);
        base += active;
    }
    centered_binomial(r, coins);
}
void DKE_getsecretB(poly *r, const unsigned char *seed, uint8_t nonce) {
    DKE_getsecretA(r, seed, nonce);
}
void DKE_geterrorA(poly *r, const unsigned char *seed, uint8_t nonce) {
    DKE_getsecretA(r, seed, nonce);
}
void DKE_geterrorB(poly *r, const unsigned char *seed, uint8_t nonce) {
    DKE_getsecretA(r, seed, nonce);
}

typedef struct {
    uint32_t prefix[8];
    unsigned char tail[128];
    unsigned char cache[8][32];
    unsigned counter;
    unsigned used;
} pqf_matrix_stream;

static void refill(pqf_matrix_stream *s) {
    const unsigned rem = (DKE_SEEDBYTES + 2) % 64;
    pqf_counter_hash8(s->tail, rem, s->prefix, s->counter, s->cache);
    s->counter += 8;
    s->used = 0;
}

static void squeeze(pqf_matrix_stream *s, unsigned char *out, unsigned bytes) {
    while (bytes) {
        if (s->used == 256) refill(s);
        unsigned take = 256 - s->used;
        if (take > bytes) take = bytes;
        memcpy(out, (unsigned char *)s->cache + s->used, take);
        s->used += take;
        out += take;
        bytes -= take;
    }
}

void DKE_gen_matrix(polyvec *res, const uint8_t seed[DKE_SEEDBYTES], int transposed) {
    const uint32_t iv[8] = {0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,
                           0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e};
    uint32_t prefix[8];
    memcpy(prefix, iv, sizeof(prefix));
#if DKE_SEEDBYTES == 64
    /* The first 64 bytes are identical for every matrix element/counter. */
    pqf_sm3_compress(prefix, seed, 1);
#endif
    unsigned char buf[DKE_GEN_MATRIX_NBLOCKS * DKE_XOF_BLOCKBYTES];
    for (unsigned i = 0; i < DKE_K; ++i) {
        for (unsigned j = 0; j < DKE_K; ++j) {
            pqf_matrix_stream s = {0};
            memcpy(s.prefix, prefix, sizeof(prefix));
#if DKE_SEEDBYTES == 32
            memcpy(s.tail, seed, 32);
#endif
            const unsigned rem = DKE_SEEDBYTES % 64;
            s.tail[rem] = transposed ? i : j;
            s.tail[rem+1] = transposed ? j : i;
            s.tail[rem+6] = 0x80;
            const unsigned bits = (DKE_SEEDBYTES + 6) * 8;
            s.tail[62] = bits >> 8;
            s.tail[63] = bits;
            s.counter = 1;
            s.used = 256;
            squeeze(&s, buf, sizeof(buf));
            unsigned ctr = rej_uniform(res[i].vec[j].coeffs, DKE_N, buf, sizeof(buf));
            while (ctr < DKE_N) {
                squeeze(&s, buf, DKE_XOF_BLOCKBYTES);
                ctr += rej_uniform(res[i].vec[j].coeffs + ctr, DKE_N-ctr,
                                   buf, DKE_XOF_BLOCKBYTES);
            }
        }
    }
}
