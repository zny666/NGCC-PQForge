"""Independent Vedak768 patch, preserved512, proof, KAT and raw timing review."""
import hashlib
import json
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r04"))
from review_hash_samples import review
from review_samples import sha

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/vedak768-breadth-r07")

def load(path):
    return json.loads(path.read_bytes())

def bind(value):
    if isinstance(value, dict):
        if "path" in value and value.get("sha256"):
            path = Path(value["path"])
            if not path.is_absolute():
                path = LANE / path
            assert sha(path) == value["sha256"], str(path)
        for child in value.values():
            bind(child)
    elif isinstance(value, list):
        for child in value:
            bind(child)

def patch_outputs(path):
    outputs = {}
    for block in path.read_bytes().split(b"diff --git ")[1:]:
        lines = block.split(b"\n")
        if lines[-1] == b"":
            lines.pop()
        plus = next(i for i, line in enumerate(lines) if line.startswith(b"+++ b/"))
        rel = lines[plus].removeprefix(b"+++ b/").decode()
        assert rel.startswith("vendor/ngcc-opt-aarch64/hash-27/")
        new = lines[plus-1] == b"--- /dev/null"
        original = [] if new else (REPO / rel).read_bytes().splitlines(keepends=True)
        cursor, output, i = 0, [], plus+1
        while i < len(lines):
            match = re.fullmatch(rb"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@.*", lines[i])
            assert match, (rel, lines[i])
            start = int(match[1])-1 if int(match[1]) else 0
            assert start >= cursor
            output.extend(original[cursor:start])
            cursor = start
            consumed, added = 0, 0
            i += 1
            while i < len(lines) and not lines[i].startswith(b"@@"):
                line = lines[i]
                assert line[:1] in (b"+", b"-", b" "), (rel, line)
                content = line[1:] + b"\n"
                if line[:1] in (b"-", b" "):
                    assert original[cursor] == content, (rel, cursor)
                    cursor += 1
                    consumed += 1
                if line[:1] in (b"+", b" "):
                    output.append(content)
                    added += 1
                i += 1
            assert consumed == int(match[2] or b"1") and added == int(match[4] or b"1")
        output.extend(original[cursor:])
        outputs[rel] = b"".join(output)
    assert len(outputs) == 3
    return outputs

