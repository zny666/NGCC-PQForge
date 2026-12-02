#!/usr/bin/env python3
"""Build retained NGCC reference modules; preserve full per-candidate logs."""
import argparse
import concurrent.futures
import json
import platform
import subprocess
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--inventory", type=Path, default=Path(__file__).resolve().parents[1] / "metadata/ngcc/candidates.json")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--jobs", type=int, default=2)
    p.add_argument("--only", nargs="*")
    p.add_argument("--rebuild", action="store_true")
    a = p.parse_args()
    a.source = a.source.resolve()
    a.output.mkdir(parents=True, exist_ok=True)
    inventory = json.loads(a.inventory.read_text())
    commit = subprocess.check_output(["git", "-C", str(a.source), "rev-parse", "HEAD"], text=True).strip()
    if commit != inventory["harness_commit"]:
        p.error("source commit does not match inventory")
    flags = "-O2 -fPIC -std=gnu11 -D_GNU_SOURCE -fwrapv -fno-strict-aliasing -Wno-error=implicit-function-declaration -Wno-error=incompatible-pointer-types -Wno-error=int-conversion -Wno-error=implicit-int"
    cppflags = "-O2 -fPIC -std=gnu++17 -D_GNU_SOURCE -fwrapv -fno-strict-aliasing"
    options = []
    compat = Path(__file__).resolve().parent / "compat"
    if platform.machine() in ("arm64", "aarch64"):
        flags += f" -I{compat / 'arm'}"
        cppflags += f" -I{compat / 'arm'}"
    if platform.system() == "Darwin":
        includes = " -I/opt/homebrew/opt/openssl@3/include -I/opt/homebrew/opt/gmp/include"
        includes += f" -I{compat / 'macos'} -include {compat / 'macos/zero.h'}"
        flags += includes
        cppflags += includes
        options = ["CC=clang", "CXX=clang++",
                   "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
                   "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib"]
    candidates = [r for r in inventory["candidates"] if r["included"] and (not a.only or r["id"] in a.only)]

    def build(row):
        identity = row["id"]
        log = a.output / (identity + ".build.log")
        command = ["make", "-k", "-C", str(a.source / identity), "libs", f"-j{a.jobs}",
                   f"NGCC_CFLAGS={flags}", f"NGCC_CXXFLAGS={cppflags}", *options]
        if a.rebuild:
            command.append("-B")
        with log.open("w") as f:
            result = subprocess.run(command, stdout=f, stderr=subprocess.STDOUT)
        libraries = sorted(str(x) for x in (a.source / identity / "lib").glob("*.so"))
        record = {"id": identity, "build_exit": result.returncode, "libraries": libraries, "log": str(log)}
        print(f"{identity}: exit={result.returncode}, modules={len(libraries)}", flush=True)
        return record

    with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
        results = list(pool.map(build, candidates))
    report = {"source_commit": commit, "system": platform.platform(), "architecture": platform.machine(),
              "cflags": flags, "cxxflags": cppflags, "candidates": results}
    (a.output / "build.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"Built {sum(len(x['libraries']) for x in results)} modules; report: {a.output / 'build.json'}")


if __name__ == "__main__":
    main()
