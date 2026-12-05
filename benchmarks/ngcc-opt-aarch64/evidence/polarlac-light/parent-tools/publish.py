"""Archive four reviewed outcomes and append three exact accepted API overlays."""
import csv
import io
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r04"))
from publish import Archive, encode, digest, nonbinary, archivable
sys.path.pop(0)
from review_signatures import load, HERE, REPO
from review_api_samples import review, sha

TABLE = REPO / "benchmarks/ngcc-opt-aarch64/comparison.csv"
START = "9140d0a477c6318b5c3275fde9938be97a3df83501626b48ed1c4122ba7bb10a"
CASES = {
    "bit128": ("bit-128", "BiT", "sign"),
    "tsuov128": ("tsuov-128", "TSUOV", "sign"),
    "polarlaclight": ("polarlac-light", "PolarLAC", "kem"),
    "yuanyang512": ("yuanyang-512", "YuanYang.KEM", "kem"),
}

def identity(row):
    return tuple(row[k] for k in ("candidate_id", "parameter", "backend", "api", "operation"))

def bind_records(archive, root, value):
    if isinstance(value, dict):
        if value.get("sha256") and ("path" in value or "resolved" in value):
            raw = value.get("resolved", value.get("path"))
            path = Path(raw)
            if not path.is_absolute():
                path = root / path
            if path.is_file():
                assert sha(path) == value["sha256"], str(path)
                if not nonbinary(path) or path.suffix in (".bin", ".tar"):
                    archive.cache_only[str(path)] = value["sha256"]
        for child in value.values():
            bind_records(archive, root, child)
    elif isinstance(value, list):
        for child in value:
            bind_records(archive, root, child)

