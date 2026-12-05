"""Isolated arithmetic validation and serialized component measurements."""
import argparse
import ctypes as C
import csv
import hashlib
import json
import os
from pathlib import Path
import platform
import random
import re
import shutil
import statistics
import subprocess

ROOT = Path(__file__).resolve().parent
REPO = next((p for p in ROOT.parents if (p/"metadata/ngcc/candidates.json").exists()), None)
SEED = ROOT.parent / "glue"
SUFFIX = ".dylib" if platform.system() == "Darwin" else ".so"
FLAGS = ["-O2", "-fPIC", "-std=gnu11", "-D_GNU_SOURCE", "-fwrapv",
         "-fno-strict-aliasing", "-march=armv8.4-a+crypto+sha3"]
U = C.c_uint16
P = C.POINTER(U)
OPS = ["matrix_mul", "matrix_vec", "transpose_vec", "linear_combination"]
PROFILES = [("TRINE-256-Balanced", "TRINE-256-balanced", 2),
            ("TRINE-256-ShortSig", "TRINE-256-ShortSig", 5)]

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def load(p, module=None):
    lib = C.CDLL(str(p))
    if module:
        lib.component_bind.argtypes = [C.c_char_p]
        lib.component_bind.restype = C.c_int
        assert lib.component_bind(os.fsencode(module)) == 0, module
    lib.component_call.argtypes = [C.c_uint, P, P, P, C.c_int, C.c_int]
    lib.component_call.restype = C.c_int
    lib.component_batch.argtypes = [C.c_uint, P, P, P, C.c_uint]
    lib.component_batch.restype = C.c_double
    return lib

def invoke(lib, op, a, b, n, count, alias=None):
    al, bl = len(a), len(b)
    size = n*n if op in (0, 3) else n
    aa = (U * (al + 16))(*([0xA55A]*8 + a + [0xA55A]*8))
    bb = (U * (bl + 16))(*([0xA55A]*8 + b + [0xA55A]*8))
    oo = (U * (size + 16))(*([0xA55A]*(size+16)))
    ap, bp = C.cast(C.byref(aa, 16), P), C.cast(C.byref(bb, 16), P)
    out = C.cast(C.byref(oo, 16), P)
    if alias:
        target, offset = alias
        buf = aa if target == "a" else bb
        assert offset + size <= (al if target == "a" else bl)
        out = C.cast(C.byref(buf, 16 + offset*2), P)
    assert lib.component_call(op, out, ap, bp, count, n) == 0
    for buf in (aa, bb, oo):
        assert list(buf[:8]) == [0xA55A]*8 and list(buf[-8:]) == [0xA55A]*8
    return list(out[:size])

def oracle(op, a, b, n, count):
    if op == 0:
        return [sum(a[r*n+k]*b[k*n+c] for k in range(n)) % 4093
                for r in range(n) for c in range(n)]
    if op == 1:
        return [sum(a[r*n+c]*b[c] for c in range(n)) % 4093 for r in range(n)]
    if op == 2:
        return [sum(a[r*n+c]*b[r] for r in range(n)) % 4093 for c in range(n)]
    return [sum(b[i]*a[i*n*n+p] for i in range(count)) % 4093 for p in range(n*n)]

