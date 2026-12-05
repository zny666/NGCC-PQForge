"""Parent verification of sealed Thunder source, complete KAT and raw timing."""
import hashlib
import json
from pathlib import Path
import re
from review_samples import sha
from review_hash_samples import review

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/thunder512-breadth-r04")


def load(p):
    return json.loads(p.read_text())


def outputs():
    result = {}
    for block in (LANE / "promotion.patch").read_bytes().decode("ascii").split("diff --git ")[1:]:
        lines = block.splitlines()
        assert lines[1:3] == ["new file mode 100644", "--- /dev/null"]
        rel = lines[3].removeprefix("+++ b/")
        assert rel.startswith("vendor/ngcc-opt-aarch64/hash-33/")
        assert lines[4].startswith("@@ -0,0 +1,")
        no_newline = lines[-1] == "\\ No newline at end of file"
        content_lines = lines[5:-1] if no_newline else lines[5:]
        assert all(v.startswith("+") for v in content_lines)
        result[rel] = ("\n".join(v[1:] for v in content_lines) + ("" if no_newline else "\n")).encode()
    assert len(result) == 4
    return result


def tokens(text):
    return re.findall(r'[A-Za-z_]\w*|0[xX][0-9a-fA-F]+[uUlL]*|\d+[uUlL]*|[^\s]',
                      re.sub(r'/\*.*?\*/|//[^\n]*', '', text, flags=re.S))


