/* RVV/optimized SM3 overlay for Aigis-Enc+ (full-copy of reference auxfunc.c
 * with two verified replacements):
 *  1. sm3_bit_compress: register-resident fully-unrolled scalar version
 *     (same variant constants T16..63=0x7a879d8a, same chaining semantics);
 *  2. pseudoXOF: counter-batched 8-way RVV compression fast path for
 *     byte-aligned single-block messages, scalar fallback otherwise.
 * Everything else verbatim from the reference. KAT + differential verified. */
#include <stdint.h>
#include <string.h>

/*
The software is provided by the Institute of Commercial Cryptography Standards
(ICCS), and is used for algorithm submissions in the Next-generation Commercial
Cryptographic Algorithms Program (NGCC).

ICCS doesn't represent or warrant that the operation of the software will be
uninterrupted or error-free in all cases. ICCS will take no responsibility for
the use of the software or the results thereof, if the software is used for any
other purposes.
*/

#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include "auxfunc.h"

#define L1 512
#define L2 256
#define HASH_SUCCESS 0
#define XOF_SUCCESS 0
#define MEMORY_ALLOCATION_FAILED -2
#define HASH_FAILED -3
#define INVALID_DIGESTBITLEN -4

#define FF1(x, y, z) ((x) ^ (y) ^ (z))
#define FF2(x, y, z) (((x) & (y)) | ((x) & (z)) | ((y) & (z)))
#define GG1(x, y, z) ((x) ^ (y) ^ (z))
#define GG2(x, y, z) ((((y) ^ (z)) & (x)) ^ (z))
#define L_SHIFT(a, n) ((a) << (n) | ((a) & 0xFFFFFFFF) >> (32 - (n)))
#define P0(x) ((x) ^ L_SHIFT((x), 9) ^ L_SHIFT((x), 17))
#define P1(x) ((x) ^ L_SHIFT((x), 15) ^ L_SHIFT((x), 23))
#define PUT32(a, b) ((a)[0] = (unsigned char)((b) >> 24), \
					 (a)[1] = (unsigned char)((b) >> 16), \
					 (a)[2] = (unsigned char)((b) >> 8),  \
					 (a)[3] = (unsigned char)(b))

// GB/T 32905-2016
static void sm3_bit_init(unsigned int *init_digest)
{
	init_digest[0] = 0x7380166F;
	init_digest[1] = 0x4914B2B9;
	init_digest[2] = 0x172442D7;
	init_digest[3] = 0xDA8A0600;
	init_digest[4] = 0xA96F30BC;
	init_digest[5] = 0x163138AA;
	init_digest[6] = 0xE38DEE4D;
	init_digest[7] = 0xB0FB0E4E;
}

/* Optimized single-stream SM3 compression (register-resident state, fully
 * unrolled 64 rounds, compile-time rotated round constants). Semantics and
 * variant constants (T16..63 = 0x7a879d8a) identical to the reference
 * sm3_bit_compress; verified by differential test and full KAT. */
