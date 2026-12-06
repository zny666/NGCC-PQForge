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

static void pl_fft_rec(const int16_t *a, int stride, ci16_t *out, int n)
{
    if (n == 2) {
        ci16_t u = { (int16_t)(a[0] << FFT_I16_SHIFT), 0 };
        ci16_t v = ci16_mul_tw(
            (ci16_t){ (int16_t)(a[stride] << FFT_I16_SHIFT), 0 },
            g_twiddle_int16_static[1]);
        out[0].re = u.re + v.re;
        out[0].im = u.im + v.im;
        return;
    }
    ci16_t even_unique[n / 4];
    ci16_t odd_unique[n / 4];
    pl_fft_rec(a, stride << 1, even_unique, n >> 1);
    pl_fft_rec(a + stride, stride << 1, odd_unique, n >> 1);
    pqf_pl_fft_combine(even_unique, odd_unique,
                       &g_twiddle_int16_static[n >> 1], out, n >> 2);
}

void real_fft_unique_raw_i16(const int16_t *a, int stride, int n, ci16_t *out)
{
    (void)n;
    pl_fft_rec(a, stride, out, RL_KEM_N);
}

int fft_within_bound_int16(const int16_t *a, int32_t bound)
{
    ci16_t uniq[RL_KEM_N_Half];
    pl_fft_rec(a, 1, uniq, RL_KEM_N);
    return pqf_pl_fft_bound(uniq, RL_KEM_N_Half, bound);
}