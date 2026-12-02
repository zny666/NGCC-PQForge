#!/usr/bin/env python3
"""Copy repaired Phoenix sources into an isolated trial and build selected modules."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--instances", nargs="+", default=["Phoenix-SM3-128f"])
    p.add_argument("--author-legacy-profile", action="store_true")
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh trial directory")
    source = a.output / "source"
    shutil.copytree(a.source / "api", source / "api")
    (source / "bin").mkdir()
    shutil.copy2(a.source / "bin/ngcc_kat", source / "bin/ngcc_kat")
    shutil.copytree(a.source / "sign-19", source / "sign-19",
                    ignore=shutil.ignore_patterns("build", "lib", "kat", "results", "src"))
    tools = Path(__file__).resolve().parent
    repair = [sys.executable, str(tools / "repair_phoenix_mgf1.py"),
              "--source", str(source), "--output", str(a.output / "repair")]
    if a.author_legacy_profile:
        repair.append("--author-legacy-profile")
    subprocess.run(repair, check=True)
    original = json.loads(a.build_report.read_text())
    log = a.output / "build.log"
    command = ["make", "libs", "-j2", "CC=clang", "CXX=clang++",
               "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
               "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib",
               f"NGCC_CFLAGS={original['cflags']}", f"NGCC_CXXFLAGS={original['cxxflags']}",
               "LIBS=" + " ".join("lib/lib" + s + ".so" for s in a.instances)]
    with log.open("w") as out:
        code = subprocess.run(command, cwd=source / "sign-19",
                              stdout=out, stderr=subprocess.STDOUT).returncode
    row = {"id": "sign-19", "build_exit": code,
           "libraries": [str(path.resolve()) for path in sorted((source / "sign-19/lib").glob("*.so"))],
           "log": str(log.resolve())}
    document = {**original, "candidates": [row],
                "source_origin": str(a.source.resolve()),
                "trial_repair_ledger": str((a.output / "repair/ledger.json").resolve())}
    (a.output / "build.json").write_text(json.dumps(document, indent=2) + "\n")
    print(f"Isolated Phoenix build: exit={code}, modules={len(row['libraries'])}")
    raise SystemExit(code)


if __name__ == "__main__":
    main()
