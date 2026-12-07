#!/usr/bin/env python3
"""Build retained NGCC reference modules; preserve full per-candidate logs."""
import argparse
import concurrent.futures
import hashlib
import json
import platform
import shutil
import subprocess
import sys
from pathlib import Path

from source_snapshot import source_commit
from build_selection import candidate_workspace, resolve_selection


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--inventory", type=Path, default=Path(__file__).resolve().parents[1] / "metadata/ngcc/candidates.json")
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--jobs", type=int, default=1)
    p.add_argument("--only", nargs="*")
    p.add_argument("--selection", type=Path, help="Candidate/parameter/backend JSON selection")
    p.add_argument("--work-dir", type=Path, help="Isolated Make workspace (required with selection)")
    p.add_argument("--module-output", type=Path, help="Copy only selected reference libraries here")
    p.add_argument("--cc", help="C compiler for the native reference build")
    p.add_argument("--cxx", help="C++ compiler for the native reference build")
    p.add_argument("--rebuild", action="store_true")
    p.add_argument("--quiet-slots", type=int, choices=range(1, 5),
                   help="Run each candidate in a shared low-priority CPU slot")
    a = p.parse_args()
    a.source = a.source.resolve()
    a.output.mkdir(parents=True, exist_ok=True)
    inventory = json.loads(a.inventory.read_text())
    commit = source_commit(a.source, inventory["harness_commit"])
    if commit != inventory["harness_commit"]:
        p.error("source commit does not match inventory")
    selected = {}
    if a.selection:
        if a.only or not a.work_dir:
            p.error("--selection requires --work-dir and cannot be combined with --only")
        try:
            plan = resolve_selection(json.loads(a.selection.read_text()), a.source, a.work_dir)
        except (ValueError, OSError, subprocess.CalledProcessError) as error:
            p.error(str(error))
        selected = {row["id"]: row["parameters"] for row in plan["candidates"]
                    if "reference" in row["backends"]}
        if not selected:
            p.error("selection contains no reference modules")
    flags = "-O2 -fPIC -std=gnu11 -D_GNU_SOURCE -fwrapv -fno-strict-aliasing -Wno-error=implicit-function-declaration -Wno-error=incompatible-pointer-types -Wno-error=int-conversion -Wno-error=implicit-int"
    cppflags = "-O2 -fPIC -std=gnu++17 -D_GNU_SOURCE -fwrapv -fno-strict-aliasing"
    options = []
    compat = Path(__file__).resolve().parent / "compat"
    if platform.machine() in ("arm64", "aarch64"):
        flags += f" -I{compat / 'arm'}"
        cppflags += f" -I{compat / 'arm'}"
    elif platform.machine() == "riscv64":
        flags += f" -I{compat / 'riscv'}"
        cppflags += f" -I{compat / 'riscv'}"
    if platform.system() == "Darwin":
        includes = " -I/opt/homebrew/opt/openssl@3/include -I/opt/homebrew/opt/gmp/include"
        includes += f" -I{compat / 'macos'} -include {compat / 'macos/zero.h'}"
        flags += includes
        cppflags += includes
        options = ["CC=clang", "CXX=clang++",
                   "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
                   "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib"]
    if a.cc:
        options = [option for option in options if not option.startswith("CC=")]
        options.append("CC=" + a.cc)
    if a.cxx:
        options = [option for option in options if not option.startswith("CXX=")]
        options.append("CXX=" + a.cxx)
    candidates = [r for r in inventory["candidates"] if r["included"] and
                  (r["id"] in selected if a.selection else (not a.only or r["id"] in a.only))]
    if not candidates or set(a.only or []) - {row["id"] for row in candidates}:
        p.error("select at least one known candidate")
    if a.module_output:
        (a.module_output / "modules.json").unlink(missing_ok=True)

    def build(row):
        identity = row["id"]
        log = a.output / (identity + ".build.log")
        # Skip candidates whose reference modules already exist in the module output
        # (unless --rebuild forces a fresh compile). A full reference build must only
        # fill missing baselines, never overwrite valid frozen ones with byte-different
        # recompiles; baseline identity is anchored to the frozen source, not the binary.
        if a.module_output and not a.rebuild:
            existing = a.module_output / identity / "lib"
            have = sorted(x.name for x in existing.glob("*.so")) if existing.is_dir() else []
            want = [f"lib{p}.so" for p in selected[identity]] if a.selection else None
            if have and (want is None or all(w in have for w in want)):
                libs = [str(existing / n) for n in (want if want is not None else have)]
                print(f"{identity}: skipped (existing modules={len(libs)})", flush=True)
                return {"id": identity, "build_exit": 0, "libraries": libs,
                        "log": str(log), "skipped": True}
        directory = candidate_workspace(a.source, a.work_dir, identity) if a.work_dir else a.source / identity
        targets = [f"lib/lib{parameter}.so" for parameter in selected[identity]] if a.selection else ["libs"]
        command = ["make", "-k", "-C", str(directory), *targets, f"-j{a.jobs}",
                   f"NGCC_CFLAGS={flags}", f"NGCC_CXXFLAGS={cppflags}", *options]
        if a.rebuild:
            command.append("-B")
        if a.quiet_slots:
            command = [sys.executable, str(Path(__file__).with_name("quiet_command.py")),
                       "--cores", str(a.quiet_slots), "--duty", "1", "--", *command]
        with log.open("w") as f:
            result = subprocess.run(command, stdout=f, stderr=subprocess.STDOUT)
        libraries = ([str(directory / target) for target in targets
                      if (directory / target).is_file()] if a.selection
                     else sorted(str(x) for x in (directory / "lib").glob("*.so")))
        if a.selection and len(libraries) != len(targets):
            result.returncode = result.returncode or 1
        if a.module_output and not result.returncode:
            output = a.module_output / identity / "lib"
            output.mkdir(parents=True, exist_ok=True)
            for library in libraries:
                shutil.copy2(library, output / Path(library).name)
        record = {"id": identity, "build_exit": result.returncode, "libraries": libraries, "log": str(log)}
        print(f"{identity}: exit={result.returncode}, modules={len(libraries)}", flush=True)
        return record

    with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
        results = list(pool.map(build, candidates))
    report = {"source_commit": commit, "system": platform.platform(), "architecture": platform.machine(),
              "cflags": flags, "cxxflags": cppflags, "candidates": results}
    if a.selection:
        report["selection"] = plan
    (a.output / "build.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"Built {sum(len(x['libraries']) for x in results)} modules; report: {a.output / 'build.json'}")
    if any(row["build_exit"] or not row["libraries"] for row in results):
        raise SystemExit(1)
    if a.module_output:
        modules = []
        for row in results:
            for library in row["libraries"]:
                relative = f"{row['id']}/lib/{Path(library).name}"
                path = a.module_output / relative
                modules.append({"id": row["id"], "path": relative,
                                "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        scope = {"schema": 1, "candidates": [
            {"id": row["id"],
             "parameters": [Path(path).stem.removeprefix("lib") for path in row["libraries"]],
             "backends": ["reference"]} for row in results]}
        manifest = {"schema": 1, "source_commit": commit, "architecture": platform.machine(),
                    "selection": scope, "modules": modules}
        temporary = a.module_output / "modules.json.tmp"
        temporary.write_text(json.dumps(manifest, indent=2) + "\n")
        temporary.replace(a.module_output / "modules.json")


if __name__ == "__main__":
    main()
