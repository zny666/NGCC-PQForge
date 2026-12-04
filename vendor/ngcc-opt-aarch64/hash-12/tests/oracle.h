#ifndef PQF_IPHE_ORACLE_H
#define PQF_IPHE_ORACLE_H
#include <stddef.h>
#include <stdint.h>
extern const uint64_t iphe_constants[26];
void iphe_oracle(uint64_t state[32], const uint64_t constants[26],
                 unsigned rounds, int boolean_arithmetic);
int iphe_oracle_hash(int bits, const unsigned char *msg, size_t msg_bits,
                     unsigned char *out);
#endif
