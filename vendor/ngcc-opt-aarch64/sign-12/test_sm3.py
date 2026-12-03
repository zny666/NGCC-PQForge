#!/usr/bin/env python3
"""Prove GALAS SM3 bit-string helpers and private DRNG against the baseline."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "_shared/sm3"))
from test_sm3 import differential, library
from test_drng import differential as drng_differential


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--optimized", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    config = json.loads((Path(__file__).parent / "implementation.json").read_text())
    records = []
    for parameter in config["parameters"]:
        relative = Path("sign-12/lib") / f"lib{parameter}.so"
        paths = [root / relative for root in (args.baseline, args.optimized)]
        reference, optimized = map(library, paths)
        records.append({
            "parameter": parameter,
            "sm3_checks": differential(reference, optimized),
            "drng_checks": drng_differential(reference, optimized),
            "sha256": [hashlib.sha256(path.read_bytes()).hexdigest() for path in paths],
        })
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"passed": True, "records": records}, indent=2) + "\n")


if __name__ == "__main__":
    main()