#define ROL(x,n) (((x) << (n)) | ((x) >> (32 - (n))))
#define P0(x) ((x) ^ ROL(x,9) ^ ROL(x,17))
static void sm3_bit_compress(unsigned int dgst[8], const unsigned char *msg, unsigned long long blocks)
{
    unsigned int A = dgst[0], B = dgst[1], C = dgst[2], D = dgst[3];
    unsigned int E = dgst[4], F = dgst[5], G = dgst[6], H = dgst[7];
    while (blocks--) {
        unsigned int W[68];
        unsigned int SS1, SS2, TT1, TT2;
        for (int i = 0; i < 16; i++)
            W[i] = ((unsigned int)msg[4*i] << 24) | ((unsigned int)msg[4*i+1] << 16) |
                   ((unsigned int)msg[4*i+2] << 8) | (unsigned int)msg[4*i+3];
        for (int i = 16; i < 68; i++) {
            unsigned int x = W[i-16] ^ W[i-9] ^ ROL(W[i-3],15);
            W[i] = (x ^ ROL(x,15) ^ ROL(x,23)) ^ ROL(W[i-13],7) ^ W[i-6];
        }
    SS1 = ROL(ROL(A,12) + E + 0x79cc4519u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[0] ^ W[4]); \
    TT2 = (E^F^G) + H + SS1 + W[0]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xf3988a32u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[1] ^ W[5]); \
    TT2 = (E^F^G) + H + SS1 + W[1]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xe7311465u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[2] ^ W[6]); \
    TT2 = (E^F^G) + H + SS1 + W[2]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xce6228cbu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[3] ^ W[7]); \
    TT2 = (E^F^G) + H + SS1 + W[3]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x9cc45197u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[4] ^ W[8]); \
    TT2 = (E^F^G) + H + SS1 + W[4]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x3988a32fu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[5] ^ W[9]); \
    TT2 = (E^F^G) + H + SS1 + W[5]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x7311465eu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[6] ^ W[10]); \
    TT2 = (E^F^G) + H + SS1 + W[6]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xe6228cbcu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[7] ^ W[11]); \
    TT2 = (E^F^G) + H + SS1 + W[7]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xcc451979u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[8] ^ W[12]); \
    TT2 = (E^F^G) + H + SS1 + W[8]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x988a32f3u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[9] ^ W[13]); \
    TT2 = (E^F^G) + H + SS1 + W[9]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x311465e7u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[10] ^ W[14]); \
    TT2 = (E^F^G) + H + SS1 + W[10]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x6228cbceu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[11] ^ W[15]); \
    TT2 = (E^F^G) + H + SS1 + W[11]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xc451979cu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[12] ^ W[16]); \
    TT2 = (E^F^G) + H + SS1 + W[12]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x88a32f39u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[13] ^ W[17]); \
    TT2 = (E^F^G) + H + SS1 + W[13]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x11465e73u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[14] ^ W[18]); \
    TT2 = (E^F^G) + H + SS1 + W[14]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x228cbce6u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = (A^B^C) + D + SS2 + (W[15] ^ W[19]); \
    TT2 = (E^F^G) + H + SS1 + W[15]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x9d8a7a87u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[16] ^ W[20]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[16]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x3b14f50fu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[17] ^ W[21]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[17]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x7629ea1eu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[18] ^ W[22]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[18]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xec53d43cu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[19] ^ W[23]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[19]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xd8a7a879u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[20] ^ W[24]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[20]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xb14f50f3u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[21] ^ W[25]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[21]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x629ea1e7u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[22] ^ W[26]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[22]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xc53d43ceu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[23] ^ W[27]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[23]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x8a7a879du, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[24] ^ W[28]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[24]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x14f50f3bu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[25] ^ W[29]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[25]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x29ea1e76u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[26] ^ W[30]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[26]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x53d43cecu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[27] ^ W[31]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[27]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xa7a879d8u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[28] ^ W[32]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[28]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x4f50f3b1u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[29] ^ W[33]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[29]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x9ea1e762u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[30] ^ W[34]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[30]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x3d43cec5u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[31] ^ W[35]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[31]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x7a879d8au, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[32] ^ W[36]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[32]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xf50f3b14u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[33] ^ W[37]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[33]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xea1e7629u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[34] ^ W[38]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[34]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xd43cec53u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[35] ^ W[39]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[35]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xa879d8a7u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[36] ^ W[40]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[36]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x50f3b14fu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[37] ^ W[41]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[37]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xa1e7629eu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[38] ^ W[42]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[38]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x43cec53du, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[39] ^ W[43]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[39]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x879d8a7au, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[40] ^ W[44]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[40]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x0f3b14f5u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[41] ^ W[45]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[41]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x1e7629eau, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[42] ^ W[46]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[42]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x3cec53d4u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[43] ^ W[47]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[43]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x79d8a7a8u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[44] ^ W[48]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[44]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xf3b14f50u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[45] ^ W[49]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[45]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xe7629ea1u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[46] ^ W[50]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[46]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xcec53d43u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[47] ^ W[51]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[47]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x9d8a7a87u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[48] ^ W[52]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[48]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x3b14f50fu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[49] ^ W[53]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[49]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x7629ea1eu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[50] ^ W[54]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[50]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xec53d43cu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[51] ^ W[55]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[51]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xd8a7a879u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[52] ^ W[56]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[52]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xb14f50f3u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[53] ^ W[57]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[53]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x629ea1e7u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[54] ^ W[58]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[54]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xc53d43ceu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[55] ^ W[59]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[55]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x8a7a879du, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[56] ^ W[60]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[56]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x14f50f3bu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[57] ^ W[61]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[57]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x29ea1e76u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[58] ^ W[62]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[58]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x53d43cecu, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[59] ^ W[63]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[59]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0xa7a879d8u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[60] ^ W[64]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[60]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x4f50f3b1u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[61] ^ W[65]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[61]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x9ea1e762u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[62] ^ W[66]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[62]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
    SS1 = ROL(ROL(A,12) + E + 0x3d43cec5u, 7); \
    SS2 = SS1 ^ ROL(A,12); \
    TT1 = ((A&B)|((A|B)&C)) + D + SS2 + (W[63] ^ W[67]); \
    TT2 = (((F^G)&E)^G) + H + SS1 + W[63]; \
    D = C; C = ROL(B,9); B = A; A = TT1; \
    H = G; G = ROL(F,19); F = E; E = P0(TT2);
        dgst[0] ^= A; dgst[1] ^= B; dgst[2] ^= C; dgst[3] ^= D;
        dgst[4] ^= E; dgst[5] ^= F; dgst[6] ^= G; dgst[7] ^= H;
        A = dgst[0]; B = dgst[1]; C = dgst[2]; D = dgst[3];
        E = dgst[4]; F = dgst[5]; G = dgst[6]; H = dgst[7];
        msg += 64;
    }
}
#undef ROL
#undef P0


