/* Bitsliced GF(4)/GF(16)/GF(256) kernels for VDOO on RVV.
 *
 * blas.h is included here so the reference static inline fallbacks are declared
 * and so the macro overrides below land after blas.h has defined them. Its
 * include guard keeps the overrides in force when a reference .c is spliced in
 * afterwards.
 *
 * Elements stay in the submission's packed representation (two GF(16) nibbles
 * per byte, one GF(256) byte per byte), so multiplication is a GF(2)-linear map
 * built from shifts, masks and XORs. No table lookup is used: vrgather on this
 * core costs tens of cycles, while the whole map is a couple of dozen ALU ops
 * per vector, and the reference's secret-indexed loads disappear with it.
 *
 * SEW=8 with byte-wise lane masks, not SEW=32. The circuits are bitwise and
 * every shift stays inside its byte after masking, so 128 bytes per iteration at
 * VLEN=256/LMUL=4 costs the same instructions as a u32 form. Measured faster end
 * to end (vdoo_128 13.0 ms/flow vs 15.8 for the u32 form): these madd calls are
 * short, and the u32 version pays an alignment test, a word-count shift and a
 * partial-word tail on every call, while SEW=8 needs neither. It also accepts
 * slices cut at an arbitrary nibble offset of the coefficient map.
 *
 * LMUL=4 measured fastest of 1/2/4: the wider group amortises the loop and
 * vsetvli overhead and the circuit's temporaries still fit without spilling. */
#ifndef PQF_VDOO_RVV_H
#define PQF_VDOO_RVV_H

#include <riscv_vector.h>
#include <stdint.h>
#include "blas.h"
#include "gf16.h"

static inline vuint8m4_t pqf_gf4v_mul_2(vuint8m4_t a, size_t vl) {
    vuint8m4_t b0 = __riscv_vand_vx_u8m4(a, 0x55, vl);
    vuint8m4_t b1 = __riscv_vand_vx_u8m4(a, 0xaa, vl);
    return __riscv_vxor_vv_u8m4(
        __riscv_vxor_vv_u8m4(__riscv_vsll_vx_u8m4(b0, 1, vl), b1, vl),
        __riscv_vsrl_vx_u8m4(b1, 1, vl), vl);
}
static inline vuint8m4_t pqf_gf4v_mul_3(vuint8m4_t a, size_t vl) {
    vuint8m4_t b0 = __riscv_vand_vx_u8m4(a, 0x55, vl);
    vuint8m4_t b1 = __riscv_vand_vx_u8m4(a, 0xaa, vl);
    return __riscv_vxor_vv_u8m4(
        __riscv_vxor_vv_u8m4(__riscv_vsll_vx_u8m4(b0, 1, vl), b0, vl),
        __riscv_vsrl_vx_u8m4(b1, 1, vl), vl);
}
static inline vuint8m4_t pqf_gf4v_mul(vuint8m4_t a, uint8_t b, size_t vl) {
    uint8_t m0 = (uint8_t)(0 - (b & 1)), m1 = (uint8_t)(0 - ((b >> 1) & 1));
    return __riscv_vxor_vv_u8m4(__riscv_vand_vx_u8m4(a, m0, vl),
        __riscv_vand_vx_u8m4(pqf_gf4v_mul_2(a, vl), m1, vl), vl);
}
static inline vuint8m4_t pqf_gf16v_mul_8(vuint8m4_t a, size_t vl) {
    vuint8m4_t a1 = __riscv_vand_vx_u8m4(a, 0xcc, vl);
    vuint8m4_t a0 = __riscv_vand_vx_u8m4(__riscv_vsll_vx_u8m4(a, 2, vl), 0xcc, vl);
    return __riscv_vor_vv_u8m4(pqf_gf4v_mul_2(__riscv_vxor_vv_u8m4(a0, a1, vl), vl),
        pqf_gf4v_mul_3(__riscv_vsrl_vx_u8m4(a1, 2, vl), vl), vl);
}
static inline vuint8m4_t pqf_gf16v_mul(vuint8m4_t a, uint8_t b, size_t vl) {
    vuint8m4_t x0 = pqf_gf4v_mul(a, b, vl), x1 = pqf_gf4v_mul(a, b >> 2, vl);
    vuint8m4_t a0b1 = __riscv_vand_vx_u8m4(__riscv_vsll_vx_u8m4(x1, 2, vl), 0xcc, vl);
    vuint8m4_t a1b1 = __riscv_vand_vx_u8m4(x1, 0xcc, vl);
    return __riscv_vxor_vv_u8m4(
        __riscv_vxor_vv_u8m4(__riscv_vxor_vv_u8m4(x0, a0b1, vl), a1b1, vl),
        pqf_gf4v_mul_2(__riscv_vsrl_vx_u8m4(a1b1, 2, vl), vl), vl);
}
static inline vuint8m4_t pqf_gf256v_mul(vuint8m4_t a, uint8_t b, size_t vl) {
    vuint8m4_t x0 = pqf_gf16v_mul(a, b, vl), x1 = pqf_gf16v_mul(a, b >> 4, vl);
    vuint8m4_t a0b1 = __riscv_vand_vx_u8m4(__riscv_vsll_vx_u8m4(x1, 4, vl), 0xf0, vl);
    vuint8m4_t a1b1 = __riscv_vand_vx_u8m4(x1, 0xf0, vl);
    return __riscv_vxor_vv_u8m4(
        __riscv_vxor_vv_u8m4(__riscv_vxor_vv_u8m4(x0, a0b1, vl), a1b1, vl),
        pqf_gf16v_mul_8(__riscv_vsrl_vx_u8m4(a1b1, 4, vl), vl), vl);
}