def inputs(rng, op, n, count, mode):
    al = count*n*n if op == 3 else n*n
    bl = n*n if op == 0 else count if op == 3 else n
    def values(length):
        if mode == "zero": return [0]*length
        if mode == "max": return [4092]*length
        if mode == "edge": return [0, 1, 4091, 4092]*(length//4)+[4092]*(length%4)
        return [rng.randrange(65536 if mode == "noncanonical" else 4093) for _ in range(length)]
    return values(al), values(bl)

def library_path(output, label, side):
    return output / f"{label}-{side}{SUFFIX}"

def execute(cmd, log):
    with log.open("w") as f:
        result = subprocess.run(list(map(str, cmd)), stdout=f, stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(f"exit {result.returncode}; inspect {log}")

def build(output, source, sanitize=False, candidate_report=None):
    output.mkdir(parents=True, exist_ok=False)
    receipts = {"head": subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"], text=True).strip(),
                "scope": "component-only; algorithm integration and KAT deferred",
                "files": {}, "commands": [], "sanitized": sanitize,
                "compiler": subprocess.check_output(["clang", "--version"], text=True),
                "host": platform.platform(), "machine": platform.machine()}
    module_paths = {}
    if candidate_report:
        report = json.loads(candidate_report.read_text())
        assert report["id"] == "sign-30" and report["backend"] == "AArch64_Assembly"
        assert report["build_exit"] == 0
        receipts["candidate_report_sha256"] = digest(candidate_report)
        receipts["candidate_build"] = report
        receipts["files"][str(candidate_report)] = digest(candidate_report)
        for row in report["modules"]:
            module = candidate_report.parent / "modules" / row["path"]
            assert digest(module) == row["sha256"]
            module_paths[row["parameter"]] = str(module.resolve())
            receipts["files"][str(module.resolve())] = row["sha256"]
        assert set(p[0] for p in PROFILES) <= set(module_paths)
        assert not sanitize, "instrumented standalone sources required for sanitizers"
        for p, expected in report["inputs_sha256"].items():
            snapshot = Path(report["source_snapshot"])/p
            assert digest(snapshot) == expected, p
            receipts["files"][str(snapshot)] = expected
        for label, _, _ in PROFILES:
            for name in ("matrixmod.c", "neon40.h"):
                relative = f"vendor/ngcc-opt-aarch64/sign-30/glue/{label}/{name}"
                assert digest(source/label/name) == report["inputs_sha256"][relative]
    receipts["module_paths"] = module_paths
    for label, ref, params in PROFILES:
        original = REPO / "vendor/ngcc/sign-30/Implementations/Reference_Implementation" / ref
        candidate = source / label
        for p in [ROOT/"component_bridge.c", ROOT/"component_test.py",
                  ROOT/"page_abi.c", ROOT/"abi_probe.S", *candidate.rglob("*"),
                  original/"matrixmod.c", original/"field.c"]:
            if p.is_file(): receipts["files"][str(p)] = digest(p)
        for side, matrix in [("scalar", original/"matrixmod.c"), ("candidate", candidate/"matrixmod.c")]:
            bound = side == "candidate" and candidate_report is not None
            cmd = ["clang", *FLAGS, "-dynamiclib" if SUFFIX == ".dylib" else "-shared",
                   *(["-fsanitize=address,undefined", "-fno-omit-frame-pointer"] if sanitize else []),
                   *(["-DPQF_BIND_MODULE"] if bound else []),
                   "-DPARAMS="+str(params),
                   "-I"+str(candidate/"original"),
                   *([] if bound else [str(matrix), str(original/"field.c")]),
                   str(ROOT/"component_bridge.c"), "-o", str(library_path(output,label,side))]
            if bound and platform.system() != "Darwin": cmd += ["-ldl"]
            execute(cmd, output/f"{label}-{side}-build.log")
            receipts["commands"].append(cmd)
        cmd = ["clang", *FLAGS, "-DPARAMS="+str(params),
               *(["-fsanitize=address,undefined", "-fno-omit-frame-pointer"] if sanitize else []),
               "-I"+str(candidate/"original"), str(ROOT/"page_abi.c"),
               str(ROOT/"abi_probe.S"), "-o", str(output/f"{label}-page-abi")]
        if platform.system() != "Darwin": cmd += ["-ldl"]
        execute(cmd, output/f"{label}-page-build.log")
        receipts["commands"].append(cmd)
    receipts["binaries"] = {str(p):digest(p) for p in output.iterdir()
                           if p.suffix in (".so", ".dylib") or p.name.endswith("-page-abi")}
    (output/"provenance.json").write_text(json.dumps(receipts, indent=2)+"\n")

def validate(output):
    rng = random.Random(0x409340)
    results = []
    for label, _, _ in PROFILES:
        module = json.loads((output/"provenance.json").read_text()).get("module_paths", {}).get(label)
        libs = [load(library_path(output,label,s), module if s == "candidate" else None)
                for s in ("scalar", "candidate")]
        cases, elements = 0, 0
        for n in [1, 5, 22, 39, 40, 41, 81]:
            for op in range(4):
                counts = [0, 1, 7, 40] if op == 3 else [n]
                for count in counts:
                    for mode in ["zero", "max", "edge", "random", "noncanonical"]:
                        a, b = inputs(rng, op, n, count, mode)
                        expected = oracle(op, a, b, n, count)
                        for lib in libs:
                            assert invoke(lib, op, a, b, n, count) == expected, (label,n,op,count,mode)
                        cases += 1
                        elements += len(expected)*2
                        aliases = [("a", 0)] if len(a) >= len(expected) else []
                        if len(a) > len(expected): aliases += [("a", 1)]
                        if len(b) >= len(expected): aliases += [("b", 0)]
                        for alias in aliases:
                            old, new = [invoke(lib, op, a, b, n, count, alias) for lib in libs]
                            assert old == new, (label,n,op,count,mode,alias)
                            if op != 3: assert new == expected
                            cases += 1
                            elements += len(expected)*2
        results.append({"profile":label,"cases":cases,"checked_elements":elements,"status":"PASS"})
    (output/"validation.json").write_text(json.dumps(results, indent=2)+"\n")
    print(json.dumps(results), flush=True)

def memory(output):
    counts = {}
    modules = json.loads((output/"provenance.json").read_text()).get("module_paths", {})
    for label, _, _ in PROFILES:
        execute([output/f"{label}-page-abi",
                 library_path(output,label,"scalar"),
                 modules.get(label, library_path(output,label,"candidate"))],
                output/f"{label}-page-abi.log")
        text = (output/f"{label}-page-abi.log").read_text()
        match = re.fullmatch(r"PASS (\d+) guard-page, differential alias and AAPCS64 cases\n", text)
        assert match, text
        counts[label] = int(match[1])
    (output/"memory.json").write_text(json.dumps({
        "status": "PASS", "profiles": [p[0] for p in PROFILES],
        "cases": counts,
        "scope": "component guard-pages, aliases, AAPCS64 integer and SIMD preservation",
        "sanitized": json.loads((output/"provenance.json").read_text())["sanitized"]}, indent=2)+"\n")

def measure(output):
    assert (output/"validation.json").exists()
    assert (output/"memory.json").exists()
    pins = json.loads((output/"provenance.json").read_text())
    assert not pins["sanitized"], "sanitizers distort timing"
    for p, expected in pins["files"].items(): assert digest(Path(p)) == expected
    for p, expected in pins["binaries"].items(): assert digest(Path(p)) == expected
    rng = random.Random(4093)
    rows, summaries = [], []
    for label, _, _ in PROFILES:
        module = pins.get("module_paths", {}).get(label)
        libs = {s:load(library_path(output,label,s), module if s == "candidate" else None)
                for s in ("scalar","candidate")}
        for op, name in enumerate(OPS):
            a,b = inputs(rng,op,40,40,"random")
            aa,bb = (U*len(a))(*a),(U*len(b))(*b)
            size = 1600 if op in (0,3) else 40
            outs = {s:(U*size)() for s in libs}
            def batch(side, repeats):
                ns = libs[side].component_batch(op,outs[side],aa,bb,repeats)
                assert list(outs[side]) == oracle_result
                return ns
            oracle_result = oracle(op,a,b,40,40)
            repeats = 1
            while min(batch(s,repeats) for s in libs) < 2e6 and repeats < 1048576:
                repeats *= 2
            samples = {s:[] for s in libs}
            for round_id in range(3):
                for sample in range(30):
                    order = ("scalar","candidate") if (round_id+sample)%2 == 0 else ("candidate","scalar")
                    for side in order:
                        ns = batch(side,repeats)/repeats
                        samples[side].append(ns)
                        rows.append([label,name,round_id,sample,side,repeats,ns])
            old,new = (statistics.median(samples[s]) for s in ("scalar","candidate"))
            item = {"profile":label,"component":name,"scalar_median_ns":old,
                    "candidate_median_ns":new,"speedup":old/new,"repeats":repeats,
                    "samples_per_side":90,
                    "scalar_mean_ns":statistics.mean(samples["scalar"]),
                    "candidate_mean_ns":statistics.mean(samples["candidate"])}
            summaries.append(item)
            print(json.dumps(item),flush=True)
    with (output/"raw.csv").open("w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(["profile","component","round","sample","side","repeats","ns_per_call"])
        writer.writerows(rows)
    (output/"summary.json").write_text(json.dumps(summaries,indent=2)+"\n")
    for p, expected in pins["files"].items(): assert digest(Path(p)) == expected
    for p, expected in pins["binaries"].items(): assert digest(Path(p)) == expected
    (output/"measurement.json").write_text(json.dumps({
        "scope": "components", "end_to_end_qualified": False,
        "samples_per_batch": 30, "batches": 3,
        "policy": "parent-supervised idle; serial alternating sides; same calibrated repeats",
        "clock": "CLOCK_MONOTONIC; nanoseconds per component call",
        "minimum_calibration_batch_ns": 2000000,
        "raw_sha256": digest(output/"raw.csv"),
        "provenance_sha256": digest(output/"provenance.json"),
        "output_validation": "all scalar and candidate outputs checked against integer oracle",
        "results": summaries}, indent=2)+"\n")

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("action",choices=["build","validate","memory","measure"])
    parser.add_argument("--repo",type=Path,default=REPO)
    parser.add_argument("--sanitize",action="store_true")
    parser.add_argument("--candidate-build-report",type=Path)
    parser.add_argument("--output",required=True,type=Path)
    parser.add_argument("--source",type=Path,default=SEED)
    args=parser.parse_args()
    if args.repo is None: parser.error("--repo required outside repository")
    REPO = args.repo.resolve()
    args.output = args.output.resolve()
    if args.action=="build": build(args.output,args.source,args.sanitize,args.candidate_build_report)
    elif args.action=="validate": validate(args.output)
    elif args.action=="memory": memory(args.output)
    else: measure(args.output)
