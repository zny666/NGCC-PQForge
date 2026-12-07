#ifndef PQF_VDOO_BINARY_FIELD_ASM_H
#define PQF_VDOO_BINARY_FIELD_ASM_H
#include <stddef.h>
#include <stdint.h>
/* Tables are native tower maps, never AES polynomial-basis products.
 * Packed leaves process every nibble in byte_count. Logical odd-element
 * padding is masked by the caller; unpacked16 inputs must be canonical.
 * Scale/madd support exact dst==src; reductions require disjoint output. */
void pqf_vdoo_xor(uint8_t *, const uint8_t *, size_t);
void pqf_vdoo_table16(uint8_t *, unsigned);
void pqf_vdoo_table256(uint8_t *, unsigned);
void pqf_vdoo_madd(uint8_t *, const uint8_t *, const uint8_t *, size_t);
void pqf_vdoo_scale(uint8_t *, const uint8_t *, const uint8_t *, size_t);
void pqf_vdoo_madd_unpacked16(uint8_t *, const uint8_t *, const uint8_t *, size_t);
void pqf_vdoo_scale_unpacked16(uint8_t *, const uint8_t *, const uint8_t *, size_t);
void pqf_vdoo_reduce(uint8_t *, const uint8_t *const *, const uint8_t *, size_t, size_t);
void pqf_vdoo_reduce64(uint8_t *, const uint8_t *, size_t, const uint8_t *, size_t, size_t);
/* Four disjoint outputs; tables[k][lane][32]. Processes complete 32-byte
 * tiles. Caller handles the remaining bytes with the single-output leaf. */
void pqf_vdoo_reduce4(uint8_t *const *, const uint8_t *const *,
                      const uint8_t *, size_t, size_t);

static inline void pqf_vdoo_madd16(uint8_t *d, const uint8_t *s, uint8_t b, unsigned n)
{
    uint8_t table[32];
    if (!n) return;
    pqf_vdoo_table16(table, b);
    pqf_vdoo_madd(d, s, table, n);
}
static inline void pqf_vdoo_madd256(uint8_t *d, const uint8_t *s, uint8_t b, unsigned n)
{
    uint8_t table[32];
    if (!n) return;
    pqf_vdoo_table256(table, b);
    pqf_vdoo_madd(d, s, table, n);
}
#endif