def main():
    baseline, result = load(HERE / "baseline.json"), load(LANE / "result.json")
    assert result["baseline_head"] == baseline["head"] and result["status"] == "PROMOTE"
    assert result["id"] == "hash-27" and result["parameter"] == "Vedak-768"
    for seal_path in (LANE / "sealed.json", LANE / "FINAL-BINDING.json"):
        seal = load(seal_path)
        assert seal["status"] == "PROMOTE" and seal["baseline_head"] == baseline["head"]
        for rel, expected in seal["artifacts"].items():
            assert sha(LANE / rel) == expected
    proof, source = load(LANE / "proof-manifest.json"), load(LANE / "source-manifest.json")
    for rel, expected in proof["artifact_hashes"].items():
        assert sha(LANE / rel) == expected, rel
    bind(source)
    for rel, expected in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == expected
    outputs = patch_outputs(LANE / "promotion.patch")
    build = load(LANE / "candidate/build/hash-27.build.json")
    assert build["parameters"] == ["Vedak-768"] and build["build_exit"] == 0
    patch_normalization = {}
    for rel, expected in build["inputs_sha256"].items():
        assert sha(LANE / "candidate/project" / rel) == sha(Path(build["source_snapshot"]) / rel) == expected
        if rel in outputs:
            accepted_bytes = (Path(build["source_snapshot"]) / rel).read_bytes()
            if hashlib.sha256(outputs[rel]).hexdigest() != expected:
                assert rel.endswith(".c") and accepted_bytes.replace(b"\r\n", b"\n") == outputs[rel], rel
                patch_normalization[rel] = dict(patch_sha256=hashlib.sha256(outputs[rel]).hexdigest(),
                    accepted_sha256=expected, difference="Patch normalizes CRLF; parent will publish accepted source bytes exactly.")
                outputs[rel] = accepted_bytes
        else:
            assert sha(REPO / rel) == expected == baseline["source_hashes"][rel]
    assert set(outputs) <= set(build["inputs_sha256"])
    config_rel = "vendor/ngcc-opt-aarch64/hash-27/implementation.json"
    old, new = load(REPO / config_rel), json.loads(outputs[config_rel])
    assert new["parameters"] == ["Vedak-512", "Vedak-768"]
    assert new["assembly"] == old["assembly"] and new["required_features"] == old["required_features"]
    assert new["overrides"]["Vedak-512"] == old["overrides"]["Vedak-512"]
    retained = dict(new)
    retained["parameters"] = old["parameters"]
    retained["overrides"] = {"Vedak-512": new["overrides"]["Vedak-512"]}
    assert retained == old
    old_c = (REPO / "vendor/ngcc/hash-27/Vedak/Implementations/Reference_Implementation/Vedak-768/CryptHash_AlgorithmInstance.c").read_text()
    new_c = outputs["vendor/ngcc-opt-aarch64/hash-27/glue/Vedak-768/CryptHash_AlgorithmInstance.c"].decode().replace("\r\n", "\n")
    first, last = old_c.index("static void apply_S("), old_c.index("static void apply_L(")
    replacement = ("/* Bytewise nibble substitution over exactly 40 words. */\n"
        "extern void pqf_vedak768_sbox(u64 state[VEDAK_STATE_WORDS]);\n\n"
        "static void apply_S(u64 state[VEDAK_STATE_WORDS])\n{\n    pqf_vedak768_sbox(state);\n}\n\n")
    assert new_c == old_c[:first] + replacement + old_c[last:]
    asm = outputs["vendor/ngcc-opt-aarch64/hash-27/asm/sbox768.S"].decode()
    table = [int(x, 16) for x in re.findall(r"0x([0-9A-Fa-f]+)", old_c.split("static const u8 S_BOX_8[256] = {", 1)[1].split("};", 1)[0])]
    nibble = list(map(int, asm.split(".byte ", 1)[1].splitlines()[0].split(",")))
    assert len(table) == 256 and len(nibble) == 16
    assert all(table[x] == nibble[x & 15] | (nibble[x >> 4] << 4) for x in range(256))
    assert "mov w2, #20" in asm and "str q2, [x0], #16" in asm
    assert set(re.findall(r"\bx(\d+)\b", asm)) <= {"0", "1", "2"}
    assert set(re.findall(r"\bv(\d+)\.", asm)) <= {"0", "1", "2", "3"}
    assert not re.search(r"\b(sp|bl|blr)\b", asm)
    paths, libraries = {side: [] for side in ("installed", "candidate")}, {}
    for side, info in result["libraries"].items():
        path = LANE / info["lane_path"]
        assert sha(path) == info["sha256"]
        bind(info["build_receipt"])
        libraries[side] = dict(path=str(path), sha256=sha(path))
    install = result["libraries"]["installed"]["cmake_installed"]
    assert sha(LANE / install["path"]) == libraries["installed"]["sha256"]
    for item in sorted(result["raw"], key=lambda r: (r["side"], r["batch"])):
        path = LANE / item["path"]
        assert sha(path) == item["sha256"]
        assert load(LANE / item["exit"])["exit"] == 0
        assert load(LANE / item["command"])["argv"] == [str(LANE / "timing-runner"), "speed-cpu",
            libraries[item["side"]]["path"], "30", str(path), "56", "256"]
        paths[item["side"]].append(str(path))
    timing = review("hash-27", "Vedak-768", paths, 256)
    assert timing["statistics"] == result["statistics"] and timing["parent_timing_gate"] == "PASS"
    kat_hashes, count = {}, 0
    for item in proof["kat"]["files"]:
        a, b = [LANE / f"kat-{side}" / item["file"] for side in paths]
        assert a.read_bytes() == b.read_bytes() and sha(a) == item["sha256"]
        text = a.read_text()
        assert len(re.findall(r"(?m)^Msg_Len = ", text)) == item["records"]
        assert len(re.findall(r"(?m)^Dst = [0-9A-F]{192}$", text)) == item["records"]
        kat_hashes[item["file"]] = sha(a)
        count += item["records"]
    assert count == 4100
    timing.update(decision="PROMOTE", baseline_HEAD=baseline["head"],
        parent_source_gate="PASS", parent_evidence_gate="PASS",
        parent_correctness_gate="PENDING_NATIVE_PARENT", libraries=libraries,
        result_sha256=sha(LANE / "result.json"), manifest_count=len(proof["artifact_hashes"]),
        kat_records_per_side=count, kat_sha256=kat_hashes,
        kat_scope="4100 complete generated KAT records/side; official submitted vectors not compared.",
        patch_outputs_sha256={rel: hashlib.sha256(content).hexdigest() for rel, content in outputs.items()},
        accepted_overlay_sha256=build["inputs_sha256"],
        patch_line_ending_equivalence=patch_normalization,
        accepted_build_path=str(LANE / "candidate/build/hash-27.build.json"),
        source_review="Only apply_S differs from reference normalized text; exact256 nibble equivalence; 320byte bounded leaf; all512 source/config preserved.",
        limitations=result["limitations"])
    (HERE / "vedak768-parent-review.json").write_text(json.dumps(timing, indent=2) + "\n")
    print(json.dumps(dict(status="PASS", parent_native="PENDING", artifacts=len(proof["artifact_hashes"]),
        wall=timing["statistics"]["wall"]["e2e_reduction_percent"])))

if __name__ == "__main__":
    main()
