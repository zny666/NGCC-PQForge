/* PolarLAC FFT overlay: same recursive DIT data flow as reference fft.c,
 * with the per-level combine loop and the spectral bound check in RVV
 * (asm/fft.S). Twiddle table and ci16_mul_tw/rsh32 come from the reference
 * fft.c included under renamed public symbols. Leaf n2 stays verbatim. */

#define real_fft_unique_raw_i16 pqf_pl_ref_real_fft
#define fft_within_bound_int16 pqf_pl_ref_fft_within_bound
#include "fft.c"
#undef real_fft_unique_raw_i16
#undef fft_within_bound_int16

#include <stddef.h>

extern void pqf_pl_fft_combine(const ci16_t *even, const ci16_t *odd,
                               const ci16_t *tw, ci16_t *out, size_t uniq);
extern int pqf_pl_fft_bound(const ci16_t *uniq, size_t count, int32_t bound);


/* Reference-style compile-time specialization with fixed arrays; only the
 * combine loop at n>=64 becomes the RVV kernel (1.74x standalone). n<=32
 * stays on the reference static-inline functions verbatim. */
#define PL_FFT_FN(N) pl_fft_n##N
#define DEFINE_PL_FFT(N, CHILD)                                              \
    static void PL_FFT_FN(N)(const int16_t *a, int stride, ci16_t *out)      \
    {                                                                        \
        enum { HALF = (N) >> 1, UNIQ = (N) >> 2 };                           \
        ci16_t even_unique[UNIQ];                                            \
        ci16_t odd_unique[UNIQ];                                             \
        PL_FFT_FN(CHILD)(a, stride << 1, even_unique);                       \
        PL_FFT_FN(CHILD)(a + stride, stride << 1, odd_unique);               \
        pqf_pl_fft_combine(even_unique, odd_unique,                          \
                           &g_twiddle_int16_static[HALF], out, UNIQ);        \
    }
#define pl_fft_n32 real_fft_unique_raw_i16_n32
DEFINE_PL_FFT(64, 32)
DEFINE_PL_FFT(128, 64)
DEFINE_PL_FFT(256, 128)
#if RL_KEM_N >= 512
DEFINE_PL_FFT(512, 256)
#endif
#if RL_KEM_N >= 1024
DEFINE_PL_FFT(1024, 512)
#endif

static void pl_fft_root(const int16_t *a, int stride, ci16_t *out)
{
#if RL_KEM_N == 256
    PL_FFT_FN(256)(a, stride, out);
#elif RL_KEM_N == 512
    PL_FFT_FN(512)(a, stride, out);
#elif RL_KEM_N == 1024
    PL_FFT_FN(1024)(a, stride, out);
#else
#error "Unsupported RL_KEM_N"
#endif
}

void real_fft_unique_raw_i16(const int16_t *a, int stride, int n, ci16_t *out)
{
    (void)n;
    pl_fft_root(a, stride, out);
}

int fft_within_bound_int16(const int16_t *a, int32_t bound)
{
    ci16_t uniq[RL_KEM_N_Half];
    pl_fft_root(a, 1, uniq);
    return pqf_pl_fft_bound(uniq, RL_KEM_N_Half, bound);
}