#!/usr/bin/env python3
"""Generate a Darwin CTL solver with MPFR precision and an auditable receipt."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh receipt directory")
    root = a.source.resolve()
    base = root / "kem-12"
    header = Path(__file__).resolve().parent / "compat/macos/ctl_quad.hpp"
    paths = sorted(base.glob("Implementations and Test_Vectors/KEM-CTL-x86-Reference_Implementation/crypto_kem/Implementations/*/ntru_solver.c"))
    if len(paths) != 3:
        p.error("expected three reference solvers")
    pending, changes = [], []
    for path in paths:
        before = path.read_bytes()
        if digest(before) != "0a44dda5c8b5be54536295177de0f11d7c84fe31703876db966671eb01831964":
            p.error("reference solver identity differs")
        text = before.decode().replace('#include <quadmath.h>', '#include "ctl_quad.hpp"')
        text = text.replace("typedef long double complex cplx;",
                            'typedef __complex__ long double cplx;\n'
                            '#define I 1.0Li\n'
                            'extern "C" long double creall(cplx);\n'
                            'extern "C" long double cabsl(cplx);')
        text = text.replace("typedef __float128 qflt;\ntypedef __complex128 qcplx;\n", "")
        text = re.sub(r"\b(\d+(?:\.\d*)?(?:e[+-]?\d+)?)Q\b", r'qflt("\1")', text)
        # Only the binary128 functions use constructed real/complex objects.
        # Keep all GMP and ordinary C buffers on their original malloc/free path.
        start = text.index("static qflt *\npoly_i8_to_q")
        end = text.index("static int64_t egcd_i64", start)
        final_start = text.index("bool compute_w_3329_2048_clean(")
        final_end = text.index("// bool solve_ntru", final_start)

        def objects(section):
            section = section.replace(" * I", " * qcplx(qflt(0), qflt(1))")
            section = re.sub(
                r"\((qflt|qcplx) \*\)(?:malloc\((\w+) \* sizeof\(\*(\w+)\)\)|calloc\((\w+), sizeof\(\*(\w+)\)\))",
                lambda m: f"new (std::nothrow) {m[1]}[{m[2] or m[4]}]", section)
            return re.sub(r"\bfree\((\w+)\);", r"delete[] \1;", section)

        text = text[:final_start] + objects(text[final_start:final_end]) + text[final_end:]
        text = text[:start] + objects(text[start:end]) + text[end:]
        generated = path.with_name("ntru_solver_macos.cpp")
        pending.append((generated, text.encode()))
        changes.append({"source": str(path.relative_to(root)), "source_sha256": digest(before),
                        "path": str(generated.relative_to(root)), "after_sha256": digest(text.encode()),
                        "reason": "Darwin 113-bit MPFR arithmetic with constructed array lifetimes"})
    make = base / "Makefile"
    before = make.read_bytes()
    text = before.decode()
    marker = "# label (= ALGORITHM_INSTANCE = dir), api source"
    config = """# Darwin ARM64 uses software 113-bit arithmetic; Linux rules remain above.
ifeq ($(shell uname -s),Darwin)
CTL_COMMON := $(subst ntru_solver.c,ntru_solver_macos.cpp,$(CTL_COMMON))
CTL_INC := -Icompat/macos -I/opt/homebrew/opt/mpfr/include
CTL_QUAD := -L/opt/homebrew/opt/mpfr/lib -lmpfr
endif

"""
    if text.count(marker) != 1 or "ntru_solver_macos" in text:
        p.error("unexpected CTL Makefile")
    text = text.replace(marker, config + marker)
    a.output.mkdir(parents=True)
    (a.output / "Makefile.before").write_bytes(before)
    for path, data in pending:
        path.write_bytes(data)
    dest = base / "compat/macos/ctl_quad.hpp"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(header.read_bytes())
    make.write_text(text)
    changes.extend([
        {"path": str(make.relative_to(root)), "before_sha256": digest(before),
         "after_sha256": digest(text.encode())},
        {"path": str(dest.relative_to(root)), "after_sha256": digest(dest.read_bytes())},
    ])
    (a.output / "ledger.json").write_text(json.dumps({"changes": changes,
        "validation": "pending", "precision_bits": 113,
        "exponent_range": "MPFR default; wider than IEEE binary128"}, indent=2) + "\n")
    print("Generated three Darwin solvers; validation pending", flush=True)


if __name__ == "__main__":
    main()
