#!/usr/bin/env python3
"""MoFang overlay: port the ISA-neutral absorption rewrite from aarch64.

The reference mallocs a whole padded buffer, memsets it, and loads each block's
key with 144 byte-at-a-time shift/or iterations.  The aarch64 version absorbs
full blocks straight from the input, keeps a 144-byte stack tail for the final
partial block, and loads the key with one little-endian memcpy.  Only the
hash_MDP / hash_MDPH function is spliced across; the block cipher stays the
reference C for now.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parents[1]
PARAMS = ["MoFang-256", "MoFang-512", "MoFang-768", "MoFang-1024",
          "MoFang-256-XOF", "MoFang-768-XOF"]


DBL = {"MoFang-768", "MoFang-1024", "MoFang-768-XOF"}
EXTERN = "extern void pqf_mofang_dbl(void *, void *, void *, void *, void *, const uint64_t *);\n"


def grab_hash_fn(text):
    m = re.search(r"\nint hash_MDPH?\(", text)
    if not m:
        raise SystemExit("hash_MDP not found")
    start = m.start() + 1
    end = text.index("\n}\n", start) + len("\n}\n")
    return start, end


def swap_dbl(text):
    """Route MoFang_BC_2_DBL at the paired kernel; keys are identical for both
    instances, so one scalar key schedule serves both lanes."""
    m = re.search(r"void MoFang_BC_2_DBL\([^)]*\)\s*\{", text)
    if not m:
        raise SystemExit("MoFang_BC_2_DBL not found")
    end = text.index("\n}\n", m.start()) + len("\n}\n")
    sig = text[m.start():m.end() - 1]
    names = re.findall(r"uint64_t (\w+)\[3\]\[3\]|uint64_t (\w+)\[2\]\[3\]\[3\]", sig)
    flat = [a or b for a, b in names]
    assert len(flat) == 5, (sig, flat)
    body = "{\n    pqf_mofang_dbl(%s, %s, %s, %s, %s, ct);\n}\n" % tuple(flat)
    return text[:m.start()] + EXTERN + sig + body + text[end:]


def swap_dm(text):
    m = re.search(r"static void MoFang_BC_1_DM\([^)]*\)\s*\{", text)
    if not m:
        raise SystemExit("MoFang_BC_1_DM not found")
    end = text.index("\n}\n", m.start()) + len("\n}\n")
    sig = text[m.start():m.end() - 1]
    names = re.findall(r"uint64_t (\w+)\[3\]\[3\]|uint64_t (\w+)\[2\]\[3\]\[3\]", sig)
    flat = [a or b for a, b in names]
    assert len(flat) == 2, (sig, flat)
    decl = "extern void pqf_mofang_dm(void *, const void *, const uint64_t *);\n"
    body = "{\n    pqf_mofang_dm(%s, %s, ct);\n}\n" % tuple(flat)
    return text[:m.start()] + decl + sig + body + text[end:]


def main():
    overrides = {}
    for p in PARAMS:
        ref = ROOT / "vendor/ngcc/hash-19/MoFang/Implementations/Reference_Implementation" / p / "CryptHash_AlgorithmInstance.c"
        arm = ROOT / "vendor/ngcc-opt-aarch64/hash-19" / (p + ".c")
        rt = ref.read_text()
        at = arm.read_text().replace("\r\n", "\n")
        rs, re_ = grab_hash_fn(rt)
        as_, ae = grab_hash_fn(at)
        new_fn = at[as_:ae]
        assert "pqf_mofang" not in new_fn, "spliced function must not call asm"
        assert "malloc" not in new_fn, "absorption should be malloc-free"
        out = rt[:rs] + new_fn + rt[re_:]
        if p in DBL:
            out = swap_dbl(out)
        else:
            out = swap_dm(out)
        dst = HERE / "glue" / p / "CryptHash_AlgorithmInstance.c"
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(out)
        overrides[p] = {"replace": {"/CryptHash_AlgorithmInstance.c":
                                    "glue/%s/CryptHash_AlgorithmInstance.c" % p}}
    (HERE / "implementation.json").write_text(json.dumps({
        "schema": 1, "id": "hash-19", "parameters": PARAMS,
        "assembly": ["asm/mofang.S"], "required_features": ["v", "zvbb", "zbb"],
        "overrides": overrides,
    }, indent=2) + "\n")
    print("hash-19 glue written for", len(PARAMS), "params;", len(DBL), "paired DBL,", len(PARAMS)-len(DBL), "single-state DM")


if __name__ == "__main__":
    main()
