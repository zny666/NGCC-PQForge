#!/usr/bin/env python3
"""Produce the ZC-DM/DMC/EDMC overlays (hash-30/31/32) from one shared ZuD leaf.

The three candidates ship byte-identical plain implementations and the same
public symbols, so one kernel plus one glue covers all 18 parameter sets.
Only the three Permute bodies are swapped; every other function is untouched.
"""
import json
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parents[1]

CANDS = [("hash-30", "ZC-DM"), ("hash-31", "ZC-DMC"), ("hash-32", "ZC-EDMC")]
PARAMS = {
    1280: ["ZC-%s-1280-512", "ZC-%s-1280-768", "ZC-%s-1280-1024"],
    1536: ["ZC-%s-1536-512", "ZC-%s-1536-768", "ZC-%s-1536-1024"],
}
TAG = {"hash-30": "DM", "hash-31": "DMC", "hash-32": "EDMC"}


def swap(text, bits):
    stem = "ZuD%d_plain_Permute_" % bits
    call = "pqf_zud%d" % bits
    text = ("extern void %s(void *, unsigned);\n" % call) + text
    for name, arg in (("Nrounds", "nr"), ("6rounds", "6"), ("12rounds", "12")):
        pat = re.compile(
            r"void " + stem + name + r"\([^)]*\)\s*\{.*?\n\}", re.S)
        m = pat.search(text)
        if not m:
            raise SystemExit("cannot find %s%s" % (stem, name))
        sig = m.group(0)[:m.group(0).index("{")]
        if name == "Nrounds":
            body = "{\n    %s(state, nr);\n}" % call
        else:
            body = "{\n    %s(state, %s);\n}" % (call, arg)
        text = text[:m.start()] + sig + body + text[m.end():]
    return text


def main():
    for cid, alg in CANDS:
        base = HERE.parent / cid
        (base / "asm").mkdir(parents=True, exist_ok=True)
        for name in ("zud.S", "gen_zud.py"):
            s, d = HERE / "asm" / name, base / "asm" / name
            if s.resolve() != d.resolve():
                shutil.copyfile(s, d)
        params = []
        for bits in (1280, 1536):
            params += [p % TAG[cid] for p in PARAMS[bits]]
        overrides = {}
        for bits in (1280, 1536):
            low = "vendor/ngcc/%s/%s/Implementations/lib/low" % (cid, alg)
            # Mirror the reference layout so the glue's "../ZuDxxxx.h" and
            # "ZuDxxxx-plain.h" includes resolve inside the overlay tree.
            for rel in ("ZuD-%d/ZuD%d.h" % (bits, bits),
                        "ZuD-%d/plain/ZuD%d-plain.h" % (bits, bits)):
                dst = base / "glue" / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / low / rel, dst)
            src = ROOT / low / ("ZuD-%d/plain/ZuD%d-plain.c" % (bits, bits))
            out = base / "glue" / ("ZuD-%d/plain/ZuD%d-plain.c" % (bits, bits))
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(swap(src.read_text(), bits))
            for p in [q % TAG[cid] for q in PARAMS[bits]]:
                overrides.setdefault(p, {"replace": {}})["replace"]["/ZuD%d-plain.c" % bits] = \
                    "glue/ZuD-%d/plain/ZuD%d-plain.c" % (bits, bits)
        (base / "implementation.json").write_text(json.dumps({
            "schema": 1, "id": cid, "parameters": sorted(params),
            "assembly": ["asm/zud.S"], "required_features": ["zbb"],
            "overrides": overrides,
        }, indent=2) + "\n")
        print(cid, "params:", len(params))


if __name__ == "__main__":
    main()
