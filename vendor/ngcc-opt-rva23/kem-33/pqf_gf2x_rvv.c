#include <stdint.h>
#include <string.h>
#include <riscv_vector.h>

/* RVV cyclic shift-XOR for R = F_2[X]/(X^N - 1).
 * out ^= cyclic_shift_left(dense, shift) = (dense<<shift) ^ ((dense<<shift)>>N).
 * Builds the linear shift dense<<shift into a temp, then folds mod X^N-1. */
void pqf_xor_shifted(uint64_t *out, const uint64_t *dense, uint32_t shift,
                     uint32_t N, uint32_t W) {
    uint64_t tmp[2 * W + 4];
    uint64_t dm[W];
    const uint32_t ws = shift >> 6, bs = shift & 63u;
    const uint32_t wN = N >> 6, bN = N & 63u;
    const uint64_t tail = (N % 64u == 0) ? ~0ULL : ((1ULL << (N % 64u)) - 1u);
    memcpy(dm, dense, W * sizeof(uint64_t));
    dm[W - 1] &= tail;
    memset(tmp, 0, (2 * W + 4) * sizeof(uint64_t));

    /* tmp[ws .. ws+W] = dm << shift (linear) */
    for (uint32_t i = 0; i < W; ) {
        size_t vl = __riscv_vsetvl_e64m8(W - i);
        vuint64m8_t d = __riscv_vle64_v_u64m8(dm + i, vl);
        vuint64m8_t lo = __riscv_vsll_vx_u64m8(d, bs, vl);
        vuint64m8_t p0 = __riscv_vle64_v_u64m8(tmp + i + ws, vl);
        __riscv_vse64_v_u64m8(tmp + i + ws, __riscv_vxor_vv_u64m8(p0, lo, vl), vl);
        if (bs) {
            vuint64m8_t hi = __riscv_vsrl_vx_u64m8(d, 64 - bs, vl);
            vuint64m8_t p1 = __riscv_vle64_v_u64m8(tmp + i + ws + 1, vl);
            __riscv_vse64_v_u64m8(tmp + i + ws + 1, __riscv_vxor_vv_u64m8(p1, hi, vl), vl);
        }
        i += vl;
    }

    /* out[j] ^= tmp[j] ^ (tmp>>N)[j] */
    for (uint32_t j = 0; j < W; ) {
        size_t vl = __riscv_vsetvl_e64m8(W - j);
        vuint64m8_t t0 = __riscv_vle64_v_u64m8(tmp + j, vl);
        vuint64m8_t t1 = __riscv_vle64_v_u64m8(tmp + j + wN, vl);
        vuint64m8_t hi = __riscv_vsrl_vx_u64m8(t1, bN, vl);
        if (bN) {
            vuint64m8_t t2 = __riscv_vle64_v_u64m8(tmp + j + wN + 1, vl);
            hi = __riscv_vor_vv_u64m8(hi, __riscv_vsll_vx_u64m8(t2, 64 - bN, vl), vl);
        }
        vuint64m8_t res = __riscv_vxor_vv_u64m8(t0, hi, vl);
        vuint64m8_t o = __riscv_vle64_v_u64m8(out + j, vl);
        __riscv_vse64_v_u64m8(out + j, __riscv_vxor_vv_u64m8(o, res, vl), vl);
        j += vl;
    }
    out[W - 1] &= tail;
}