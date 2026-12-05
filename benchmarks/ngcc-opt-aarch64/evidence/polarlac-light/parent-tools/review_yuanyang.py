"""Parent review of YuanYang sealed arithmetic/source and full KAT claims."""
import hashlib
import json
import math
from pathlib import Path
import re
from review_api_samples import review, sha
from review_signatures import patch_outputs, tokens

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/yuanyang512-breadth-r06")


def load(path):
    return json.loads(path.read_text())


def canonical(text):
    return "".join(line.rstrip("\r \t") + "\n" for line in text.split("\n") if line.rstrip("\r \t")).encode()


def main():
    baseline, result = load(HERE / "baseline.json"), load(LANE / "result.json")
    assert result["head"] == baseline["head"] and result["id"] == "kem-40"
    assert result["parameter"] == "yuanyang-512" and result["status"] == "PROMOTE"
    proof, source = load(LANE / "proof-manifest.json"), load(LANE / "source-manifest.json")
    for manifest in (proof, source):
        for relative, expected in manifest["files"].items():
            assert sha(LANE / relative) == expected, relative
    seal = load(LANE / "FINAL-BINDING.json")
    for field, path in (("source_manifest_sha256", "source-manifest.json"),
                        ("proof_manifest_sha256", "proof-manifest.json"),
                        ("result_sha256", "result.json"), ("patch_sha256", "promotion.patch")):
        assert seal[field] == sha(LANE / path)
    for relative, expected in baseline["reference_hashes"].items():
        assert sha(REPO / relative) == expected
    audit = load(LANE / "dependency-audit.json")
    for item in audit["tool_sdk_external_identities"].values():
        if isinstance(item, dict) and "path" in item and item.get("sha256"):
            assert sha(item["path"]) == item["sha256"]
    paths = {side: [str(LANE / f"formal-{side}-{i}.json") for i in range(3)]
             for side in ("installed", "candidate")}
    libraries = result["timing"]["libraries"]
    for side, filenames in paths.items():
        lib = libraries[side]
        assert sha(lib["path"]) == lib["sha256"] == seal["libraries"][side]["sha256"]
        for i, filename in enumerate(filenames):
            assert load(LANE / f"raw/formal-{side}-{i}.exit.json")["exit"] == 0
            assert load(LANE / f"raw/formal-{side}-{i}.command.json")["argv"][1:] == [
                "speed-cpu", lib["path"], "30", filename, "56"]
            assert sha(LANE / "raw" / Path(filename).name) == sha(filename)
    timing = review("kem-40", "yuanyang-512", paths, ("keygen", "encaps", "decaps"),
                    metadata_instance="YuanYang-KEM")
    assert timing["parent_timing_gate"] == "PASS"
    for clock, sides in timing["statistics"].items():
        for side in ("installed", "candidate"):
            for op, values in sides[side].items():
                for field, value in values.items():
                    assert math.isclose(value, result["timing"]["statistics"][clock][side][op][field], abs_tol=1e-11)
        for field, value in sides["e2e_reduction_percent"].items():
            assert math.isclose(value, result["timing"]["statistics"][clock]["e2e_reduction_percent"][field], abs_tol=1e-11)
    kats = [LANE / f"kat-{side}/KAT_KEM_YuanYang-KEM.txt" for side in paths]
    assert kats[0].read_bytes() == kats[1].read_bytes()
    kat = result["kat"]
    assert sha(kats[0]) == kat["sha256"]
    text = kats[0].read_text()
    counts = {key: len(re.findall(r"(?m)^" + key + r" = ", text))
              for key in ("Count", "PK", "SK", "CT", "SS")}
    assert set(counts.values()) == {100}, counts
    assert hashlib.sha256(canonical(text)).hexdigest() == kat["canonical_sha256"]
    first10 = text.split("Count = 10\n")[0]
    expected = [line.split() for line in (REPO / "vendor/ngcc/kem-40/kat.sha256").read_text().splitlines()
                if "yuanyang-512/KAT_KEM_yuanyang-512.txt" in line]
    assert len(expected) == 1 and expected[0][1] == "strict"
    assert hashlib.sha256(canonical(first10)).hexdigest() == expected[0][0] == kat["official_expected_sha256"]
    outputs = patch_outputs(LANE / "promotion.patch")
    build = load(LANE / "candidate/build/kem-40.build.json")
    assert set(outputs) == set(build["inputs_sha256"])
    for relative, content in outputs.items():
        assert hashlib.sha256(content).hexdigest() == sha(Path(build["source_snapshot"]) / relative) == build["inputs_sha256"][relative]
    reference = (REPO / "vendor/ngcc/kem-40/Implementations/Reference_Implementation/yuanyang-512/ntt.c").read_text()
    updated = next(c.decode() for r, c in outputs.items() if r.endswith("/ntt.c"))
    updated = updated.replace("extern void yy512_forward4(uint32_t *, uint32_t *, unsigned long, uint32_t);", "")
    updated = re.sub(r"\s*if \(ht >= 4\) \{\s*\\\n\s*yy512_forward4\(a \+ j1, a \+ j2, ht, s\);\s*\\\n\s*\} else \{\s*\\\n", "\n", updated)
    updated = re.sub(r"(\s*}\s*\\\n)\s*}\s*\\\n(\s*}\s*\\\n\s*} while \(0\))", r"\1\2", updated, count=1)
    assert tokens(updated) == tokens(reference)
    asm = next(c.decode() for r, c in outputs.items() if r.endswith(".S"))
    stripped = re.sub(r"/\*.*?\*/|//[^\n]*", "", asm, flags=re.S)
    assert not re.search(r"\b(x18|x19|x20|x21|x22|x23|x24|x25|x26|x27|x28|x29|bl|blr|sp)\b", stripped)
    assert not re.search(r"\b[vqds](?:8|9|1[0-5])\b", stripped)
    config = json.loads(next(c for r, c in outputs.items() if r.endswith("implementation.json")))
    assert config["parameters"] == ["yuanyang-512"] and config["required_features"] == []
    assert load(LANE / "raw/oracle-run.exit.json")["exit"] == 0
    oracle = json.loads((LANE / "raw/oracle-run.stdout").read_text())
    assert oracle == result["oracle"]
    assert load(LANE / "direct-api.json")["status"] == "PASS"
    assert load(LANE / "install-receipt.json")["ordinary_builder_exact_equal"]
    timing.update({
        "decision": "PROMOTE", "baseline_HEAD": baseline["head"],
        "parent_evidence_gate": "PASS", "parent_source_gate": "PASS",
        "parent_correctness_gate": "PENDING_NATIVE_PARENT", "libraries": libraries,
        "result_sha256": sha(LANE / "result.json"), "manifest_count": len(proof["files"]),
        "source_count": len(source["files"]), "kat_records_per_side": 100,
        "kat_scope": "100 generated full records exactly equal; frozen official strict manifest matches first10 only.",
        "kat_sha256": kat["sha256"], "official_matched_records": 10,
        "accepted_build_path": str(LANE / "candidate/build/kem-40.build.json"),
        "patch_outputs_sha256": build["inputs_sha256"],
        "source_review": "Exact original NTT tokens except one declaration and ht>=4 forward leaf calls; original scalar ht1/2, assertions, inverse, pointwise alias paths and other functions retained.",
        "limitations": result["limitations"],
    })
    (HERE / "yuanyang512-parent-review.json").write_text(json.dumps(timing, indent=2) + "\n")
    print(json.dumps({"decision": "PROMOTE", "proof_files": len(proof["files"]),
                      "source_files": len(source["files"]), "wall": timing["statistics"]["wall"]["e2e_reduction_percent"]}))


if __name__ == "__main__":
    main()
