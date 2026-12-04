#ifndef PQF_KEM19_SM3_BATCH_H
#define PQF_KEM19_SM3_BATCH_H

#include <stdint.h>

void pqf_sm3_compress(unsigned int *dgst, const unsigned char *msg,
                      unsigned long long blocks);
void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);

/* ICCS counter-mode SM3 XOF read: block n (1-based) is SM3(msg || BE32(n)).
 * Returns bytes [offset, offset+outlen) of the concatenated stream. */
void pqf_sm3_xof_read(unsigned char *out, unsigned long long outlen,
                      unsigned long long offset,
                      const unsigned char *msg, unsigned long long msglen);

/* Batched replacement for the ICCS pseudoXOF helper (bit-exact). */
int pqf_pseudoXOF_bits(unsigned long long outbits, const unsigned char *msg,
                       unsigned long long bits, unsigned char *out);

#endif