static void sm3_bit(const unsigned char *msg, unsigned long long msg_bitlen, unsigned char *dgst)
{
	unsigned long long block_num;
	unsigned long long remain;
	block_num = msg_bitlen / 512;
	remain = msg_bitlen & 0x1FF;
	/*********************Initializing value********************/
	unsigned int digest[8];
	sm3_bit_init(digest);
	/******************Round function**************************/
	if (block_num != 0)
	{
		sm3_bit_compress(digest, msg, block_num);
	}
	unsigned char block[64];
	memset(block, 0, 64);
	memcpy(block, msg + block_num * 64, (remain + 7) >> 3);
	block[remain >> 3] &= ((0xFF00 >> (remain & 0x7)) & 0xFF);
	block[remain >> 3] |= (1 << (7 - (remain & 0x7)));
	/*************************Padding**************************/
	if (remain <= 512 - 65)
	{
		memset(block + (remain >> 3) + 1, 0, (512 - remain - 65) >> 3);
	}
	else
	{
		memset(block + (remain >> 3) + 1, 0, (512 - remain - 1) >> 3);
		sm3_bit_compress(digest, block, 1);
		memset(block, 0, 64 - 8);
	}
	PUT32(block + 56, block_num >> 32 << 9);
	PUT32(block + 60, (block_num << 9) + (remain));
	/**********************Round function************************/
	sm3_bit_compress(digest, block, 1);
	/*********************Output hash value**********************/
	for (int i = 0; i < 8; i++)
	{
		PUT32(dgst + i * 4, digest[i]);
	}
}

// key = SM3(UTF-8("3.14159265358979")) || SM3(UTF-8("2.71828182845904"))
static const unsigned char key[] = {
	0x53, 0x07, 0xf6, 0xd5, 0xeb, 0x6a, 0x3c, 0xed,
	0x3d, 0x24, 0xc5, 0x3c, 0xc9, 0xc8, 0x2c, 0xce,
	0x2f, 0x89, 0x36, 0x39, 0x70, 0x23, 0xf0, 0x69,
	0x5c, 0x26, 0xc8, 0x0c, 0x1a, 0xb1, 0x82, 0xa7,
	0x1d, 0xb0, 0x2b, 0xa9, 0x2f, 0x54, 0x40, 0x18,
	0x11, 0x5a, 0x96, 0xe7, 0x19, 0x66, 0x2c, 0xa3,
	0x2b, 0x7c, 0x7e, 0xfc, 0x0a, 0x6d, 0x24, 0x82,
	0x15, 0x07, 0x66, 0xba, 0x6f, 0x65, 0x5b, 0x8e};

static unsigned long long key_len_bits = (sizeof(key) / sizeof(key[0])) * 8;

