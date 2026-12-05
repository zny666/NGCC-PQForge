"""Verify exact Vedak source scope, sealed evidence and raw complete API gate."""
import hashlib
import json
from pathlib import Path
import re
from review_samples import sha
from review_hash_samples import review

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/vedak512-breadth-r04")


def load(path):
    return json.loads(path.read_text())


def bound(record):
    path = Path(record["path"])
    path = path if path.is_absolute() else LANE / path
    assert sha(path) == record["sha256"], path
    return path


def recursive_bindings(value):
    if isinstance(value, dict):
        if set(("path", "sha256")) <= value.keys():
            bound(value)
        for child in value.values():
            recursive_bindings(child)
    elif isinstance(value, list):
        for child in value:
            recursive_bindings(child)


def new_patch_outputs(text):
    outputs = {}
    for block in text.split("diff --git ")[1:]:
        lines = block.split("\n")
        if lines[-1] == "":
            lines.pop()
        assert lines[1] == "new file mode 100644"
        assert lines[2] == "--- /dev/null"
        rel = lines[3].removeprefix("+++ b/")
        assert rel.startswith("vendor/ngcc-opt-aarch64/hash-27/")
        assert lines[4].startswith("@@ -0,0 +1,")
        assert all(line.startswith("+") for line in lines[5:])
        outputs[rel] = ("\n".join(line[1:] for line in lines[5:]) + "\n").encode()
    assert len(outputs) == 3
    return outputs


