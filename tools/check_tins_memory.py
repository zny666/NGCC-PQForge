#!/usr/bin/env python3
"""Compile standalone AddressSanitizer Tins controls outside the source tree."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--driver", type=Path, default=Path(__file__).resolve().parent / "checks/tins_memory.c")
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    a.output.mkdir(parents=True, exist_ok=True)
    records = []
    for level in (128, 256, 512):
        directory = a.source / f"sign-29/Implementations/Reference_Implementation/Tins{level}"
        executable = a.output / f"tins{level}-asan"
        inputs = [directory / f"SIG_TINS{level}.c"] + [
            directory / name for name in ("ff_arith.c", "bavc_commit.c", "drng.c", "auxfunc.c")]
        command = ["clang", "-O1", "-g", "-fsanitize=address", "-fno-omit-frame-pointer",
                   "-fwrapv", "-fno-strict-aliasing", "-std=gnu11", "-I" + str(directory),
                   f'-DTINS_API="SIG_TINS{level}.h"', str(a.driver), *map(str, inputs),
                   "-o", str(executable)]
        build_log, run_log = a.output / f"{level}.build.log", a.output / f"{level}.run.log"
        with build_log.open("w") as f:
            compiled = subprocess.run(command, stdout=f, stderr=subprocess.STDOUT).returncode
        if compiled:
            raise RuntimeError(f"compile failed: {build_log}")
        with run_log.open("w") as f:
            # Darwin ASan checks invalid accesses; this report makes no leak claim.
            code = subprocess.run([str(executable)], stdout=f, stderr=subprocess.STDOUT,
                                  env={**os.environ, "ASAN_OPTIONS": "detect_leaks=0"}).returncode
        records.append({"instance": f"Tins{level}", "exit": code, "command": command,
                        "build_log_sha256": hashlib.sha256(build_log.read_bytes()).hexdigest(),
                        "run_log_sha256": hashlib.sha256(run_log.read_bytes()).hexdigest(),
                        "source_sha256": {str(path): hashlib.sha256(path.read_bytes()).hexdigest()
                                          for path in [a.driver, *inputs]}})
        print(f"Tins{level}: AddressSanitizer exit={code}", flush=True)
        if code:
            raise RuntimeError(f"memory controls failed: {run_log}")
    (a.output / "memory.json").write_text(json.dumps({"schema": 1,
        "scope": "standalone AddressSanitizer access checks; leak detection disabled on Darwin",
        "records": records}, indent=2) + "\n")


if __name__ == "__main__":
    main()
