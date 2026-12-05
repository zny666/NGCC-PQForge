#!/usr/bin/env python3
"""Build selected candidates in an isolated source copy for repair validation."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--only", nargs="+", required=True)
    p.add_argument("--prepare-only", action="store_true")
    p.add_argument("--build-existing", action="store_true")
    a = p.parse_args()
    source = a.output / "source"
    report = json.loads(a.build_report.read_text())
    available = {row["id"] for row in report["candidates"]}
    missing = set(a.only) - available
    if missing:
        p.error("build report lacks requested candidates: " + ", ".join(sorted(missing)))
    if not a.build_existing:
        if a.output.exists():
            p.error("use a fresh trial directory")
        shutil.copytree(a.source / "api", source / "api")
        shutil.copytree(a.source / "bin", source / "bin")
        for identity in a.only:
            candidate_root = a.source / identity
            def ignore(directory, names):
                # Only candidate-root directories are generated build output.
                # Nested lib/ and src/ contain submitted implementation code.
                if Path(directory) == candidate_root:
                    return {"build", "lib", "kat", "results", "src"} & set(names)
                return set()
            shutil.copytree(a.source / identity, source / identity,
                            ignore=ignore,
                            symlinks=True)
    if a.prepare_only:
        return
    rows = []
    for row in report["candidates"]:
        if row["id"] not in a.only:
            continue
        identity = row["id"]
        log = a.output / f"{identity}.build.log"
        command = ["make", "libs", "-j1", "CC=clang", "CXX=clang++",
                   "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
                   "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib",
                   f"NGCC_CFLAGS={report['cflags']}", f"NGCC_CXXFLAGS={report['cxxflags']}"]
        with log.open("w") as out:
            code = subprocess.run(command, cwd=source / identity,
                                  stdout=out, stderr=subprocess.STDOUT).returncode
        rows.append({"id": identity, "build_exit": code,
                     "libraries": [str(s.resolve()) for s in sorted((source / identity / "lib").glob("*.so"))],
                     "log": str(log.resolve())})
        print(f"{identity}: build_exit={code}", flush=True)
        if code == 0 and not rows[-1]["libraries"]:
            raise RuntimeError(f"build produced no parameter modules: {identity}")
    (a.output / "build.json").write_text(json.dumps({**report, "candidates": rows,
                                                   "source_origin": str(a.source)}, indent=2) + "\n")
    raise SystemExit(any(r["build_exit"] for r in rows))


if __name__ == "__main__":
    main()
