#ifndef PQF_LOONG_KERNELS_H
#define PQF_LOONG_KERNELS_H
#include <stddef.h>
#include <stdint.h>

/* n is exactly 12, 16, 20 or 24; outputs may alias inputs. */
void pqf_loong_poly_mul(const int16_t *, const int16_t *, int16_t *, size_t n);
/* Signed int32 dot accumulator; B advances by stride halfwords. */
uint16_t pqf_loong_dot(const int16_t *, const int16_t *, size_t n, size_t stride);
#endif
