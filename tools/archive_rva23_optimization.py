#!/usr/bin/env python3
"""Archive exact code, binaries, raw samples and full KAT evidence together (RVA23)."""
import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path
import tarfile

from rva23_optimization import ROOT, OPT, sha, write


def collect(evidence, runner=None, harness=None, supplements=()):
    """Validate all receipts before collecting regular files for an archive."""
    files, rows = {}, []

    def add(path, name, digest=None):
        path = Path(path)
        actual = sha(path)
        if digest is not None and actual != digest:
            raise ValueError(f"changed archive input: {path}")
        if name in files and files[name][1] != actual:
            raise ValueError(f"conflicting archive member: {name}")
        files[name] = (path, actual)

    def local_file(folder, relative):
        path = (folder / relative).resolve(strict=True)
        if not path.is_relative_to(folder.resolve()):
            raise ValueError("evidence path escapes its run directory")
        return path

    for number, folder in enumerate(evidence):
        folder = folder.resolve(strict=True)
        plan = json.loads((folder / "plan.json").read_text())
        results = json.loads((folder / "results.json").read_text())
        if results["status"] != "complete":
            raise ValueError("cannot archive an incomplete measurement run")
        prefix = f"runs/{number}"
        add(folder / "plan.json", prefix + "/plan.json")
        add(folder / "results.json", prefix + "/results.json")
        for name in ("comparison.csv",):
            add(folder / name, prefix + "/" + name)
        for text, digest in plan["build_reports_sha256"].items():
            report_path = Path(text)
            add(report_path, prefix + "/build/" + report_path.name, digest)
            report = json.loads(report_path.read_text())
            if report["build_exit"] != 0:
                raise ValueError("cannot archive a failed build as a tested module")
            add(report["log"], prefix + "/build/" + Path(report["log"]).name)
            for relative, expected in report["inputs_sha256"].items():
                source_root = Path(report["source_snapshot"]) if report.get("source_snapshot") else ROOT
                source = local_file(source_root, relative)
                add(source, prefix + "/source/" + relative, expected)
            candidate = OPT / report["id"]
            for path in candidate.rglob("*"):
                if path.is_file() and not path.is_symlink():
                    # The build snapshot above is authoritative for compiled
                    # inputs; current test scripts/docs are supplemental.
                    if str(path.relative_to(ROOT)) not in report["inputs_sha256"]:
                        add(path, prefix + "/source/" + str(path.relative_to(ROOT)))
        for job in plan["profiles"]:
            for kind in ("baseline", "optimized"):
                module_prefix = prefix + "/modules/optimized" if kind == "optimized" else "modules/baseline"
                add(job[kind + "_path"], f"{module_prefix}/{job['path']}",
                    job["sha256"] if kind == "optimized" else job["baseline_sha256"])
        result_by_path = {row["module"]: row for row in results["results"]}
        if set(result_by_path) != {row["path"] for row in plan["profiles"]}:
            raise ValueError("measurement results do not cover the run plan")
        for row in results["results"]:
            kat = row.get("kat")
            if row.get("qualified") and (
                    not plan["qualification_run"] or plan["workers"] != 1
                    or not kat or kat["status"] != "pass"
                    or row["status"] not in ("pass", "target")):
                raise ValueError("invalid performance qualification claim")
            stem = f"{row['id']}/{row['parameter']}"
            add(local_file(folder, stem + "/result.json"), prefix + "/" + stem + "/result.json")
            for record in row["records"]:
                raw = local_file(folder, record["raw"])
                add(raw, prefix + "/" + record["raw"], record["sha256"])
                add(raw.with_suffix(".log"), prefix + "/" +
                    str(Path(record["raw"]).with_suffix(".log")), record["log_sha256"])
            if kat:
                add(local_file(folder, stem + "/kat.log"), prefix + "/" + stem + "/kat.log",
                    kat["log_sha256"])
                add(local_file(folder, stem + "/kat-recipe.log"),
                    prefix + "/" + stem + "/kat-recipe.log")
                for relative, digest in kat["generated_sha256"].items():
                    name = stem + "/kat-generated/" + relative
                    add(local_file(folder, name), prefix + "/" + name, digest)
            end = next((s for s in row["summary"] if s["operation"] == "end_to_end"), {})
            rows.append({"id": row["id"], "parameter": row["parameter"],
                         "status": row["status"], "qualified": row.get("qualified", False),
                         "wall_speedup": end.get("wall_speedup"),
                         "cpu_speedup": end.get("cpu_speedup"), "run": number})
        # Executables and the frozen baseline package manifest form part of
        # the evidence even when a command uses an external absolute path.
        command = next((r["kat"]["command"] for r in results["results"] if r.get("kat")), None)
        harness_path = plan.get("harness") or (command[0] if command else harness)
        if harness_path is None:
            raise ValueError("archive requires the exact recorded KAT harness")
        add(harness_path, "executables/ngcc_kat", plan["harness_sha256"])
        runner_path = plan.get("runner") or runner
        if runner_path is None:
            raise ValueError("old run plans require --runner for a complete archive")
        add(runner_path, "executables/pqforge-ngcc", plan["runner_sha256"])
        baseline_manifest = plan.get("baseline_manifest") or (
            Path(plan["profiles"][0]["baseline_path"]).parents[2] / "modules.json")
        add(baseline_manifest, "modules/baseline/modules.json",
            plan["baseline_manifest_sha256"])
    for number, source in enumerate(supplements):
        source = Path(source).resolve(strict=True)
        paths = [source] if source.is_file() else source.rglob("*")
        for path in paths:
            if path.is_symlink():
                raise ValueError("supplemental evidence must not contain symbolic links")
            if path.is_file():
                relative = path.name if source.is_file() else str(path.relative_to(source))
                add(path, f"supplements/{number}/{relative}")
    for tree in ("tools", "src", "include"):
        for path in (ROOT / tree).rglob("*"):
            if path.is_file() and path.suffix in (".py", ".c", ".h"):
                add(path, "source/" + str(path.relative_to(ROOT)))
    for path in (ROOT / "tests").glob("test_*optimization*.py"):
        add(path, "source/" + str(path.relative_to(ROOT)))
    for name in ("CMakeLists.txt", "docs/zh/optimization.md", "docs/en/optimization.md"):
        add(ROOT / name, "source/" + name)
    return files, rows


