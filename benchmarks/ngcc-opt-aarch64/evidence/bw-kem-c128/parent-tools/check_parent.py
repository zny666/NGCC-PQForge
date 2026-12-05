"""Record and bind ordinary parent builds, exact source/flags/API/ABI evidence."""
import json
from pathlib import Path
import subprocess
import sys
from review_samples import sha

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
BASE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume")
CASES = {"cheetah128": ("kem-09", "Cheetah128"), "weaver128": ("kem-39", "WeaverKEM-128"),
         "bwkem128": ("kem-08", "BW_KEM_C128")}


def load(path):
    return json.loads(path.read_text())


def main():
    name = sys.argv[1]
    identity, parameter = CASES[name]
    lane, out = BASE / (name + "-breadth-r03"), HERE / (name + "-parent-build")
    parent = load(HERE / (name + "-parent-review.json"))
    accepted = load(lane / f"candidate/build/{identity}.build.json")
    report = load(out / f"build/{identity}.build.json")
    assert report["build_exit"] == 0 and report["parameters"] == [parameter]
    assert report["inputs_sha256"] == accepted["inputs_sha256"]
    for rel, digest in report["inputs_sha256"].items():
        assert sha(REPO / rel) == sha(Path(report["source_snapshot"]) / rel) == digest
    for rel, digest in parent["patch_outputs_sha256"].items():
        assert sha(REPO / rel) == digest
    flags = {key: report[key].replace(str(REPO), "<PROJECT>")
             for key in ("compile_flags", "cxxflags", "assembly_flags")}
    assert flags == parent["normalized_flags"]
    closure = {}
    directory = out / f"work/{identity}/src/{parameter}"
    reference = REPO / f"vendor/ngcc/{identity}/Implementations/Reference_Implementation/{parameter}"
    for p in directory.rglob("*"):
        if p.is_file() and p.suffix in (".c", ".h", ".inc", ".S"):
            rel = p.relative_to(directory)
            assert sha(p) == sha(reference / rel), str(p)
            closure[str(reference.relative_to(REPO) / rel)] = sha(p)
    assert closure
    for p in (out / "work/api").rglob("*"):
        if p.is_file() and p.suffix in (".c", ".h", ".inc"):
            rel = p.relative_to(out / "work/api")
            assert sha(p) == sha(lane / "candidate/work/api" / rel)
            closure["adapted-api/" + str(rel)] = sha(p)
    module = out / "build/modules" / report["modules"][0]["path"]
    assert sha(module) == report["modules"][0]["sha256"]
    installed, candidate = [Path(parent["libraries"][side]["path"]) for side in ("installed", "candidate")]
    commands = []

    def run(argv, filename):
        with (out / filename).open("wb") as log:
            proc = subprocess.run(argv, stdout=log, stderr=subprocess.STDOUT)
        commands.append({"argv": argv, "exit": proc.returncode, "log": filename, "sha256": sha(out / filename)})
        assert proc.returncode == 0, filename

    run([sys.executable, str(HERE.parent / "run_four_native.py"), sys.executable,
         str(HERE / "parent_kem_api.py"), str(installed), str(module),
         str(out / "public-api.json")], "public-api-output.txt")
    for label, lib in (("parent", module), ("candidate", candidate)):
        run(["nm", "-g", str(lib)], label + "-symbols.txt")
        run(["otool", "-L", str(lib)], label + "-dependencies.txt")
    def symbols(label):
        return sorted(tuple(line.split()[-2:]) for line in (out / (label + "-symbols.txt")).read_text().splitlines()
                      if line.strip())
    def dependencies(label):
        return sorted(line.strip() for line in (out / (label + "-dependencies.txt")).read_text().splitlines()
                      if line.strip() and not line.endswith(":"))
    assert symbols("parent") == symbols("candidate")
    assert dependencies("parent") == dependencies("candidate")
    assert load(out / "public-api.json")["status"] == "PASS"
    verified = {"status": "PASS", "source_inputs_equal_accepted": True, "normal_flags_equal": True,
                "reference_and_adapted_api_sha256": closure, "exports_equal": True,
                "undefined_symbols_equal": True, "native_dependencies_equal": True,
                "build_receipt": {"path": str(out / f"build/{identity}.build.json"),
                                  "sha256": sha(out / f"build/{identity}.build.json")},
                "module": {"path": str(module), "sha256": sha(module)}, "commands": commands}
    (out / "verified.json").write_text(json.dumps(verified, indent=2) + "\n")
    print(json.dumps({"parameter": parameter, "status": "PASS", "reference_files": len(closure)}))


if __name__ == "__main__":
    main()
