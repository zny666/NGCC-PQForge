#!/usr/bin/env python3
"""Build and pair native FIPS202 AES/SHAKE profiles without changing official KAT identities."""
import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from arm_optimization import source_listing, sha, write, overlay_inputs
from benchmark_arm_optimization import compare, validate
from benchmark_all import THREAD_KEYS


def build(args):
    output = args.output.resolve()
    cache = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/frost")
    assert output.is_relative_to(cache) and not output.exists()
    output.mkdir(parents=True)
    shutil.copytree(BASE, output / "overlay-source")
    report = json.loads(args.build_report.read_text())
    directory = args.work / "kem-20"
    flags = shlex.split(report["compile_flags"])
    native = ROOT / "vendor/ngcc/kem-20/API_PKC/Native_Implementation/common/sha3/fips202.c"
    jobs = [(f"MAMBA-Frost-{level}", mode, kind)
            for level in (128, 192, 256, 384, 512)
            for mode in ("AES", "SHAKE") for kind in ("baseline", "optimized")]
    sources = {label: source_listing(directory, label) for label in sorted({j[0] for j in jobs})}

    def one(job):
        label, mode, kind = job
        folder = ROOT / "vendor/ngcc/kem-20/Implementations/Reference_Implementation" / label
        core = f"frost{label.rsplit('-', 1)[1]}.c"
        inputs = [Path(x) for x in sources[label]]
        inputs = [(directory / x).resolve() for x in inputs]
        inputs = [native if x.name == "fips202.c" else x for x in inputs]
        if kind == "optimized":
            inputs = [BASE / "glue" / core if x.name == core else
                      BASE / "glue/aes.c" if x.name == "aes_c.c" else
                      BASE / "glue/shake.c" if x == native else x for x in inputs]
        defines = ["-DNIX", "-D_AMD64_", "-D_REFERENCE_", "-DFROST_USE_E8_CODE",
                   f"-D_{mode}128_FOR_A_",
                   "-DNGCC_BUILD_KEM", '-DNGCC_ID="kem-20"', '-DNGCC_ALG="MAMBA-Frost"',
                   f'-DNGCC_VARIANT="{"Reference_Implementation" if kind == "baseline" else "AArch64_Assembly"}"',
                   f'-DNGCC_SRCDIR="Implementations/Reference_Implementation/{label}"',
                   '-DNGCC_FLAGS="native-FIPS202; -O2"']
        if label.endswith("-512"):
            defines.append("-DFROST_U16_STREAMING_MATMUL")
        if mode == "SHAKE" and kind == "optimized":
            defines.append("-DPQF_FROST_SHAKE8")
        includes = [folder, folder / "Frost/src", folder / "common/aes",
                    folder / "common/sha3", folder / "common/random",
                    ROOT / "vendor/ngcc/api", BASE / "glue"]
        dest = output / kind / mode / "kem-20/lib" / f"lib{label}.so"
        dest.parent.mkdir(parents=True, exist_ok=True)
        command = ["clang", *flags, *defines, *["-I" + str(p) for p in includes],
                   *map(str, inputs), str(ROOT / "vendor/ngcc/api/link_shim.c")]
        if kind == "optimized":
            # Assembly gets only ISA flags, not C-only forced includes.
            objects = []
            for name in ("aes", "matrix", "gemm", "keccak", "keccak_sme"):
                obj = dest.parent / f"{label}-{name}.o"
                asm = BASE / f"asm/{name}.S"
                subprocess.run(["clang", "-c", "-march=armv8.4-a+crypto+sha3",
                                str(asm), "-o", str(obj)], check=True)
                objects.append(obj)
            command += list(map(str, objects))
            inputs += [BASE / f"asm/{x}.S" for x in ("aes", "matrix", "gemm", "keccak", "keccak_sme")]
        command += ["-dynamiclib", "-Wl,-undefined,error", "-lm", "-o", str(dest)]
        log = dest.with_suffix(".build.log")
        with log.open("w") as f:
            subprocess.run(command, cwd=directory, stdout=f, stderr=subprocess.STDOUT, check=True)
        return {"parameter": label, "mode": mode, "kind": kind, "path": str(dest),
                "sha256": sha(dest), "command": command,
                "inputs_sha256": {str(x): sha(x) for x in inputs}, "log": str(log)}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        modules = list(pool.map(one, jobs))
    write(output / "build.json", {"schema": 1, "profiles": modules,
          "note": "Native FIPS202 variants; not the frozen API_PKC SM3 baseline",
          "source_commit": report["source_commit"], "overlay_inputs_sha256": overlay_inputs(BASE)})