def prepare(entry, fields, original):
    name, candidate, parameter = entry["name"], entry["candidate_id"], entry["parameter"]
    folder, algorithm, category = CASES[name]
    lane = Path(entry["lane"])
    sealed = lane / "sealed" if name == "bit128" else lane
    raw = sealed / "raw" if name == "bit128" else lane
    parent = load(HERE / (name + "-parent-review.json"))
    result = load(sealed / "result.json")
    decision = result.get("decision", result.get("status"))
    assert parent["decision"] == decision
    assert all(parent[k] == "PASS" for k in ("parent_source_gate", "parent_evidence_gate", "parent_correctness_gate"))
    assert parent["result_sha256"] == sha(sealed / "result.json")
    api = load(HERE / (name + "-parent-api.json"))
    receipt = load(HERE / (name + "-parent-api-receipt.json"))
    assert api["status"] == "PASS" and api["libraries"] == parent["libraries"]
    assert receipt["exit"] == 0 and sha(Path(receipt["result"])) == receipt["result_sha256"]
    assert sha(Path(receipt["log"])) == receipt["log_sha256"]
    operations = ("keygen", "sign", "verify") if category == "sign" else ("keygen", "encaps", "decaps")
    paths = {side: [str(raw / f"formal-{side}-{i}.json") for i in range(3)] for side in ("installed", "candidate")}
    timing = review(candidate, parameter, paths, operations,
        metadata_instance="YuanYang-KEM" if name == "yuanyang512" else None)
    assert timing["statistics"] == parent["statistics"]
    assert timing["raw_sha256"] == parent["raw_sha256"]
    assert timing["parent_timing_gate"] == parent["parent_timing_gate"]
    assert (decision == "PROMOTE") == (timing["parent_timing_gate"] == "PASS")
    archive = Archive()
    proof_path = sealed / ("manifests/proof-manifest.json" if name == "bit128" else "proof-manifest.json")
    source_path = sealed / ("manifests/source-manifest.json" if name == "bit128" else "source-manifest.json")
    proof, source = load(proof_path), load(source_path)
    for rel, expected in (proof if name == "bit128" else proof["files"]).items():
        archive.bound(sealed, rel, expected)
    if name == "bit128":
        for rel, expected in source.items():
            archive.bound(sealed, "source/" + rel, expected)
    else:
        for rel, record in source["files"].items():
            if isinstance(record, str):
                archive.bound(lane, rel, record)
            else:
                archive.bound(lane, record["snapshot"], record["sha256"])
    seal = load(sealed / "FINAL-BINDING.json")
    for rel, expected in seal.get("files", {}).items():
        archive.bound(sealed, rel, expected)
    for value in (source, proof, seal, result):
        bind_records(archive, sealed, value)
    archive.copy(proof_path, "lane/" + str(proof_path.relative_to(sealed)))
    archive.copy(source_path, "lane/" + str(source_path.relative_to(sealed)))
    for path in sealed.iterdir():
        if path.is_file() and archivable(path) and nonbinary(path):
            archive.copy(path, "lane/" + path.name)
    for directory in ("timing-source", "proof-source", "source-snapshot", "runner-provenance", "dependency-closure"):
        root = lane / directory
        if root.is_dir():
            archive.tree(root, "lane/" + directory, full=True)
    for side in paths:
        library = parent["libraries"][side]
        assert sha(Path(library["path"])) == library["sha256"]
        archive.cache_only[library["path"]] = library["sha256"]
        for filename in paths[side]:
            archive.copy(Path(filename), "raw/" + Path(filename).name, timing["raw_sha256"][filename])
    kats = [raw / f"kat-{side}" for side in paths]
    kat_files = list(kats[0].glob("KAT_*.txt"))
    assert len(kat_files) == 1
    filename = kat_files[0].name
    assert (kats[0] / filename).read_bytes() == (kats[1] / filename).read_bytes()
    assert sha(kats[0] / filename) == parent["kat_sha256"] and parent["kat_records_per_side"] == 100
    for side, directory in zip(paths, kats):
        archive.copy(directory / filename, f"generated-kat/{side}/{filename}", parent["kat_sha256"])
    for path in HERE.iterdir():
        if path.is_file() and nonbinary(path) and (path.name.startswith(name + "-") or path.suffix == ".py" or
            path.name in ("baseline.json", "agents.json", "assignments.json", "contract.md")):
            archive.copy(path, "parent-tools/" + path.name)
    archive.copy(HERE / (name + "-parent-review.json"), "parent-review.json")
    rows, verified = [], None
    if decision == "PROMOTE":
        out = HERE / (name + "-parent-build")
        verified = load(out / "verified.json")
        assert verified["status"] == "PASS"
        for k in ("source_inputs_equal_accepted", "normal_flags_equal", "exports_equal",
                  "undefined_symbols_equal", "native_dependencies_equal"):
            assert verified[k] is True
        for command in verified["commands"]:
            assert command["exit"] == 0 and sha(out / command["log"]) == command["sha256"]
        report_path = out / f"build/{candidate}.build.json"
        report, accepted = load(report_path), load(Path(parent["accepted_build_path"]))
        assert sha(report_path) == verified["build_receipt"]["sha256"]
        assert report["inputs_sha256"] == accepted["inputs_sha256"] == parent["patch_outputs_sha256"]
        archive.copy(Path(parent["accepted_build_path"]), "accepted-build.json")
        archive.cache_only[verified["module"]["path"]] = verified["module"]["sha256"]
        assert sha(Path(verified["module"]["path"])) == verified["module"]["sha256"]
        archive.tree(out, "parent", full=False)
        for rel, expected in report["inputs_sha256"].items():
            archive.copy(Path(accepted["source_snapshot"]) / rel, "accepted-source/" + rel, expected)
            archive.copy(REPO / rel, "parent-source/" + rel, expected)
        for rel, expected in verified["reference_and_adapted_api_sha256"].items():
            path = out / "work/api" / rel.removeprefix("adapted-api/") if rel.startswith("adapted-api/") else REPO / rel
            archive.copy(path, "reference-source/" + rel, expected)
        for operation in (*operations, "end_to_end"):
            row = dict.fromkeys(fields, "")
            row.update(category=category, candidate_id=candidate, algorithm=algorithm, parameter=parameter,
                backend="AArch64_Assembly", api="reference", operation=operation, samples="90")
            stat = timing["statistics"]["wall"]["candidate"][operation]
            assert stat["samples"] == 90
            for field in ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"):
                row[field] = f"{stat[field]:.6f}"
            assert identity(row) not in original
            rows.append(row)
    wall, cpu = [timing["statistics"][clock]["e2e_reduction_percent"] for clock in ("wall", "cpu")]
    archive.files["README.md"] = (
        f"# {parameter} AArch64 evidence\n\nDecision: **{decision}**. "
        f"Wall mean/median reductions: {wall['mean']:.2f}% / {wall['median']:.2f}%; "
        f"CPU: {cpu['mean']:.2f}% / {cpu['median']:.2f}%.\n\n"
        "Complete reference APIs use three batches of 30 samples per side. Every wall/CPU sample is retained. "
        "end_to_end is the per-sample sum of the three API stage measurements. "
        "All public output checksums are reconstructed from actual complete records.\n\n"
        f"KAT scope: {parent['kat_scope']}\n\n"
        "Independent parent checks include exact keys, secrets, public outputs, DRNG state, "
        "cross-library operations, rejection behavior, guards and integer arithmetic oracles. "
        "Sanitizer scope and exclusions remain in the sealed report; assembly is uninstrumented.\n\n"
        + ("Ordinary parent O2 rebuild preserves exact accepted source bytes, flags, exports and dependencies "
           "and passes full API/integer checks.\n\n" if verified else
           "This experiment is HOLD. Its evidence is archived; source and measured rows are not promoted.\n\n")
        + "[Sealed report](lane/RESULT.md) | [Parent review](parent-review.json) | "
        "[Raw samples](raw/) | [Generated KATs](generated-kat/) | [Publication](publication.json)\n\n"
        "Original proof bytes are preserved. Binary identities refer to cache-only artifacts. "
        "Complete secret transcripts are retained in parent-tools and parent API JSON. "
        "manifest.json hashes every repository evidence file except itself.\n").encode()
    publication = dict(candidate_id=candidate, parameter=parameter, decision=decision, rows=rows,
        source_table_sha256=START, preserved_rows=2058, statistics=timing["statistics"],
        baseline_head=parent["baseline_HEAD"], kat_records_per_side=100, kat_sha256=parent["kat_sha256"],
        kat_scope=parent["kat_scope"], reference_bytes_equal=True,
        sealed_result_sha256=parent["result_sha256"], full_cache_proof=str(sealed),
        cache_only_identities=archive.cache_only, parent_verification=verified)
    return folder, archive, publication