def pack(files, destination):
    # Normalized tar metadata and gzip timestamp make identical inputs produce
    # identical archive bytes. Read/hash each member again to detect races.
    with destination.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as compressed:
            with tarfile.open(fileobj=compressed, mode="w|") as archive:
                for name, (path, digest) in sorted(files.items()):
                    data = path.read_bytes()
                    if hashlib.sha256(data).hexdigest() != digest:
                        raise ValueError(f"archive input changed while reading: {path}")
                    info = tarfile.TarInfo(name)
                    info.size = len(data)
                    info.mode = 0o755 if name.startswith("executables/") else 0o644
                    archive.addfile(info, io.BytesIO(data))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--evidence", type=Path, action="append", required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--runner", type=Path, help="Exact runner for older plans without its path")
    p.add_argument("--harness", type=Path, help="Exact harness for older exploratory plans")
    p.add_argument("--supplement", type=Path, action="append", default=[],
                   help="Additional differential test logs, receipts or binary directories")
    args = p.parse_args()
    if args.output.exists() or args.output.resolve().is_relative_to(ROOT):
        p.error("use a fresh archive directory outside the repository")
    files, rows = collect(args.evidence, args.runner, args.harness, args.supplement)
    args.output.mkdir(parents=True)
    inventory = {"schema": 1, "results": rows,
                 "members_sha256": {name: digest for name, (_, digest) in sorted(files.items())}}
    write(args.output / "manifest.json", inventory)
    files["manifest.json"] = (args.output / "manifest.json", sha(args.output / "manifest.json"))
    archive = args.output / "evidence.tar.gz"
    try:
        pack(files, archive)
    except Exception:
        archive.unlink(missing_ok=True)
        raise
    write(args.output / "archive.json", {
        "schema": 1, "archive": archive.name, "sha256": sha(archive),
        "bytes": archive.stat().st_size, "members": len(files),
        "manifest_sha256": sha(args.output / "manifest.json"),
        "qualified": sum(row["qualified"] for row in rows), "results": rows})
    print(archive)


if __name__ == "__main__":
    main()
