#!/usr/bin/env python3
"""Produce the Litchi/Laurus overlays: swap only the F1600_StatePermute body.

Everything outside that one function stays byte-identical to the reference, so
the sponge, padding and rate constants are untouched.  The RVV kernel is shared:
aarch64 already proved one permutation serves both candidates.
"""
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parents[1]

SPECS = [
    ("hash-15", "Litchi", ["litchi_512", "litchi_768", "litchi_1024", "litchi_xof"],
     ["Litchi-512", "Litchi-768", "Litchi-1024", "Litchi-XOF"],
     ["litchi_512", "litchi_768", "litchi_1024", "litchi_xof"]),
    ("hash-14", "Laurus", ["Laurus-512", "Laurus-768", "Laurus-1024", "Laurus-XOF"],
     ["Laurus-512", "Laurus-768", "Laurus-1024", "Laurus-XOF"],
     ["laurus_512", "laurus_768", "laurus_1024", "laurus_xof"]),
]

REPLACEMENT = """extern void pqf_f1600(uint64_t *);
static void F1600_StatePermute(uint64_t A[25])
{
    pqf_f1600(A);
}
"""


def swap(text):
    start = text.index("static void F1600_StatePermute(uint64_t A[25])")
    end = text.index("\n}\n", start) + len("\n}\n")
    return text[:start] + REPLACEMENT + text[end:]


def main():
    for cid, alg, params, dirs, labels in SPECS:
        base = HERE.parent / cid
        (base / "asm").mkdir(parents=True, exist_ok=True)
        for name in ("f1600.S", "gen_f1600.py"):
            src, dst = HERE / "asm" / name, base / "asm" / name
            if src.resolve() != dst.resolve():
                shutil.copyfile(src, dst)
        overrides = {}
        for param, pdir, label in zip(params, dirs, labels):
            src = ROOT / "vendor/ngcc" / cid / alg / "Implementations/Reference_Implementation" / pdir / (label + ".c")
            text = src.read_text()
            assert "static void F1600_StatePermute(uint64_t A[25])" in text, src
            out = base / "glue" / param / (label + ".c")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(swap(text))
            overrides[param] = {"replace": {"/" + label + ".c": "glue/%s/%s.c" % (param, label)}}
        import json
        (base / "implementation.json").write_text(json.dumps({
            "schema": 1, "id": cid, "parameters": params,
            "assembly": ["asm/f1600.S"], "required_features": ["v", "zvbb"],
            "overrides": overrides,
        }, indent=2) + "\n")
        print(cid, "params:", len(params))


if __name__ == "__main__":
    main()