static void normalize(unsigned char *input, unsigned long long total_bits)
{
	unsigned long long full_bytes = total_bits / 8;
	unsigned long long remaining_bits = total_bits % 8;
	if (remaining_bits > 0)
	{
		input[full_bytes] = input[full_bytes] & ~((1 << (8 - remaining_bits)) - 1);
	}
}

// GB/T 15852.2-2024 Section 7
static int hmac(const unsigned char *msg, unsigned long long msg_len_bits, const unsigned char *key, unsigned long long key_len_bits, unsigned char *mac)
{
	// key expansion
	unsigned char K[L1 / 8] = {0};
	memcpy(K, key, key_len_bits / 8);
	unsigned char K1[L1 / 8], K2[L1 / 8];
	unsigned char IPAD[L1 / 8], OPAD[L1 / 8];
	memset(IPAD, 0x36, sizeof(IPAD));
	memset(OPAD, 0x5C, sizeof(OPAD));
	for (unsigned long long i = 0; i < L1 / 8; i++)
	{
		K1[i] = K[i] ^ IPAD[i];
		K2[i] = K[i] ^ OPAD[i];
	}
	// hash operation
	unsigned char H1[L2 / 8], H2[L2 / 8];
	unsigned char *temp1;
	temp1 = (unsigned char *)malloc(L1 / 8 + (msg_len_bits + 7) / 8);
	if (temp1 == NULL)
	{
		fprintf(stderr, "ERROR: Memory allocation failed at %s, line %d. \n", __FILE__, __LINE__);
		return MEMORY_ALLOCATION_FAILED;
	}
	memcpy(temp1, K1, L1 / 8);
	memcpy(temp1 + L1 / 8, msg, (msg_len_bits + 7) / 8);
	sm3_bit(temp1, L1 + msg_len_bits, H1);
	// output transformation
	unsigned char temp2[L1 / 8 + L2 / 8];
	memcpy(temp2, K2, L1 / 8);
	memcpy(temp2 + L1 / 8, H1, L2 / 8);
	sm3_bit(temp2, L1 + L2, H2);
	// truncation operation
	memcpy(mac, H2, L2 / 8);
	free(temp1);
	return HASH_SUCCESS;
}

static int pseudohash_512(const unsigned char *msg, unsigned long long msg_len_bits, unsigned char *hash512)
{
	// k1
	unsigned char k1[32];
	unsigned char *cascade_0200_msg;
	cascade_0200_msg = (unsigned char *)malloc((msg_len_bits + 7) / 8 + 2);
	if (cascade_0200_msg == NULL)
	{
		fprintf(stderr, "ERROR: Memory allocation failed at %s, line %d. \n", __FILE__, __LINE__);
		return MEMORY_ALLOCATION_FAILED;
	}
	cascade_0200_msg[0] = 0x02;
	cascade_0200_msg[1] = 0x00;
	memcpy(cascade_0200_msg + 2, msg, (msg_len_bits + 7) / 8);
	if (hmac(cascade_0200_msg, 16 + msg_len_bits, key, key_len_bits, k1) != 0)
	{
		fprintf(stderr, "ERROR: HMAC failed at %s, line %d. \n", __FILE__, __LINE__);
		return HASH_FAILED;
	}
	// h1
	unsigned char h1[32];
	unsigned char *cascade_msg_0200;
	cascade_msg_0200 = (unsigned char *)malloc((msg_len_bits + 7) / 8 + 2);
	if (cascade_msg_0200 == NULL)
	{
		fprintf(stderr, "ERROR: Memory allocation failed at %s, line %d. \n", __FILE__, __LINE__);
		return MEMORY_ALLOCATION_FAILED;
	}
	memcpy(cascade_msg_0200, msg, (msg_len_bits + 7) / 8);
	if (msg_len_bits % 8 == 0)
	{
		cascade_msg_0200[(msg_len_bits + 7) / 8] = 0x02;
		cascade_msg_0200[(msg_len_bits + 7) / 8 + 1] = 0x00;
	}
	else
	{
		normalize(cascade_msg_0200, msg_len_bits);
		cascade_msg_0200[(msg_len_bits + 7) / 8 - 1] = cascade_msg_0200[(msg_len_bits + 7) / 8 - 1] ^ (0x02 >> (msg_len_bits % 8));
		cascade_msg_0200[(msg_len_bits + 7) / 8] = (0x02 << (8 - msg_len_bits % 8)) & 0xff;
		cascade_msg_0200[(msg_len_bits + 7) / 8 + 1] = 0x00;
	}
	sm3_bit(cascade_msg_0200, 16 + msg_len_bits, h1);
	// h2
	unsigned char h2[32];
	unsigned char k1_cascade_h1[64];
	memcpy(k1_cascade_h1, k1, 32);
	memcpy(k1_cascade_h1 + 32, h1, 32);
	sm3_bit(k1_cascade_h1, (sizeof(k1_cascade_h1) / sizeof(k1_cascade_h1)[0]) * 8, h2);
	// final result
	memcpy(hash512, h1, 32);
	memcpy(hash512 + 32, h2, 32);
	// free
	free(cascade_0200_msg);
	free(cascade_msg_0200);
	return HASH_SUCCESS;
}

