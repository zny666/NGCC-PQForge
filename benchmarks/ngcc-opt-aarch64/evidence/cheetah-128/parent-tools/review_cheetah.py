"""Independent sealed Cheetah source, command, KAT and sample acceptance."""
import json
from pathlib import Path
import sys
from review_samples import review, sha

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/cheetah128-breadth-r03")
sys.path.append(str(HERE.parent / "breadth-next"))
from review_three import patch_outputs


def load(path):
    return json.loads(path.read_text())


def main():
    baseline = load(HERE / "baseline.json")
    result = load(LANE / "result.json")
    assert result["baseline_head"] == baseline["head"] and result["status"] == "PROMOTE"
    binding = load(LANE / "FINAL-BINDING.json")
    assert binding["status"] == "SEALED" and binding["baseline_head"] == baseline["head"]
    for key, name in (("proof_manifest_sha256", "proof-manifest.json"),
                      ("result_sha256", "result.json"), ("patch_sha256", "promotion.patch")):
        assert sha(LANE / name) == binding[key]
    proof = load(LANE / "proof-manifest.json")
    for rel, entry in proof["files"].items():
        path = LANE / rel
        assert path.stat().st_size == entry["bytes"] and sha(path) == entry["sha256"], rel
    assert len(proof["files"]) == binding["verified_artifacts"]
    sources = load(LANE / "source-manifest.json")
    assert sources["baseline_head"] == baseline["head"]
    for rel, digest in sources["references_sha256"].items():
        assert sha(REPO / rel) == digest
        assert sha(LANE / "installed/project" / rel) == digest
        assert sha(LANE / "candidate/project" / rel) == digest
    for rel, digest in sources["external_dependencies"].items():
        assert sha(Path(rel)) == digest
    for section in ("kat_sources", "timing_source"):
        for rel, digest in sources["harness"][section].items():
            assert sha(LANE / rel) == digest
    assert sha(LANE / "timing-runner") == sources["harness"]["runner_sha256"]
    outputs = patch_outputs((LANE / "promotion.patch").read_text())
    assert set(outputs) == set(result["changed_paths"])
    for rel, content in outputs.items():
        assert (LANE / "candidate/project" / rel).read_text() == content
    old_config = load(REPO / "vendor/ngcc-opt-aarch64/kem-09/implementation.json")
    new_config = load(LANE / "candidate/project/vendor/ngcc-opt-aarch64/kem-09/implementation.json")
    old_config["overrides"]["Cheetah128"]["replace"]["src/Cheetah128/poly.c"] = "glue/Cheetah128/poly.c"
    assert old_config == new_config
    assert "ETA 5" in (REPO / "vendor/ngcc/kem-09/Implementations/Reference_Implementation/Cheetah128/params.h").read_text()
    flags, modules = {}, {}
    for side, entry in sources["sides"].items():
        for rel, info in entry["source_closure"].items():
            assert sha(LANE / rel) == sha(LANE / info["snapshot"]) == info["sha256"]
        root = LANE / side / "project"
        report = load(LANE / entry["build_receipt"])
        assert report["build_exit"] == 0 and report["parameters"] == ["Cheetah128"]
        assert "-j1" in report["command"] and "-O2" in report["compile_flags"]
        assert "-O3" not in report["compile_flags"]
        for rel, digest in report["inputs_sha256"].items():
            assert sha(root / rel) == sha(Path(report["source_snapshot"]) / rel) == digest
            if side == "installed":
                assert sha(REPO / rel) == digest
        flags[side] = {key: report[key].replace(str(root), "<PROJECT>")
                       for key in ("compile_flags", "cxxflags", "assembly_flags")}
        assert flags[side] == entry["normalized_flags"]
        module = LANE / entry["library"]
        assert sha(module) == entry["library_sha256"] == report["modules"][0]["sha256"]
        modules[side] = {"path": str(module), "sha256": sha(module)}
        for batch in range(3):
            prefix = LANE / f"formal-{side}-{batch}"
            command, receipt = load(prefix.with_suffix(".command.json")), load(prefix.with_suffix(".exit.json"))
            assert receipt["exit"] == 0
            assert command["argv"] == [str(LANE / "timing-runner"), "speed-cpu",
                                       str(module), "30", str(prefix.with_suffix(".json")), "56"]
    assert flags["installed"] == flags["candidate"]
    for receipt in LANE.glob("*.exit.json"):
        rc = load(receipt)["exit"]
        assert rc == 0 or (receipt.name in ("kat-installed.exit.json", "kat-candidate.exit.json") and rc == 2)
    kat = LANE / "kat-installed/KAT_KEM_Cheetah128.txt"
    assert kat.read_bytes() == (LANE / "kat-candidate/KAT_KEM_Cheetah128.txt").read_bytes()
    assert kat.read_text().count("Count = ") == 100
    for kind in ("exports", "imports"):
        symbols = lambda side: sorted(tuple(line.split()[-2:]) if kind == "exports" else line.strip() for line in
            (LANE / f"{kind}-{side}.log").read_text().splitlines() if line.strip())
        assert symbols("installed") == symbols("candidate")
    assert load(LANE / "correctness.json")["status"] == "PASS"
    independent = load(HERE / "cheetah128-independent-api.json")
    assert independent["status"] == "PASS" and independent["paired_exact_checks"] == 90
    assert independent["libraries"] == [modules[side] for side in ("installed", "candidate")]
    files = {side: [str(LANE / f"formal-{side}-{batch}.json") for batch in range(3)]
             for side in ("installed", "candidate")}
    summary = review("kem-09", "Cheetah128", files)
    assert summary["parent_timing_gate"] == "PASS"
    for filename, digest in result["raw_files_sha256"].items():
        assert sha(LANE / filename) == digest
    summary.update({
        "baseline_HEAD": baseline["head"], "parent_source_gate": "PASS",
        "parent_correctness_gate": "PASS", "result_sha256": sha(LANE / "result.json"),
        "manifest_count": len(proof["files"]), "libraries": modules, "normalized_flags": flags["candidate"],
        "kat_records_per_side": 100, "kat_sha256": sha(kat),
        "kat_scope": "Full installed/candidate generated KAT file parity, no official submitted vector comparison.",
        "patch_outputs_sha256": {rel: __import__("hashlib").sha256(text.encode()).hexdigest()
                                for rel, text in outputs.items()},
        "source_review": "ETA=5: each coefficient consumes exactly ten LSB-first bits. Two byte reads cover all four possible bit offsets (0,2,4,6); each output follows its reads, preserving sequential overlap behavior. The frozen reference body remains included with the old sampler hidden. Mapping changes only Cheetah128.",
        "independent_api_sha256": sha(HERE / "cheetah128-independent-api.json")})
    (HERE / "cheetah128-parent-review.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "artifacts": len(proof["files"]),
                      "wall": summary["statistics"]["wall"]["e2e_reduction_percent"],
                      "cpu": summary["statistics"]["cpu"]["e2e_reduction_percent"]}))


if __name__ == "__main__":
    main()
