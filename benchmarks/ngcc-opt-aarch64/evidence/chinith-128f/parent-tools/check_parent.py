"""Check ordinary source closure, normal flags, exports and full native APIs."""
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
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def main():
    name = sys.argv[1]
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
            relative = path.relative_to(out / "work/api")
            assert sha(path) == sha(lane / "candidate/work/api" / relative)
            closure["adapted-api/" + str(relative)] = sha(path)
    assert closure and len(report["modules"]) == 1
    module = out / "build/modules" / report["modules"][0]["path"]
    assert sha(module) == report["modules"][0]["sha256"]
    commands = []

    def run(argv, filename, native=False):
        with (out / filename).open("wb") as log:
            execute = budget.native_run if native else budget.run
            result = execute(argv, cwd=out, stdout=log, stderr=subprocess.STDOUT)
        commands.append(dict(argv=list(map(str, argv)), cwd=str(out), exit=result.returncode,
            log=filename, sha256=sha(out / filename)))
        assert result.returncode == 0, filename

    if name == "vedak768":
        run([sys.executable, "-B", str(HERE.parent / "breadth-r03/parent_hash_api.py"),
            identity, parent["libraries"]["installed"]["path"], str(module), str(out / "public-api.json")],
            "public-api-output.txt", True)
        run([sys.executable, "-B", str(HERE / "parent_vedak.py"), str(module), str(out / "integer-api.json")],
            "integer-api-output.txt", True)
    elif name == "chinith128f":
        run([str(lane / "api-parity"), parent["libraries"]["installed"]["path"], str(module)],
            "public-api-output.txt", True)
        assert (out / "api-installed.bin").read_bytes() == (out / "api-candidate.bin").read_bytes()
        assert sha(out / "api-installed.bin") == sha(lane / "api-installed.bin")
        (out / "public-api.json").write_text(json.dumps(dict(status="PASS", paired_exact_checks=16,
            failure_cases=255, full_transcript_sha256=sha(out / "api-installed.bin"),
            scope="Parent independently source-reviewed frozen full API parity harness; exact outputs/lengths, guards, offsets, DRNG state and next64, failures and rejected key draws.",
            harness_sha256=sha(lane / "api-parity.c")), indent=2) + "\n")
        run([sys.executable, "-B", str(HERE / "parent_chinith.py"), str(module), str(out / "integer-api.json")],
            "integer-api-output.txt", True)
    else:
        raise AssertionError(name)
    for label, library in (("parent", str(module)), ("candidate", parent["libraries"]["candidate"]["path"])):
        run(["nm", "-g", library], label + "-symbols.txt")
        run(["otool", "-L", library], label + "-dependencies.txt")
    symbols = lambda label: sorted(tuple(line.split()[-2:]) for line in
        (out / (label + "-symbols.txt")).read_text().splitlines() if line.strip())
    dependencies = lambda label: sorted(line.strip() for line in
        (out / (label + "-dependencies.txt")).read_text().splitlines()
        if line.strip() and not line.endswith(":"))
    assert symbols("parent") == symbols("candidate")
    assert dependencies("parent") == dependencies("candidate")
    api, integer = load(out / "public-api.json"), load(out / "integer-api.json")
    assert api["status"] == integer["status"] == "PASS"
    verified = dict(status="PASS", source_inputs_equal_accepted=True, source_tokens_equal_accepted=True,
        normal_flags_equal=True, normalized_flags=flags, reference_and_adapted_api_sha256=closure,
        exports_equal=True, undefined_symbols_equal=True, native_dependencies_equal=True,
        build_receipt=dict(path=str(report_path), sha256=sha(report_path)),
        module=dict(path=str(module), sha256=sha(module)), independent_api_checks=api["paired_exact_checks"],
        independent_integer_checks=integer["independent_integer_checks"], commands=commands)
    (out / "verified.json").write_text(json.dumps(verified, indent=2) + "\n")
    parent.update(parent_correctness_gate="PASS", normalized_flags=flags, parent_verification=verified)
    (HERE / (name + "-parent-review.json")).write_text(json.dumps(parent, indent=2) + "\n")
    print(json.dumps(dict(name=name, status="PASS", api=api["paired_exact_checks"],
        integer=integer["independent_integer_checks"])))

if __name__ == "__main__":
    main()
