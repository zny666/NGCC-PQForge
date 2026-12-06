"""Independent exact Thunder768 patch, retained512, KAT and raw timing gate."""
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
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/thunder1024-breadth-r10")

def load(path):
    return json.loads(path.read_bytes())

def outputs():
    result = {}
    for block in (LANE / "promotion.patch").read_bytes().split(b"diff --git ")[1:]:
        lines = block.split(b"\n")
        if lines[-1] == b"":
            lines.pop()
        plus = next(i for i, line in enumerate(lines) if line.startswith(b"+++ b/"))
        rel = lines[plus][6:].decode()
        assert rel.startswith("vendor/ngcc-opt-aarch64/hash-33/")
        original = [] if lines[plus-1] == b"--- /dev/null" else (REPO / rel).read_bytes().splitlines(keepends=True)
        cursor, out, i = 0, [], plus + 1
        while i < len(lines):
            match = re.fullmatch(rb"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@.*", lines[i])
            assert match, (rel, lines[i])
            start = max(0, int(match[1])-1)
            assert start >= cursor
            out.extend(original[cursor:start])
            cursor, consumed, added, i = start, 0, 0, i+1
            while i < len(lines) and not lines[i].startswith(b"@@"):
                line = lines[i]
                assert line[:1] in (b"+", b"-", b" ")
                no_final = i+1 < len(lines) and lines[i+1] == b"\\ No newline at end of file"
                content = line[1:] + (b"" if no_final else b"\n")
                if line[:1] in (b"-", b" "):
                    assert original[cursor] == content, (rel, cursor)
                    cursor += 1
                    consumed += 1
                if line[:1] in (b"+", b" "):
                    out.append(content)
                    added += 1
                i += 2 if no_final else 1
            assert consumed == int(match[2] or b"1") and added == int(match[4] or b"1")
        out.extend(original[cursor:])
        result[rel] = b"".join(out)
    assert len(result) == 3
    return result

def tokens(data):
    text = data.decode("latin1") if isinstance(data, bytes) else data
    return re.findall(r'[A-Za-z_]\w*|0[xX][0-9a-fA-F]+[uUlL]*|\d+[uUlL]*|[^\s]',
        re.sub(r'/\*.*?\*/|//[^\n]*', '', text, flags=re.S))