static int pseudohash_768(const unsigned char *msg, unsigned long long msg_len_bits, unsigned char *hash768)
{
	// k1
	unsigned char k1[32];
	unsigned char *cascade_0300_msg;
	cascade_0300_msg = (unsigned char *)malloc((msg_len_bits + 7) / 8 + 2);
	if (cascade_0300_msg == NULL)
	{
		fprintf(stderr, "ERROR: Memory allocation failed at %s, line %d. \n", __FILE__, __LINE__);
		return MEMORY_ALLOCATION_FAILED;
	}
	cascade_0300_msg[0] = 0x03;
	cascade_0300_msg[1] = 0x00;
	memcpy(cascade_0300_msg + 2, msg, (msg_len_bits + 7) / 8);
	if (hmac(cascade_0300_msg, 16 + msg_len_bits, key, key_len_bits, k1) != 0)
	{
		fprintf(stderr, "ERROR: HMAC failed at %s, line %d. \n", __FILE__, __LINE__);
		return HASH_FAILED;
	}
	// h1
	unsigned char h1[32];
	unsigned char *cascade_msg_0300;
	cascade_msg_0300 = (unsigned char *)malloc((msg_len_bits + 7) / 8 + 2);
	if (cascade_msg_0300 == NULL)
	{
		fprintf(stderr, "ERROR: Memory allocation failed at %s, line %d. \n", __FILE__, __LINE__);
		return MEMORY_ALLOCATION_FAILED;
	}
	memcpy(cascade_msg_0300, msg, (msg_len_bits + 7) / 8);

	if (msg_len_bits % 8 == 0)
	{
		cascade_msg_0300[(msg_len_bits + 7) / 8] = 0x03;
		cascade_msg_0300[(msg_len_bits + 7) / 8 + 1] = 0x00;
	}
	else
	{
		normalize(cascade_msg_0300, msg_len_bits);
		cascade_msg_0300[(msg_len_bits + 7) / 8 - 1] = cascade_msg_0300[(msg_len_bits + 7) / 8 - 1] ^ (0x03 >> (msg_len_bits % 8));
		cascade_msg_0300[(msg_len_bits + 7) / 8] = (0x03 << (8 - msg_len_bits % 8)) & 0xff;
		cascade_msg_0300[(msg_len_bits + 7) / 8 + 1] = 0x00;
	}
	sm3_bit(cascade_msg_0300, 16 + msg_len_bits, h1);
	// k2
	unsigned char k2[32];
	if (hmac(h1, (sizeof(h1) / sizeof(h1[0])) * 8, key, key_len_bits, k2) != 0)
	{
		fprintf(stderr, "ERROR: HMAC failed at %s, line %d. \n", __FILE__, __LINE__);
		return HASH_FAILED;
	}
	// h2
	unsigned char h2[32];
	unsigned char k1_cascade_h1[64];
	memcpy(k1_cascade_h1, k1, 32);
	memcpy(k1_cascade_h1 + 32, h1, 32);
	sm3_bit(k1_cascade_h1, (sizeof(k1_cascade_h1) / sizeof(k1_cascade_h1[0])) * 8, h2);
	// h3
	unsigned char h3[32];
	unsigned char h2_cascade_k2[64];
	memcpy(h2_cascade_k2, h2, 32);
	memcpy(h2_cascade_k2 + 32, k2, 32);
	sm3_bit(h2_cascade_k2, (sizeof(h2_cascade_k2) / sizeof(h2_cascade_k2[0])) * 8, h3);
	// final result
	memcpy(hash768, h1, 32);
	memcpy(hash768 + 32, h2, 32);
	memcpy(hash768 + 64, h3, 32);
	// free
	free(cascade_0300_msg);
	free(cascade_msg_0300);
	return HASH_SUCCESS;
}

