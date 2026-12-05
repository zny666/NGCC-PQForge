"""Parent independent sealed evidence, raw samples and minimal ZC source review."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r04"))
from review_hash_samples import review
from review_thunder import tokens
from parent_zc_oracle import digest as zc_digest, permutation
from parent_wchain_oracle import digest as wchain_digest

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")


def load(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def patch_outputs(lane, identity):
    outputs = {}
    for block in (lane / "promotion.patch").read_text().split("diff --git ")[1:]:
        lines = block.splitlines()
        assert lines[1:3] == ["new file mode 100644", "--- /dev/null"]
        relative = lines[3].removeprefix("+++ b/")
        assert relative.startswith(f"vendor/ngcc-opt-aarch64/{identity}/")
        assert lines[4].startswith("@@ -0,0 +1,")
        no_newline = lines[-1] == "\\ No newline at end of file"
        additions = lines[5:-1] if no_newline else lines[5:]
        assert all(line.startswith("+") for line in additions)
        content = ("\n".join(line[1:] for line in additions) +
                   ("" if no_newline else "\n")).encode()
        assert (lane / "candidate/project" / relative).read_bytes() == content
        outputs[relative] = content
    assert outputs
    return outputs


def main():
    name = sys.argv[1]
    entry = next(e for e in load(HERE / "agents.json")["agents"] if e["name"] == name)
    lane, identity, parameter = Path(entry["lane"]), entry["candidate_id"], entry["parameter"]
    baseline, result = load(HERE / "baseline.json"), load(lane / "result.json")
    assert result["baseline_head"] == baseline["head"]
    assert result["id"] == identity and result["parameter"] == parameter
    proof, source = load(lane / "proof-manifest.json"), load(lane / "source-manifest.json")
    for relative, expected in proof["files"].items():
        assert sha(lane / relative) == expected, relative
    for relative, expected in baseline["reference_hashes"].items():
        assert sha(REPO / relative) == expected, relative
    for item in source["files"].values():
        assert sha(lane / item["snapshot"]) == item["sha256"]
    for item in source["tools"].values():
        assert sha(Path(item["resolved"])) == item["sha256"]
    for item in proof["cache_only_binary_identities"].values():
        assert sha(Path(item["path"])) == item["sha256"]
    if (lane / "FINAL-BINDING.json").is_file():
        binding = load(lane / "FINAL-BINDING.json")
        for relative, expected in binding["files"].items():
            assert sha(lane / relative) == expected
        assert binding["decision"] == result["decision"]
    paths = {side: [str(lane / f"formal-{side}-{i}.json") for i in range(3)]
             for side in ("installed", "candidate")}
    for side, filenames in paths.items():
        lib = result["libraries"][side]
        assert sha(Path(lib["path"])) == lib["sha256"]
        for i, filename in enumerate(filenames):
            assert load(lane / f"formal-{side}-{i}.exit.json")["exit"] == 0
            assert load(lane / f"formal-{side}-{i}.command.json")["argv"] == [
                str(lane / "timing-runner"), "speed-cpu", lib["path"], "30", filename, "56", "256"]
    timing = review(identity, parameter, paths, 256)
    assert timing == result["performance"]
    assert result["decision"] == ("PROMOTE" if timing["parent_timing_gate"] == "PASS" else "HOLD")
    kat = load(lane / "kat-parity.json")
    kat_records = 0
    for relative, item in kat["files"].items():
        a, b = (lane / f"kat-{side}" / relative for side in ("installed", "candidate"))
        assert a.read_bytes() == b.read_bytes()
        assert sha(a) == item["sha256"]
        text = a.read_text()
        assert len(re.findall(r"(?m)^Msg_Len = ", text)) == item["records"]
        assert len(re.findall(r"(?m)^Dst = [0-9A-Fa-f]{128}$", text)) == item["records"]
        kat_records += item["records"]
    assert kat_records >= 4097
    full = load(lane / "formal-full-checksums.json")["outputs"]
    for side in paths:
        record = full[side]
        message = bytes.fromhex(record["message_hex"])
        expected = wchain_digest(message, 448) if identity == "hash-34" else zc_digest(identity, message, 448, 512)
        assert expected.hex() == record["digest_hex"]
        checksum_message = bytes.fromhex(record.get("checksum_message_hex",
            record.get("runner_checksum_message_hex", ""))) or bytes([0x80]) + message[1:]
        checksum = 14695981039346656037
        encoded = len(checksum_message).to_bytes(8, "little") + checksum_message + len(expected).to_bytes(8, "little") + expected
        for byte in encoded:
            checksum = ((checksum ^ byte) * 1099511628211) & ((1 << 64) - 1)
        assert f"{checksum:016x}" == record["public_case_fnv1a64"]
        for filename in paths[side]:
            assert load(Path(filename))["public_case_fnv1a64"] == [record["public_case_fnv1a64"]] * 30
    patch = patch_outputs(lane, identity)
    source_review = "HOLD evidence retained; patch not applied."
    if result["decision"] == "PROMOTE":
        assert identity in ("hash-30", "hash-32") and len(patch) == 5
        mode = "ZC-DM" if identity == "hash-30" else "ZC-EDMC"
        root = REPO / "vendor/ngcc" / identity / mode / "Implementations/lib/low/ZuD-1280"
        old = (root / "plain/ZuD1280-plain.c").read_text()
        relative = next(r for r in patch if r.endswith("ZuD1280-plain.c"))
        new = patch[relative].decode()
        if identity == "hash-30":
            assert tokens(new) == tokens(old[:old.index("void ZuD1280_plain_Permute_12rounds(")])
        else:
            start = old.index("void ZuD1280_plain_Permute_Nrounds(")
            wrappers = """extern void pqf_zcedmc1280_rounds(ZuD1280_plain64_state *, const uint64_t *, unsigned int);
