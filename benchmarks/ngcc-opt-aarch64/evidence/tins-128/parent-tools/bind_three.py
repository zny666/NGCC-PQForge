"""Bind reviewed candidate sources and parent-built API/ABI evidence."""
import json
from pathlib import Path
from review_samples import sha
from review_three import CASES, locations

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
BASE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume")


def load(p):
    return json.loads(p.read_text())


def symbols(p, undefined):
    return sorted(line.split()[-1] for line in p.read_text().splitlines()
                  if line.strip() and ((" U " in line) == undefined))


def main():
    baseline = load(HERE / "baseline.json")
    for rel, digest in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == digest
    for name, identity, parameter, _ in CASES:
        lane = BASE / (name + "-breadth-r02")
        out = HERE / (name + "-parent-build")
        accepted_root, accepted_build, _ = locations(lane, name, "candidate", identity)
        report = load(out / f"build/{identity}.build.json")
        accepted = load(accepted_build / f"{identity}.build.json")
        assert report["build_exit"] == 0 and report["parameters"] == [parameter]
        assert report["inputs_sha256"].keys() == accepted["inputs_sha256"].keys()
        guard_difference = {}
        for rel, digest in report["inputs_sha256"].items():
            assert sha(REPO / rel) == digest
            assert sha(Path(report["source_snapshot"]) / rel) == digest
            old_digest = accepted["inputs_sha256"][rel]
            if old_digest != digest:
                assert name == "greatwall128f" and rel.endswith("implementation.json"), rel
                old_config, new_config = load(accepted_root / rel), load(REPO / rel)
                old_config["required_features"].append("FEAT_AES")
                assert old_config == new_config
                guard_difference = {"path": rel, "accepted_sha256": old_digest,
                                    "parent_sha256": digest, "change": "Add FEAT_AES host admission guard"}
        flags = {key: report[key].replace(str(REPO), "<PROJECT>")
                 for key in ("compile_flags", "cxxflags", "assembly_flags")}
        expected_flags = {key: accepted[key].replace(str(accepted_root), "<PROJECT>") for key in flags}
        assert flags == expected_flags
        # Exact reference closure: all local parameter and copied API sources.
        reference_closure = {}
        directory = out / f"work/{identity}/src/{parameter}"
        reference = REPO / f"vendor/ngcc/{identity}/Implementations/Reference_Implementation/{parameter}"
        for p in directory.rglob("*"):
            if p.is_file() and p.suffix in (".c", ".h", ".inc", ".S"):
                rel = p.relative_to(directory)
                assert sha(p) == sha(reference / rel), str(p)
                reference_closure[str(Path("vendor/ngcc") / identity / "Implementations/Reference_Implementation" / parameter / rel)] = sha(p)
        assert reference_closure
        for p in (out / "work/api").rglob("*"):
            if p.is_file() and p.suffix in (".c", ".h", ".inc"):
                rel = p.relative_to(out / "work/api")
                accepted_api = (lane / ("work-candidate/api" if name == "lynxer160f" else "candidate/work/api")) / rel
                assert sha(p) == sha(accepted_api), str(p)
                reference_closure["adapted-api/" + str(rel)] = sha(p)
        assert symbols(out / "symbols.txt", False) == sorted(
            line.split()[-1] for line in (lane / "exports-candidate.log").read_text().splitlines() if line.strip())
        dependency_source = lane / ("dependencies-candidate.log" if name == "greatwall128f" else "imports-candidate.log")
        dep = lambda p: sorted(line.strip() for line in p.read_text().splitlines() if line.strip() and not line.endswith(":"))
        assert dep(out / "dependencies.txt") == dep(dependency_source)
        if name == "greatwall128f":
            assert symbols(out / "symbols.txt", True) == sorted((lane / "imports-candidate.log").read_text().splitlines())
            assert load(out / "correctness.json")["pass"] is True
        elif name == "lynxer160f":
            assert load(out / "public-api.txt")["status"] == "pass"
            assert load(out / "kernel-oracle.txt")["oracle_cases"] == 26605
        else:
            assert "cases=6 cross-verifications=12 rejection_checks=58 canaries=PASS" in (out / "public-api.txt").read_text()
        commands = load(out / "commands.json")
        for rec in commands:
            assert rec["exit"] == 0
            rec["log_sha256"] = sha(out / rec["log"])
        module = out / "build/modules" / report["modules"][0]["path"]
        assert sha(module) == report["modules"][0]["sha256"]
        verified = {
            "status": "PASS", "source_inputs_equal_accepted": True,
            "feature_guard_difference": guard_difference, "normal_flags_equal": True,
            "reference_and_adapted_api_sha256": reference_closure,
            "exports_equal": True, "native_dependencies_equal": True,
            "undefined_symbols_sha256": __import__("hashlib").sha256(
                "\n".join(symbols(out / "symbols.txt", True)).encode()).hexdigest(),
            "build_receipt": {"path": str(out / f"build/{identity}.build.json"),
                              "sha256": sha(out / f"build/{identity}.build.json")},
            "module": {"path": str(module), "sha256": sha(module)},
            "commands": commands,
        }
        (out / "verified.json").write_text(json.dumps(verified, indent=2) + "\n")
        print(json.dumps({"parameter": parameter, "status": "PASS", "reference_files": len(reference_closure)}))


if __name__ == "__main__":
    main()
