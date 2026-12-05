"""Verify TSUOV256 ordinary build closure, integer/full APIs and ABI."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
sys.path.insert(0, str(HERE.parent / "four-worker-budget"))
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
budget.install()

def load(path):
    return json.loads(path.read_bytes())

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    name = sys.argv[1]
    assert name == "tsuov256"
    entry = next(e for e in load(HERE / "agents.json")["agents"] if e["name"] == name)
    identity, parameter = entry["candidate_id"], entry["parameter"]
    lane, out = Path(entry["lane"]), HERE / (name + "-parent-build")
    parent = load(HERE / (name + "-parent-review.json"))
    report_path = out / f"build/{identity}.build.json"
    report, accepted = load(report_path), load(Path(parent["accepted_build_path"]))
    assert load(out / "build-exit.json")["exit"] == report["build_exit"] == 0
    assert report["parameters"] == [parameter] and report["backend"] == "AArch64_Assembly"
    assert report["inputs_sha256"] == accepted["inputs_sha256"] == parent["accepted_overlay_sha256"]
    for rel, expected in report["inputs_sha256"].items():
        assert sha(REPO / rel) == sha(Path(report["source_snapshot"]) / rel) == expected
    keys = ("compile_flags", "cxxflags", "assembly_flags")
    flags = {k: report[k].replace(str(REPO), "<PROJECT>") for k in keys}
    assert flags == {k: accepted[k].replace(str(lane / "candidate/project"), "<PROJECT>") for k in keys}
    closure = {}
    for path in (out / f"work/{identity}/src/{parameter}").rglob("*"):
        if path.is_file() and path.suffix in (".c", ".h", ".inc"):
            original = path.resolve(strict=True)
            assert original.is_relative_to(REPO / "vendor/ngcc")
            closure[str(original.relative_to(REPO))] = sha(original)
    for path in (out / "work/api").rglob("*"):
        if path.is_file() and path.suffix in (".c", ".h", ".inc"):
            rel = path.relative_to(out / "work/api")
            assert sha(path) == sha(lane / "candidate/work/api" / rel)
            closure["adapted-api/" + str(rel)] = sha(path)
    assert closure and len(report["modules"]) == 1
    module = out / "build/modules" / report["modules"][0]["path"]
    assert sha(module) == report["modules"][0]["sha256"]
    commands = []

    def run(argv, filename, native=False):
        with (out / filename).open("wb") as log:
            execute = budget.native_run if native else budget.run
            result = execute(argv, cwd=out, stdout=log, stderr=subprocess.STDOUT)
        commands.append(dict(argv=argv, cwd=str(out), exit=result.returncode,
            log=filename, sha256=sha(out / filename)))
        assert result.returncode == 0, filename

    run([sys.executable, "-B", str(HERE / "parent_tsuov.py"), name,
        str(module), str(out / "integer-api.json")], "integer-api-output.txt", True)

    run([str(lane / "api-parity"), parent["libraries"]["installed"]["path"], str(module)],
        "api-parity-output.txt", True)
    for side in ("installed", "candidate"):
        assert (out / ("api-" + side + ".bin")).read_bytes() == (lane / ("api-" + side + ".bin")).read_bytes()
    for label, library in (("parent", str(module)), ("candidate", parent["libraries"]["candidate"]["path"])):
        run(["nm", "-g", library], label + "-symbols.txt")
        run(["otool", "-L", library], label + "-dependencies.txt")
    symbols = lambda label: sorted(tuple(line.split()[-2:]) for line in
        (out / (label + "-symbols.txt")).read_text().splitlines() if line.strip())
    deps = lambda label: sorted(line.strip() for line in
        (out / (label + "-dependencies.txt")).read_text().splitlines()
        if line.strip() and not line.endswith(":"))
    assert symbols("parent") == symbols("candidate") and deps("parent") == deps("candidate")
    api = load(out / "integer-api.json")
    assert api["status"] == "PASS" and api["all90_checksums_per_side_reconstructed"]
    (out / "public-api.json").write_text(json.dumps(dict(status="PASS", id=identity,
        paired_exact_checks=api["paired_exact_checks"], full_records="integer-api.json",
        model_sha256=sha(HERE / "parent_tsuov.py")), indent=2) + "\n")
    verified = dict(status="PASS", source_inputs_equal_accepted=True, source_tokens_equal_accepted=True,
        normal_flags_equal=True, normalized_flags=flags, reference_and_adapted_api_sha256=closure,
        exports_equal=True, undefined_symbols_equal=True, native_dependencies_equal=True,
        build_receipt=dict(path=str(report_path), sha256=sha(report_path)),
        module=dict(path=str(module), sha256=sha(module)), independent_api_checks=api["paired_exact_checks"],
        independent_integer_checks=api["integer_checks"], commands=commands)
    (out / "verified.json").write_text(json.dumps(verified, indent=2) + "\n")
    parent.update(parent_correctness_gate="PASS", normalized_flags=flags, parent_verification=verified)
    (HERE / (name + "-parent-review.json")).write_text(json.dumps(parent, indent=2) + "\n")
    print(json.dumps(dict(name=name, status="PASS", api=api["paired_exact_checks"],
        integer=api["integer_checks"])))

if __name__ == "__main__":
    main()
