#!/usr/bin/env python3
"""Build the submitted allocation-count driver in Linux and save measured output."""
import argparse
from pathlib import Path
import re
import subprocess


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    source = a.source.resolve()
    a.output.mkdir(parents=True, exist_ok=True)
    makefile = (source / "sign-25/Makefile").read_text().replace("\\\n", " ")
    files = re.search(r"^SQI_CORE := (.*)$", makefile, re.M)[1].split()
    directory = source / "sign-25/Implementations/Reference_Implementation/SQISign2Dsquare-Level1-eff"
    binary = a.output / "sqi-memory"
    command = ["gcc", "-O2", "-DNDEBUG", "-DCOMPRESSED=0", "-std=gnu99", "-w",
               "-Isqisign", "-I.", "-Iec_arithmetic/include",
               "-Wl,--wrap=malloc,--wrap=calloc,--wrap=realloc,--wrap=free",
               "-o", str(binary), str(source / "sign-25/reproduce_leak.c"), *files,
               "ec_arithmetic/fp_p255.c", "-lgmp"]
    with (a.output / "build.log").open("w") as log:
        subprocess.run(command, cwd=directory, stdout=log, stderr=subprocess.STDOUT, check=True)
    with (a.output / "measure.log").open("w") as log:
        subprocess.run([str(binary)], stdout=log, stderr=subprocess.STDOUT, check=True)
    print((a.output / "measure.log").read_text())


if __name__ == "__main__":
    main()