static int pseudohash_1024(const unsigned char *msg, unsigned long long msg_len_bits, unsigned char *hash1024)
{
	// k1
	unsigned char k1[32];
	unsigned char *cascade_0400_msg;
	cascade_0400_msg = (unsigned char *)malloc((msg_len_bits + 7) / 8 + 2);
	if (cascade_0400_msg == NULL)
	{
		fprintf(stderr, "ERROR: Memory allocation failed at %s, line %d. \n", __FILE__, __LINE__);
		return MEMORY_ALLOCATION_FAILED;
	}
	cascade_0400_msg[0] = 0x04;
	cascade_0400_msg[1] = 0x00;
	memcpy(cascade_0400_msg + 2, msg, (msg_len_bits + 7) / 8);
	if (hmac(cascade_0400_msg, 16 + msg_len_bits, key, key_len_bits, k1) != 0)
	{
		fprintf(stderr, "ERROR: HMAC failed at %s, line %d. \n", __FILE__, __LINE__);
		return HASH_FAILED;
	}
	// h1
	unsigned char h1[32];
	unsigned char *cascade_msg_0400;
	cascade_msg_0400 = (unsigned char *)malloc((msg_len_bits + 7) / 8 + 2);
	if (cascade_msg_0400 == NULL)
	{
		fprintf(stderr, "ERROR: Memory allocation failed at %s, line %d. \n", __FILE__, __LINE__);
		return MEMORY_ALLOCATION_FAILED;
	}
	memcpy(cascade_msg_0400, msg, (msg_len_bits + 7) / 8);
	normalize(cascade_msg_0400, msg_len_bits);
	if (msg_len_bits % 8 == 0)
	{
		cascade_msg_0400[(msg_len_bits + 7) / 8] = 0x04;
		cascade_msg_0400[(msg_len_bits + 7) / 8 + 1] = 0x00;
	}
	else
	{
		cascade_msg_0400[(msg_len_bits + 7) / 8 - 1] = cascade_msg_0400[(msg_len_bits + 7) / 8 - 1] ^ (0x04 >> (msg_len_bits % 8));
		cascade_msg_0400[(msg_len_bits + 7) / 8] = (0x04 << (8 - msg_len_bits % 8)) & 0xff;
		cascade_msg_0400[(msg_len_bits + 7) / 8 + 1] = 0x00;
	}
	sm3_bit(cascade_msg_0400, 16 + msg_len_bits, h1);
	// k2
	unsigned char k2[32];
	if (hmac(h1, (sizeof(h1) / sizeof(h1[0])) * 8, key, key_len_bits, k2) != 0)
	{
		fprintf(stderr, "ERROR: HMAC failed at %s, line %d. \n", __FILE__, __LINE__);
		return HASH_FAILED;
	}
	// h2
	unsigned char h2[32];
	unsigned char k1_cascade_h1[64];
	memcpy(k1_cascade_h1, k1, 32);
	memcpy(k1_cascade_h1 + 32, h1, 32);
	sm3_bit(k1_cascade_h1, (sizeof(k1_cascade_h1) / sizeof(k1_cascade_h1[0])) * 8, h2);
	// k3
	unsigned char k3[32];
	if (hmac(h2, (sizeof(h2) / sizeof(h2[0])) * 8, key, key_len_bits, k3) != 0)
	{
		fprintf(stderr, "ERROR: HMAC failed at %s, line %d. \n", __FILE__, __LINE__);
		return HASH_FAILED;
	}
	// h3
	unsigned char h3[32];
	unsigned char h2_cascade_k2[64];
	memcpy(h2_cascade_k2, h2, 32);
	memcpy(h2_cascade_k2 + 32, k2, 32);
	sm3_bit(h2_cascade_k2, (sizeof(h2_cascade_k2) / sizeof(h2_cascade_k2[0])) * 8, h3);
	// k4
	unsigned char k4[32];
	if (hmac(h3, (sizeof(h3) / sizeof(h3[0])) * 8, key, key_len_bits, k4) != 0)
	{
		fprintf(stderr, "ERROR: HMAC failed at %s, line %d. \n", __FILE__, __LINE__);
		return HASH_FAILED;
	}
	// h4
	unsigned char h4[32];
	unsigned char k3_cascade_h3_k4[96];
	memcpy(k3_cascade_h3_k4, k3, 32);
	memcpy(k3_cascade_h3_k4 + 32, h3, 32);
	memcpy(k3_cascade_h3_k4 + 64, k4, 32);
	sm3_bit(k3_cascade_h3_k4, (sizeof(k3_cascade_h3_k4) / sizeof(k3_cascade_h3_k4[0])) * 8, h4);
	// final result
	memcpy(hash1024, h1, 32);
	memcpy(hash1024 + 32, h2, 32);
	memcpy(hash1024 + 64, h3, 32);
	memcpy(hash1024 + 96, h4, 32);
	// free
	free(cascade_0400_msg);
	free(cascade_msg_0400);
	return HASH_SUCCESS;
}