def main():
    baseline, result = load(HERE / "baseline.json"), load(LANE / "result.json")
    assert result["decision"] == "PROMOTE" and result["baseline_head"] == baseline["head"]
    assert result["id"] == "hash-33" and result["parameter"] == "Thunder-512"
    binding, proof, source = [load(LANE / f) for f in
                              ("FINAL-BINDING.json", "proof-manifest.json", "source-manifest.json")]
    for rel, digest in binding["files"].items():
        assert sha(LANE / rel) == digest, rel
    for rel, digest in proof["files"].items():
        assert sha(LANE / rel) == digest, rel
    for original, entry in source["files"].items():
        assert sha(LANE / entry["snapshot"]) == entry["sha256"]
    for entry in source["tools"].values():
        assert sha(Path(entry["resolved"])) == entry["sha256"]
    for rel, digest in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == digest, rel
    patch = outputs()
    for rel, content in patch.items():
        assert (LANE / "candidate/project" / rel).read_bytes().replace(b"\r\n", b"\n") == content
        if rel.endswith(".h"):
            patch[rel] = content + b"\n"
        if (REPO / rel).exists():
            assert (REPO / rel).read_bytes() == patch[rel]
    refroot = REPO / "vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-X86/Implementations/Reference_Implementation/Thunder-512"
    old = (refroot / "CryptHash_AlgorithmInstance.c").read_bytes().decode("latin1").replace("\r\n", "\n")
    new = patch["vendor/ngcc-opt-aarch64/hash-33/glue/CryptHash_AlgorithmInstance.c"].decode()
    start = old.index("void pho_step(")
    end = old.index("// 3.", start)
    replacement = "void pho_step(u64 state[25]);\n\n\n"
    assert tokens(new) == tokens(old[:start] + replacement + old[end:])
    header = (refroot / "CryptHash_AlgorithmInstance.h").read_bytes()
    assert patch["vendor/ngcc-opt-aarch64/hash-33/glue/CryptHash_AlgorithmInstance.h"] == header.replace(b"\r\n", b"\n") + b"\n"
    asm = patch["vendor/ngcc-opt-aarch64/hash-33/asm/pho.S"].decode()
    rotations = [int(v) for v in re.findall(r"\d+", re.sub(r"//[^\n]*", "", old.split("static const int pho_rotc[25] = {")[1].split("};")[0]))]
    assert len(rotations) == 25
    emitted = [0] * 25
    registers = {}
    touched = []
    for line in asm.splitlines():
        if m := re.match(r"\s*ldp x1, x2, \[x0, #(\d+)\]", line):
            offset = int(m[1]); registers = {"x1": offset // 8, "x2": offset // 8 + 1}
            touched.extend([offset // 8, offset // 8 + 1])
        elif m := re.match(r"\s*ldr x1, \[x0, #(\d+)\]", line):
            registers = {"x1": int(m[1]) // 8}; touched.append(int(m[1]) // 8)
        elif m := re.match(r"\s*ror (x[12]), \1, #(\d+)", line):
            emitted[registers[m[1]]] = int(m[2])
    assert touched == list(range(25)) and emitted == rotations
    assert set(re.findall(r"\bx(\d+)\b", asm)) <= {"0", "1", "2"}
    assert not re.search(r"\b(sp|bl|blr)\b", asm)
    build = load(LANE / "candidate/build/hash-33.build.json")
    assert build["build_exit"] == 0 and build["parameters"] == ["Thunder-512"]
    for rel, digest in build["inputs_sha256"].items():
        assert sha(LANE / "candidate/project" / rel) == sha(Path(build["source_snapshot"]) / rel) == digest
    libraries = result["libraries"]
    for entry in libraries.values():
        assert sha(Path(entry["path"])) == entry["sha256"]
    paths = {s: [str(LANE / f"formal-{s}-{i}.json") for i in range(3)]
             for s in ("installed", "candidate")}
    for side in paths:
        for i, p in enumerate(paths[side]):
            cmd = load(LANE / f"formal-{side}-{i}.command.json")
            assert load(LANE / f"formal-{side}-{i}.exit.json")["exit"] == 0
            assert cmd["argv"] == [str(LANE / "timing-runner"), "speed-cpu",
                                   libraries[side]["path"], "30", p, "56", "256"]
    timing = review("hash-33", "Thunder-512", paths, 256)
    assert timing == result["performance"] and timing["parent_timing_gate"] == "PASS"
    kat = load(LANE / "kat-parity.json")
    count, hashes = 0, {}
    assert kat["status"] == "PASS"
    for rel, entry in kat["files"].items():
        a, b = [LANE / f"kat-{s}" / rel for s in ("installed", "candidate")]
        assert a.read_bytes() == b.read_bytes() and sha(a) == entry["sha256"]
        assert len(re.findall(r"(?m)^Msg_Len = ", a.read_text())) == entry["records"]
        assert len(re.findall(r"(?m)^Dst = [0-9A-F]{128}$", a.read_text())) == entry["records"]
        count += entry["records"]; hashes[rel] = sha(a)
    assert count == 4100
    api, oracle = load(LANE / "parent-api.json"), load(LANE / "arithmetic-oracle.json")
    assert api["status"] == oracle["status"] == "PASS"
    assert api["paired_exact_checks"] == len(api["records"]) == 1232
    assert all(v["exact_equal"] for v in api["records"])
    assert oracle["independent_pho_and_permutation_cases"] == 300
    assert oracle["independent_complete_hash_cases"] == 64
    timing.update({"baseline_HEAD": baseline["head"], "parent_source_gate": "PASS",
                   "parent_correctness_gate": "PASS", "result_sha256": sha(LANE / "result.json"),
                   "manifest_count": len(proof["files"]), "libraries": libraries,
                   "kat_records_per_side": count, "kat_sha256": hashes,
                   "kat_scope": "Complete generated KAT parity; submitted-vector comparison not performed.",
                   "normalized_flags": {k: build[k].replace(str(LANE / "candidate/project"), "<PROJECT>")
                                        for k in ("compile_flags", "cxxflags", "assembly_flags")},
                   "patch_outputs_sha256": {rel: hashlib.sha256(content).hexdigest() for rel, content in patch.items()},
                   "source_review": "Executable C tokens equal reference except external PHO declaration. All 25 fixed rotations equal reference constants; 200-byte caller-saved leaf.",
                   "publication_line_endings": "LF; unused archival overlay header has a final LF appended. Header is not selected by implementation.json; builder inventory still records it. Accepted cache patch/header bytes remain unchanged.",
                   "accepted_overlay_sha256": {rel: hashlib.sha256(content).hexdigest()
                                               for rel, content in outputs().items()}})
    (HERE / "thunder512-parent-review.json").write_text(json.dumps(timing, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "artifacts": len(proof["files"]),
                      "wall": timing["statistics"]["wall"]["e2e_reduction_percent"]}))


if __name__ == "__main__":
    main()
