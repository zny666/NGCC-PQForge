#!/usr/bin/env python3
"""Integrate the completed UVW trial and verify the final source/package deployment."""
import argparse
import json
import os
from pathlib import Path
import select
import shutil
import subprocess
import sys

from validate_repair_trial import verify_results


def wait_for_receipt(trial):
    """Use a filesystem completion event; never poll or restart the live trial."""
    receipt = trial / "validation-complete.json"
    if receipt.is_file():
        return
    if not hasattr(select, "kqueue"):
        raise RuntimeError("invoke after trial completion on platforms without kqueue")
    descriptor = os.open(trial, os.O_RDONLY)
    queue = select.kqueue()
    try:
        event = select.kevent(descriptor, filter=select.KQ_FILTER_VNODE,
                              flags=select.KQ_EV_ADD | select.KQ_EV_CLEAR,
                              fflags=select.KQ_NOTE_WRITE)
        queue.control([event], 0, 0)
        # Checking after registration also covers creation during setup.
        while not receipt.is_file():
            queue.control(None, 1, None)
    finally:
        queue.close()
        os.close(descriptor)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--wait-for-uvw", action="store_true")
    a = p.parse_args()
    cache = a.cache.resolve()
    root = a.output.resolve()
    repo = Path(__file__).resolve().parents[1]
    tools = repo / "tools"
    trial = cache / "uvw-corrected-stage4"
    if a.wait_for_uvw:
        print("Awaiting the original UVW trial's completion receipt via filesystem event", flush=True)
        wait_for_receipt(trial)
    if not (trial / "validation-complete.json").is_file():
        p.error("UVW must finish all three modes before final integration")
    if root.exists():
        p.error("use a fresh final output directory")
    root.mkdir(parents=True)
    native = Path("/tmp/pqforge-ngcc-cli-stage4-paths")
    build = json.loads((trial / "build.json").read_text())
    actual = verify_results(trial, build["candidates"], native)
    if actual != json.loads((trial / "validation-complete.json").read_text()):
        raise ValueError("UVW completion receipt differs from current evidence")

    def command(name, arguments, quiet=True):
        cmd = list(map(str, arguments))
        if quiet:
            cmd = [sys.executable, str(tools / "quiet_command.py"),
                   "--cores", "4", "--duty", "1", "--", *cmd]
        log = root / (name + ".log")
        print("START " + name, flush=True)
        with log.open("w") as stream:
            result = subprocess.run(cmd, cwd=repo, stdout=stream, stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(f"{name} failed: {log}")
        print("PASS " + name, flush=True)

    def tool(name, script, *arguments):
        command(name, [sys.executable, tools / script, *arguments])

    overlay = root / "uvw-overlay.json"
    core = root / "core-modules"
    package = root / "modules"
    integration = root / "integration.json"
    verification = root / "verification"
    source = root / "source"
    tool("collect-uvw", "collect_ngcc_repairs.py",
         "--build-report", cache / "all119-stage4/build/build.json",
         "--trials", trial, "--native-runner", native, "--output", overlay)
    tool("package-core", "package_ngcc.py", "--build-reports", overlay,
         "--base-package", cache / "ngcc-arm-stage4-local-kat-core-modules",
         "--output", core)
    tool("package-experimental", "package_phoenix_wide.py",
         "--trial", cache / "phoenix-wide-v1-fixed-stage4",
         "--base-package", core, "--runner", native, "--output", package)
    tool("enumerate", "record_stage4_integration.py",
         "--package", package, "--runner", native, "--output", integration)
    tool("report", "finalize_ngcc_stage4.py", "--cache", cache,
         "--package", package, "--integration-receipt", integration,
         "--previous-composition", cache / "stage4-local-kat-verification-build.json",
         "--additional-reports", overlay,
         "--local-kat-receipts", cache / "phoenix-wide-local-kat-stage4/kat.json",
         "--output", verification)
    completion = root / "completion.json"
    tool("completion", "check_ngcc_completion.py", "--package", package,
         "--verification", verification.with_suffix(".json"),
         "--integration", integration, "--output", completion)
    tool("promote-source", "promote_ngcc_sources.py",
         "--source", cache / "ngcc-forum-fixed",
         "--composition", root / "verification-build.json",
         "--package", package, "--output", source)
    cmake = cache / "build-tools-stage4-venv/bin/cmake"
    ctest = cache / "build-tools-stage4-venv/bin/ctest"
    framework = cache / "framework-integration-stage4"
    prefix = cache / "install-integration-stage4"
    command("configure-framework", [cmake, "-S", repo, "-B", framework,
                                   f"-DPQFORGE_NGCC_SOURCE={source}"])
    command("build-framework", [cmake, "--build", framework, "--parallel", "1"])
    command("test-framework", [ctest, "--test-dir", framework, "--output-on-failure"])
    command("install-framework", [cmake, "--install", framework, "--prefix", prefix])
    tool("deployment", "check_ngcc_deployment.py", "--prefix", prefix,
         "--package", package, "--output", root / "deployment")
    metadata = repo / "metadata/ngcc"
    for origin, target in (
        (integration, "remediation-stage4-integration.json"),
        (integration.with_suffix(".list.log"), "remediation-stage4-integration.list.log"),
        (verification.with_suffix(".json"), "remediation-stage4-verification.json"),
        (verification.with_suffix(".tsv"), "remediation-stage4-verification.tsv"),
        (completion, "remediation-stage4-completion.json"),
        (source / "pqforge-source-promotion.json", "remediation-stage4-source-promotion.json"),
        (root / "deployment/deployment.json", "remediation-stage4-deployment.json"),
    ):
        shutil.copy2(origin, metadata / target)
    tool("archive-uvw", "archive_ngcc_evidence.py", "--records",
         trial / "validation-complete.json", trial / "build.json",
         "--log-dirs", trial / "validated-native", trial / "validated-controls",
         trial / "validated-kat", root / "test-framework.log",
         "--output", metadata / "remediation-stage4-uvw.json")
    command("git-whitespace", ["git", "diff", "--check"], quiet=False)
    print(f"FINAL VALIDATION PASS: package={package}, source={source}; documentation and Git publication remain",
          flush=True)


if __name__ == "__main__":
    main()
