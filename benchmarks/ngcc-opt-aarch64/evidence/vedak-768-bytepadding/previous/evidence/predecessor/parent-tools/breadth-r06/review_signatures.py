"""Parent sealed signature evidence and byte-preserving narrow source review."""
import json
import math
from pathlib import Path
import re
import sys
from review_api_samples import review, sha

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
BASE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume")


def load(path):
    return json.loads(path.read_text())


def patch_outputs(path):
    result = {}
    for block in path.read_bytes().split(b"diff --git ")[1:]:
        lines = block.split(b"\n")
        assert lines[1:3] == [b"new file mode 100644", b"--- /dev/null"]
        relative = lines[3].removeprefix(b"+++ b/").decode()
        assert relative.startswith("vendor/ngcc-opt-aarch64/")
        assert lines[4].startswith(b"@@ -0,0 +1,")
        no_final = lines[-2] == b"\\ No newline at end of file"
        additions = lines[5:-2] if no_final else lines[5:-1]
        assert all(line.startswith(b"+") for line in additions), relative
        content = b"\n".join(line[1:] for line in additions) + (b"" if no_final else b"\n")
        result[relative] = content
    assert result
    return result


def tokens(content):
    text = content.decode() if isinstance(content, bytes) else content
    text = re.sub(r"/\*.*?\*/|//[^\n]*", "", text, flags=re.S)
    return re.findall(r"[A-Za-z_]\w*|\d+|[^\s]", text)


