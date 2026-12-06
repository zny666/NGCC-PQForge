/* CTL's binary128-precision path on Darwin ARM64. MPFR rounds each real
 * operation to 113 bits, nearest-even. Constants are parsed from decimal text.
 * MPFR has a wider exponent range; author-vector validation remains required.
 */
#ifndef PQFORGE_CTL_QUAD_HPP
#define PQFORGE_CTL_QUAD_HPP
#include <cstdint>
#include <exception>
#include <mpfr.h>
#include <new>
#include <type_traits>
#include <limits>

class qflt {
public:
    mpfr_t value;
    qflt() { mpfr_init2(value, 113); mpfr_set_zero(value, 1); }
    qflt(const qflt &x) : qflt() { mpfr_set(value, x.value, MPFR_RNDN); }
    explicit qflt(const char *x) : qflt() {
        if (mpfr_set_str(value, x, 10, MPFR_RNDN)) std::terminate();
    }
    template<class T, typename std::enable_if<std::is_integral<T>::value, int>::type = 0>
    qflt(T x) : qflt() {
        if constexpr (std::is_signed<T>::value) mpfr_set_sj(value, x, MPFR_RNDN);
        else mpfr_set_uj(value, x, MPFR_RNDN);
    }
    ~qflt() { mpfr_clear(value); }
    qflt &operator=(const qflt &x) {
        if (this != &x) mpfr_set(value, x.value, MPFR_RNDN);
        return *this;
    }
    friend qflt operator+(const qflt &a, const qflt &b) {
        qflt r; mpfr_add(r.value, a.value, b.value, MPFR_RNDN); return r;
    }
    friend qflt operator-(const qflt &a, const qflt &b) {
        qflt r; mpfr_sub(r.value, a.value, b.value, MPFR_RNDN); return r;
    }
    friend qflt operator*(const qflt &a, const qflt &b) {
        qflt r; mpfr_mul(r.value, a.value, b.value, MPFR_RNDN); return r;
    }
    friend qflt operator/(const qflt &a, const qflt &b) {
        qflt r; mpfr_div(r.value, a.value, b.value, MPFR_RNDN); return r;
    }
    qflt operator-() const {
        qflt r; mpfr_neg(r.value, value, MPFR_RNDN); return r;
    }
    friend bool operator<(const qflt &a, const qflt &b) {
        return mpfr_less_p(a.value, b.value);
    }
};

class qcplx {
public:
    qflt re, im;
    qcplx() = default;
    qcplx(const qflt &r, const qflt &i = qflt()) : re(r), im(i) {}
    friend qcplx operator+(const qcplx &a, const qcplx &b) {
        return qcplx(a.re + b.re, a.im + b.im);
    }
    friend qcplx operator-(const qcplx &a, const qcplx &b) {
        return qcplx(a.re - b.re, a.im - b.im);
    }
    friend qcplx operator*(const qcplx &a, const qcplx &b) {
        return qcplx(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re);
    }
    friend qcplx operator/(const qcplx &a, const qcplx &b) {
        qflt den = b.re * b.re + b.im * b.im;
        return qcplx((a.re * b.re + a.im * b.im) / den,
                     (a.im * b.re - a.re * b.im) / den);
    }
    qcplx &operator*=(const qcplx &b) { return *this = *this * b; }
};

inline qflt sinq(const qflt &x) {
    qflt r; mpfr_sin(r.value, x.value, MPFR_RNDN); return r;
}
inline qflt cosq(const qflt &x) {
    qflt r; mpfr_cos(r.value, x.value, MPFR_RNDN); return r;
}
inline qflt crealq(const qcplx &x) { return x.re; }
inline qflt cimagq(const qcplx &x) { return x.im; }
inline long long llroundq(const qflt &x) {
    qflt rounded;
    mpfr_round(rounded.value, x.value); /* nearest, ties away from zero */
    if (!mpfr_fits_intmax_p(rounded.value, MPFR_RNDZ))
        return std::numeric_limits<long long>::min();
    return mpfr_get_sj(rounded.value, MPFR_RNDZ);
}
#endif
