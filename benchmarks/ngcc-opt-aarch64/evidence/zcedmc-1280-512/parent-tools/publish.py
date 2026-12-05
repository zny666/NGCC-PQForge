"""Publish two verified ZC overlays and archive all four sealed outcomes."""
import csv
import io
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r04"))
from publish import Archive, encode, digest, nonbinary, archivable
from review_hash_samples import review

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
TABLE = REPO / "benchmarks/ngcc-opt-aarch64/comparison.csv"
CASES = {"zcdm512": ("zcdm-1280-512", "ZC-DM"),
         "zcdmc512": ("zcdmc-1280-512", "ZC-DMC"),
         "zcedmc512": ("zcedmc-1280-512", "ZC-EDMC"),
         "wchain512": ("wchain-v1-512", "WChain")}


def load(path):
    return json.loads(path.read_text())


def sha(path):
    return digest(path.read_bytes())


def identity(row):
    return tuple(row[k] for k in ("candidate_id", "parameter", "backend", "api", "operation"))


def main():
    baseline, entries = load(HERE / "baseline.json"), load(HERE / "agents.json")["agents"]
    before = TABLE.read_bytes()
    assert before == (HERE / "baseline.csv").read_bytes()
    assert sha(TABLE) == baseline["table_sha256"] and before.endswith(b"\n")
    reader = csv.DictReader(io.StringIO(before.decode()))
    fields, old = reader.fieldnames, list(reader)
    assert len(old) == len({identity(r) for r in old}) == 2054
    for relative, expected in baseline["reference_hashes"].items():
        assert sha(REPO / relative) == expected
    prepared, added = [], []
    for entry in entries:
        name, candidate, parameter = entry["name"], entry["candidate_id"], entry["parameter"]
        folder, algorithm = CASES[name]
        lane = Path(entry["lane"])
        result = load(lane / "result.json")
        parent = load(HERE / (name + "-parent-review.json"))
        assert parent["parent_source_gate"] == parent["parent_evidence_gate"] == "PASS"
        assert parent["result_sha256"] == sha(lane / "result.json")
        assert parent["decision"] == result["decision"]
        assert load(HERE / (name + "-parent-api.json"))["status"] == "PASS"
        for side in ("installed", "candidate"):
            assert load(HERE / (name + "-" + side + "-oracle.json"))["status"] == "PASS"
        paths = {side: [str(lane / f"formal-{side}-{batch}.json") for batch in range(3)]
                 for side in ("installed", "candidate")}
        timing = review(candidate, parameter, paths, 256)
        assert timing == result["performance"]
        archive = Archive()
        proof, source = load(lane / "proof-manifest.json"), load(lane / "source-manifest.json")
        for relative, expected in proof["files"].items():
            archive.bound(lane, relative, expected)
        for record in source["files"].values():
            archive.bound(lane, record["snapshot"], record["sha256"])
        for record in proof["cache_only_binary_identities"].values():
            assert sha(Path(record["path"])) == record["sha256"]
            archive.cache_only[record["path"]] = record["sha256"]
        for filename in ("result.json", "RESULT.md", "promotion.patch",
                         "source-manifest.json", "proof-manifest.json", "FINAL-BINDING.json"):
            if (lane / filename).is_file():
                archive.copy(lane / filename, "lane/" + filename)
        archive.tree(lane / "proof-source", "lane/proof-source", full=True)
        archive.tree(lane / "timing-source", "lane/timing-source", full=True)
        for side in paths:
            for filename in paths[side]:
                path = Path(filename)
                archive.copy(path, "raw/" + path.name, timing["raw_sha256"][filename])
            lib = result["libraries"][side]
            assert sha(Path(lib["path"])) == lib["sha256"]
            archive.cache_only[lib["path"]] = lib["sha256"]
        kat = load(lane / "kat-parity.json")
        for relative, record in kat["files"].items():
            assert record["exact_equal"]
            a, b = (lane / f"kat-{side}" / relative for side in ("installed", "candidate"))
            assert a.read_bytes() == b.read_bytes()
            for side, path in (("installed", a), ("candidate", b)):
                archive.copy(path, f"generated-kat/{side}/{relative}", record["sha256"])
        assert sum(record["records"] for record in kat["files"].values()) >= 4097
        for path in lane.iterdir():
            if path.is_file() and archivable(path) and nonbinary(path):
                archive.copy(path, "lane/" + path.name)
        archive.copy(HERE / (name + "-parent-review.json"), "parent-review.json")
        for path in HERE.iterdir():
            if path.is_file() and (path.name.startswith(name + "-") or
                path.name in ("baseline.json", "agents.json", "review_completed.py",
                              "parent_hash_api.py", "parent_zc_oracle.py", "parent_wchain_oracle.py",
                              "check_completed_apis.py", "build_parent.py", "check_parent.py", "publish.py")):
                if nonbinary(path):
                    archive.copy(path, "parent-tools/" + path.name)
        rows = []
        verified = None
        if result["decision"] == "PROMOTE":
            assert parent["parent_correctness_gate"] == parent["parent_timing_gate"] == "PASS"
            out = HERE / (name + "-parent-build")
            verified = load(out / "verified.json")
            assert verified["status"] == "PASS"
            assert all(verified[key] for key in ("source_inputs_equal_accepted", "normal_flags_equal",
                "exports_equal", "undefined_symbols_equal", "native_dependencies_equal"))
            report_path = out / f"build/{candidate}.build.json"
            report = load(report_path)
            accepted = load(lane / f"candidate/build/{candidate}.build.json")
            assert report["inputs_sha256"] == accepted["inputs_sha256"] == parent["patch_outputs_sha256"]
            assert sha(report_path) == verified["build_receipt"]["sha256"]
            assert sha(Path(verified["module"]["path"])) == verified["module"]["sha256"]
            archive.cache_only[verified["module"]["path"]] = verified["module"]["sha256"]
            archive.tree(out, "parent", full=False)
            for relative, expected in accepted["inputs_sha256"].items():
                archive.copy(Path(accepted["source_snapshot"]) / relative, "accepted-source/" + relative, expected)
                archive.copy(REPO / relative, "parent-source/" + relative, expected)
            for operation in ("hash", "end_to_end"):
                row = dict.fromkeys(fields, "")
                row.update(category="hash", candidate_id=candidate, algorithm=algorithm,
                    parameter=parameter, backend="AArch64_Assembly", api="reference",
                    operation=operation, samples="90")
                stat = timing["statistics"]["wall"]["candidate"][operation]
                for key in ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"):
                    row[key] = f"{stat[key]:.6f}"
                assert identity(row) not in {identity(r) for r in old + added}
                rows.append(row)
            added.extend(rows)
        else:
            assert result["decision"] == timing["parent_timing_gate"] == "HOLD"
        wall, cpu = (timing["statistics"][clock]["e2e_reduction_percent"] for clock in ("wall", "cpu"))
        archive.files["README.md"] = (
            f"# {parameter} AArch64 evidence\n\n"
            f"Decision: **{result['decision']}**. Wall mean/median reductions: "
            f"{wall['mean']:.2f}% / {wall['median']:.2f}%; CPU: "
            f"{cpu['mean']:.2f}% / {cpu['median']:.2f}%.\n\n"
            "Complete hash API measurements use 56-byte messages, 256 calls per sample "
            "and 90 retained samples per side. Hash and end_to_end describe the same "
            "complete operation. Raw wall/CPU elapsed times, output checksums, "
            "full generated KATs and source/dependency identities are archived.\n\n"
            "Independent parent integer digest and guarded API checks passed on both "
            "sealed libraries. Generated KAT parity is exact; submitted official "
            "vectors were not compared. Sanitizer scope and exclusions are retained "
            "in the sealed report; assembly is uninstrumented.\n\n" +
            ("Parent ordinary O2 rebuild preserves exact accepted overlay bytes, flags, "
             "exports and dependencies and passes independent API/integer checks.\n\n"
             if verified else "This direction ended with HOLD. Its patch remains an archived "
             "experiment; no source or measured table rows are promoted.\n\n") +
            "[Sealed report](lane/RESULT.md) | [Parent review](parent-review.json) | "
            "[Raw samples](raw/) | [Generated KATs](generated-kat/) | "
            "[Publication binding](publication.json)\n\n"
            "Original proof bytes are preserved. Binary identities refer to cache-only "
            "artifacts. manifest.json seals all repository evidence except itself.\n").encode()
        publication = dict(candidate_id=candidate, parameter=parameter, decision=result["decision"],
            baseline_head=baseline["head"], added_rows=rows, statistics=timing["statistics"],
            source_table_sha256=baseline["table_sha256"], preserved_rows=2054,
            generated_kat=kat["files"], reference_bytes_equal=True,
            sealed_result_sha256=sha(lane / "result.json"), full_cache_proof=str(lane),
            cache_only_identities=archive.cache_only, parent_verification=verified)
        prepared.append((folder, archive, publication))
    assert len(added) == 4
    stream = io.StringIO(newline="")
    csv.DictWriter(stream, fieldnames=fields, lineterminator="\n").writerows(added)
    after = before + stream.getvalue().encode()
    assert len(list(csv.DictReader(io.StringIO(after.decode())))) == 2058
    index = TABLE.parent / "README.md"
    index_before = index.read_bytes()
    for folder, archive, publication in prepared:
        assert not (TABLE.parent / "evidence" / folder).exists()
        publication["published_table_sha256"] = digest(after)
        archive.files["publication.json"] = encode(publication)
        archive.files["artifact-origins.json"] = encode(archive.origins)
        archive.files["manifest.json"] = encode({rel: digest(content) for rel, content in archive.files.items()})
    assert TABLE.read_bytes() == before and index.read_bytes() == index_before
    for folder, archive, publication in prepared:
        for relative, content in archive.files.items():
            destination = TABLE.parent / "evidence" / folder / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            with destination.open("xb") as output:
                output.write(content)
            assert sha(destination) == digest(content)
    TABLE.write_bytes(after)
    links = "\n\n".join(f"[{p['parameter']} {p['decision']} evidence](evidence/{folder}/README.md)."
                         for folder, _, p in prepared)
    index.write_bytes(index_before + ("\n\n" + links + "\n").encode())
    assert TABLE.read_bytes().startswith(before)
    for relative, expected in baseline["reference_hashes"].items():
        assert sha(REPO / relative) == expected
    receipt = dict(status="PASS", added_rows=4, total_rows=2058, preserved_rows=2054,
        existing_table_prefix_bytes_equal=True, reference_bytes_equal=True,
        source_table_sha256=baseline["table_sha256"], published_table_sha256=digest(after),
        evidence={folder: len(archive.files) for folder, archive, _ in prepared})
    (HERE / "publication-review.json").write_bytes(encode(receipt))
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()
