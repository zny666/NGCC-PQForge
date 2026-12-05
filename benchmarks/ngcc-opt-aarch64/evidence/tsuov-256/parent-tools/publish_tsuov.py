"""Archive independently verified Chinith128f/Vedak768 and append six rows."""
import csv
import io
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r04"))
from publish import Archive, archivable, nonbinary, digest, encode
from review_hash_samples import review as review_hash
sys.path.pop(0)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r06"))
from review_api_samples import review as review_signature, sha

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
TABLE = REPO / "benchmarks/ngcc-opt-aarch64/comparison.csv"
START = "f97cbbe669feecef8e8733054c8968f1a1900b5050dfde32f89e96765a6964d9"
CASES = {
    "tsuov256": ("tsuov-256", "TSUOV", "sign"),
}

def load(path):
    return json.loads(path.read_bytes())

def identity(row):
    return tuple(row[k] for k in ("candidate_id", "parameter", "backend", "api", "operation"))

def bind_records(archive, root, value):
    if isinstance(value, dict):
        if value.get("sha256") and (value.get("path") or value.get("resolved")):
            path = Path(value.get("resolved") or value["path"])
            path = path if path.is_absolute() else root / path
            archive.bound(root, str(path), value["sha256"])
        for child in value.values():
            bind_records(archive, root, child)
    elif isinstance(value, list):
        for child in value:
            bind_records(archive, root, child)

