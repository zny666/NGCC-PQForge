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
#include <stdlib.h>
#include <string.h>
#include "CryptHash_AlgorithmInstance.h"

#define ULL unsigned long long

/// @brief The rotation offsets for ShiftRow
static const int rhoY[4][4] = {
    {0, 14, 20, 22},
    {0, 13, 68, 91},
    {0, 27, 42, 106},
    {0, 32, 48, 80}
};

/// @brief The round constants for AddRoundConstant
static const ULL RCON[24] = {
    0x24, 0x3f, 0x6a, 0x88, 0x85, 0xa3, 0x08, 0xd3, 0x13, 0x19, 0x8a, 0x2e,
    0x03, 0x70, 0x73, 0x44, 0xa4, 0x09, 0x38, 0x22, 0x29, 0x9f, 0x31, 0xd0
};

/// @brief The multiplication function for bit-sliced operations
static inline void MUL(ULL *x0, ULL *x1, ULL *x2, ULL *x3){
    ULL tmp = *x3; 
    *x3 = *x2; *x2 = *x1; *x1 = *x0; *x0 = tmp; // rotation
    *x1 ^= *x0; // XOR
}

/// @brief The bit-sliced MDS matrix multiplication
static inline void bitSliceMDS(ULL *x0, ULL *x1, ULL *x2, ULL *x3,
                        ULL *x4, ULL *x5, ULL *x6, ULL *x7,
                        ULL *x8, ULL *x9, ULL *xa, ULL *xb, 
                        ULL *xc, ULL *xd, ULL *xe, ULL *xf){
    *x8 ^= *xc; *x9 ^= *xd; *xa ^= *xe; *xb ^= *xf; // C ^= D
    *x0 ^= *x4; *x1 ^= *x5; *x2 ^= *x6; *x3 ^= *x7; // A ^= B
    MUL(x4, x5, x6, x7); // B = MUL(B)
    MUL(xc, xd, xe, xf); // D = MUL(D)
    *x4 ^= *x8; *x5 ^= *x9; *x6 ^= *xa; *x7 ^= *xb; // B ^= C
    *xc ^= *x0; *xd ^= *x1; *xe ^= *x2; *xf ^= *x3; // D ^= A
    MUL(x0, x1, x2, x3); // A = MUL(A)
    MUL(x0, x1, x2, x3); // A = MUL(A)
    MUL(x8, x9, xa, xb); // C = MUL(C)
    MUL(x8, x9, xa, xb); // C = MUL(C)
    *x8 ^= *xc; *x9 ^= *xd; *xa ^= *xe; *xb ^= *xf; // C ^= D
    *x0 ^= *x4; *x1 ^= *x5; *x2 ^= *x6; *x3 ^= *x7; // A ^= B
    *x4 ^= *x8; *x5 ^= *x9; *x6 ^= *xa; *x7 ^= *xb; // B ^= C
    *xc ^= *x0; *xd ^= *x1; *xe ^= *x2; *xf ^= *x3; // D ^= A
}

/// @brief The permutation function of MOZI-384
/// @param[in] state The base address of the internal state
/// @param[in] roundNum The number of rounds to execute (should be equal to 20)
void pqf_mozi_perm20(unsigned char *state);
void pqf_mozi_perm24(unsigned char *state);
void permutation(unsigned char *state, int roundNum){
    if (roundNum == 24) pqf_mozi_perm24(state);
    else pqf_mozi_perm20(state);
}

/// @brief The hash function based on sponge construction
/// @param[in] hash The hash length in BYTES (should be equal to 0 in XOF mode)
/// @param[in] rate The rate in BYTES (should be equal to 160)
/// @param[in] input The base address of message
/// @param[in] input_len_bits The length of message in BITS
/// @param[in] output_len_bits The length of digest in BITS (arbitrary in XOF mode)
/// @param[out] output The base address of digest
/// @return 0 for success, 1 for error
int hash_sponge(int hash, int rate, const unsigned char *input, ULL input_len_bits, int output_len_bits, unsigned char *output){
    unsigned char state[256];
    unsigned char IV[256];
    memset(IV, 0, sizeof(IV));
    memcpy(state, IV, sizeof(IV));
    // padding
    ULL padded_input_len_bits = ((input_len_bits + rate*8) / (rate*8)) * rate*8;
    ULL padded_input_len = padded_input_len_bits / 8;
    unsigned char *padded_input = (unsigned char *)malloc(padded_input_len);
    memset(padded_input, 0, padded_input_len);
    ULL full_bytes = input_len_bits / 8;
    int remaining_bits = input_len_bits % 8;
    memcpy(padded_input, input, full_bytes);
    if (remaining_bits > 0) {
        unsigned char mask = 0xFF << (8 - remaining_bits);
        padded_input[full_bytes] = input[full_bytes] & mask;
        padded_input[full_bytes] |= 0x80 >> remaining_bits; // padding with 0x80
    } else {
        padded_input[full_bytes] = 0x80; // padding with 0x80
    }

    // absorbing phase
    ULL blocks = padded_input_len / rate;
    for (ULL i = 0; i < blocks; i++) {
        for (int j = 0; j < rate; j++) {
            state[j] ^= padded_input[i * rate + j];
        }
        permutation(state, 20);
    }
    // squeezing phase
    int output_blocks = (output_len_bits + rate*8 - 1) / (rate*8);
    int output_len_bytes = (output_len_bits + 7) / 8;
    for (int i = 0; i < output_blocks; i++) {
        if (i != 0) {
            permutation(state, 20);
        }
        for (int j = 0; j < rate && i * rate + j < output_len_bytes; j++) {
            if (i * rate + j == output_len_bytes - 1){
                int remaining_bits = output_len_bits % 8;
                if (remaining_bits == 0) remaining_bits = 8;
                unsigned char mask = 0xFF << (8 - remaining_bits);
                output[i * rate + j] = state[j] & mask;
            }
            else {
                output[i * rate + j] = state[j];
            }
        }
    }
    return 0;
}

int CryptHash(int digest_len_bits, const unsigned char *msg, unsigned long long msg_len_bits, unsigned char *digest)
{
    return hash_sponge(0, 160, msg, msg_len_bits, digest_len_bits, digest);
}