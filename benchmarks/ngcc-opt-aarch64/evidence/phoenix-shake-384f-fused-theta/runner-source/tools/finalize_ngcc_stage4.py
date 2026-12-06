#!/usr/bin/env python3
"""Compose and report a completed stage-four package from immutable receipts."""
import argparse
import json
from pathlib import Path
import subprocess
import sys


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--package", type=Path, required=True)
    p.add_argument("--integration-receipt", type=Path, required=True)
    p.add_argument("--previous-composition", type=Path, required=True)
    p.add_argument("--additional-reports", nargs="*", type=Path, default=[])
    p.add_argument("--local-kat-receipts", nargs="*", type=Path, default=[])
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    cache = a.cache.resolve()
    tools = Path(__file__).resolve().parent
    prior = json.loads(a.previous_composition.read_text())
    # Experimental origins must come last, following official replacements.
    reports = [Path(row["path"]) for row in prior["origin_reports"]]
    experimental = [path for path in reports if json.loads(path.read_text()).get("experimental")]
    reports = [path for path in reports if path not in experimental]
    reports += a.additional_reports + experimental
    reports = list(dict.fromkeys(reports))
    composition = a.output.with_name(a.output.name + "-build.json")

    def run(script, *arguments):
        subprocess.run([sys.executable, str(tools / script), *map(str, arguments)], check=True)

    run("compose_ngcc_verification_build.py", "--build-reports", *reports,
        "--package", a.package, "--integration-receipt", a.integration_receipt,
        "--info-log", a.integration_receipt.with_suffix(".list.log"), "--output", composition)
    directories = {
        "native": [cache / "all119-stage4/native"],
        "controls": [cache / "controls-stage4", cache / "controls-stage4-smoke"],
        "kat": [cache / "kat-current-stage4", cache / "kat-current-stage4-smoke"],
    }
    trials = []
    for path in reports:
        for evidence in json.loads(path.read_text()).get("repair_evidence", []):
            trials.append(Path(evidence["trial"]))
    trials += [cache / "phoenix-legacy-two-stage4", cache / "phoenix-wide-v1-fixed-stage4"]
    for trial in dict.fromkeys(trials):
        for mode in directories:
            directory = trial / f"validated-{mode}"
            if not (directory / f"{mode}.json").is_file():
                directory = trial / mode
            if (directory / f"{mode}.json").is_file():
                directories[mode].append(directory)
            elif not (mode == "kat" and trial.name == "phoenix-wide-v1-fixed-stage4"):
                raise ValueError(f"completed {mode} summary missing: {trial}")
    run("report_ngcc.py", "--build-reports", composition,
        "--native-dirs", *directories["native"],
        "--control-dirs", *directories["controls"],
        "--current-kat-dirs", *directories["kat"],
        "--local-kat-receipts", *a.local_kat_receipts, "--output", a.output)


if __name__ == "__main__":
    main()