def main():
    baseline, result = load(HERE.parent / "breadth-r10/baseline.json"), load(LANE / "result.json")
    assert result["decision"] == "PROMOTE" and result["baseline_head"] == baseline["head"]
    assert result["id"] == "hash-33" and result["parameter"] == "Thunder-1024"
    binding, proof, source = [load(LANE / n) for n in ("FINAL-BINDING.json", "proof-manifest.json", "source-manifest.json")]
    for manifest in (binding["files"], proof["files"]):
        for rel, expected in manifest.items():
            assert sha(LANE / rel) == expected, rel
    for rel, item in source["files"].items():
        assert sha(LANE / item["snapshot"]) == item["sha256"], rel
    for item in source["tools"].values():
        assert sha(Path(item["resolved"])) == item["sha256"]
    for rel, expected in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == expected
    patch = outputs()
    accepted_path = LANE / "candidate/build/hash-33.build.json"
    accepted = load(accepted_path)
    assert accepted["parameters"] == ["Thunder-1024"] and accepted["build_exit"] == 0
    for rel, expected in accepted["inputs_sha256"].items():
        assert sha(Path(accepted["source_snapshot"]) / rel) == sha(LANE / "candidate/project" / rel) == expected
        if rel in patch:
            assert hashlib.sha256(patch[rel]).hexdigest() == expected
        else:
            assert sha(REPO / rel) == expected == baseline["source_hashes"][rel]
    config_rel = "vendor/ngcc-opt-aarch64/hash-33/implementation.json"
    old, new = load(REPO / config_rel), json.loads(patch[config_rel])
    assert new["parameters"] == old["parameters"] + ["Thunder-1024"]
    retained = dict(new)
    retained["parameters"] = old["parameters"]
    retained["overrides"] = {p:new["overrides"][p] for p in old["parameters"]}
    assert retained == old
    ref = REPO / "vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-X86/Implementations/Reference_Implementation/Thunder-1024"
    original = (ref / "CryptHash_AlgorithmInstance.c").read_bytes().decode("latin1").replace("\r\n", "\n")
    replacement = patch["vendor/ngcc-opt-aarch64/hash-33/glue/thunder1024/CryptHash_AlgorithmInstance.c"]
    first, last = original.index("void pho_step("), original.index("// 3.", original.index("void pho_step("))
    assert tokens(replacement) == tokens(original[:first] + "void pho_step(u64 state[25]);\n\n\n" + original[last:])
    assert patch["vendor/ngcc-opt-aarch64/hash-33/glue/thunder1024/CryptHash_AlgorithmInstance.h"] == (ref / "CryptHash_AlgorithmInstance.h").read_bytes()
    asm = (REPO / "vendor/ngcc-opt-aarch64/hash-33/asm/pho.S").read_text()
    rotations = [int(v) for v in re.findall(r"\d+", re.sub(r"//[^\n]*", "", original.split("static const int pho_rotc[25] = {")[1].split("};")[0]))]
    emitted, touched, registers = [0]*25, [], {}
    for line in asm.splitlines():
        if m := re.match(r"\s*ldp x1, x2, \[x0, #(\d+)\]", line):
            offset = int(m[1])//8
            registers = {"x1": offset, "x2": offset+1}
            touched.extend((offset, offset+1))
        elif m := re.match(r"\s*ldr x1, \[x0, #(\d+)\]", line):
            registers = {"x1": int(m[1])//8}
            touched.append(int(m[1])//8)
        elif m := re.match(r"\s*ror (x[12]), \1, #(\d+)", line):
            emitted[registers[m[1]]] = int(m[2])
    assert touched == list(range(25)) and emitted == rotations
    assert set(re.findall(r"\bx(\d+)\b", asm)) <= {"0", "1", "2"}
    assert not re.search(r"\b(sp|bl|blr)\b", asm)
    libraries = result["libraries"]
    paths = {side: [] for side in libraries}
    for side, info in libraries.items():
        assert sha(Path(info["path"])) == info["sha256"]
        for batch in range(3):
            path = LANE / f"formal-{side}-{batch}.json"
            assert load(path.with_suffix(".exit.json"))["exit"] == 0
            assert load(path.with_suffix(".command.json"))["argv"] == [
                str(LANE / "timing-runner"), "speed-cpu", info["path"], "30", str(path), "56", "256"]
            paths[side].append(str(path))
    timing = review("hash-33", "Thunder-1024", paths, 256)
    assert timing["parent_timing_gate"] == "PASS" and timing["statistics"] == result["performance"]["statistics"]
    assert timing["raw_sha256"] == result["performance"]["raw_sha256"]
    kat, count, hashes = load(LANE / "kat-parity.json"), 0, {}
    assert kat["status"] == "PASS"
    for rel, item in kat["files"].items():
        a, b = [LANE / f"complete-kat-{side}" / rel for side in libraries]
        assert a.read_bytes() == b.read_bytes() and sha(a) == item["sha256"]
        text = a.read_text()
        assert item["exact_equal"] is True
        assert len(re.findall(r"(?m)^Msg_Len = ", text)) == item["complete_records"]
        assert len(re.findall(r"(?m)^Dst = [0-9A-F]{256}$", text)) == item["complete_records"]
        lengths = list(map(int, re.findall(r"(?m)^Msg_Len = (\d+)$", text)))
        messages = re.findall(r"(?m)^Msg = ([0-9A-F]*)$", text)
        assert len(messages) == len(lengths)
        assert all(len(message) == 2*((bits+7)//8) for message, bits in zip(messages, lengths))
        count += item["complete_records"]
        hashes[rel] = sha(a)
    assert count == 4100
    original_harness = (LANE / "installed/project/vendor/ngcc/api/ngcc_kat.c").read_text()
    assert (LANE / "ngcc_kat_complete.c").read_text() == original_harness.replace(
        "hash_msg_partial(msg.p, bits, k == 2 ? seed : NULL);", "hash_msg_full(msg.p, bits);")
    for name in ("parent-api.json", "arithmetic-oracle.json"):
        assert load(LANE / name)["status"] == "PASS"
    timing.update(decision="PROMOTE", baseline_HEAD=baseline["head"],
        parent_source_gate="PASS", parent_evidence_gate="PASS", parent_correctness_gate="PENDING_NATIVE_PARENT",
        libraries=libraries, result_sha256=sha(LANE / "result.json"), manifest_count=len(proof["files"]),
        source_count=len(source["files"]), kat_records_per_side=4100, kat_sha256=hashes,
        kat_scope="4100 complete generated KAT records per side; official submitted vectors not compared.",
        kat_directory_pattern="complete-kat-{side}",
        patch_outputs_sha256={rel: hashlib.sha256(data).hexdigest() for rel, data in patch.items()},
        accepted_overlay_sha256=accepted["inputs_sha256"], accepted_build_path=str(accepted_path),
        source_review="All executable reference tokens retained except external PHO declaration; exact header; fixed25 rotations over200bytes; retained512 bytes/config exact.",
        limitations=result["limitations"])
    (HERE / "thunder1024-parent-review.json").write_text(json.dumps(timing, indent=2) + "\n")
    print(json.dumps(dict(status="PASS", artifacts=len(proof["files"]),
        wall=timing["statistics"]["wall"]["e2e_reduction_percent"])))

if __name__ == "__main__":
    main()
