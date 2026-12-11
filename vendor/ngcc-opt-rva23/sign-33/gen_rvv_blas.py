#!/usr/bin/env python3
"""Splice the RVV BLAS header into the reference VDOO translation units.

parallel_matrix_op.c and blas_comm.c are byte-identical across vdoo_128/256/512,
so one pair of generated files serves all three parameters; the per-parameter
dimensions come from the workspace's own config headers.

The header is inserted after the reference includes so that blas.h has already
defined the gf16v_madd / gf256v_madd / gf256v_add macros it overrides. blas.h's
include guard keeps those overrides in force for the rest of the file.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
REF = ROOT / "vendor/ngcc/sign-33/Implementation/Reference_Implementation/vdoo_128"
TARGETS = {"parallel_matrix_op.c": "rvv_parallel_matrix_op.c",
           "blas_comm.c": "rvv_blas_comm.c"}


def splice(name):
    lines = (REF / name).read_text().splitlines(keepends=True)
    last = max(i for i, l in enumerate(lines[:24]) if l.startswith("#include"))
    lines.insert(last + 1, '\n#include "vdoo_rvv.h"\n')
    return "".join(lines)


def main():
    for source, target in TARGETS.items():
        text = splice(source)
        (HERE / target).write_text(text)
        print(f"{target}: {len(text.splitlines())} lines from {source}")


if __name__ == "__main__":
    main()