/* n is a byte count, as in the reference Blas contract. */
static inline void pqf_gf16v_madd_rvv(uint8_t *accu_c, const uint8_t *a, uint8_t b, unsigned n) {
    size_t i = 0;
    while (i < n) {
        size_t vl = __riscv_vsetvl_e8m4(n - i);
        vuint8m4_t ax = __riscv_vle8_v_u8m4(a + i, vl);
        vuint8m4_t cx = __riscv_vle8_v_u8m4(accu_c + i, vl);
        __riscv_vse8_v_u8m4(accu_c + i,
            __riscv_vxor_vv_u8m4(cx, pqf_gf16v_mul(ax, b, vl), vl), vl);
        i += vl;
    }
}
static inline void pqf_gf256v_madd_rvv(uint8_t *accu_c, const uint8_t *a, uint8_t b, unsigned n) {
    size_t i = 0;
    while (i < n) {
        size_t vl = __riscv_vsetvl_e8m4(n - i);
        vuint8m4_t ax = __riscv_vle8_v_u8m4(a + i, vl);
        vuint8m4_t cx = __riscv_vle8_v_u8m4(accu_c + i, vl);
        __riscv_vse8_v_u8m4(accu_c + i,
            __riscv_vxor_vv_u8m4(cx, pqf_gf256v_mul(ax, b, vl), vl), vl);
        i += vl;
    }
}
static inline void pqf_gf256v_add_rvv(uint8_t *accu_b, const uint8_t *a, unsigned n) {
    size_t i = 0;
    while (i < n) {
        size_t vl = __riscv_vsetvl_e8m4(n - i);
        vuint8m4_t ax = __riscv_vle8_v_u8m4(a + i, vl);
        vuint8m4_t bx = __riscv_vle8_v_u8m4(accu_b + i, vl);
        __riscv_vse8_v_u8m4(accu_b + i, __riscv_vxor_vv_u8m4(bx, ax, vl), vl);
        i += vl;
    }
}

/* Unpacked GF(16): one 4-bit element per byte, low nibble. Same tower circuit
 * with GF(4) lanes at bits 0-1 and 2-3 of each byte. Used by the tiled
 * public-key reduction, whose panel holds one element per byte for either
 * field. */
static inline vuint8m4_t pqf_gf4v_mul_2_u8(vuint8m4_t a, size_t vl) {
    vuint8m4_t b0 = __riscv_vand_vx_u8m4(a, 0x05, vl);
    vuint8m4_t b1 = __riscv_vand_vx_u8m4(a, 0x0a, vl);
    return __riscv_vxor_vv_u8m4(
        __riscv_vxor_vv_u8m4(__riscv_vsll_vx_u8m4(b0, 1, vl), b1, vl),
        __riscv_vsrl_vx_u8m4(b1, 1, vl), vl);
}
static inline vuint8m4_t pqf_gf4v_mul_u8(vuint8m4_t a, uint8_t b, size_t vl) {
    uint8_t m0 = (uint8_t)(0 - (b & 1)), m1 = (uint8_t)(0 - ((b >> 1) & 1));
    return __riscv_vxor_vv_u8m4(__riscv_vand_vx_u8m4(a, m0, vl),
        __riscv_vand_vx_u8m4(pqf_gf4v_mul_2_u8(a, vl), m1, vl), vl);
}
static inline vuint8m4_t pqf_gf16v_mul_u8(vuint8m4_t a, uint8_t b, size_t vl) {
    vuint8m4_t x0 = pqf_gf4v_mul_u8(a, b, vl), x1 = pqf_gf4v_mul_u8(a, b >> 2, vl);
    vuint8m4_t a0b1 = __riscv_vand_vx_u8m4(__riscv_vsll_vx_u8m4(x1, 2, vl), 0x0c, vl);
    vuint8m4_t a1b1 = __riscv_vand_vx_u8m4(x1, 0x0c, vl);
    return __riscv_vxor_vv_u8m4(
        __riscv_vxor_vv_u8m4(__riscv_vxor_vv_u8m4(x0, a0b1, vl), a1b1, vl),
        pqf_gf4v_mul_2_u8(__riscv_vsrl_vx_u8m4(a1b1, 2, vl), vl), vl);
}
static inline void pqf_gf16v_madd_u8_rvv(uint8_t *accu_c, const uint8_t *a, uint8_t b, unsigned n) {
    size_t i = 0;
    while (i < n) {
        size_t vl = __riscv_vsetvl_e8m4(n - i);
        vuint8m4_t ax = __riscv_vle8_v_u8m4(a + i, vl);
        vuint8m4_t cx = __riscv_vle8_v_u8m4(accu_c + i, vl);
        __riscv_vse8_v_u8m4(accu_c + i,
            __riscv_vxor_vv_u8m4(cx, pqf_gf16v_mul_u8(ax, b, vl), vl), vl);
        i += vl;
    }
}

#undef gf16v_madd
#define gf16v_madd pqf_gf16v_madd_rvv
#undef gf256v_madd
#define gf256v_madd pqf_gf256v_madd_rvv
#undef gf256v_add
#define gf256v_add pqf_gf256v_add_rvv

#endif
