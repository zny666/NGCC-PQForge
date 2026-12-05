"""Parent review of sealed source, correctness and all actual timing samples."""
import difflib
import json
from pathlib import Path
from review_samples import review, sha

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
BASE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume")
CASES = (
    ("greatwall128f", "sign-13", "GreatWall128f", 100),
    ("lynxer160f", "sign-14", "Lynxer-160f", 100),
    ("tins128", "sign-29", "Tins128", 10),
)


def load(p):
    return json.loads(p.read_text())


def check_manifest(root, records):
    for rel, digest in records.items():
        p = Path(rel) if Path(rel).is_absolute() else root / rel
        assert sha(p) == digest, str(p)
    return len(records)


def locations(lane, name, side, identity):
    if name == "lynxer160f":
        return lane / f"{side}-project", lane / f"build-{side}", lane / f"work-{side}" / identity
    return lane / side / "project", lane / side / "build", lane / side / "work" / identity


def patch_outputs(text):
    lines = text.splitlines()
    assert lines[0] == "*** Begin Patch" and lines[-1] == "*** End Patch"
    outputs = {}
    i = 1
    while i < len(lines) - 1:
        header = lines[i]
        add = header.startswith("*** Add File: ")
        assert add or header.startswith("*** Update File: ")
        rel = header.split(": ", 1)[1]
        i += 1
        if add:
            added = []
            while i < len(lines) and not lines[i].startswith("***"):
                assert lines[i].startswith("+")
                added.append(lines[i][1:])
                i += 1
            outputs[rel] = "\n".join(added) + "\n"
        else:
            content = (REPO / rel).read_text()
            cursor = 0
            while i < len(lines) and not lines[i].startswith("***"):
                assert lines[i].startswith("@@")
                i += 1
                old, new = [], []
                while i < len(lines) and not lines[i].startswith(("@@", "***")):
                    line = lines[i]
                    assert line[0] in " +-"
                    if line[0] in " -":
                        old.append(line[1:])
                    if line[0] in " +":
                        new.append(line[1:])
                    i += 1
                before, after = "\n".join(old), "\n".join(new)
                at = content.find(before, cursor)
                if i == len(lines) - 1 and content.endswith(before + "\n"):
                    at = len(content) - len(before) - 1
                assert at >= 0, rel
                content = content[:at] + after + content[at + len(before):]
                cursor = at + len(after)
            outputs[rel] = content
    return outputs