def main():
    baseline, result = load(HERE / "baseline.json"), load(LANE / "result.json")
    assert result["status"] == "PROMOTE" and result["baseline_head"] == baseline["head"]
    assert result["id"] == "hash-27" and result["parameter"] == "Vedak-512"
    seal = load(LANE / "sealed.json")
    assert seal["status"] == "PROMOTE" and seal["baseline_head"] == baseline["head"]
    for rel, digest in seal["artifacts"].items():
        assert sha(LANE / rel) == digest
    proof, sources = load(LANE / "proof-manifest.json"), load(LANE / "source-manifest.json")
    for rel, digest in proof["artifact_hashes"].items():
        assert sha(LANE / rel) == digest, rel
    recursive_bindings(sources)
    for side, entries in sources["selected"].items():
        for relative, entry in entries.items():
            bound(entry)
            if relative in baseline["source_hashes"]:
                assert sha(REPO / relative) == entry["sha256"] == baseline["source_hashes"][relative]
    for rel, digest in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == digest
    outputs = new_patch_outputs((LANE / "promotion.patch").read_bytes().decode())
    for rel, content in outputs.items():
        assert (LANE / "candidate/project" / rel).read_bytes().replace(b"\r\n", b"\n") == content
        assert not (REPO / rel).exists()
    config = load(LANE / "candidate/project/vendor/ngcc-opt-aarch64/hash-27/implementation.json")
    assert config["parameters"] == ["Vedak-512"] and list(config["overrides"]) == ["Vedak-512"]
    reference = REPO / "vendor/ngcc/hash-27/Vedak/Implementations/Reference_Implementation/Vedak-512/CryptHash_AlgorithmInstance.c"
    old = reference.read_text()
    new = outputs["vendor/ngcc-opt-aarch64/hash-27/glue/Vedak-512/CryptHash_AlgorithmInstance.c"].decode().replace("\r\n", "\n")
    first = old.index("static void apply_S(")
    last = old.index("static void apply_L(", first)
    replacement = "/* Bytewise nibble substitution over exactly 40 words. */\n" + \
        "extern void pqf_vedak512_sbox(u64 state[VEDAK_STATE_WORDS]);\n\n" + \
        "static void apply_S(u64 state[VEDAK_STATE_WORDS])\n{\n" + \
        "    pqf_vedak512_sbox(state);\n}\n\n"
    assert new == old[:first] + replacement + old[last:]
    table_text = old.split("static const u8 S_BOX_8[256] = {", 1)[1].split("};", 1)[0]
    byte_table = [int(value, 16) for value in re.findall(r"0x([0-9A-Fa-f]+)", table_text)]
    asm = outputs["vendor/ngcc-opt-aarch64/hash-27/asm/sbox.S"].decode()
    nibble_table = [int(value) for value in asm.split(".byte ", 1)[1].splitlines()[0].split(",")]
    assert len(byte_table) == 256 and len(nibble_table) == 16
    assert all(byte_table[value] == nibble_table[value & 15] |
               (nibble_table[value >> 4] << 4) for value in range(256))
    # Exact assembly bounds and ABI are visible in the accepted leaf:
    assert "mov w2, #20" in asm and "str q2, [x0], #16" in asm
    assert set(re.findall(r"\bx(\d+)\b", asm)) <= {"0", "1", "2"}
    assert not re.search(r"\b(sp|bl|blr)\b", asm)
    libraries = {}
    for side, info in result["libraries"].items():
        path = LANE / info["lane_path"]
        assert sha(path) == info["sha256"]
        bound(info["build_receipt"])
        libraries[side] = {"path": str(path), "sha256": sha(path)}
    assert result["libraries"]["installed"]["exports"] == result["libraries"]["candidate"]["exports"]
    assert result["libraries"]["installed"]["imports"] == result["libraries"]["candidate"]["imports"]
    candidate_build = load(LANE / "candidate/build/hash-27.build.json")
    assert candidate_build["parameters"] == ["Vedak-512"] and candidate_build["build_exit"] == 0
    for rel, digest in candidate_build["inputs_sha256"].items():
        assert sha(LANE / "candidate/project" / rel) == digest
        assert sha(Path(candidate_build["source_snapshot"]) / rel) == digest
    paths = {side: [] for side in ("installed", "candidate")}
    for entry in sorted(result["raw"], key=lambda value: (value["side"], value["batch"])):
        path = bound(entry)
        command, receipt = load(LANE / entry["command"]), load(LANE / entry["exit"])
        assert receipt["exit"] == 0
        assert command["argv"] == [str(LANE / "timing-runner"), "speed-cpu",
                                    libraries[entry["side"]]["path"], "30", str(path), "56", "256"]
        paths[entry["side"]].append(str(path))
    summary = review("hash-27", "Vedak-512", paths, 256)
    assert summary["statistics"] == result["statistics"] and summary["parent_timing_gate"] == "PASS"
    kat_hashes, count = {}, 0
    for record in proof["kat"]["files"]:
        a, b = [LANE / ("kat-" + side) / record["file"] for side in ("installed", "candidate")]
        assert a.read_bytes() == b.read_bytes() and sha(a) == record["sha256"]
        assert len(re.findall(r"(?m)^Msg_Len = ", a.read_text())) == record["records"]
        assert len(re.findall(r"(?m)^Dst = [0-9A-F]{128}$", a.read_text())) == record["records"]
        count += record["records"]
        kat_hashes[record["file"]] = sha(a)
    assert count == 4100
    independent = load(LANE / "direct-api.json")
    assert independent["status"] == "PASS" and independent["paired_exact_checks"] == 1988
    summary.update({"baseline_HEAD": baseline["head"], "parent_source_gate": "PASS",
                    "parent_correctness_gate": "PASS",
                    "result_sha256": sha(LANE / "result.json"), "manifest_count": len(proof["artifact_hashes"]),
                    "libraries": libraries, "kat_records_per_side": count, "kat_sha256": kat_hashes,
                    "normalized_flags": {key: candidate_build[key].replace(str(LANE / "candidate/project"), "<PROJECT>")
                                         for key in ("compile_flags", "cxxflags", "assembly_flags")},
                    "patch_outputs_sha256": {rel: hashlib.sha256(content).hexdigest() for rel, content in outputs.items()},
                    "kat_scope": "Complete generated KAT parity; submitted-vector comparison not performed.",
                    "source_review": "Only apply_S differs from normalized reference text. All 256 byte values equal nibble recombination. Leaf touches 20 consecutive 16-byte blocks with only caller-saved registers; no stack or calls.",
                    "scope_note": "Exact source review includes all runtime Vedak digest sizes; measured performance is Vedak-512. New C file publication normalizes CRLF to LF; all source tokens and normalized text remain identical.",
                    "accepted_overlay_sha256": candidate_build["inputs_sha256"],
                    "publication_line_endings": "LF; accepted cache source bytes and receipts retained unchanged."})
    (HERE / "vedak512-parent-review.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "artifacts": len(proof["artifact_hashes"]),
                      "wall": summary["statistics"]["wall"]["e2e_reduction_percent"]}))


if __name__ == "__main__":
    main()
