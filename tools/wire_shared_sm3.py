#!/usr/bin/env python3
"""Wire the shared K3 hardware SM3 compression into candidates that ship the
identical software sm3_bit_compress.

Every target here uses the same IV, the same variant constants
(T0..15 = 0x79cc4519, T16..63 = 0x7a879d8a), big-endian message loading and the
same chaining (dgst[i] ^= A..H), which is exactly the contract of
_shared/sm3/hw_compress.S (draft vsm3c/vsm3me encodings that K3 executes).
Only the compress body is replaced; init, padding, sm3_bit and every caller are
untouched.

Measured outcomes (end-to-end, --qualify, cpu2, 90 samples/side): the gain is
SM3's share of the candidate's runtime, so it varies widely. Adopted: kem-02
1.81-2.29x, kem-09 1.62-2.43x, kem-41 1.48-1.74x, kem-28 1.32-1.71x, kem-27
1.33-1.42x, kem-21 1.25-1.28x, kem-40 1.09-1.14x. Rejected: sign-02 BiT
0.993-1.001x and sign-34 YuanYang.DSA 1.002-1.015x (SM3 is not on their hot
path, so the wiring is pure overhead).
Also rejected: hash-16/20/21/28/29/34, whose SM3 lives in drng.c and is not on
the hash path at all (0.85-1.10x, noise). Candidates whose per-sample cost is
minutes or more (kem-32, sign-30, sign-25/26/27, kem-31, kex-08) are not
measurable under the standard protocol and were skipped; sign-32 UVW is
excluded by project scope. The tractable sweep is therefore exhausted.
"""
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OPT = ROOT / "vendor/ngcc-opt-rva23"
SIG = "static void sm3_bit_compress(unsigned int dgst[8], const unsigned char *msg, unsigned long long blocks)"
DECL = "void pqf_sm3_hw_compress(unsigned int *, const unsigned char *, unsigned long long);\n"
SM3_ASM = "/* %s SM3: shared K3 hardware compression (draft vsm3c/vsm3me). */\n" \
          '#include "../../_shared/sm3/hw_compress.S"\n'


def wire(cid, rel):
    base = OPT / cid
    (base / "asm").mkdir(parents=True, exist_ok=True)
    (base / "asm" / "sm3.S").write_text(SM3_ASM % cid)
    src = ROOT / "vendor/ngcc" / cid / rel
    t = src.read_text()
    assert "0x7a879d8a" in t and "0x79cc4519" in t, cid
    assert "0x7380166F" in t, cid
    m = re.search(re.escape(SIG) + r"\s*\{", t)
    assert m, cid
    end = t.index("\n}\n", m.start()) + len("\n}\n")
    sig = t[m.start():m.end() - 1]
    body = "{\n\tpqf_sm3_hw_compress(dgst, msg, blocks);\n}\n"
    out = t[:m.start()] + DECL + sig + body + t[end:]
    dst = base / "glue" / "auxfunc.c"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(out)
    perf = json.loads((ROOT / "benchmarks/data/rva23/performance.json").read_text())
    params = sorted({pathlib.Path(r["module"]).stem[3:] for r in perf["statuses"]
                     if r["id"] == cid and r.get("status") == "pass"})
    (base / "implementation.json").write_text(json.dumps({
        "schema": 1, "id": cid, "parameters": params,
        "assembly": ["asm/sm3.S"], "required_features": ["v", "zvksh"],
        "default": {"replace": {"/auxfunc.c": "glue/auxfunc.c"}},
    }, indent=2) + "\n")
    print(cid, params)


TARGETS = {
    "kem-41": "Implementations/Reference_Implementation/ZEN_128/auxfunc.c",
    "kem-28": "Implementations/Reference_Implementation/OAEP-NTRU-1296/auxfunc.c",
    "kem-02": "Implementations/Reference_Implementation/Amoeba-1152/src/symmetric/auxfunc.c",
    "kem-09": "Implementations/Reference_Implementation/Cheetah128/auxfunc.c",
    "kem-21": "API_PKC/API_PKC/Implementations/Reference_Implementation/AlgorithmInstance/auxfunc.c",
    "kem-40": "Implementations/Reference_Implementation/yuanyang-1024/auxfunc.c",
    "kem-14": "Implementations and Test_Vectors/Implementations/Reference_Implementation/DTRU-1024/auxfunc.c",
}

if __name__ == "__main__":
    for cid in (sys.argv[1:] or TARGETS):
        wire(cid, TARGETS[cid])
