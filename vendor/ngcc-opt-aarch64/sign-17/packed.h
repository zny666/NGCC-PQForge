#ifndef PQF_OPS_PACKED_H
#define PQF_OPS_PACKED_H
#include <stdint.h>
/* N is 512/1024. Words wrap as unsigned integers, never saturate.
 * Input rows can be unaligned but contain exactly N contiguous words. */
void pqf_ops_add32(uint32_t *, const uint32_t *, unsigned long, uint32_t, unsigned);
void pqf_ops_add64(uint64_t *, const uint64_t *, unsigned long, uint64_t, unsigned);
#endif