def prepare(entry, fields, old):
    name, candidate, parameter = entry["name"], entry["candidate_id"], entry["parameter"]
    folder, algorithm, category = CASES[name]
    lane, out = Path(entry["lane"]), HERE / (name + "-parent-build")
    parent, result = load(HERE / (name + "-parent-review.json")), load(lane / "result.json")
    assert result.get("decision", result.get("status")) == parent["decision"] == "PROMOTE"
    assert parent["result_sha256"] == sha(lane / "result.json")
    assert all(parent[k] == "PASS" for k in ("parent_source_gate", "parent_evidence_gate",
        "parent_correctness_gate", "parent_timing_gate"))
    verified = load(out / "verified.json")
    assert verified["status"] == "PASS" and verified == parent["parent_verification"]
    assert all(verified[k] is True for k in ("source_inputs_equal_accepted", "normal_flags_equal",
        "exports_equal", "undefined_symbols_equal", "native_dependencies_equal"))
    assert load(out / "build-exit.json")["exit"] == 0
    for c in verified["commands"]:
        assert c["exit"] == 0 and sha(out / c["log"]) == c["sha256"]
    integer = load(out / "integer-api.json")
    assert integer["status"] == "PASS"
    assert integer.get("all90_checksums_per_side_reconstructed", name == "vedak768")
    archive = Archive()
    proof, source = load(lane / "proof-manifest.json"), load(lane / "source-manifest.json")
    for rel, expected in proof.get("files", proof.get("artifact_hashes", {})).items():
        archive.bound(lane, rel, expected)
    binding = load(lane / "FINAL-BINDING.json")
    for rel, expected in binding.get("files", binding.get("artifacts", {})).items():
        archive.bound(lane, rel, expected)
    if name == "chinith128f":
        for item in source["files"].values():
            archive.bound(lane, item["snapshot"], item["sha256"])
    bind_records(archive, lane, source)
    for item in source["files"].values():
        archive.bound(lane, item["snapshot"], item["sha256"])
    for item in parent["libraries"].values():
        archive.bound(lane, item["path"], item["sha256"])
    for path in lane.iterdir():
        if path.is_file() and archivable(path) and nonbinary(path):
            archive.copy(path, "lane/" + path.name)
    for directory in ("proof-source", "dependency-snapshot", "runner-provenance", "timing-source"):
        root = lane / directory
        if root.is_dir():
            archive.tree(root, "lane/" + directory, full=True)
    archive.bound(lane, str(lane / "timing-runner"), sha(lane / "timing-runner"))
    if name == "tsuov256":
        archive.bound(lane, str(lane / "api-parity"), sha(lane / "api-parity"))
        for path in (lane / "api-installed.bin", lane / "api-candidate.bin",
            out / "api-installed.bin", out / "api-candidate.bin"):
            archive.bound(lane, str(path), sha(path))

    for path in (lane / "full-installed.bin", lane / "full-candidate.bin"):
        archive.bound(lane, str(path), sha(path))
    paths = {side: [str(Path(p)) for p in parent["raw_sha256"] if f"formal-{side}-" in Path(p).name]
        for side in ("installed", "candidate")}
    paths = {side: sorted(values) for side, values in paths.items()}
    operations = ("keygen", "sign", "verify") if category == "sign" else ("hash",)
    timing = review_signature(candidate, parameter, paths, operations) if category == "sign" else review_hash(candidate, parameter, paths, 256)
    def equal_stats(a, b):
        if isinstance(a, dict):
            assert set(a) == set(b)
            for k in a:
                equal_stats(a[k], b[k])
        else:
            assert a == b or __import__("math").isclose(a, b, rel_tol=1e-14, abs_tol=1e-12)
    equal_stats(timing["statistics"], parent["statistics"])
    assert timing["raw_sha256"] == parent["raw_sha256"]
    assert timing["parent_timing_gate"] == "PASS"
    for side, filenames in paths.items():
        for filename in filenames:
            archive.copy(Path(filename), "raw/" + Path(filename).name, parent["raw_sha256"][filename])
    kats = sorted((lane / "kat-installed").glob("KAT_*.txt"))
    assert kats
    for installed in kats:
        candidate_kat = lane / "kat-candidate" / installed.name
        assert installed.read_bytes() == candidate_kat.read_bytes()
        expected = parent["kat_sha256"] if isinstance(parent["kat_sha256"], str) else parent["kat_sha256"][installed.name]
        for side, path in (("installed", installed), ("candidate", candidate_kat)):
            archive.copy(path, f"generated-kat/{side}/{path.name}", expected)
    report_path = out / f"build/{candidate}.build.json"
    report, accepted = load(report_path), load(Path(parent["accepted_build_path"]))
    assert sha(report_path) == verified["build_receipt"]["sha256"]
    assert report["inputs_sha256"] == accepted["inputs_sha256"] == parent["accepted_overlay_sha256"]
    archive.copy(Path(parent["accepted_build_path"]), "accepted-build.json")
    for rel, expected in report["inputs_sha256"].items():
        assert sha(REPO / rel) == expected
        archive.copy(Path(accepted["source_snapshot"]) / rel, "accepted-source/" + rel, expected)
        archive.copy(REPO / rel, "parent-source/" + rel, expected)
    for rel, expected in verified["reference_and_adapted_api_sha256"].items():
        path = out / "work/api" / rel.removeprefix("adapted-api/") if rel.startswith("adapted-api/") else REPO / rel
        archive.copy(path, "reference-source/" + rel, expected)
    archive.tree(out, "parent")
    archive.bound(lane, verified["module"]["path"], verified["module"]["sha256"])
    for path in HERE.iterdir():
        if path.is_file() and nonbinary(path) and (path.name.startswith(name + "-") or
            path.suffix == ".py" or path.name in ("baseline.json", "agents.json", "contract.md")):
            archive.copy(path, "parent-tools/" + path.name)
    for directory, filenames in (
        ("breadth-r06", ("review_api_samples.py", "review_signatures.py", "parent_signature_api.py")),
        ("breadth-r04", ("review_samples.py", "review_hash_samples.py")),
        ("breadth-r03", ("parent_hash_api.py", "parent_kem_api.py"))):
        for filename in filenames:
            archive.copy(HERE.parent / directory / filename, "parent-tools/" + directory + "/" + filename)
    archive.copy(HERE / (name + "-parent-review.json"), "parent-review.json")
    rows = []
    for operation in (*operations, "end_to_end"):
        row = dict.fromkeys(fields, "")
        row.update(category=category, candidate_id=candidate, algorithm=algorithm, parameter=parameter,
            backend="AArch64_Assembly", api="reference", operation=operation, samples="90")
        stat = timing["statistics"]["wall"]["candidate"][operation]
        assert stat["samples"] == 90
        for field in ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"):
            row[field] = f"{stat[field]:.6f}"
        assert identity(row) not in old
        rows.append(row)
    wall, cpu = [timing["statistics"][clock]["e2e_reduction_percent"] for clock in ("wall", "cpu")]
    mechanism = ("Four unsigned dot sums use a vector leaf with exact scalar tails. "
        "The modulo31 extension-field formulas, all remaining reference tokens and headers "
        "are preserved, along with all accepted TSUOV128 source and configuration bytes.")
    archive.files["README.md"] = (
        f"# {parameter} AArch64 evidence\n\nDecision: **PROMOTE**. {mechanism}\n\n"
        f"Complete API wall mean/median reductions: {wall['mean']:.2f}% / {wall['median']:.2f}%; "
        f"CPU: {cpu['mean']:.2f}% / {cpu['median']:.2f}%.\n\n"
        "Three paired batches retain 30 wall/CPU samples each. "
        + ("end_to_end sums complete keygen/sign/verify times for each sample. " if category == "sign" else
           "Each sample averages 256 complete hash calls; hash and end_to_end describe the same full call. ")
        + "Actual complete output records reconstruct all 90 public checksums per side.\n\n"
        f"KAT scope: {parent['kat_scope']}\n\n"
        "Ordinary parent O2 builds preserve accepted source bytes, compile flags, exports and dependencies. "
        "Parent full API and independent integer checks pass. Exact test counts and sanitizer scope "
        "are recorded in the linked receipts.\n\n"
        "[Parent review](parent-review.json) | [Ordinary build verification](parent/verified.json) | "
        "[Full integer/API records](parent/integer-api.json) | [Raw samples](raw/) | "
        "[Generated KATs](generated-kat/) | [Publication](publication.json)\n\n"
        "Original proof bytes and source line endings are preserved. Binary identities and secret "
        "transcripts retained in cache are recorded in publication.json. artifact-origins.json maps "
        "archive files to their sources; manifest.json hashes every file except itself.\n").encode()
    publication = dict(candidate_id=candidate, parameter=parameter, decision="PROMOTE", rows=rows,
        source_table_sha256=START, preserved_rows=2082, baseline_head=parent["baseline_HEAD"],
        statistics=timing["statistics"], kat_records_per_side=parent["kat_records_per_side"],
        kat_sha256=parent["kat_sha256"], sealed_result_sha256=parent["result_sha256"],
        reference_bytes_equal=True, accepted_source_inputs_sha256=accepted["inputs_sha256"],
        parent_source_inputs_sha256=report["inputs_sha256"], cache_only_identities=archive.cache_only,
        full_cache_proof=str(lane), parent_verification=verified)
    return folder, archive, publication