def measure(args):
    build = json.loads(args.build_report.read_text())
    assert not args.output.exists()
    args.output.mkdir(parents=True)
    env = dict(os.environ, **{key: "1" for key in THREAD_KEYS})
    profiles = {(r["parameter"], r["mode"], r["kind"]): r for r in build["profiles"]}
    results = []
    for label, mode in sorted({(r["parameter"], r["mode"]) for r in build["profiles"]}):
        folder = args.output / f"{label}-{mode}"
        folder.mkdir()
        pairs = {}
        for kind in ("baseline", "optimized"):
            module = profiles[label, mode, kind]
            assert sha(module["path"]) == module["sha256"]
            # Deterministic 100-case validation is archived in raw runner output.
            log = folder / f"{kind}-kat.log"
            raw = folder / f"{kind}-kat.json"
            command = [str(args.runner), "speed-cpu", module["path"],
                       str(args.kat_cases), str(raw), "56"]
            with log.open("w") as file:
                subprocess.run(command, stdout=file, stderr=subprocess.STDOUT, env=env, check=True)
            data = json.loads(raw.read_text())
            validate(data, "kem-20", f"kem-20/lib/lib{label}.so",
                     "Reference_Implementation" if kind == "baseline" else "AArch64_Assembly",
                     args.kat_cases, 56)
            pairs[kind] = data
        compare(pairs["baseline"], pairs["optimized"])
        combined = {kind: {"measurements": [], "cpu_measurements": [],
                          "public_case_fnv1a64": [], "samples": 0}
                    for kind in ("baseline", "optimized")}
        for batch in range(args.batches):
            pair = {}
            order = ("baseline", "optimized") if batch % 2 == 0 else ("optimized", "baseline")
            for kind in order:
                raw = folder / f"{kind}-{batch}.json"
                log = folder / f"{kind}-{batch}.log"
                command = [str(args.runner), "speed-cpu", profiles[label, mode, kind]["path"],
                           str(args.samples), str(raw), "56"]
                with log.open("w") as file:
                    subprocess.run(command, stdout=file, stderr=subprocess.STDOUT, env=env, check=True)
                data = json.loads(raw.read_text())
                validate(data, "kem-20", f"kem-20/lib/lib{label}.so",
                         "Reference_Implementation" if kind == "baseline" else "AArch64_Assembly",
                         args.samples, 56)
                pair[kind] = data
                for key in ("measurements", "cpu_measurements", "public_case_fnv1a64"):
                    combined[kind][key].extend(data[key])
                combined[kind]["samples"] += args.samples
            compare(pair["baseline"], pair["optimized"])
        summary = compare(combined["baseline"], combined["optimized"])
        end = next(r for r in summary if r["operation"] == "end_to_end")
        result = {"parameter": label, "mode": mode, "status": "exploratory_" + end["performance_status"],
                  "qualification": False, "kat_cases": args.kat_cases, "summary": summary}
        results.append(result)
        write(folder / "result.json", result)
        print(label, mode, f'{end["wall_speedup"]:.3f}x', flush=True)
    write(args.output / "results.json", {"schema": 1, "results": results,
          "baseline": "Retained native FIPS202 scalar source, not frozen API_PKC modules",
          "runner_sha256": sha(args.runner), "build_report_sha256": sha(args.build_report)})


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=("build", "measure"))
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--work", type=Path)
    p.add_argument("--runner", type=Path)
    p.add_argument("--jobs", type=int, default=1)
    p.add_argument("--samples", type=int, default=10)
    p.add_argument("--batches", type=int, default=3)
    p.add_argument("--kat-cases", type=int, default=100)
    args = p.parse_args()
    (build if args.action == "build" else measure)(args)
