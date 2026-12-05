"""Verify ordinary rebuild bytes, public APIs, integer oracles and ABI."""
import json
from pathlib import Path
import subprocess
import sys
from review_signatures import load, HERE, REPO
from review_api_samples import sha

name = sys.argv[1]
entry = next(e for e in load(HERE / "agents.json")["agents"] if e["name"] == name)
identity, parameter = entry["candidate_id"], entry["parameter"]
lane, out = Path(entry["lane"]), HERE / (name + "-parent-build")
parent = load(HERE / (name + "-parent-review.json"))
report_path = out / f"build/{identity}.build.json"
report, accepted = load(report_path), load(Path(parent["accepted_build_path"]))
assert load(out / "build-exit.json")["exit"] == report["build_exit"] == 0
assert report["parameters"] == [parameter] and report["backend"] == "AArch64_Assembly"
assert report["inputs_sha256"] == accepted["inputs_sha256"] == parent["patch_outputs_sha256"]
for rel, expected in report["inputs_sha256"].items():
    assert sha(REPO / rel) == sha(Path(report["source_snapshot"]) / rel) == expected
keys = ("compile_flags", "cxxflags", "assembly_flags")
flags = {k: report[k].replace(str(REPO), "<PROJECT>") for k in keys}
assert flags == {k: accepted[k].replace(str(lane / "candidate/project"), "<PROJECT>") for k in keys}
closure = {}
directory = out / f"work/{identity}/src/{parameter}"
for path in directory.rglob("*"):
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

def run(argv, filename):
    with (out / filename).open("wb") as log:
        result = subprocess.run(argv, stdout=log, stderr=subprocess.STDOUT)
    commands.append(dict(argv=argv, exit=result.returncode, log=filename, sha256=sha(out / filename)))
    assert result.returncode == 0, filename

script, args = ("parent_yuanyang.py", []) if name == "yuanyang512" else ("parent_signature_api.py", [name])
run([sys.executable, "-B", str(HERE.parent / "run_four_native.py"), sys.executable,
    "-B", str(HERE / script), *args, str(module), str(out / "public-api.json")], "public-api-output.txt")
for label, library in (("parent", str(module)), ("candidate", parent["libraries"]["candidate"]["path"])):
    run(["nm", "-g", library], label + "-symbols.txt")
    run(["otool", "-L", library], label + "-dependencies.txt")

def symbols(label):
    return sorted(tuple(line.split()[-2:]) for line in
        (out / (label + "-symbols.txt")).read_text().splitlines() if line.strip())

def dependencies(label):
    return sorted(line.strip() for line in
        (out / (label + "-dependencies.txt")).read_text().splitlines()
        if line.strip() and not line.endswith(":"))

assert symbols("parent") == symbols("candidate")
assert dependencies("parent") == dependencies("candidate")
api = load(out / "public-api.json")
assert api["status"] == "PASS"
verified = dict(status="PASS", source_inputs_equal_accepted=True,
    source_tokens_equal_accepted=True, line_ending_equivalence={}, normal_flags_equal=True,
    normalized_flags=flags, reference_and_adapted_api_sha256=closure,
    exports_equal=True, undefined_symbols_equal=True, native_dependencies_equal=True,
    build_receipt=dict(path=str(report_path), sha256=sha(report_path)),
    module=dict(path=str(module), sha256=sha(module)),
    independent_api_checks=api["paired_exact_checks"], independent_integer_checks=api["integer_checks"],
    commands=commands)
(out / "verified.json").write_text(json.dumps(verified, indent=2) + "\n")
parent["normalized_flags"] = flags
(HERE / (name + "-parent-review.json")).write_text(json.dumps(parent, indent=2) + "\n")
print(json.dumps(dict(name=name, status="PASS", paired_api=api["paired_exact_checks"],
    integer_oracle=api["integer_checks"])))