int sm3hash(int digest_len_bits, const unsigned char *msg, unsigned long long msg_len_bits, unsigned char *digest)
{
	if (digest_len_bits == 256)
	{
		sm3_bit(msg, msg_len_bits, digest);
		return HASH_SUCCESS;
	}
	else
	{
		fprintf(stderr, "ERROR: Digestbitlen not in the limitation. \n");
		return INVALID_DIGESTBITLEN;
	}
}

int pseudohash(int digest_len_bits, const unsigned char *msg, unsigned long long msg_len_bits, unsigned char *digest)
{
	if (digest_len_bits == 512)
	{
		return pseudohash_512(msg, msg_len_bits, digest);
	}
	else if (digest_len_bits == 768)
	{
		return pseudohash_768(msg, msg_len_bits, digest);
	}
	else if (digest_len_bits == 1024)
	{
		return pseudohash_1024(msg, msg_len_bits, digest);
	}
	else
	{
		fprintf(stderr, "ERROR: Digestbitlen not in the limitation. \n");
		return INVALID_DIGESTBITLEN;
	}
}

// GB/T 32918.4-2016 Section 5.4.3
static int __attribute__((unused)) pqf_aigis_unused_pseudoXOF_scalar(unsigned long long output_len_bits, const unsigned char *msg, unsigned long long msg_len_bits, unsigned char *output)
{
	unsigned int ct = 1;
	unsigned char *cascade_msg_ct;
	cascade_msg_ct = (unsigned char *)malloc((msg_len_bits + 7) / 8 + 4);
	if (cascade_msg_ct == NULL)
	{
		fprintf(stderr, "ERROR: Memory allocation failed at %s, line %d. \n", __FILE__, __LINE__);
		return MEMORY_ALLOCATION_FAILED;
	}
	unsigned char *K;
	K = (unsigned char *)malloc((output_len_bits + 255) / 8);
	if (K == NULL)
	{
		fprintf(stderr, "ERROR: Memory allocation failed at %s, line %d. \n", __FILE__, __LINE__);
		return MEMORY_ALLOCATION_FAILED;
	}

	for (unsigned int i = 0; i < (output_len_bits + 255) / 256; i++)
	{
		memcpy(cascade_msg_ct, msg, (msg_len_bits + 7) / 8);
		if (msg_len_bits % 8 == 0)
		{
			cascade_msg_ct[(msg_len_bits + 7) / 8] = ct >> 24;
			cascade_msg_ct[(msg_len_bits + 7) / 8 + 1] = (ct & 0xffffff) >> 16;
			cascade_msg_ct[(msg_len_bits + 7) / 8 + 2] = (ct & 0xffff) >> 8;
			cascade_msg_ct[(msg_len_bits + 7) / 8 + 3] = ct & 0xff;
		}
		else
		{
			normalize(cascade_msg_ct, msg_len_bits);
			cascade_msg_ct[(msg_len_bits + 7) / 8 - 1] = cascade_msg_ct[(msg_len_bits + 7) / 8 - 1] ^ (ct >> (32 - (8 - (msg_len_bits % 8))));
			cascade_msg_ct[(msg_len_bits + 7) / 8] = ((ct << (8 - (msg_len_bits % 8))) & 0xffffffff) >> 24;
			cascade_msg_ct[(msg_len_bits + 7) / 8 + 1] = ((ct << (16 - (msg_len_bits % 8))) & 0xffffffff) >> 24;
			cascade_msg_ct[(msg_len_bits + 7) / 8 + 2] = ((ct << (24 - (msg_len_bits % 8))) & 0xffffffff) >> 24;
			cascade_msg_ct[(msg_len_bits + 7) / 8 + 3] = ((ct << (32 - (msg_len_bits % 8))) & 0xffffffff) >> 24;
		}
		sm3_bit(cascade_msg_ct, msg_len_bits + 32, K + i * 32);
		ct++;
	}
	memcpy(output, K, (output_len_bits + 7) / 8);
	free(cascade_msg_ct);
	free(K);
	if (output_len_bits % 256 != 0)
	{
		normalize(output, output_len_bits);
	}
	return XOF_SUCCESS;
}
void pqf_scloud_rvv_sm3_compress8(uint32_t state[8][8],
                                  const uint32_t block[16][8]);

