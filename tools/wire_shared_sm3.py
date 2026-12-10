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
0.993-1.001x (SM3 is not on its hot path, so the wiring is pure overhead).
Also rejected: hash-16/20/21/28/29/34, whose SM3 lives in drng.c and is not on
the hash path at all (0.85-1.10x, noise). Candidates whose per-sample cost is
minutes or more (kem-32, sign-30, sign-25/26/27, kem-31, kex-08) are not
measurable under the standard protocol and were skipped; sign-32 UVW is
excluded by project scope.

Correction: the earlier sign-34 YuanYang.DSA rejection (1.002-1.015x) was a
misattribution.  This script only ever replaced auxfunc.c, but sign-34 ships a
second, identical sm3_bit_compress in drng.c, and its DRNG -- not its hash API
-- is a real SM3 consumer (sign.c/keygen.c call get_random_number directly).
`--drng` wires that second copy.  Measured with it wired (cpu2, --qualify,
3 batches x 5 samples): sign 1.24-1.26x, verify 1.54-1.60x, keygen 1.00-1.08x,
end-to-end only 1.09-1.16x -- still below the 2.5x bar, so not adopted.
perf on the yuanyang-2048 baseline shows why: keygen dominates end-to-end and
its cost is a software big-integer library (bigint_mul_quadratic 21.5%,
bigint_fast_normalize* 14.7%, bigint_add/sub/mul_scalar ~5%) plus a
floating-point FFT (sincosf32x 5.0%, llrintf32x 1.4%) and the NTTs (~15%);
sm3_bit_compress is only 11.2%.  Even a 3x bigint win is bounded by Amdahl to
roughly 1.4x end-to-end, so sign-34 has no tractable >=2.5x point.

DRNG sweep over the already-adopted candidates (increment over the published
auxfunc-only build, same reference baseline; exploratory 30 samples/side, then
--qualify 90 or 30 samples/side for the winners).  Adopted: kem-23 Mito
1.08-1.46x, kem-40 YuanYang.KEM 1.11-1.14x, kem-14 DTRU 1.06-1.13x, kem-06 BRA
1.05-1.07x, kem-07 BRQC 1.04-1.11x, kem-28 OAEP-NTRU 1.05-1.10x, kem-27 NTRE
1.02-1.05x, kem-41 ZEN 1.01-1.05x.  No gain, unwired: kem-16 HARE 0.998-1.000x,
kem-37 TriQ-KEM 0.998-1.001x, kem-09 Cheetah 0.995-1.017x, kem-21 MAMBA-Viper
0.997-1.018x, kem-02 Amoeba 1.004-1.029x.  Their DRNG either is not on the hot
path or already spends its time outside SM3.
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


def replace_compress(src_text, cid):
    assert "0x7a879d8a" in src_text and "0x79cc4519" in src_text, cid
    assert "0x7380166F" in src_text, cid
    m = re.search(re.escape(SIG) + r"\s*\{", src_text)
    assert m, cid
    end = src_text.index("\n}\n", m.start()) + len("\n}\n")
    sig = src_text[m.start():m.end() - 1]
    body = "{\n\tpqf_sm3_hw_compress(dgst, msg, blocks);\n}\n"
    return src_text[:m.start()] + DECL + sig + body + src_text[end:]


def add_glue(cid, rel, key, out):
    """Replace one more source file, merging into implementation.json."""
    base = OPT / cid
    (base / "asm").mkdir(parents=True, exist_ok=True)
    if not (base / "asm" / "sm3.S").exists():
        (base / "asm" / "sm3.S").write_text(SM3_ASM % cid)
    src = ROOT / "vendor/ngcc" / cid / rel
    dst = base / "glue" / out
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(replace_compress(src.read_text(), cid))
    cfg_path = base / "implementation.json"
    cfg = json.loads(cfg_path.read_text())
    if "asm/sm3.S" not in cfg["assembly"]:
        cfg["assembly"].append("asm/sm3.S")
    for feat in ("v", "zvksh"):
        if feat not in cfg["required_features"]:
            cfg["required_features"].append(feat)
    scopes = [cfg["default"]] if "default" in cfg else []
    scopes += list(cfg.get("overrides", {}).values())
    assert scopes, cid
    for sc in scopes:
        sc.setdefault("replace", {})[key] = "glue/" + out
    cfg_path.write_text(json.dumps(cfg, indent=2) + "\n")
    print(cid, key, "->", out)