def main():
    name = sys.argv[1]
    assert name in ("bit128", "tsuov128")
    lane = BASE / (name + "-breadth-r06")
    sealed = lane / "sealed" if name == "bit128" else lane
    raw = sealed / "raw" if name == "bit128" else lane
    result = load(sealed / "result.json")
    baseline = load(HERE / "baseline.json")
    identity, parameter = ("sign-02", "BiT-128") if name == "bit128" else ("sign-31", "TSUOV_128")
    assert result["baseline_head"] == baseline["head"]
    assert result.get("id", result.get("candidate_id")) == identity and result["parameter"] == parameter
    proof_path = sealed / ("manifests/proof-manifest.json" if name == "bit128" else "proof-manifest.json")
    source_path = sealed / ("manifests/source-manifest.json" if name == "bit128" else "source-manifest.json")
    proof, source = load(proof_path), load(source_path)
    proof_files = proof if name == "bit128" else proof["files"]
    for relative, expected in proof_files.items():
        assert sha(sealed / relative) == expected, relative
    if name == "bit128":
        for relative, expected in source.items():
            assert sha(sealed / "source" / relative) == expected, relative
        for path, expected in load(raw / "tool-identities.json").items():
            assert sha(path) == expected
        external = load(raw / "external-library-identities.json")
        for item in external.values():
            if item["sha256"] is not None:
                assert sha(item["resolved"]) == item["sha256"]
        libraries = {side: {"path": str(sealed / result[key]["path"]),
                           "sha256": result[key]["sha256"]}
                     for side, key in (("installed", "reference_library"), ("candidate", "candidate_library"))}
        accepted = load(raw / "candidate-build/sign-02.build.json")
    else:
        for item in source["files"].values():
            assert sha(lane / item["snapshot"]) == item["sha256"]
        for item in source["tools"].values():
            assert sha(item["resolved"]) == item["sha256"]
        libraries = source["libraries"]
        accepted = load(lane / "candidate/build/sign-31.build.json")
    for relative, expected in baseline["reference_hashes"].items():
        assert sha(REPO / relative) == expected
    binding = load(sealed / "FINAL-BINDING.json")
    assert binding["decision"] == result["decision"] == "PROMOTE"
    if "files" in binding:
        for relative, expected in binding["files"].items():
            assert sha(sealed / relative) == expected
    else:
        assert binding["result_sha256"] == sha(sealed / "result.json")
        assert binding["source_manifest_sha256"] == sha(source_path)
        assert binding["proof_manifest_sha256"] == sha(proof_path)
        assert binding["patch_sha256"] == sha(sealed / "promotion.patch")
    paths = {side: [str(raw / f"formal-{side}-{i}.json") for i in range(3)]
             for side in libraries}
    for side, library in libraries.items():
        assert sha(library["path"]) == library["sha256"]
        for i, path in enumerate(paths[side]):
            assert load(raw / f"formal-{side}-{i}.exit.json")["exit"] == 0
            argv = load(raw / f"formal-{side}-{i}.command.json")["argv"]
            assert argv[1] == "speed-cpu" and argv[-3:] == ["30", str(lane / Path(path).name), "56"]
            assert sha(argv[2]) == library["sha256"]
    timing = review(identity, parameter, paths, ("keygen", "sign", "verify"))
    assert timing["parent_timing_gate"] == "PASS"
    for clock in ("wall", "cpu"):
        values = timing["statistics"][clock]["e2e_reduction_percent"]
        if name == "bit128":
            assert math.isclose(values["mean"], result["performance"][clock]["mean_reduction_percent"], abs_tol=1e-11)
            assert math.isclose(values["median"], result["performance"][clock]["median_reduction_percent"], abs_tol=1e-11)
        else:
            assert all(math.isclose(values[k], result["reduction_percent"][clock][k], abs_tol=1e-11) for k in values)
    kats = [raw / f"kat-{side}/KAT_SIG_{parameter}.txt" for side in libraries]
    assert kats[0].read_bytes() == kats[1].read_bytes()
    expected_kat = result["correctness"]["kat_sha256"] if name == "bit128" else load(lane / "kat-parity.json")["sha256"]
    assert sha(kats[0]) == expected_kat
    counts = {key: len(re.findall(r"(?m)^" + key + r" = ", kats[0].read_text()))
              for key in ("Count", "PK", "SK", "Sn")}
    assert set(counts.values()) == {100}, counts
    outputs = patch_outputs(sealed / "promotion.patch")
    assert set(outputs) == set(accepted["inputs_sha256"])
    for relative, content in outputs.items():
        assert sha(Path(accepted["source_snapshot"]) / relative) == accepted["inputs_sha256"][relative]
        assert __import__("hashlib").sha256(content).hexdigest() == accepted["inputs_sha256"][relative], relative
    asm = next(content for relative, content in outputs.items() if relative.endswith(".S")).decode()
    stripped = re.sub(r"/\*.*?\*/|//[^\n]*", "", asm, flags=re.S)
    assert not re.search(r"\b(x18|x19|x20|x21|x22|x23|x24|x25|x26|x27|x28|x29|bl|blr|sp)\b", stripped)
    assert not re.search(r"\b[vqds](?:8|9|1[0-5])\b", stripped)
    config = json.loads(next(c for r, c in outputs.items() if r.endswith("implementation.json")))
    assert config["parameters"] == [parameter] and config.get("required_features", []) == []
    if name == "bit128":
        original = (REPO / "vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-128/ntt.c").read_text()
        updated = next(c.decode() for r, c in outputs.items() if r.endswith("/ntt.c"))
        addition = ("void bit128_forward_block(int16_t *u, int16_t *v, int twiddle, int count, int reduce);\n"
                    "void bit128_inverse_block(int16_t *u, int16_t *v, int twiddle, int count, int reduce);\n")
        updated = updated.replace(addition, "")
        updated = updated.replace("            if (t >= 8) {\n                bit128_forward_block(a + s, a + e, S, t, reduce_layer);\n                continue;\n            }\n", "")
        updated = updated.replace("            if (t >= 8) {\n                bit128_inverse_block(a + s, a + e, S, t, reduce_layer);\n                s += 2 * t;\n                continue;\n            }\n", "")
        assert tokens(updated) == tokens(original)
        assert sha(raw / "api-transcript.bin") == sha(raw / "api-transcript-sanitized-r1.bin") == result["correctness"]["api_transcript_sha256"]
        source_review = "Exact original NTT tokens except declarations and >=8-lane leaf calls; scalar tails, reduction cadence, tables and complete API retained."
    else:
        root = REPO / "vendor/ngcc/sign-31/Implementations/Digital_Signature-TSUOV-x86-Reference_Implementation/API_PKC/Implementations/Reference_Implementation/TSUOV_128"
        updated = next(c.decode() for r, c in outputs.items() if r.endswith("/tsuov_core.c"))
        original = (root / "tsuov_core.c").read_text()
        marker = "static void vector_add("
        assert tokens(updated[updated.index(marker):]) == tokens(original[original.index(marker):])
        for relative, content in outputs.items():
            if relative.endswith(".h"):
                assert content == (root / Path(relative).name).read_bytes(), relative
        assert sha(lane / "api-installed.bin") == sha(lane / "api-candidate.bin") == result["correctness"]["api_binary_sha256"]
        source_review = "Only MATRIX_mul_MATRIX and VECTOR_mul_MATRIX accumulation loops replaced by four unsigned uint32 dot sums; original modulo31 formulas and all later core/API/header bytes retained."
    timing.update({
        "decision": "PROMOTE", "baseline_HEAD": baseline["head"],
        "parent_evidence_gate": "PASS", "parent_source_gate": "PASS",
        "parent_correctness_gate": "PENDING_NATIVE_PARENT",
        "result_sha256": sha(sealed / "result.json"), "libraries": libraries,
        "manifest_count": len(proof_files), "source_count": len(source if name == "bit128" else source["files"]),
        "kat_records_per_side": 100, "kat_sha256": expected_kat,
        "kat_scope": "Complete generated KAT parity; submitted official vectors not compared.",
        "source_review": source_review, "accepted_build_receipt": str(Path(accepted["source_snapshot"]).parent),
        "accepted_build_path": str(raw / "candidate-build/sign-02.build.json" if name == "bit128" else lane / "candidate/build/sign-31.build.json"),
        "patch_outputs_sha256": accepted["inputs_sha256"], "limitations": result["limitations"],
    })
    (HERE / (name + "-parent-review.json")).write_text(json.dumps(timing, indent=2) + "\n")
    print(json.dumps({"name": name, "decision": "PROMOTE", "proof_files": len(proof_files),
                      "patch_files": len(outputs), "wall": timing["statistics"]["wall"]["e2e_reduction_percent"]}))


if __name__ == "__main__":
    main()
