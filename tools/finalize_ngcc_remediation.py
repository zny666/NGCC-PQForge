#!/usr/bin/env python3
"""Collect completed second-round repair evidence and package verified replacements."""
import argparse
from pathlib import Path
import subprocess
import sys


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--metadata", type=Path, required=True)
    p.add_argument("--include-uvw", action="store_true")
    a = p.parse_args()
    cache, metadata = a.cache.resolve(), a.metadata.resolve()
    tools = Path(__file__).resolve().parent
    builds = ["ngcc-forum-build", "ngcc-forum-build-final", "ngcc-forum-build-layout",
              "sqi-cleanup-stage3/build", "phoenix-guard-stage2-final/build", "shuttle-refresh-stage2/build"]
    native = ["ngcc-forum-native", "ngcc-forum-native-final", "ngcc-forum-native-layout",
              "ngcc-forum-native-stable", "sqi-cleanup-stage3/native",
              "phoenix-guard-stage2-final/native", "shuttle-refresh-stage2/native"]
    kat = ["ngcc-forum-baseline-kat", "ngcc-forum-author-kat", "ngcc-forum-second-author-kat",
           "ngcc-forum-sqi-kat-final", "sqi-cleanup-stage3/kat",
           "remaining-validation-stage2/kat-original", "remaining-validation-stage2/kat-after-shuttle",
           "remaining-validation-stage2/kat-refreshed"]
    ledgers = ["ngcc-forum-adaptation.json", "ngcc-forum-completion.json", "ngcc-forum-kat-manifests.json",
               "ngcc-forum-second-kat-manifests.json", "sqi-cleanup-stage2-final/ledger.json",
               "sqi-cleanup-stage3/ledger.json", "phoenix-guard-stage2-final/ledger.json",
               "shuttle-refresh-stage2/ledger.json", "independent-author-driver-stage2/manifest-ledger.json"]
    replacements = builds[3:]
    if a.include_uvw:
        # The caller invokes this only after the complete native run has finished.
        if not (cache / "remaining-validation-stage2/native/native.json").is_file():
            p.error("UVW native run has not produced its completed summary")
        builds.append("remaining-validation-stage2/build")
        native.append("remaining-validation-stage2/native")
        replacements = [*replacements, builds[-1]]

    def run(script, *args):
        subprocess.run([sys.executable, str(tools / script), *map(str, args)], check=True)

    def paths(names, suffix=""):
        return [cache / (name + suffix) for name in names]

    source_receipt = cache / "remediation-stage2-source-receipt.json"
    run("record_ngcc_source_receipt.py", "--source", cache / "ngcc-forum-fixed",
        "--previous", metadata / "forum-source-receipt.json", "--ledgers",
        *paths(ledgers), cache / "ngcc-forum-fixed-ledger.json", "--output", source_receipt)
    review = metadata / "forum-review.json"
    run("report_ngcc_forum.py", "--forum", cache / "forum-review-20261202/forum.json",
        "--build-reports", *paths(builds, "/build.json"), "--native-dirs", *paths(native),
        "--kat-dirs", *paths(kat), "--ledgers", *paths(ledgers),
        "--source-receipt", source_receipt, "--output", review)
    records = [*ledgers[4:], "sqi-cleanup-stage3/memory/measure.json",
               "sqi-cleanup-stage3/memory-compressed/measure.json",
               "sqi-cleanup-stage3/negative.json", "phoenix-guard-stage2-final/guard.json",
               "independent-author-driver-stage2/receipt.json",
               "independent-author-driver-stage2/comparison-final.json"]
    run("archive_ngcc_evidence.py", "--records", *paths(records),
        "--log-dirs", cache / "sqi-cleanup-stage3/memory",
        cache / "sqi-cleanup-stage3/memory-compressed", *paths(kat[-3:]),
        Path("/tmp/pqforge-arm-release/Testing/Temporary/LastTest.log"),
        "--output", metadata / "remediation-stage2.json")
    run("package_ngcc.py", "--build-reports", *paths(replacements, "/build.json"),
        "--base-package", cache / "ngcc-arm-forum-modules", "--review", review,
        "--output", cache / "ngcc-arm-remediation-stage2-modules")
    selected = ["sign-25", "sign-19", "sign-23"]
    if a.include_uvw:
        selected.append("sign-32")
    run("check_ngcc_package.py", "--package", cache / "ngcc-arm-remediation-stage2-modules",
        "--runner", Path("/tmp/pqforge-arm-release/pqforge-ngcc"), "--only", *selected,
        "--output", cache / "remediation-stage2-package-check")


if __name__ == "__main__":
    main()
