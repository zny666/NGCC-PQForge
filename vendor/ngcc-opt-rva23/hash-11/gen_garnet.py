#!/usr/bin/env python3
"""Generate the Garnet glue for the six parameter sets beyond Garnet_512_Cap1024.

The existing overlay accelerates two kernels in Garnet_512.c:
  pqf_garnet_subword  - 16 independent AES middle rounds sharing one round key,
                        one zvkned vaesem.vs over 16 blocks
  pqf_garnet_mixcol   - circulant [2,3,1,1] over GF(2^128), reduction poly 0x87

Verified identical across all seven source files before reuse:
  - STATE_4x4 == 16 everywhere; garnet_u128_t / struct garnet_u128_t are both
    {uint64_t v[2]}, i.e. the same contiguous 16-byte layout the kernels assume.
  - subword is 16 x aesround(out, state[i], round_key) in every variant.
  - mix_column uses indices col, col+4, col+8, col+12 and the multiplier
    gf128_mul_alpha_aa_MC4 in every variant.
  - reduction_table_1_MC4 == {0x0, 0x87} in every variant (x^128+x^7+x^2+x+1).

mix_diagonal_4x4 is deliberately NOT touched: it uses a different polynomial
(x^128+x^29+x^15+x^2+1, the MD4 multiplier), so pqf_garnet_mixcol does not apply.

CryptHash_Garnet.c dispatches on digest_len_bits, so each instance needs its own
source file replaced - extending the parameter list alone would do nothing for
the Garnet_768 / Garnet_1024 instances.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
REF = ROOT / "vendor/ngcc/hash-11/Garnet/Implementations/API_CryptHash/Implementations/Reference_Implementation/Garnet"

DECL = ("void pqf_garnet_subword(void *state, const void *key);\n"
        "void pqf_garnet_mixcol(void *state);\n")

# (file, subword name, mixcol name, state type, key passing)
TARGETS = [
    ("Garnet_512_512.c", "subword_4x4", "mix_column_4x4", "garnet_u128_t", "&key"),
    ("Garnet_512_640.c", "subword_4x4", "mix_column_4x4", "garnet_u128_t", "&key"),
    ("Garnet_512_768.c", "subword_4x4", "mix_column_4x4", "garnet_u128_t", "&key"),
    ("Garnet_512_896.c", "subword_4x4", "mix_column_4x4", "garnet_u128_t", "&key"),
    ("Garnet_768.c", "subword_4x4_st", "mix_column_4x4_st", "struct  garnet_u128_t", "&key"),
    ("Garnet_1024.c", "subword_4x4_st", "mix_column_4x4_st", "struct  garnet_u128_t", "&key"),
]


def find_body(text, name):
    """Return (start, end) spanning the whole function definition of name."""
    m = re.search(r"static (?:inline )?void " + re.escape(name)
                  + r"\s*\([^)]*\)\s*(?://[^\n]*\n\s*|/\*.*?\*/\s*)?\{", text, re.S)
    if not m:
        raise SystemExit("function not found: " + name)
    i = m.end() - 1
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return m.start(), j + 1
    raise SystemExit("unbalanced braces in " + name)


def build(fname, sub, mix, stype, keyarg):
    t = (REF / fname).read_bytes().replace(b"\r\n", b"\n").decode("utf-8", errors="replace")
    # sanity: the variant really uses the same multiplier and reduction
    assert "reduction_table_1_MC4" in t, fname
    assert re.search(r"reduction_table_1_MC4\[2\]\s*=\s*\{?\s*0x0,\s*0x87", t), fname
    s0, s1 = find_body(t, sub)
    m0, m1 = find_body(t, mix)
    assert s1 < m0 or m1 < s0, fname
    new_sub = ("static void %s(%s state[STATE_4x4], %s key)\n{\n"
               "    pqf_garnet_subword(state, %s);\n}" % (sub, stype, stype, keyarg))
    new_mix = ("static void %s(%s state[STATE_4x4])\n{\n"
               "    pqf_garnet_mixcol(state);\n}" % (mix, stype))
    # splice from the later function first so offsets stay valid
    if s0 > m0:
        t = t[:s0] + new_sub + t[s1:]
        t = t[:m0] + new_mix + t[m1:]
    else:
        t = t[:m0] + new_mix + t[m1:]
        t = t[:s0] + new_sub + t[s1:]
    # declare the kernels after the last #include, never inside a definition
    inc = [m.end() for m in re.finditer(r"^#include[^\n]*\n", t, re.M)]
    assert inc, "no #include found"
    pos = max(inc)
    t = t[:pos] + "\n" + DECL + t[pos:]
    return t


if __name__ == "__main__":
    for fname, sub, mix, stype, keyarg in TARGETS:
        out = HERE / fname.replace(".c", "_rvv.c").lower()
        text = build(fname, sub, mix, stype, keyarg)
        out.write_text(text)
        print("wrote", out.name, len(text.splitlines()), "lines")