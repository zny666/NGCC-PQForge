#!/usr/bin/env python3
"""Regenerate the six Mozi instance glue files from the published reference.

Two changes, both output-identical:

1. `permutation` dispatches to the straight-line kernels in mozi_perm.c
   (20 or 24 rounds) instead of the array/bit-slice reference body.  The
   exported signature and semantics are unchanged.

2. The sponge wrapper stops materialising a malloc'd padded copy of the whole
   message.  For every input length the reference's block count is exactly
   floor(full_bytes/rate) + 1, so whole input blocks can be absorbed in place
   and only one tail block needs to be built, on the stack.  The byte-wise
   absorb loop becomes 8-byte XORs.  The IV memset+memcpy becomes one memset.

MOZI-768/1024 use an F-sponge: domain separation on the last block and a
capacity feed-forward around every permutation.  That structure is preserved
verbatim - only the padding/absorb mechanics change.  The XOF squeeze and both
plain squeezes are left untouched.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
REF = ROOT / "vendor/ngcc/hash-20/Mozi/Implementations/Reference_Implementation"
VARIANTS = ["MOZI-384", "MOZI-512", "MOZI-768", "MOZI-1024",
            "MOZI-384-XOF", "MOZI-512-XOF"]

DECL = ("void pqf_mozi_perm20(unsigned char *state);\n"
        "void pqf_mozi_perm24(unsigned char *state);\n")
PERM = ("void permutation(unsigned char *state, int roundNum){\n"
        "    if (roundNum == 24) pqf_mozi_perm24(state);\n"
        "    else pqf_mozi_perm20(state);\n}\n")

HELPER = """static void pqf_mozi_xor_rate(unsigned char *state, const unsigned char *blk, int rate)
{
    int j;
    for (j = 0; j + 8 <= rate; j += 8) {
        ULL a, b;
        memcpy(&a, state + j, 8);
        memcpy(&b, blk + j, 8);
        a ^= b;
        memcpy(state + j, &a, 8);
    }
    for (; j < rate; j++) state[j] ^= blk[j];
}

"""

PREAMBLE = """    unsigned char state[256];
    memset(state, 0, sizeof(state));
    ULL full_bytes = input_len_bits / 8;
    int remaining_bits = input_len_bits % 8;
    unsigned char pad;
    if (remaining_bits > 0) {
        unsigned char mask = 0xFF << (8 - remaining_bits);
        pad = (unsigned char)((input[full_bytes] & mask) | (0x80 >> remaining_bits));
    } else {
        pad = 0x80;
    }
    /* The reference's block count is floor(full_bytes/rate) + 1 for every input
       length, so no padded copy of the message is needed. */
    ULL whole = full_bytes / (ULL)rate;
    ULL rest = full_bytes - whole * (ULL)rate;
    unsigned char tail[256];
"""

PLAIN_ABSORB = """    // absorbing phase
    for (ULL i = 0; i < whole; i++) {
        pqf_mozi_xor_rate(state, input + i * rate, rate);
        permutation(state, @NR@);
    }
    memset(tail, 0, sizeof(tail));
    if (rest) memcpy(tail, input + whole * rate, (size_t)rest);
    tail[rest] = pad;
    pqf_mozi_xor_rate(state, tail, rate);
    permutation(state, @NR@);
"""

F_ABSORB = """    // absorbing phase
    unsigned char forward[256];
    memset(forward, 0, sizeof(forward));
    for (ULL i = 0; i < whole; i++) {
        pqf_mozi_xor_rate(state, input + i * rate, rate);
        memcpy(forward + rate, state + rate, 256 - rate);
        permutation(state, @NR@);
        // feedforward
        for (int j = rate; j < 256; j++) {
            state[j] ^= forward[j];
        }
    }
    memset(tail, 0, sizeof(tail));
    if (rest) memcpy(tail, input + whole * rate, (size_t)rest);
    tail[rest] = pad;
    pqf_mozi_xor_rate(state, tail, rate);
    state[rate] ^= 0x80; // domain separation
    memcpy(forward + rate, state + rate, 256 - rate);
    permutation(state, @NR@);
    // feedforward
    for (int j = rate; j < 256; j++) {
        state[j] ^= forward[j];
    }
"""

ABSORB = re.compile(r"    unsigned char state\[256\];.*?(?=    // squeezing phase)", re.S)


def build(variant):
    t = (REF / variant / "CryptHash_AlgorithmInstance.c").read_text()
    m = re.search(r"void permutation\(unsigned char \*state, int roundNum\)\{.*?\n\}\n", t, re.S)
    assert m, variant
    t = t[:m.start()] + DECL + PERM + t[m.end():]

    m = ABSORB.search(t)
    assert m, variant
    region = m.group(0)
    nr = sorted({int(x) for x in re.findall(r"permutation\(state, (\d+)\)", region)})
    assert len(nr) == 1, (variant, nr)
    shape = F_ABSORB if "forward" in region else PLAIN_ABSORB
    assert ("forward" in region) == ("feedforward" in region), variant
    t = t[:m.start()] + PREAMBLE + shape.replace("@NR@", str(nr[0])) + t[m.end():]

    fn = re.search(r"^int hash_\w+\(", t, re.M)
    assert fn, variant
    t = t[:fn.start()] + HELPER + t[fn.start():]
    assert "malloc" not in t and "padded_input" not in t, variant
    return t


if __name__ == "__main__":
    for v in VARIANTS:
        out = HERE / ("CryptHash_%s.c" % v)
        text = build(v)
        out.write_text(text)
        print("wrote", out.name, len(text.splitlines()), "lines")