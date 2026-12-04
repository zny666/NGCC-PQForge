#include <stddef.h>
#include "drng.h"
_Static_assert(SEEDLEN == 55, "SM3 DRNG SEEDLEN");
_Static_assert(sizeof(unsigned int) == 4, "SM3 word ABI");
_Static_assert(sizeof(DRNG_ctx) == 165, "DRNG state ABI");
_Static_assert(offsetof(DRNG_ctx, V) == 0, "DRNG V ABI");
_Static_assert(offsetof(DRNG_ctx, C) == 55, "DRNG C ABI");
_Static_assert(offsetof(DRNG_ctx, reseed_counter) == 110, "DRNG counter ABI");
#include "../../../_shared/sm3/xof.h"
#include "../../../_shared/sm3/drng_batch.h"

/* Single-stream SM3 compression.  The shared four-lane kernel stays in use
 * for the parallel XOF/DRNG paths; measured on this core the scalar C form
 * schedules better for one long message than the four-lane ring kernel. */
static inline unsigned int pqf_rol32(unsigned int x, unsigned int n)
{
    return (x << n) | (x >> (32 - n));
}

static void pqf_sm3_compress_c(unsigned int dgst[8], const unsigned char *msg,
                               unsigned long long blocks)
{
    unsigned int W[68];
    unsigned int Wp[64];
    unsigned int A, B, C, D, E, F, G, H, SS1, SS2, TT1, TT2;

    while (blocks--) {
        int i;
        for (i = 0; i < 16; i++) {
            W[i] = ((unsigned int)msg[i * 4] << 24)
                 | ((unsigned int)msg[i * 4 + 1] << 16)
                 | ((unsigned int)msg[i * 4 + 2] << 8)
                 | (unsigned int)msg[i * 4 + 3];
        }
        for (; i < 68; i++) {
            unsigned int x = W[i - 16] ^ W[i - 9] ^ pqf_rol32(W[i - 3], 15);
            W[i] = (x ^ pqf_rol32(x, 15) ^ pqf_rol32(x, 23))
                 ^ pqf_rol32(W[i - 13], 7) ^ W[i - 6];
        }
        for (i = 0; i < 64; i++) {
            Wp[i] = W[i] ^ W[i + 4];
        }
        A = dgst[0]; B = dgst[1]; C = dgst[2]; D = dgst[3];
        E = dgst[4]; F = dgst[5]; G = dgst[6]; H = dgst[7];
        for (i = 0; i < 64; i++) {
            unsigned int t = (i < 16) ? 0x79cc4519u : 0x7a879d8au;
            SS1 = pqf_rol32(pqf_rol32(A, 12) + E + pqf_rol32(t, i & 31), 7);
            SS2 = SS1 ^ pqf_rol32(A, 12);
            if (i < 16) {
                TT1 = (A ^ B ^ C) + D + SS2 + Wp[i];
                TT2 = (E ^ F ^ G) + H + SS1 + W[i];
            } else {
                TT1 = ((A & B) | (A & C) | (B & C)) + D + SS2 + Wp[i];
                TT2 = (((F ^ G) & E) ^ G) + H + SS1 + W[i];
            }
            D = C;
            C = pqf_rol32(B, 9);
            B = A;
            A = TT1;
            H = G;
            G = pqf_rol32(F, 19);
            F = E;
            E = TT2 ^ pqf_rol32(TT2, 9) ^ pqf_rol32(TT2, 17);
        }
        dgst[0] ^= A; dgst[1] ^= B; dgst[2] ^= C; dgst[3] ^= D;
        dgst[4] ^= E; dgst[5] ^= F; dgst[6] ^= G; dgst[7] ^= H;
        msg += 64;
    }
}

#define pqf_sm3_compress pqf_sm3_compress_c
#include "../../../_shared/sm3/drng_helpers.inc"
#undef pqf_sm3_compress