def main():
    before = TABLE.read_bytes()
    assert digest(before) == START and before == (HERE.parent / "breadth-r11/baseline.csv").read_bytes()
    reader = csv.DictReader(io.StringIO(before.decode()))
    fields, old = reader.fieldnames, list(reader)
    original = {identity(row) for row in old}
    assert len(old) == len(original) == 2082 and before.endswith(b"\n")
    baseline = load(HERE / "baseline.json")
    for rel, expected in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == expected
    entries = [e for e in load(HERE / "agents.json")["agents"] if e["name"] in CASES]
    prepared = [prepare(e, fields, original) for e in entries]
    rows = [r for _, _, p in prepared for r in p["rows"]]
    assert len(rows) == len({identity(r) for r in rows}) == 4
    stream = io.StringIO(newline="")
    csv.DictWriter(stream, fieldnames=fields, lineterminator="\n").writerows(rows)
    after = before + stream.getvalue().encode()
    index = TABLE.parent / "README.md"
    index_before = index.read_bytes()
    for folder, archive, publication in prepared:
        assert not (TABLE.parent / "evidence" / folder).exists()
        publication["published_table_sha256"] = digest(after)
        archive.files["publication.json"] = encode(publication)
        archive.files["artifact-origins.json"] = encode(archive.origins)
        archive.files["manifest.json"] = encode({rel: digest(data) for rel, data in archive.files.items()})
    assert TABLE.read_bytes() == before and index.read_bytes() == index_before
    for folder, archive, _ in prepared:
        for rel, data in archive.files.items():
            path = TABLE.parent / "evidence" / folder / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as output:
                output.write(data)
            assert sha(path) == digest(data)
    TABLE.write_bytes(after)
    links = "\n\n".join(f"[{p['parameter']} evidence](evidence/{folder}/README.md)." for folder, _, p in prepared)
    final_rows = list(csv.DictReader(io.StringIO(after.decode())))
    counts = (len({r["candidate_id"] for r in final_rows}),
        len({(r["candidate_id"], r["parameter"]) for r in final_rows}), len(final_rows))
    old_count = "当前包含 111 个候选、519 个参数、2082 行操作统计。".encode()
    assert index_before.count(old_count) == 1
    index_updated = index_before.replace(old_count,
        f"当前包含 {counts[0]} 个候选、{counts[1]} 个参数、{counts[2]} 行操作统计。".encode())
    index.write_bytes(index_updated + ("\n\n" + links + "\n").encode())
    assert TABLE.read_bytes().startswith(before)
    for rel, expected in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == expected
    receipt = dict(status="PASS", added_rows=4, total_rows=2086, preserved_rows=2082,
        existing_table_prefix_bytes_equal=True, reference_bytes_equal=True,
        source_table_sha256=START, published_table_sha256=digest(after),
        evidence={folder: len(archive.files) for folder, archive, _ in prepared})
    (HERE / "tsuov256-publication").mkdir(exist_ok=True)
    (HERE / "tsuov256-publication/publication-review.json").write_bytes(encode(receipt))
    print(json.dumps(receipt))

if __name__ == "__main__":
    main()
