#!/usr/bin/env python3
"""Splice vistrutah.c so the AES rounds use zvkned instead of a bitsliced S-box.

Profiling the RISC-V vistrutith build after the GF(2^512) carry-less rewrite put
aes_sub_bytes at 42.25%, aes_mix_columns at 11.04% and aes_shift_rows at 3.12%
-- 56.4% of the flow -- while bf512_mul had fallen to 0.17%. The remaining
headroom is therefore the AES round, not the field multiply.

The reference aes_round is SubBytes + ShiftRows + MixColumns + AddRoundKey on a
16-byte state, i.e. exactly vaesem.vs; aes_final_round omits MixColumns, i.e.
exactly vaesef.vs. Both are replaced wholesale (both branches of the
REF_USE_LOOKUP_TABLES conditional) by a call into asm/vistrutah_aes.S. Every
caller -- aes_round_zero, vistrutah_aes_round_128, vistrutah_aes_final_round_128
and the encrypt drivers -- goes through these two, so no other change is needed.

The S-box is the standard AES one (affine constant 0x63, field x^8+x^4+x^3+x+1),
verified against the hardware instruction by differential test before adoption.

vistrutah.c is byte-identical across vistrutith_d3_512f and _512s. Everything
else in it is retained verbatim.

Usage: python3 gen_vistrutah.py [repo-root]
"""
import pathlib
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else
                    pathlib.Path(__file__).resolve().parents[3])
HERE = pathlib.Path(__file__).resolve().parent
REF = (ROOT / "vendor/ngcc/sign-05/Implementations/Reference_Implementation"
       / "vistrutith_d3_512f/utils_vistrutah/vistrutah.c")

DECL = """extern void pqf_vistrutah_aesem(uint8_t state[16], const uint8_t round_key[16]);
extern void pqf_vistrutah_aesef(uint8_t state[16], const uint8_t round_key[16]);
"""

ROUND = """aes_round(uint8_t state[16], const uint8_t round_key[16])
{
    /* SubBytes + ShiftRows + MixColumns + AddRoundKey == vaesem.vs */
    pqf_vistrutah_aesem(state, round_key);
}"""

FINAL = """aes_final_round(uint8_t state[16], const uint8_t round_key[16])
{
    /* SubBytes + ShiftRows + AddRoundKey == vaesef.vs */
    pqf_vistrutah_aesef(state, round_key);
}"""


def replace_function(t, signature, replacement):
    start = t.index(signature)
    i = t.index("{", start)
    depth = 0
    while True:
        if t[i] == "{":
            depth += 1
        elif t[i] == "}":
            depth -= 1
            if depth == 0:
                break
        i += 1
    return t[:start] + replacement + t[i + 1:]


def main():
    text = REF.read_text()
    for sig in ("aes_round(uint8_t state[16], const uint8_t round_key[16])",
                "aes_final_round(uint8_t state[16], const uint8_t round_key[16])"):
        assert text.count(sig) >= 1, sig
    text = replace_function(text, "aes_round(uint8_t state[16], const uint8_t round_key[16])\n{", ROUND)
    text = replace_function(text, "aes_final_round(uint8_t state[16], const uint8_t round_key[16])\n{", FINAL)
    # 声明插到首个 #include 之后
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith("#include"):
            last = i
    lines.insert(last + 1, "\n" + DECL)
    text = "\n".join(lines)
    out = HERE / "vistrutah_rvv.c"
    out.write_text(text)
    print("vistrutah_rvv.c:", len(text.splitlines()), "lines")


if __name__ == "__main__":
    main()
