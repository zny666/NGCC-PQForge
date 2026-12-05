"""Independent BW source, sealing, generated vectors and complete sample review."""
import hashlib
import json
from pathlib import Path
import sys
from review_samples import review, sha

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/bwkem128-breadth-r03")
sys.path.append(str(HERE.parent / "breadth-next"))
from review_three import patch_outputs


def load(path):
    return json.loads(path.read_text())


def main():
    baseline, result = load(HERE / "baseline.json"), load(LANE / "result.json")
    assert result["status"] == "PROMOTE" and result["baseline_head"] == baseline["head"]
    proof = load(LANE / "proof-manifest.json")
    assert sha(LANE / "proof-manifest.json") == result["proof_manifest"]["sha256"]
    assert sha(LANE / "promotion.patch") == result["promotion_patch"]["sha256"]
    checked = 0
    for group in ("artifact_hashes", "harness_sources", "validation_sources"):
        for rel, digest in proof[group].items():
            assert sha(LANE / rel) == digest, rel
            checked += 1
    modules = {}
    for side in ("installed", "candidate"):
        root = LANE / side / "project"
        for rel, digest in proof["sources"][side].items():
            assert sha(root / rel) == digest
            if side == "installed":
                assert sha(REPO / rel) == digest
            checked += 1
        for original, digest in proof["dependencies"][side].items():
            assert sha(LANE / "dependency-snapshot" / original.lstrip("/")) == digest
            assert sha(Path(original)) == digest
            checked += 1
        entry = result["libraries"][side]
        report = load(LANE / entry["build_receipt"])
        assert report["build_exit"] == 0 and report["parameters"] == ["BW_KEM_C128"]
        assert "-j1" in report["command"] and "-O2" in report["compile_flags"]
        for rel, digest in report["inputs_sha256"].items():
            assert sha(root / rel) == sha(Path(report["source_snapshot"]) / rel) == digest
        flags = {key: report[key].replace(str(root), "<PROJECT>")
                 for key in ("compile_flags", "cxxflags", "assembly_flags")}
        assert flags == proof["normalized_flags"][side]
        module = LANE / entry["lane_path"]
        assert sha(module) == entry["sha256"] == report["modules"][0]["sha256"]
        modules[side] = {"path": str(module), "sha256": sha(module)}
        for batch in range(3):
            prefix = LANE / f"formal-{side}-{batch}"
            assert load(prefix.with_suffix(".exit.json"))["exit"] == 0
            assert load(prefix.with_suffix(".command.json"))["argv"] == [
                str(LANE / "timing-runner"), "speed-cpu", str(module), "30",
                str(prefix.with_suffix(".json")), "56"]
        for group in ("exports", "undefined", "dependencies"):
            suffix = "candidate" if side == "candidate" else "installed"
            assert load(LANE / f"{group}-{suffix}.exit.json")["exit"] == 0
    assert proof["normalized_flags"]["installed"] == proof["normalized_flags"]["candidate"]
    for group in ("exports", "undefined", "dependencies"):
        def symbols(side):
            return sorted(tuple(line.split()[-2:]) if group == "exports" else line.strip()
                          for line in (LANE / f"{group}-{side}.stdout").read_text().splitlines()
                          if line.strip() and not line.endswith(":"))
        assert symbols("installed") == symbols("candidate")
    outputs = patch_outputs((LANE / "promotion.patch").read_text())
    assert set(outputs) == set(proof["promotion"]["files"])
    for rel, text in outputs.items():
        assert (LANE / "candidate/project" / rel).read_text() == text
    config = "vendor/ngcc-opt-aarch64/kem-08/implementation.json"
    before, after = load(REPO / config), load(LANE / "candidate/project" / config)
    before["overrides"]["BW_KEM_C128"]["replace"]["src/BW_KEM_C128/ntt.c"] = "glue/BW_KEM_C128/ntt.c"
    assert before == after
    kat = LANE / "kat-installed/KAT_KEM_BW_KEM_C128.txt"
    assert kat.read_bytes() == (LANE / "kat-candidate/KAT_KEM_BW_KEM_C128.txt").read_bytes()
    assert kat.read_text().count("Count = ") == 100 and sha(kat) == proof["kat"]["sha256"]
    for label in ("api-r1", "oracle-extended", "oracle-extended-san"):
        assert load(LANE / (label + ".exit.json"))["exit"] == 0
        assert (LANE / (label + ".stdout")).read_text().startswith("PASS ")
    independent = load(HERE / "bwkem128-independent-api.json")
    assert independent["status"] == "PASS" and independent["paired_exact_checks"] == 90
    assert independent["libraries"] == [modules[side] for side in ("installed", "candidate")]
    summary = review("kem-08", "BW_KEM_C128", {
        side: [str(LANE / f"formal-{side}-{i}.json") for i in range(3)]
        for side in ("installed", "candidate")})
    assert summary["parent_timing_gate"] == "PASS"
    summary.update({
        "baseline_HEAD": baseline["head"], "parent_source_gate": "PASS",
        "parent_correctness_gate": "PASS", "result_sha256": sha(LANE / "result.json"),
        "verified_identities": checked, "libraries": modules,
        "normalized_flags": proof["normalized_flags"]["candidate"],
        "kat_records_per_side": 100, "kat_sha256": sha(kat),
        "kat_scope": "Full installed/candidate generated KAT file parity, no official submitted vector comparison.",
        "patch_outputs_sha256": {rel: hashlib.sha256(text.encode()).hexdigest() for rel, text in outputs.items()},
        "source_review": "Eight-lane signed Montgomery correction and wrapping butterflies match scalar int16 semantics. Barrett rounding uses widened products and arithmetic shift26. Vector stages len>=8 and final scaling; small stages scalar. Twiddles and sequential basemul alias semantics preserved. Parameter-only mapping.",
        "independent_api_sha256": sha(HERE / "bwkem128-independent-api.json")})
    (HERE / "bwkem128-parent-review.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "identities": checked,
                      "wall": summary["statistics"]["wall"]["e2e_reduction_percent"],
                      "cpu": summary["statistics"]["cpu"]["e2e_reduction_percent"]}))


if __name__ == "__main__":
    main()
