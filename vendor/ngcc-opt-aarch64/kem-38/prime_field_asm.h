#ifndef PQF_UVW_PRIME_FIELD_ASM_H
#define PQF_UVW_PRIME_FIELD_ASM_H
#include <stddef.h>
#include <stdint.h>
#include "params.h"
void pqf_uvw_scale(uint16_t *, const uint16_t *, size_t, uint32_t, uint32_t);
void pqf_uvw_submul(uint16_t *, const uint16_t *, size_t, uint32_t, uint32_t);
void pqf_uvw_addmul(uint16_t *, const uint16_t *, size_t, uint32_t, uint32_t);
void pqf_uvw_combine(uint16_t *, const uint16_t *, size_t, uint32_t, uint32_t, uint32_t);
uint16_t pqf_uvw_dot(const uint16_t *, const uint16_t *, size_t, uint32_t);
void pqf_uvw_acc32(uint32_t *, const uint16_t *, size_t, uint32_t);
void pqf_uvw_acc64(uint64_t *, const uint16_t *, size_t, uint32_t);
void pqf_uvw_horner(uint16_t *, const uint16_t *, size_t,
                    const uint16_t *, size_t, uint32_t);
static inline void uvw_scale(gf_elem_t *d, const gf_elem_t *s, size_t n, gf_elem_t a) {
    pqf_uvw_scale(d, s, n, a, UVW_Q);
}
static inline void uvw_submul(gf_elem_t *d, const gf_elem_t *s, size_t n, gf_elem_t a) {
    pqf_uvw_submul(d, s, n, a, UVW_Q);
}
static inline void uvw_addmul(gf_elem_t *d, const gf_elem_t *s, size_t n, gf_elem_t a) {
    pqf_uvw_addmul(d, s, n, a, UVW_Q);
}
static inline void uvw_combine(gf_elem_t *d, const gf_elem_t *s,
                                size_t n, gf_elem_t a, gf_elem_t b) {
    pqf_uvw_combine(d, s, n, a, b, UVW_Q);
}
#endif
