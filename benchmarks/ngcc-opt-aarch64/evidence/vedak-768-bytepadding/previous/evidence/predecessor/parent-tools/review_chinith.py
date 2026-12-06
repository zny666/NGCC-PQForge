"""Independently bind sealed bytes, field substitution and all formal samples."""
import hashlib
import json
import math
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r06"))
from review_api_samples import review, sha
from review_signatures import patch_outputs

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/chinith128f-breadth-r07")

def load(path):
    return json.loads(path.read_bytes())

def main():
    result, baseline = load(LANE / "result.json"), load(HERE / "baseline.json")
    assert result["baseline_head"] == baseline["head"]
    assert result["decision"] == "PROMOTE" and result["id"] == "sign-05"
    parameter = result["parameter"]
    binding = load(LANE / "FINAL-BINDING.json")
    assert binding["decision"] == "PROMOTE" and binding["sealed"]
    for rel, expected in binding["files"].items():
        assert sha(LANE / rel) == expected, rel
    proof, source = load(LANE / "proof-manifest.json"), load(LANE / "source-manifest.json")
    for rel, expected in proof["files"].items():
        assert sha(LANE / rel) == expected, rel
    for rel, item in source["files"].items():
        assert sha(LANE / item["snapshot"]) == item["sha256"], rel
        if Path(rel).is_absolute() and Path(rel).exists():
            assert sha(rel) == item["sha256"], rel
    for item in source["tools"].values():
        assert sha(item["resolved"]) == item["sha256"]
    for rel, expected in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == expected, rel
    accepted_path = LANE / "candidate/build/sign-05.build.json"
    accepted = load(accepted_path)
    assert accepted["parameters"] == [parameter] and accepted["build_exit"] == 0
    outputs = patch_outputs(LANE / "promotion.patch")
    assert set(outputs) == set(accepted["inputs_sha256"])
    for rel, data in outputs.items():
        expected = accepted["inputs_sha256"][rel]
        assert hashlib.sha256(data).hexdigest() == expected, rel
        assert sha(Path(accepted["source_snapshot"]) / rel) == expected
        assert sha(LANE / "candidate/project" / rel) == expected
    root = REPO / "vendor/ngcc/sign-05/Implementations/Reference_Implementation" / parameter
    fields = next(v for k, v in outputs.items() if k.endswith("/fields.c"))
    original = (root / "fields.c").read_text()
    needle = "bf8_t bf8_inv_sm4(bf8_t in)"
    assert original.count(needle) == 1
    assert fields.decode() == original.replace(needle, "bf8_t pqf_reference_bf8_inv_sm4(bf8_t in)")
    for rel, data in outputs.items():
        if rel.endswith(".h"):
            assert data == (root / Path(rel).name).read_bytes(), rel
    config = json.loads(next(v for k, v in outputs.items() if k.endswith("implementation.json")))
    assert config == dict(schema=1, id="sign-05", parameters=[parameter],
        assembly=["asm/inverse_sm4.S"], overrides={parameter: {"replace": {
            parameter + "/fields.c": "glue/" + parameter + "/fields.c"}}})
    asm = next(v for k, v in outputs.items() if k.endswith(".S")).decode()
    stripped = re.sub(r"//[^\n]*", "", asm)
    assert set(re.findall(r"\b[wx](\d+)\b", stripped)) <= {"0", "1", "2", "3", "4", "5", "12", "13", "14"}
    assert not re.search(r"\b(sp|bl|blr|ldr|str|ldp|stp)\b", stripped)
    assert "mov w4, #0xf5" in asm and "mov w5, #0xf5" in asm and ".rept 7" in asm
    assert "bf8_modulus_sm4" in original
    libraries = source["libraries"]
    for side, item in libraries.items():
        assert sha(item["path"]) == item["sha256"] == binding["libraries"][side]
    install = load(LANE / "install-receipt.json")
    assert install["exact"] and sha(install["built"]) == sha(install["installed"]) == install["sha256"]
    paths = {side: [] for side in libraries}
    for side in paths:
        for i in range(3):
            path = LANE / f"formal-{side}-{i}.json"
            assert load(path.with_suffix(".exit.json"))["exit"] == 0
            argv = load(path.with_suffix(".command.json"))["argv"]
            assert argv == [str(LANE / "timing-runner"), "speed-cpu", libraries[side]["path"], "30", str(path), "56"]
            paths[side].append(str(path))
    timing = review("sign-05", parameter, paths, ("keygen", "sign", "verify"))
    assert timing["parent_timing_gate"] == "PASS"
    for clock in ("wall", "cpu"):
        for stat in ("mean", "median"):
            assert math.isclose(timing["statistics"][clock]["e2e_reduction_percent"][stat],
                result["reduction_percent"][clock][stat], abs_tol=1e-11)
    kat_paths = [LANE / f"kat-{side}/KAT_SIG_{parameter}.txt" for side in paths]
    assert kat_paths[0].read_bytes() == kat_paths[1].read_bytes()
    kat = load(LANE / "kat-parity.json")
    assert sha(kat_paths[0]) == kat["sha256"]
    counts = {k: len(re.findall(r"(?m)^" + k + " = ", kat_paths[0].read_text())) for k in ("Count", "PK", "SK", "Sn")}
    assert set(counts.values()) == {100}, counts
    assert sha(LANE / "api-installed.bin") == sha(LANE / "api-candidate.bin") == result["correctness"]["api_binary_sha256"]
    for name in ("api-parity", "oracle", "oracle-sanitized"):
        assert load(LANE / (name + ".exit.json"))["exit"] == 0
        assert (LANE / (name + ".stdout")).read_text().startswith("PASS")
    timing.update(decision="PROMOTE", baseline_HEAD=baseline["head"],
        parent_source_gate="PASS", parent_evidence_gate="PASS", parent_correctness_gate="PENDING_NATIVE_PARENT",
        libraries=libraries, accepted_build_path=str(accepted_path),
        accepted_overlay_sha256=accepted["inputs_sha256"], patch_outputs_sha256=accepted["inputs_sha256"],
        manifest_count=len(proof["files"]), source_count=len(source["files"]),
        result_sha256=sha(LANE / "result.json"), kat_records_per_side=100, kat_sha256=kat["sha256"],
        source_review="Exact original fields text except inverse symbol rename; exact original header bytes; GF256 polynomial0x1f5 fixed inverse chain; memory-free caller-saved leaf.",
        kat_scope="100 complete generated KAT records per side; official vectors not compared.",
        limitations=result["limitations"])
    (HERE / "chinith128f-parent-review.json").write_text(json.dumps(timing, indent=2) + "\n")
    print(json.dumps(dict(status="PASS", artifacts=len(proof["files"]),
        source_files=len(source["files"]), wall=timing["statistics"]["wall"]["e2e_reduction_percent"])))

if __name__ == "__main__":
    main()