void ZuD1280_plain_Permute_Nrounds(ZuD1280_plain64_state *state, unsigned int nr) {
if (nr > ZUD1280_MAXROUNDS) nr = ZUD1280_MAXROUNDS;
pqf_zcedmc1280_rounds(state, RC + ZUD1280_MAXROUNDS - nr, nr); }
void ZuD1280_plain_Permute_6rounds(ZuD1280_plain64_state *state) {
pqf_zcedmc1280_rounds(state, RC + 6, 6); }
void ZuD1280_plain_Permute_12rounds(ZuD1280_plain64_state *state) {
pqf_zcedmc1280_rounds(state, RC, 12); }"""
            assert tokens(new) == tokens(old[:start] + wrappers)
        for suffix, reference in (("ZuD1280.h", root / "ZuD1280.h"),
                                   ("ZuD1280-plain.h", root / "plain/ZuD1280-plain.h")):
            relative = next(r for r in patch if r.endswith("/" + suffix))
            assert patch[relative] == reference.read_bytes()
        asm = next(content.decode() for relative, content in patch.items() if relative.endswith(".S"))
        executable_asm = re.sub(r"/\*.*?\*/|//[^\n]*", "", asm, flags=re.S)
        assert not re.search(r"\b(x18|x29|x30|bl|blr)\b", executable_asm)
        assert "#80" in asm and "x19, x20" in asm and "x27, x28" in asm
        config = json.loads(next(c for r, c in patch.items() if r.endswith("implementation.json")))
        assert config["parameters"] == [parameter] and config["required_features"] == []
        build = load(lane / "candidate/build" / (identity + ".build.json"))
        assert build["build_exit"] == 0 and build["parameters"] == [parameter]
        for relative, expected in build["inputs_sha256"].items():
            assert sha(lane / "candidate/project" / relative) == sha(Path(build["source_snapshot"]) / relative) == expected
        source_review = "Unchanged byte utilities, headers, constants and original API; narrow permutation replacement, 80-byte ABI frame, no reserved x18 or calls."
    timing.update(dict(baseline_HEAD=baseline["head"], decision=result["decision"],
        parent_source_gate="PASS", parent_evidence_gate="PASS", result_sha256=sha(lane / "result.json"),
        manifest_count=len(proof["files"]), source_count=len(source["files"]),
        libraries=result["libraries"], kat_records_per_side=kat_records,
        kat_scope="Complete generated KAT parity; submitted-vector comparison not performed.",
        source_review=source_review,
        patch_outputs_sha256={r: hashlib.sha256(c).hexdigest() for r, c in patch.items()},
        accepted_overlay_sha256={r: hashlib.sha256(c).hexdigest() for r, c in patch.items()},
        full_checksum_independent_oracle="PASS", limitations=result["limitations"]))
    destination = HERE / (name + "-parent-review.json")
    destination.write_text(json.dumps(timing, indent=2) + "\n")
    print(json.dumps(dict(name=name, decision=result["decision"], parent_evidence="PASS",
                         proof_files=len(proof["files"]), wall=timing["statistics"]["wall"]["e2e_reduction_percent"])))


if __name__ == "__main__":
    main()
