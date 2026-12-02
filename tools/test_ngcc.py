#!/usr/bin/env python3
"""Run isolated PQForge reference flows and upstream KATs with full evidence."""
import argparse
import concurrent.futures
import json
import platform
import hashlib
import subprocess
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--runner", type=Path, required=True)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--mode", choices=["native", "kat", "controls"], default="native")
    p.add_argument("--only", nargs="*")
    p.add_argument("--exclude", nargs="*", default=[])
    p.add_argument("--first", action="store_true", help="Check one parameter module per candidate")
    a = p.parse_args()
    report = json.loads(a.build_report.read_text())
    available = {r["id"] for r in report["candidates"]}
    missing = set(a.only or []) - available
    if missing:
        p.error("build report lacks requested candidates: " + ", ".join(sorted(missing)))
    candidates = [r for r in report["candidates"] if
                  (not a.only or r["id"] in a.only) and r["id"] not in a.exclude]
    if not candidates or any(not r["libraries"] for r in candidates):
        p.error("validation requires candidates with built parameter modules")
    a.output.mkdir(parents=True, exist_ok=True)

    def run(command, log, cwd=None):
        with log.open("w") as f:
            result = subprocess.run(command, cwd=cwd, stdout=f, stderr=subprocess.STDOUT)
        lines = log.read_text(errors="replace").splitlines()
        return result.returncode, [line for line in lines if line.startswith("RESULT") or line.startswith("LOAD_FAIL")]

    def test(row):
        results = []
        if a.mode != "kat":
            libraries = row["libraries"][:1] if a.first else row["libraries"]
            for path in libraries:
                library = Path(path)
                before_sha256 = hashlib.sha256(library.read_bytes()).hexdigest()
                log = a.output / (row["id"] + "." + library.stem + f".{a.mode}.log")
                command = [str(a.runner), path] if a.mode == "controls" else [str(a.runner), "test", path]
                code, lines = run(command, log)
                if not any(line.startswith("RESULT ") for line in lines):
                    # Loader failures and signals must remain visible in summaries.
                    status = "LOADFAIL" if any(line.startswith("LOAD_FAIL") for line in lines) else "PROCESSFAIL"
                    line = f"RESULT {row['id']} {library.stem} {status} exit={code}"
                    with log.open("a") as f:
                        f.write("\n" + line + "\n")
                    lines.append(line)
                result = {"id": row["id"], "module": path, "exit": code, "results": lines, "log": str(log),
                          "module_sha256": hashlib.sha256(library.read_bytes()).hexdigest()}
                if result["module_sha256"] != before_sha256:
                    result["module_sha256"] = None
                    result["evidence_error"] = "module changed during execution"
                results.append(result)
                result["mode"] = a.mode
                (a.output / (row["id"] + "." + library.stem + f".{a.mode}.json")).write_text(json.dumps(result, indent=2) + "\n")
                print(f"{row['id']} {library.stem} {a.mode}_exit={code}", flush=True)
        else:
            log = a.output / (row["id"] + ".kat.log")
            # Candidate recipes preserve KAT names, manifest labels and flags.
            options = [f"NGCC_CFLAGS={report['cflags']}", f"NGCC_CXXFLAGS={report['cxxflags']}",
                       "NGCC_TESTFLAGS=--timeout 0"]
            if a.first:
                if not row["libraries"]:
                    return results
                instance = Path(row["libraries"][0]).stem.removeprefix("lib")
                options += [f"TESTS=test-{instance}", f"NGCC_TEST_INSTANCES={instance}"]
            if platform.system() == "Darwin":
                options += ["CC=clang", "CXX=clang++", "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
                            "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib"]
            code, lines = run(["make", "-k", "test", "-j1", *options], log, a.source / row["id"])
            result = {"id": row["id"], "exit": code, "results": lines, "log": str(log)}
            results.append(result)
            (a.output / (row["id"] + ".kat.json")).write_text(json.dumps(result, indent=2) + "\n")
            print(f"{row['id']} kat_exit={code} results={len(lines)}", flush=True)
        return results

    with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
        results = [r for group in pool.map(test, candidates) for r in group]
    (a.output / (a.mode + ".json")).write_text(json.dumps({
        "source_commit": report["source_commit"], "architecture": report["architecture"],
        "mode": a.mode, "results": results,
    }, indent=2) + "\n")


if __name__ == "__main__":
    main()