def main():
    baseline = load(HERE / "baseline.json")
    for rel, digest in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == digest
    for name, identity, parameter, kat_count in CASES:
        lane = BASE / (name + "-breadth-r02")
        result = load(lane / "result.json")
        assert result["status"] == "PROMOTE"
        assert result.get("baseline_HEAD", result.get("baseline_head")) == baseline["head"]
        manifest_counts = {}
        if name == "greatwall128f":
            manifest_counts["final"] = check_manifest(lane, load(lane / "FINAL-BINDING.json"))
            manifest_counts["proof"] = check_manifest(lane, load(lane / "proof-manifest.json"))
            sm = load(lane / "source-manifest.json")
            for side in ("installed", "candidate"):
                root, _, _ = locations(lane, name, side, identity)
                for rel, digest in sm["bindings"][side]["source_manifest"].items():
                    p = lane / "proof-source" / side / rel if rel.startswith("expanded-work/") else root / rel
                    assert sha(p) == digest, str(p)
                manifest_counts[side + "_sources"] = len(sm["bindings"][side]["source_manifest"])
        elif name == "lynxer160f":
            manifest_counts["sealed"] = check_manifest(lane, load(lane / "source-manifest.json")["files_sha256"])
            check_manifest(lane / "reference-source", load(lane / "reference-source/manifest.json"))
            check_manifest(lane, load(lane / "initial-bindings.json")["runner_sources"])
            for side in ("installed", "candidate"):
                expanded = load(lane / f"expanded-source-manifest-{side}.json")
                for rec in expanded.values():
                    assert sha(Path(rec["resolved_path"])) == rec["sha256"]
                manifest_counts[side + "_expanded"] = len(expanded)
            for rec in result["command_exit_receipts"]:
                assert sha(Path(rec["command"])) == rec["command_sha256"]
                assert sha(Path(rec["exit"])) == rec["exit_sha256"]
                assert sha(Path(rec["actual_log"])) == rec["log_sha256"]
        else:
            manifest_counts["sealed"] = check_manifest(lane, load(lane / "final-manifest.json"))
            manifest_counts["sources"] = check_manifest(lane, load(lane / "source-manifest.json")["files"])
            for marker in ("asan-confirm.main-completed", "ubsan-confirm.main-completed"):
                assert (lane / marker).read_text().startswith("PASS")
        for rel, digest in baseline["source_hashes"].items():
            if f"/{identity}/" in rel or "/_shared/" in rel:
                assert sha(REPO / rel) == digest, rel
        outputs = patch_outputs((lane / "promotion.patch").read_text())
        reports, libs = {}, {}
        for side in ("installed", "candidate"):
            root, build, work = locations(lane, name, side, identity)
            report = load(build / f"{identity}.build.json")
            assert report["build_exit"] == 0 and report["parameters"] == [parameter]
            assert "-j1" in report["command"]
            assert "-O2" in report["compile_flags"] and "-O3" not in report["compile_flags"]
            for rel, digest in report["inputs_sha256"].items():
                assert sha(root / rel) == digest
                assert sha(Path(report["source_snapshot"]) / rel) == digest
                if side == "installed":
                    assert sha(REPO / rel) == digest, rel
            lib = build / "modules" / report["modules"][0]["path"]
            assert sha(lib) == report["modules"][0]["sha256"]
            libs[side] = {"path": str(lib), "sha256": sha(lib)}
            report["normalized_flags"] = {key: report[key].replace(str(root), "<PROJECT>")
                                           for key in ("compile_flags", "cxxflags", "assembly_flags")}
            reports[side] = report
            if side == "candidate":
                for rel, content in outputs.items():
                    assert (root / rel).read_text() == content, rel
        assert reports["installed"]["normalized_flags"] == reports["candidate"]["normalized_flags"]
        kat_files = [lane / f"kat-{side}" / f"KAT_SIG_{parameter}.txt" for side in ("installed", "candidate")]
        assert kat_files[0].read_bytes() == kat_files[1].read_bytes()
        assert kat_files[0].read_text().count("Count = ") == kat_count
        exports = {}
        imports = {}
        for side in ("installed", "candidate"):
            exports[side] = sorted(line.split()[-1] for line in (lane / f"exports-{side}.log").read_text().splitlines() if line.strip())
            if (lane / f"imports-{side}.log").exists():
                imports[side] = sorted(line.strip() for line in (lane / f"imports-{side}.log").read_text().splitlines() if line.strip() and not line.endswith(":"))
        assert exports["installed"] == exports["candidate"]
        if len(imports) == 2:
            assert imports["installed"] == imports["candidate"]
        paths = {side: [str(lane / (f"formal/{side}-{batch}.json" if name == "lynxer160f" else
                                   f"formal-{side}-{batch}.json")) for batch in range(3)]
                 for side in ("installed", "candidate")}
        reviewed = review(identity, parameter, paths)
        for side in paths:
            for filename in paths[side]:
                raw = load(Path(filename))
                assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
        if name == "lynxer160f":
            for rec in result["formal"]["raw"]:
                assert sha(Path(rec["path"])) == rec["sha256"]
                side = "installed" if "/installed-" in rec["path"] else "candidate"
                assert rec["module_sha256"] == libs[side]["sha256"]
        else:
            for side in paths:
                for batch, filename in enumerate(paths[side]):
                    command = load(lane / f"formal-{side}-{batch}.command.json")
                    exit_receipt = load(lane / f"formal-{side}-{batch}.exit.json")
                    assert exit_receipt["exit"] == 0
                    assert str(libs[side]["path"]) in str(command)
                    assert str(lane / "timing-runner") in str(command)
        # AES reference bytes outside the replaced function are exact.
        if name == "greatwall128f":
            ref = REPO / f"vendor/ngcc/{identity}/Implementations/Reference_Implementation/{parameter}/aes_impl.c"
            text = ref.read_text()
            new = next(content for rel, content in outputs.items() if rel.endswith("aes_impl.c"))
            start = text.index("void aes_encrypt_block_portable(")
            end = text.index("\nvoid aes_round_function_portable(", start)
            ns = new.index("void aes_encrypt_block_portable(")
            ne = new.index("\nvoid aes_round_function_portable(", ns)
            assert text[:start] == new[:ns].replace("#include <arm_neon.h>\n", "")
            assert text[end:] == new[ne:]
        reviewed.update({
            "parent_source_gate": "PASS", "parent_correctness_gate": "PASS",
            "baseline_HEAD": baseline["head"], "result_sha256": sha(lane / "result.json"),
            "manifest_counts": manifest_counts, "patch_outputs_sha256": {
                rel: __import__("hashlib").sha256(content.encode()).hexdigest() for rel, content in outputs.items()},
            "libraries": libs, "normalized_flags": reports["candidate"]["normalized_flags"],
            "kat_records_per_side": kat_count, "kat_sha256": sha(kat_files[0]),
            "kat_scope": "Exact installed/candidate generated full-file parity; no official submitted KAT comparison",
            "exports_equal": True, "imports_equal": len(imports) == 2,
            "source_review": {
                "greatwall128f": "AES-128 AESE includes initial key XOR; nine AESE/AESMC, one AESE, final XOR. Key expansion, proof after_sbox and wide Rijndael exact.",
                "lynxer160f": "3x3 PMULL low-160-bit operands; polynomial x^160+x^5+x^3+x^2+1 folded twice; independent convolution/long-division monomial and padding tests.",
                "tins128": "Eight uint16 coefficients selected MSB-first; bitwise XOR preserves all 16 bits. Disjoint span check enables NEON; overlap keeps sequential scalar reads; nonpositive dimensions do no accesses."
            }[name],
            "p95_method": "Linear interpolation at 0.95*(n-1); parent statistics supersede lane nearest-rank P95",
        })
        (HERE / f"{name}-parent-review.json").write_text(json.dumps(reviewed, indent=2) + "\n")
        print(json.dumps({"parameter": parameter, "manifests": manifest_counts,
                          "wall": reviewed["statistics"]["wall"]["e2e_reduction_percent"],
                          "cpu": reviewed["statistics"]["cpu"]["e2e_reduction_percent"]}))


if __name__ == "__main__":
    main()
