#!/usr/bin/env python3
"""Port the ISA-neutral balanced Kronecker substitution into the Linux CTL solver.

The aarch64 overlay edits ntru_solver_macos.cpp, which the Makefile only selects
on Darwin; Linux/K3 builds ntru_solver.c.  The two files differ by ~129 lines of
113-bit software arithmetic, so the three convolution kernels are spliced across
verbatim rather than re-derived.
"""
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parents[1]
D = "vendor/ngcc/kem-12/Implementations and Test_Vectors/KEM-CTL-x86-Reference_Implementation/crypto_kem/Implementations/CTL-3329-2048"

START = "static mpz_t *negacyclic_mul(const mpz_t *a, const mpz_t *b, size_t n)"
END = "static mpz_t *poly_embed_x2(const mpz_t *a, size_t h)"
PACKED_MARK = "/* Balanced Kronecker substitution."


def region(text, start, end):
    i = text.index(start)
    j = text.index(end, i)
    return i, j


def main():
    src = (ROOT / D / "ntru_solver.c").read_text()
    arm = (ROOT / "vendor/ngcc-opt-aarch64/kem-12/glue/CTL-3329-2048/ntru_solver_macos.cpp").read_text()

    assert "poly_free" in src, "poly_free missing in Linux solver"
    ai = arm.index(PACKED_MARK)
    aj = arm.index(END, ai)
    new_block = arm[ai:aj]

    si, sj = region(src, START, END)
    out = src[:si] + new_block + src[sj:]

    # the spliced block uses bool / uintptr_t, which the C file does not include
    out = out.replace('#include <gmp.h>', '#include <gmp.h>\n#include <stdbool.h>\n#include <stdint.h>', 1)

    # This gcc has no builtin __float128, so it rejects the Q literal suffix in
    # both C and C++ (the aarch64 build used clang).  Substitute exact hex
    # long-double literals: same binary128 value, standard C99 spelling.
    hexq = {
        "3.1415926535897932384626433832795028841971693993751": "0x1.921fb54442d18469898cc51701b8p+1L",
        "2.0": "0x1p+1L", "1.0": "0x1p+0L", "0.0": "0x0p+0L",
        "64513.0": "0x1.f802p+15L", "21.0": "0x1.5p+4L",
        "1e-60": "0x1.9b604aaaca62636c6f25e825960dp-200L",
    }
    import re
    def sub(m):
        tok = m.group(1)
        assert tok in hexq, "unmapped Q literal: " + tok
        return hexq[tok]
    out, nq = re.subn(r"([0-9][0-9.]*(?:[eE][-+]?[0-9]+)?)Q\b", sub, out)
    assert nq == 14, "expected 14 Q literals, got %d" % nq

    dst = HERE / "glue" / "CTL-3329-2048" / "ntru_solver.c"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(out)
    print("wrote", dst, len(out.splitlines()), "lines")


if __name__ == "__main__":
    main()
