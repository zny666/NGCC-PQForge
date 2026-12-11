#!/usr/bin/env python3
"""Generate the GreatWall block layer with hardware carry-less arithmetic.

block.h and block_impl.h are headers, so they are not part of the replaceable
source listing, and -Isrc/<label> precedes the overlay include directory. The
two are therefore reproduced here with three surgical changes:

  * REF_CLMUL64 - a 64-iteration bit-serial carry-less multiply - becomes
    zbc clmul/clmulh.
  * ref_gf_mul - a bit-serial schoolbook multiply plus a bit-serial reduction -
    becomes a clmul schoolbook plus two word-wise folds.
  * the include guards are renamed so a wrapper can pre-define the reference
    guards and reach this copy instead.

Everything else is copied verbatim from the pinned reference, including the
order and extent of every memset and the exact truncation of the top word.
block.h is byte-identical across all eight GreatWall parameters, and so is
block_impl.h; one generated pair serves all of them.

Usage: python3 gen_block13.py [repo-root]
"""
import pathlib
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "../..").resolve()
REF = ROOT / "vendor/ngcc/sign-13/Implementations/Reference_Implementation/GreatWall128f"
OUT = pathlib.Path(__file__).resolve().parent

CLMUL_OLD_START = "#define REF_CLMUL64(out_, a_, b_)"
CLMUL_NEW = """#define REF_CLMUL64(out_, a_, b_)                                                     \\
\tdo {                                                                              \\
\t\tconst uint64_t ref_a_ = (a_);                                                   \\
\t\tconst uint64_t ref_b_ = (b_);                                                   \\
\t\t(out_)[0] = pqf_gw_clmul(ref_a_, ref_b_);                                       \\
\t\t(out_)[1] = pqf_gw_clmulh(ref_a_, ref_b_);                                      \\
\t} while (0)"""

GF_NEW = """/* dst ^= src << shift, over n source words; dst needs n + (shift>>6) + 1 words. */
static inline void pqf_gw_shl_xor(uint64_t* dst, const uint64_t* src, size_t n, unsigned shift)
{
\tconst size_t w = shift >> 6;
\tconst unsigned b = shift & 63;
\tif (!b) {
\t\tfor (size_t i = 0; i < n; ++i)
\t\t\tdst[i + w] ^= src[i];
\t\treturn;
\t}
\tuint64_t carry = 0;
\tfor (size_t i = 0; i < n; ++i) {
\t\tconst uint64_t v = src[i];
\t\tdst[i + w] ^= (v << b) | carry;
\t\tcarry = v >> (64 - b);
\t}
\tdst[n + w] ^= carry;
}

/* p = L + x^degree * H  ->  L ^ H * (sum x^taps), high bits cleared.
 * Every GreatWall field has 2*max(taps) < degree (128:7, 137:21, 197:21,
 * 263:93, 521:32), so a second fold leaves nothing above degree. */
static inline void pqf_gw_gf_fold(uint64_t* p, size_t words, int degree,
                                  const int* taps, size_t num_taps)
{
\tconst size_t ws = (size_t)degree >> 6;
\tconst unsigned bs = (unsigned)degree & 63;
\tuint64_t h[10] = {0};
\tfor (size_t i = 0; i < words; ++i) {
\t\tconst uint64_t lo = p[i + ws];
\t\tconst uint64_t hi = p[i + ws + 1];
\t\th[i] = bs ? ((lo >> bs) | (hi << (64 - bs))) : lo;
\t}
\tif (bs)
\t\tp[words - 1] &= (UINT64_C(1) << bs) - 1;
\tfor (size_t i = words; i < 2 * words + 2; ++i)
\t\tp[i] = 0;
\tfor (size_t t = 0; t < num_taps; ++t)
\t\tpqf_gw_shl_xor(p, h, words, (unsigned)taps[t]);
}

static inline void ref_gf_mul(uint64_t* out, size_t out_words,
                              const uint64_t* a, const uint64_t* b,
                              int degree, const int* taps, size_t num_taps)
{
\tuint64_t p[20] = {0};
\tuint64_t bb[10];
\tconst size_t words = (degree + 63u) / 64u;
\tconst unsigned top = (unsigned)degree & 63;
\tmemcpy(bb, b, words * sizeof(uint64_t));
\tif (top)
\t\tbb[words - 1] &= (UINT64_C(1) << top) - 1;
\tfor (size_t i = 0; i < words; ++i)
\t\tfor (size_t j = 0; j < words; ++j) {
\t\t\tp[i + j] ^= pqf_gw_clmul(a[i], bb[j]);
\t\t\tp[i + j + 1] ^= pqf_gw_clmulh(a[i], bb[j]);
\t\t}
\tpqf_gw_gf_fold(p, words, degree, taps, num_taps);
\tpqf_gw_gf_fold(p, words, degree, taps, num_taps);
\tmemcpy(out, p, out_words * sizeof(uint64_t));
\tif (top)
\t\tout[out_words - 1] &= (UINT64_C(1) << top) - 1;
}"""


def replace_macro(text):
    start = text.index(CLMUL_OLD_START)
    end = text.index("} while (0)", start) + len("} while (0)")
    return text[:start] + CLMUL_NEW + text[end:]


def replace_gf_mul(text):
    start = text.index("static inline void ref_gf_mul(")
    end = text.index("\n}\n", start) + len("\n}\n")
    return text[:start] + GF_NEW + "\n" + text[end:]


def main():
    impl = (REF / "block_impl.h").read_text()
    assert impl.count("#ifndef BLOCK_IMPL_REFERENCE_H") == 1
    impl = replace_macro(impl)
    impl = replace_gf_mul(impl)
    impl = impl.replace("#ifndef BLOCK_IMPL_REFERENCE_H\n#define BLOCK_IMPL_REFERENCE_H",
                        "#ifndef BLOCK_IMPL_REFERENCE_H\n#define BLOCK_IMPL_REFERENCE_H\n"
                        "#include \"clmul_rvv.h\"", 1)
    (OUT / "block_impl_rvv.h").write_text(impl)

    block = (REF / "block.h").read_text()
    assert block.count('#include "block_impl.h"') == 1
    block = block.replace('#include "block_impl.h"', '#include "block_impl_rvv.h"', 1)
    block = block.replace("#ifndef BLOCK_H\n#define BLOCK_H",
                          "#ifndef PQF_BLOCK_RVV_H\n#define PQF_BLOCK_RVV_H", 1)
    (OUT / "block_rvv.h").write_text(block)
    print("generated block_rvv.h and block_impl_rvv.h")


if __name__ == "__main__":
    main()