def main():
    assert not sys.flags.optimize
    baseline = load(HERE / "baseline.json")
    before = TABLE.read_bytes()
    assert digest(before) == START and before == (HERE.parent / "breadth-r07/baseline.csv").read_bytes()
    assert before.startswith((HERE / "baseline.csv").read_bytes())
    assert load(HERE.parent / "breadth-r05/publication-review.json")["published_table_sha256"] == START
    reader = csv.DictReader(io.StringIO(before.decode()))
    fields, old = reader.fieldnames, list(reader)
    original = {identity(row) for row in old}
    assert len(old) == len(original) == 2058 and before.endswith(b"\n")
    for rel, expected in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == expected
    prepared = [prepare(e, fields, original) for e in load(HERE / "agents.json")["agents"]]
    rows = [r for _, _, p in prepared for r in p["rows"]]
    assert len(rows) == len({identity(r) for r in rows}) == 12
    stream = io.StringIO(newline="")
    csv.DictWriter(stream, fieldnames=fields, lineterminator="\n").writerows(rows)
    after = before + stream.getvalue().encode()
    assert len(list(csv.DictReader(io.StringIO(after.decode())))) == 2070
    index = TABLE.parent / "README.md"
    index_before = index.read_bytes()
    for folder, archive, publication in prepared:
        assert not (TABLE.parent / "evidence" / folder).exists()
        publication["published_table_sha256"] = digest(after)
        archive.files["publication.json"] = encode(publication)
        archive.files["artifact-origins.json"] = encode(archive.origins)
        archive.files["manifest.json"] = encode({rel: digest(content) for rel, content in archive.files.items()})
    assert TABLE.read_bytes() == before and index.read_bytes() == index_before
    for rel, expected in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == expected
    for folder, archive, _ in prepared:
        for rel, content in archive.files.items():
            dest = TABLE.parent / "evidence" / folder / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as output:
                output.write(content)
            assert sha(dest) == digest(content)
    TABLE.write_bytes(after)
    links = "\n\n".join(f"[{p['parameter']} {p['decision']} evidence](evidence/{folder}/README.md)."
        for folder, _, p in prepared)
    index.write_bytes(index_before + ("\n\n" + links + "\n").encode())
    assert TABLE.read_bytes().startswith(before)
    receipt = dict(status="PASS", added_rows=12, total_rows=2070, preserved_rows=2058,
        existing_table_prefix_bytes_equal=True, reference_bytes_equal=True,
        source_table_sha256=START, published_table_sha256=digest(after),
        evidence={folder: len(archive.files) for folder, archive, _ in prepared})
    (HERE / "publication-review.json").write_bytes(encode(receipt))
    print(json.dumps(receipt))

if __name__ == "__main__":
    main()
