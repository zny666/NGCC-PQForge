"""Independently validate PolarLACLight sealed evidence, samples and full bytes."""
import hashlib
import json
from pathlib import Path
import re
from review_api_samples import review, sha

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/polarlaclight-breadth-r06")


def load(path):
    return json.loads(path.read_text())


def main():
    baseline, result = load(HERE / "baseline.json"), load(LANE / "result.json")
    assert result["baseline_head"] == baseline["head"]
    assert result["id"] == "kem-30" and result["parameter"] == "POLARLAC-Light"
    proof, source = load(LANE / "proof-manifest.json"), load(LANE / "source-manifest.json")
    for relative, expected in proof["files"].items():
        assert sha(LANE / relative) == expected, relative
    for item in proof["binaries"].values():
        assert sha(item["path"]) == item["sha256"], item["path"]
    for item in source["files"].values():
        assert sha(LANE / item["snapshot"]) == item["sha256"]
    for item in source["tools_and_external_libraries"].values():
        assert sha(item["resolved"]) == item["sha256"]
    for relative, expected in baseline["reference_hashes"].items():
        assert sha(REPO / relative) == expected
    binding = load(LANE / "FINAL-BINDING.json")
    assert binding["decision"] == result["decision"] == "HOLD"
    for relative, expected in binding["files"].items():
        assert sha(LANE / relative) == expected
    paths = {side: [str(LANE / f"formal-{side}-{i}.json") for i in range(3)]
             for side in ("installed", "candidate")}
    for side in paths:
        lib = result["libraries"][side]
        assert sha(lib["path"]) == lib["sha256"]
        for i, path in enumerate(paths[side]):
            assert (LANE / "raw" / Path(path).name).read_bytes() == Path(path).read_bytes()
            assert load(LANE / f"formal-{side}-{i}.exit.json")["exit"] == 0
            argv = load(LANE / f"formal-{side}-{i}.command.json")["argv"]
            assert argv[1:] == ["speed-cpu", lib["path"], "30", path, "56"]
    timing = review("kem-30", "POLARLAC-Light", paths, ("keygen", "encaps", "decaps"))
    assert timing["parent_timing_gate"] == "HOLD"
    for clock, sides in timing["statistics"].items():
        for side in ("installed", "candidate"):
            for operation, values in sides[side].items():
                for name in ("samples", "mean_us", "median_us", "stdev_us"):
                    assert values[name] == result["performance"]["statistics"][clock][side][operation][name]
        assert sides["e2e_reduction_percent"] == result["performance"]["statistics"][clock]["e2e_reduction_percent"]
    kat = load(LANE / "kat-parity.json")
    kats = [LANE / f"kat-{side}/KAT_KEM_POLARLAC-Light.txt" for side in paths]
    assert kats[0].read_bytes() == kats[1].read_bytes()
    assert sha(kats[0]) == kat["sha256"]
    text = kats[0].read_text()
    counts = {name: len(re.findall(r"(?m)^" + name + r" = ", text))
              for name in ("Count", "PK", "SK", "CT", "SS")}
    assert set(counts.values()) == {100}, counts
    records = load(LANE / "api-full-records.json")
    assert len(records) == 30
    checksums = []
    for record in records:
        sizes = {"pk": 530, "sk": 1570, "ct": 608, "ss": 16,
                 "keygen_drng": 165, "encaps_drng": 165, "decaps_drng": 165}
        assert set(record) == set(sizes)
        for key, size in sizes.items():
            assert len(bytes.fromhex(record[key])) == size
        assert record["encaps_drng"] == record["decaps_drng"]
        value = 14695981039346656037
        for data in (bytes.fromhex(record["pk"]), bytes(range(56)), b"", bytes.fromhex(record["ct"])):
            for byte in len(data).to_bytes(8, "little") + data:
                value = ((value ^ byte) * 1099511628211) & ((1 << 64) - 1)
        checksums.append(f"{value:016x}")
    for side in paths:
        for path in paths[side]:
            assert load(Path(path))["public_case_fnv1a64"] == checksums
    for name in ("direct-api", "oracle-run", "oracle-run-sanitized",
                 "abi-installed", "abi-candidate", "build-candidate", "reference-install"):
        assert load(LANE / (name + ".exit.json"))["exit"] == 0
    for name in ("oracle-run", "oracle-run-sanitized"):
        assert "PASS polynomial_cases=8192 butterfly_cases=294912 main_completed=1" in (LANE / (name + ".stdout")).read_text()
    asm = (LANE / "candidate/project/vendor/ngcc-opt-aarch64/kem-30/asm/butterfly.S").read_text()
    stripped = re.sub(r"/\*.*?\*/|//[^\n]*", "", asm, flags=re.S)
    assert not re.search(r"\b(x18|x19|x20|x21|x22|x23|x24|x25|x26|x27|x28|x29|bl|blr|sp)\b", stripped)
    assert not re.search(r"\b[vqds](?:8|9|1[0-5])\b", stripped)
    timing.update({
        "decision": "HOLD", "baseline_HEAD": baseline["head"],
        "parent_evidence_gate": "PASS", "parent_source_gate": "PASS",
        "parent_correctness_gate": "PENDING_NATIVE_PARENT",
        "result_sha256": sha(LANE / "result.json"),
        "manifest_count": len(proof["files"]), "source_count": len(source["files"]),
        "libraries": result["libraries"], "kat_records_per_side": 100,
        "kat_sha256": kat["sha256"], "kat_scope": "Full generated parity; no official vectors compared.",
        "full_output_checksum_binding": "PASS: reconstructed length-prefixed FNV from actual pk/message/empty sig/ct",
        "source_review": "Only disjoint signed wrapping NTT/INTT butterfly arithmetic replaced; zero stack/calls, caller-saved registers, original constants/pointwise/API retained.",
        "limitations": result["limitations"],
    })
    (HERE / "polarlaclight-parent-review.json").write_text(json.dumps(timing, indent=2) + "\n")
    print(json.dumps({"decision": "HOLD", "proof_files": len(proof["files"]),
                      "source_files": len(source["files"]), "kat_counts": counts,
                      "wall": timing["statistics"]["wall"]["e2e_reduction_percent"]}))


if __name__ == "__main__":
    main()
