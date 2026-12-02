#!/usr/bin/env python3
"""Test whether four old NEV-2048 vectors match the alternative SHA3 backend."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

from check_ngcc_signature_vectors import records
from test_ngcc_forum import kem


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--vectors", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    tools = Path(__file__).resolve().parent

    def run(script, *args):
        subprocess.run([sys.executable, str(tools / script), *map(str, args)], check=True)

    run("prepare_repair_trial.py", "--source", a.source,
        "--build-report", a.build_report, "--output", a.output,
        "--only", "kem-25", "--prepare-only")
    source = a.output / "source"
    makefile = source / "kem-25/Makefile"
    text = makefile.read_text()
    if text.count("-DUSE_ICCS") != 2:
        raise ValueError("unexpected NEV recipe backend declarations")
    text = "\n".join(line for line in text.splitlines()
                     if not line.startswith("$(eval $(call NEV,") or "NEV_2048_" in line)
    text = text.replace("-DUSE_ICCS", "-DUSE_SHA3")
    makefile.write_text(text + "\n")
    run("prepare_repair_trial.py", "--source", source,
        "--build-report", a.build_report, "--output", a.output,
        "--only", "kem-25", "--build-existing")
    build = json.loads((a.output / "build.json").read_text())
    summaries = []
    for module in build["candidates"][0]["libraries"]:
        instance = Path(module).stem.removeprefix("lib")
        vectors = list(a.vectors.rglob(f"KAT_KEM_{instance}.txt"))
        if len(vectors) != 1:
            raise ValueError("expected a unique original vector for each profile")
        _, sizes = kem(Path(module))
        shapes = {}
        vector_rows = records(vectors[0])
        for row in vector_rows:
            shape = tuple(len(bytes.fromhex(row[key])) for key in ("PK", "SK", "CT", "SS"))
            shapes[shape] = shapes.get(shape, 0) + 1
        expected = tuple(sizes[key] for key in ("pk", "sk", "ct", "ss"))
        if any(shape != expected for shape in shapes):
            summaries.append({
                "instance": instance, "tested_backend": "SHA3",
                "records": len(vector_rows), "status": "vector-size-mismatch",
                "module_sizes": sizes,
                "vector_size_counts": [
                    {"sizes": list(shape), "records": count}
                    for shape, count in sorted(shapes.items())],
                "field_replay_executed": False})
            continue
        target = a.output / f"{instance}.diagnostic.json"
        run("diagnose_kem_vectors.py", "--module", module,
            "--vector", vectors[0], "--output", target)
        rows = json.loads(target.read_text())["records"]
        summaries.append({"instance": instance, "tested_backend": "SHA3",
                          "records": len(rows),
                          "all_fields_match": all(not any(r["different_bytes"].values()) for r in rows),
                          "reference_decapsulation_matches": all(
                              r["reference_decaps_exit"] == 0 and
                              r["reference_secret_matches"] for r in rows)})
    (a.output / "summary.json").write_text(json.dumps({
        "scope": "alternative-backend diagnostic; original sources and expectations unchanged",
        "results": summaries}, indent=2) + "\n")


if __name__ == "__main__":
    main()
