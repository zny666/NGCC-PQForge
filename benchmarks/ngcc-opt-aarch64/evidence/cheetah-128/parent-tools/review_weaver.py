"""Parent inspection of Weaver NTT proof and all measured complete API samples."""
import json
from pathlib import Path
import sys
from review_samples import review, sha

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/weaver128-breadth-r03")
sys.path.append(str(HERE.parent / "breadth-next"))
from review_three import patch_outputs


def load(path):
    return json.loads(path.read_text())


def main():
    baseline, result = load(HERE / "baseline.json"), load(LANE / "result.json")
    assert result["status"] == "PROMOTE" and result["baseline_head"] == baseline["head"]
    checked = {}

    def walk(value, project=None):
        if isinstance(value, dict):
            if "path" in value and "sha256" in value:
                path = Path(value["path"])
                if not path.is_absolute():
                    path = LANE / project / "project" / path if project else LANE / path
                assert sha(path) == value["sha256"], str(path)
                if "bytes" in value:
                    assert path.stat().st_size == value["bytes"]
                checked[str(path)] = value["sha256"]
            if "original_path" in value and "snapshot" in value:
                assert sha(Path(value["original_path"])) == value["snapshot"]["sha256"]
            for key, child in value.items():
                side = ("installed" if key == "promotion_preimages" else
                        "candidate" if key == "promotion_postimages" else project)
                walk(child, side)
        elif isinstance(value, list):
            for child in value:
                walk(child, project)

    for name in ("result.json", "source-proof-manifest.json", "proof-manifest.json"):
        walk(load(LANE / name))
    for rel, digest in load(LANE / "handoff-manifest.json")["sealed_artifacts"].items():
        assert sha(LANE / rel) == digest
    source = load(LANE / "source-proof-manifest.json")
    assert source["baseline_head"] == baseline["head"] and source["normalized_flags_equal"]
    for rel, digest in baseline["source_hashes"].items():
        if "/kem-39/" in rel or "/_shared/" in rel:
            assert sha(REPO / rel) == digest
    outputs = patch_outputs((LANE / "promotion.patch").read_text())
    assert set(outputs) == set(source["scope"])
    for rel, content in outputs.items():
        assert (LANE / "candidate/project" / rel).read_text() == content
    config = "vendor/ngcc-opt-aarch64/kem-39/implementation.json"
    before, after = load(REPO / config), load(LANE / "candidate/project" / config)
    before["overrides"]["WeaverKEM-128"]["replace"]["ntt.c"] = "ntt128.c"
    assert before == after
    flags, modules = {}, {}
    for side, entry in source["source"].items():
        root = LANE / side / "project"
        report = load(LANE / entry["build_receipt"]["path"])
        assert report["build_exit"] == 0 and report["parameters"] == ["WeaverKEM-128"]
        assert "-j1" in report["command"] and "-O2" in report["compile_flags"]
        assert "-O3" not in report["compile_flags"]
        for rel, digest in report["inputs_sha256"].items():
            assert sha(root / rel) == sha(Path(report["source_snapshot"]) / rel) == digest
            if side == "installed":
                assert sha(REPO / rel) == digest
        flags[side] = {key: report[key].replace(str(root), "<PROJECT>")
                       for key in ("compile_flags", "cxxflags", "assembly_flags")}
        expected = {key: value.replace("$PROJECT", "<PROJECT>")
                    for key, value in entry["normalized_flags"].items()}
        assert flags[side] == expected
        module = LANE / entry["module"]["path"]
        assert sha(module) == entry["module"]["sha256"] == report["modules"][0]["sha256"]
        modules[side] = {"path": str(module), "sha256": sha(module)}
        for batch in range(3):
            prefix = LANE / f"formal-{side}-{batch}"
            assert load(prefix.with_suffix(".exit.json"))["exit"] == 0
            assert load(prefix.with_suffix(".command.json"))["argv"] == [
                str(LANE / "timing-runner"), "speed-cpu", str(module), "30",
                str(prefix.with_suffix(".json")), "56"]
    assert flags["installed"] == flags["candidate"]
    for kind in ("exports", "imports", "dependencies"):
        def symbols(side):
            lines = (LANE / f"{kind}-{side}.log").read_text().splitlines()
            return sorted(tuple(line.split()[-2:]) if kind == "exports" else line.strip()
                          for line in lines if line.strip() and not line.endswith(":"))
        assert symbols("installed") == symbols("candidate")
    kat = LANE / "kat-installed/KAT_KEM_WeaverKEM-128.txt"
    assert kat.read_bytes() == (LANE / "kat-candidate/KAT_KEM_WeaverKEM-128.txt").read_bytes()
    assert kat.read_text().count("Count = ") == 100
    correct = load(LANE / "correctness.json")
    assert correct["complete_generated_kat_exact"] and correct["arithmetic_cases_per_run"] == 8720
    independent = load(HERE / "weaver128-independent-api.json")
    assert independent["status"] == "PASS" and independent["paired_exact_checks"] == 90
    assert independent["libraries"] == [modules[side] for side in ("installed", "candidate")]
    paths = {side: [str(LANE / f"formal-{side}-{batch}.json") for batch in range(3)]
             for side in ("installed", "candidate")}
    summary = review("kem-39", "WeaverKEM-128", paths)
    assert summary["parent_timing_gate"] == "PASS"
    summary.update({
        "baseline_HEAD": baseline["head"], "parent_source_gate": "PASS",
        "parent_correctness_gate": "PASS", "result_sha256": sha(LANE / "result.json"),
        "verified_identities": len(checked), "libraries": modules, "normalized_flags": flags["candidate"],
        "kat_records_per_side": 100, "kat_sha256": sha(kat),
        "kat_scope": "Full installed/candidate generated KAT file parity, no official submitted vector comparison.",
        "patch_outputs_sha256": {rel: __import__("hashlib").sha256(text.encode()).hexdigest()
                                for rel, text in outputs.items()},
        "source_review": "Signed low-half multiply with QINV=-3327, widened signed product minus t*3329, then high-half quotient equals installed Montgomery. Eight-lane wrapping add/sub preserve int16 butterfly outputs. Vector stages 64/32/16/8 and scalar 4/2/1 consume identical zeta schedule. Inverse/tables/basemul remain included reference bytes; only WeaverKEM-128 mapping changes.",
        "independent_api_sha256": sha(HERE / "weaver128-independent-api.json")})
    (HERE / "weaver128-parent-review.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "identities": len(checked),
                      "wall": summary["statistics"]["wall"]["e2e_reduction_percent"],
                      "cpu": summary["statistics"]["cpu"]["e2e_reduction_percent"]}))


if __name__ == "__main__":
    main()
