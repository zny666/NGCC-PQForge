"""Bind the parent ordinary module to accepted source, API and native ABI."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
sys.path.insert(0, str(HERE))
from review_samples import sha


def load(path):
    return json.loads(path.read_text())


def main():
    name = sys.argv[1]
    entry = next(row for row in load(HERE / "agents.json")["agents"] if row["name"] == name)
    identity, parameter = entry["candidate_id"], entry["parameter"]
    lane, out = Path(entry["lane"]), HERE / (name + "-parent-build")
    parent = load(HERE / (name + "-parent-review.json"))
    report = load(out / f"build/{identity}.build.json")
    accepted = load(lane / f"candidate/build/{identity}.build.json")
    assert report["build_exit"] == 0 and report["parameters"] == [parameter]
    assert report["backend"] == "AArch64_Assembly"
    assert set(report["inputs_sha256"]) == set(accepted["inputs_sha256"])
    equivalence = {}
    for rel, digest in report["inputs_sha256"].items():
        accepted_file = Path(accepted["source_snapshot"]) / rel
        assert sha(accepted_file) == accepted["inputs_sha256"][rel]
        if digest != accepted["inputs_sha256"][rel]:
            ending = b"\n" if identity == "hash-33" and rel.endswith(".h") else b""
            assert rel.endswith(".c") or ending
            assert (REPO / rel).read_bytes() == accepted_file.read_bytes().replace(b"\r\n", b"\n") + ending
            equivalence[rel] = {"accepted_sha256": accepted["inputs_sha256"][rel],
                                "parent_sha256": digest,
                                "difference": "CRLF normalized to LF; final LF appended to unused overlay header" if ending else "CRLF normalized to LF only"}
    for rel, digest in report["inputs_sha256"].items():
        assert sha(REPO / rel) == sha(Path(report["source_snapshot"]) / rel) == digest
    for rel, digest in parent["patch_outputs_sha256"].items():
        assert sha(REPO / rel) == digest
    flags = {key: report[key].replace(str(REPO), "<PROJECT>")
             for key in ("compile_flags", "cxxflags", "assembly_flags")}
    assert flags == parent["normalized_flags"]
    closure = {}
    directory = out / f"work/{identity}/src/{parameter}"
    assert directory.exists(), directory
    for p in directory.rglob("*"):
        if not p.is_file() or p.suffix not in (".c", ".h", ".inc", ".S"):
            continue
        original = p.resolve(strict=True)
        assert original.is_relative_to(REPO / "vendor/ngcc"), original
        rel = str(original.relative_to(REPO))
        assert sha(p) == sha(original)
        closure[rel] = sha(p)
    assert closure
    for p in (out / "work/api").rglob("*"):
        if p.is_file() and p.suffix in (".c", ".h", ".inc"):
            rel = p.relative_to(out / "work/api")
            assert sha(p) == sha(lane / "candidate/work/api" / rel)
            closure["adapted-api/" + str(rel)] = sha(p)
    assert len(report["modules"]) == 1
    module = out / "build/modules" / report["modules"][0]["path"]
    assert sha(module) == report["modules"][0]["sha256"]
    installed = Path(parent["libraries"]["installed"]["path"])
    candidate = Path(parent["libraries"]["candidate"]["path"])
    commands = []

    def run(argv, filename):
        with (out / filename).open("wb") as log:
            proc = subprocess.run(argv, stdout=log, stderr=subprocess.STDOUT)
        commands.append({"argv": argv, "exit": proc.returncode,
                         "log": filename, "sha256": sha(out / filename)})
        assert proc.returncode == 0, filename

    run([sys.executable, str(HERE.parent / "run_four_native.py"), sys.executable,
         str(HERE.parent / "breadth-r03/parent_hash_api.py"), identity, str(installed),
         str(module), str(out / "public-api.json")], "public-api-output.txt")
    for label, library in (("parent", module), ("candidate", candidate)):
        run(["nm", "-g", str(library)], label + "-symbols.txt")
        run(["otool", "-L", str(library)], label + "-dependencies.txt")

    def symbols(label):
        return sorted(tuple(line.split()[-2:])
                      for line in (out / (label + "-symbols.txt")).read_text().splitlines()
                      if line.strip())

    def dependencies(label):
        return sorted(line.strip()
                      for line in (out / (label + "-dependencies.txt")).read_text().splitlines()
                      if line.strip() and not line.endswith(":"))

    assert symbols("parent") == symbols("candidate")
    assert dependencies("parent") == dependencies("candidate")
    independent = load(out / "public-api.json")
    assert independent["status"] == "PASS" and independent["id"] == identity
    verified = {"status": "PASS", "source_inputs_equal_accepted": not equivalence,
                "source_tokens_equal_accepted": True, "line_ending_equivalence": equivalence,
                "normal_flags_equal": True, "reference_and_adapted_api_sha256": closure,
                "exports_equal": True, "undefined_symbols_equal": True,
                "native_dependencies_equal": True,
                "build_receipt": {"path": str(out / f"build/{identity}.build.json"),
                                  "sha256": sha(out / f"build/{identity}.build.json")},
                "module": {"path": str(module), "sha256": sha(module)},
                "independent_api_checks": independent["paired_exact_checks"],
                "commands": commands,
                "closure_scope": "Selected instance files and adapted API; full accepted build closure is also bound in parent-review.json."}
    (out / "verified.json").write_text(json.dumps(verified, indent=2) + "\n")
    print(json.dumps({"parameter": parameter, "status": "PASS",
                      "reference_files": len(closure),
                      "paired_exact_checks": independent["paired_exact_checks"]}))


if __name__ == "__main__":
    main()