int pseudoXOF(unsigned long long output_len_bits, const unsigned char *msg,
              unsigned long long msg_len_bits, unsigned char *output)
{
    static const uint32_t iv[8] = {
        0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
        0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e
    };
    if (msg_len_bits % 8 == 0) {
        const size_t msg_bytes = (size_t)(msg_len_bits / 8);
        const size_t total = msg_bytes + 4;
        if (total <= 55) {
            uint32_t block[16][8] __attribute__((aligned(32)));
            uint32_t state[8][8] __attribute__((aligned(32)));
            uint8_t b[8][64];
            memset(b, 0, sizeof(b));
            const uint32_t bitlen = (uint32_t)(total * 8);
            for (int lane = 0; lane < 8; lane++) {
                memcpy(b[lane], msg, msg_bytes);
                b[lane][total] = 0x80;
                b[lane][62] = (uint8_t)(bitlen >> 8);
                b[lane][63] = (uint8_t)bitlen;
            }
            const size_t out_bytes = (size_t)((output_len_bits + 7) / 8);
            size_t produced = 0;
            uint32_t ct = 1;
            while (produced < out_bytes) {
                for (int lane = 0; lane < 8; lane++) {
                    const uint32_t c = ct + (uint32_t)lane;
                    b[lane][msg_bytes] = (uint8_t)(c >> 24);
                    b[lane][msg_bytes + 1] = (uint8_t)(c >> 16);
                    b[lane][msg_bytes + 2] = (uint8_t)(c >> 8);
                    b[lane][msg_bytes + 3] = (uint8_t)c;
                    for (int w = 0; w < 16; w++)
                        block[w][lane] = ((uint32_t)b[lane][4 * w] << 24) |
                                         ((uint32_t)b[lane][4 * w + 1] << 16) |
                                         ((uint32_t)b[lane][4 * w + 2] << 8) |
                                         (uint32_t)b[lane][4 * w + 3];
                    for (int w = 0; w < 8; w++)
                        state[w][lane] = iv[w];
                }
                pqf_scloud_rvv_sm3_compress8(state, block);
                for (int lane = 0; lane < 8 && produced < out_bytes; lane++) {
                    uint8_t dg[32];
                    for (int w = 0; w < 8; w++) {
                        dg[4 * w] = (uint8_t)(state[w][lane] >> 24);
                        dg[4 * w + 1] = (uint8_t)(state[w][lane] >> 16);
                        dg[4 * w + 2] = (uint8_t)(state[w][lane] >> 8);
                        dg[4 * w + 3] = (uint8_t)state[w][lane];
                    }
                    size_t take = out_bytes - produced;
                    if (take > sizeof(dg))
                        take = sizeof(dg);
                    memcpy(output + produced, dg, take);
                    produced += take;
                }
                ct += 8;
            }
            if (output_len_bits % 256 != 0)
                normalize(output, output_len_bits);
            return XOF_SUCCESS;
        }
    }
    return pqf_aigis_unused_pseudoXOF_scalar(output_len_bits, msg,
                                             msg_len_bits, output);
}
