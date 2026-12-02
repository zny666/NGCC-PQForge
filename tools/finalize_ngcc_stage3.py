#!/usr/bin/env python3
"""Package only explicitly selected, completed third-round validation batches."""
import argparse
import json
from pathlib import Path
import subprocess
import sys


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--metadata", type=Path, required=True)
    p.add_argument("--package-output", type=Path, required=True)
    p.add_argument("--include-galas", action="store_true")
    p.add_argument("--include-uvw", action="store_true")
    a = p.parse_args()
    cache, metadata = a.cache.resolve(), a.metadata.resolve()
    if a.package_output.exists():
        p.error("use a fresh package output directory")
    tools = Path(__file__).resolve().parent

    def run(script, *args):
        subprocess.run([sys.executable, str(tools / script), *map(str, args)], check=True)

    def paths(names, suffix=""):
        return [cache / (name + suffix) for name in names]

    builds = ["ngcc-forum-build", "ngcc-forum-build-final", "ngcc-forum-build-layout",
              "sqi-cleanup-stage3/build", "phoenix-guard-stage2-final/build", "shuttle-refresh-stage2/build",
              "remaining-signature-stage3/build", "ctl-port-stage3/build2"]
    native = ["ngcc-forum-native", "ngcc-forum-native-final", "ngcc-forum-native-layout",
              "ngcc-forum-native-stable", "sqi-cleanup-stage3/native",
              "phoenix-guard-stage2-final/native", "shuttle-refresh-stage2/native",
              "remaining-signature-stage3/native", "ctl-port-stage3/native"]
    kat = ["ngcc-forum-baseline-kat", "ngcc-forum-author-kat", "ngcc-forum-second-author-kat",
           "ngcc-forum-sqi-kat-final", "sqi-cleanup-stage3/kat",
           "remaining-validation-stage2/kat-original", "remaining-validation-stage2/kat-after-shuttle",
           "remaining-validation-stage2/kat-refreshed", "ctl-port-stage3/kat"]
    ledgers = ["ngcc-forum-adaptation.json", "ngcc-forum-completion.json", "ngcc-forum-kat-manifests.json",
               "ngcc-forum-second-kat-manifests.json", "sqi-cleanup-stage2-final/ledger.json",
               "sqi-cleanup-stage3/ledger.json", "phoenix-guard-stage2-final/ledger.json",
               "shuttle-refresh-stage2/ledger.json", "independent-author-driver-stage2/manifest-ledger.json",
               "galas-rng-stage3/ledger.json", "ctl-port-stage3/revision2/ledger.json"]
    replacements = builds[-2:]
    selected = ["kem-12", "sign-15", "sign-26"]
    extra_records, extra_logs = [], []

    def batch(identity, root, expected):
        build = cache / root / "build/build.json"
        normal = cache / root / "native/native.json"
        vectors = cache / root / "kat/kat.json"
        for path in (build, normal, vectors):
            if not path.is_file():
                p.error(f"completed batch summary missing: {path}")
        built = [r for r in json.loads(build.read_text())["candidates"] if r["id"] == identity]
        flows = [r for r in json.loads(normal.read_text())["results"] if r["id"] == identity]
        kats = [r for r in json.loads(vectors.read_text())["results"] if r["id"] == identity]
        if (len(built) != 1 or built[0]["build_exit"] or len(built[0]["libraries"]) != expected
                or len(flows) != expected or any(r["exit"] for r in flows)
                or len(kats) != 1 or kats[0]["exit"]
                or len(kats[0]["results"]) != expected
                or any(line.split()[3] != "PASS" for line in kats[0]["results"])):
            p.error(f"batch is not fully passing: {identity}")
        builds.append(root + "/build")
        replacements.append(root + "/build")
        native.append(root + "/native")
        kat.append(root + "/kat")
        selected.append(identity)
        extra_records.extend([build, normal, vectors])
        extra_logs.extend([cache / root / part for part in ("build", "native", "kat")])

    if a.include_galas:
        batch("sign-12", "galas-rng-stage3", 8)
    if a.include_uvw:
        # UVW's KAT run has its own completed summary outside the native batch.
        # Supply it separately without reading still-growing per-module logs.
        root = "remaining-validation-stage2"
        build = cache / root / "build/build.json"
        normal = cache / root / "native/native.json"
        vectors = cache / root / "kat-uvw-stage3/kat.json"
        if not normal.is_file() or not vectors.is_file():
            p.error("completed UVW normal and KAT summaries are required")
        flows = [r for r in json.loads(normal.read_text())["results"] if r["id"] == "sign-32"]
        runs = [r for r in json.loads(vectors.read_text())["results"] if r["id"] == "sign-32"]
        if (len(flows) != 3 or any(r["exit"] for r in flows) or len(runs) != 1
                or runs[0]["exit"] or len(runs[0]["results"]) != 3
                or any(line.split()[3] != "PASS" for line in runs[0]["results"])):
            p.error("UVW batch has failures")
        # The mixed build report contains other candidates; package only UVW.
        report = json.loads(build.read_text())
        report["candidates"] = [r for r in report["candidates"] if r["id"] == "sign-32"]
        if len(report["candidates"]) != 1 or report["candidates"][0]["build_exit"]:
            p.error("successful UVW build is required")
        dest = cache / "uvw-stage3-selected/build.json"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(report, indent=2) + "\n")
        builds.append("uvw-stage3-selected")
        replacements.append("uvw-stage3-selected")
        native.append(root + "/native")
        kat.append(root + "/kat-uvw-stage3")
        selected.append("sign-32")
        extra_records.extend([dest, normal, vectors])
        extra_logs.extend([cache / root / "native", cache / root / "kat-uvw-stage3"])

    receipt = metadata / "remediation-stage3-source-receipt.json"
    run("record_ngcc_source_receipt.py", "--source", cache / "ngcc-forum-fixed",
        "--previous", metadata / "forum-source-receipt.json", "--ledgers", *paths(ledgers),
        "--output", receipt)
    review = metadata / "forum-review.json"
    run("report_ngcc_forum.py", "--forum", cache / "forum-review-20261202/forum.json",
        "--build-reports", *paths(builds, "/build.json"), "--native-dirs", *paths(native),
        "--kat-dirs", *paths(kat), "--ledgers", *paths(ledgers),
        "--source-receipt", receipt, "--output", review)
    run("package_ngcc.py", "--base-package", cache / "ngcc-arm-remediation-stage2-modules",
        "--build-reports", *paths(replacements, "/build.json"), "--review", review,
        "--output", a.package_output)
    check = cache / (a.package_output.name + "-check")
    run("check_ngcc_package.py", "--package", a.package_output,
        "--runner", "/tmp/pqforge-arm-release/pqforge-ngcc", "--only", *selected, "--output", check)
    archive = metadata / "remediation-stage3.json"
    previous = json.loads(archive.read_text())
    records = list(dict.fromkeys([Path(r["path"]) for r in previous["records"]]
                                + extra_records + [check / "package-check.json"]))
    logs = list(dict.fromkeys([Path(r["path"]) for r in previous["logs"]] + extra_logs))
    run("archive_ngcc_evidence.py", "--records", *records, "--log-dirs", *logs, "--output", archive)


if __name__ == "__main__":
    main()
