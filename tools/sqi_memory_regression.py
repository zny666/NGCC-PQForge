#!/usr/bin/env python3
"""Build the submitted allocation-count driver in Linux and save measured output."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--instance", default="SQISign2Dsquare-Level1-eff")
    p.add_argument("--compressed", type=int, choices=(0, 1), default=0)
    p.add_argument("--expect-zero", action="store_true")
    p.add_argument("--analyze-existing", action="store_true", help="Summarize a completed measurement without rerunning it")
    a = p.parse_args()
    source = a.source.resolve()
    a.output.mkdir(parents=True, exist_ok=True)
    makefile = (source / "sign-25/Makefile").read_text().replace("\\\n", " ")
    files = re.search(r"^SQI_CORE := (.*)$", makefile, re.M)[1].split()
    directory = source / "sign-25/Implementations/Reference_Implementation" / a.instance
    primes = dict(re.findall(r"\$\(call SQI2,([^,]+),([^)]+)\)", makefile))
    if a.instance not in primes:
        p.error("instance does not appear in the SQI source recipe")
    binary = a.output / "sqi-memory"
    command = ["gcc", "-O2", "-DNDEBUG", f"-DCOMPRESSED={a.compressed}", "-std=gnu99", "-w",
               "-Isqisign", "-I.", "-Iec_arithmetic/include",
               "-Wl,--wrap=malloc,--wrap=calloc,--wrap=realloc,--wrap=free",
               "-o", str(binary), str(source / "sign-25/reproduce_leak.c"), *files,
               f"ec_arithmetic/fp_{primes[a.instance]}.c", "-lgmp"]
    if not a.analyze_existing:
        with (a.output / "build.log").open("w") as log:
            subprocess.run(command, cwd=directory, stdout=log, stderr=subprocess.STDOUT, check=True)
        with (a.output / "measure.log").open("w") as log:
            subprocess.run([str(binary)], stdout=log, stderr=subprocess.STDOUT, check=True)
    text = (a.output / "measure.log").read_text()
    measured = [{"call": name, "candidate_blocks": int(cb), "gmp_blocks": int(gb),
                 "candidate_bytes": int(cy), "gmp_bytes": int(gy), "total_bytes": int(total)}
                for name, cb, gb, cy, gy, total in re.findall(
                    r"(.+): per call \+(-?\d+)/\+(-?\d+) blocks, \+(-?\d+)/\+(-?\d+) bytes "
                    r"\(candidate/GMP\), total \+(-?\d+) bytes", text)]
    all_zero = len(measured) == 4 and all(
        r["candidate_blocks"] == r["gmp_blocks"] ==
        r["candidate_bytes"] == r["gmp_bytes"] == 0 for r in measured)
    acceptance = re.search(r"honest accepted (\d+)/(\d+), bit-flipped rejected (\d+)/(\d+)", text)
    valid = bool(acceptance and acceptance[1] == acceptance[2] and acceptance[3] == acceptance[4])
    report = {"instance": a.instance, "compressed": a.compressed, "measurements": measured,
              "all_zero": all_zero, "verdict_controls_pass": valid,
              "binary_sha256": hashlib.sha256(binary.read_bytes()).hexdigest(),
              "driver_sha256": hashlib.sha256((source / "sign-25/reproduce_leak.c").read_bytes()).hexdigest()}
    (a.output / "measure.json").write_text(json.dumps(report, indent=2) + "\n")
    print(text)
    if a.expect_zero and not (all_zero and valid):
        raise SystemExit("expected zero surviving allocations and correct verdicts")


if __name__ == "__main__":
    main()