def add_drng(cid, rel):
    """Add the DRNG's own sm3_bit_compress copy to an existing (or new) overlay.

    Merges into implementation.json so unrelated replaces survive.  Several
    candidates call get_random_number from their real API, not just from the
    KAT generator, so this copy can be the dominant SM3 consumer.
    """
    base = OPT / cid
    (base / "asm").mkdir(parents=True, exist_ok=True)
    if not (base / "asm" / "sm3.S").exists():
        (base / "asm" / "sm3.S").write_text(SM3_ASM % cid)
    src = ROOT / "vendor/ngcc" / cid / rel
    dst = base / "glue" / "drng.c"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(replace_compress(src.read_text(), cid))

    cfg_path = base / "implementation.json"
    if cfg_path.exists():
        cfg = json.loads(cfg_path.read_text())
    else:
        perf = json.loads((ROOT / "benchmarks/data/rva23/performance.json").read_text())
        params = sorted({pathlib.Path(r["module"]).stem[3:] for r in perf["statuses"]
                         if r["id"] == cid and r.get("status") == "pass"})
        cfg = {"schema": 1, "id": cid, "parameters": params,
               "assembly": [], "required_features": [], "default": {"replace": {}}}
    if "asm/sm3.S" not in cfg["assembly"]:
        cfg["assembly"].append("asm/sm3.S")
    for feat in ("v", "zvksh"):
        if feat not in cfg["required_features"]:
            cfg["required_features"].append(feat)
    scopes = [cfg["default"]] if "default" in cfg else []
    scopes += list(cfg.get("overrides", {}).values())
    assert scopes, cid
    for sc in scopes:
        sc.setdefault("replace", {})["/drng.c"] = "glue/drng.c"
    cfg_path.write_text(json.dumps(cfg, indent=2) + "\n")
    print(cid, "drng wired", cfg["parameters"])


def unwire_drng(cid):
    """Drop the DRNG wiring again when measurement shows no gain."""
    base = OPT / cid
    (base / "glue" / "drng.c").unlink(missing_ok=True)
    cfg_path = base / "implementation.json"
    cfg = json.loads(cfg_path.read_text())
    scopes = [cfg["default"]] if "default" in cfg else []
    scopes += list(cfg.get("overrides", {}).values())
    for sc in scopes:
        sc.get("replace", {}).pop("/drng.c", None)
    cfg_path.write_text(json.dumps(cfg, indent=2) + "\n")
    print(cid, "drng unwired")


DRNG_TARGETS = {
    "kex-06": "API_PKC/API_PKC/Implementations/Reference_Implementation/MAMBA-NIKE-128/drng.c",
    "sign-34": "Implementations/Reference_Implementation/yuanyang-1024/drng.c",
    "kem-02": "Implementations/Reference_Implementation/Amoeba-1152/src/symmetric/drng.c",
    "kem-06": "Implementations/Reference_Implementation/BRA-128/drng.c",
    "kem-07": "Implementations/Reference_Implementation/BRQC-128/drng.c",
    "kem-09": "Implementations/Reference_Implementation/Cheetah128/drng.c",
    "kem-14": "Implementations and Test_Vectors/Implementations/Reference_Implementation/DTRU-1024/drng.c",
    "kem-16": "Implementations and Test_Vectors/Implementations/_shared/api_pkc/drng.c",
    "kem-21": "API_PKC/API_PKC/Implementations/Reference_Implementation/AlgorithmInstance/drng.c",
    "kem-23": "Implementations/Reference_Implementation/Mito-1-128/drng.c",
    "kem-27": "Implementations/Reference_Implementation/NTRE-128/drng.c",
    "kem-28": "Implementations/Reference_Implementation/OAEP-NTRU-1296/drng.c",
    "kem-37": "Implementations/Reference_Implementation/TriQ-KEM-128/drng.c",
    "kem-40": "Implementations/Reference_Implementation/yuanyang-1024/drng.c",
    "kem-41": "Implementations/Reference_Implementation/ZEN_128/drng.c",
}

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
    argv = sys.argv[1:]
    if argv and argv[0] == "--aux":
        for cid in argv[1:]:
            rel = DRNG_TARGETS[cid].replace("/drng.c", "/auxfunc.c")
            add_glue(cid, rel, "/auxfunc.c", "auxfunc.c")
    elif argv and argv[0] == "--undrng":
        for cid in argv[1:]:
            unwire_drng(cid)
    elif argv and argv[0] == "--drng":
        for cid in (argv[1:] or DRNG_TARGETS):
            rel = DRNG_TARGETS[cid]
            base = OPT / cid
            if not (base / "glue" / "auxfunc.c").exists():
                wire(cid, rel.replace("/drng.c", "/auxfunc.c"))
            add_drng(cid, rel)
    else:
        for cid in (argv or TARGETS):
            wire(cid, TARGETS[cid])
