"""Publish BiT256 only after every independent parent gate passes."""
import csv
import io
import json
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "breadth-r04"))
from publish import Archive, digest, encode, sha
sys.path.insert(0, str(HERE.parent / "breadth-r06"))
from review_api_samples import review

REPO = Path("/Users/bytedance/dev/PQForge")
TABLE = REPO / "benchmarks/ngcc-opt-aarch64/comparison.csv"
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/bit256-breadth-r08")
SEALED = LANE / "sealed"
OUT = HERE / "bit256-parent-build"
RECEIPTS = HERE / "bit256-publication"
START = "607df1a8666b5546f748c3b0e03ec1b2f96c5d4f535abb5860a645276b4ca222"

def load(path):
    return json.loads(path.read_bytes())

def identity(row):
    return tuple(row[k] for k in ("candidate_id", "parameter", "backend", "api", "operation"))

def main():
    before = TABLE.read_bytes()
    assert digest(before) == START and before == (HERE.parent / "breadth-r10/baseline.csv").read_bytes()
    reader = csv.DictReader(io.StringIO(before.decode()))
    fields, old = reader.fieldnames, list(reader)
    assert len(old) == len({identity(r) for r in old}) == 2078
    parent = load(HERE / "bit256-parent-review.json")
    result = load(SEALED / "result.json")
    assert result["decision"] == parent["decision"] == "PROMOTE"
    assert parent["result_sha256"] == sha(SEALED / "result.json")
    assert all(parent[k] == "PASS" for k in ("parent_source_gate", "parent_evidence_gate",
        "parent_correctness_gate", "parent_timing_gate"))
    verified = load(OUT / "verified.json")
    assert verified == parent["parent_verification"] and verified["status"] == "PASS"
    for key in ("source_inputs_equal_accepted", "source_tokens_equal_accepted", "normal_flags_equal",
                "exports_equal", "undefined_symbols_equal", "native_dependencies_equal"):
        assert verified[key] is True
    for command in verified["commands"]:
        assert command["exit"] == 0 and sha(OUT / command["log"]) == command["sha256"]
    assert load(OUT / "integer-api.json")["all90_checksums_per_side_reconstructed"]
    assert (OUT / "api-transcript.bin").read_bytes() == (LANE / "api-transcript.bin").read_bytes()
    raw = {side: [str(SEALED / f"raw/formal-{side}-{i}.json") for i in range(3)]
        for side in ("installed", "candidate")}
    timing = review("sign-02", "BiT-256", raw, ("keygen", "sign", "verify"))
    rounding_differences = []
    def same_stats(actual, expected, path=""):
        if isinstance(actual, dict):
            assert set(actual) == set(expected), path
            for key in actual:
                same_stats(actual[key], expected[key], path + "/" + key)
        elif actual != expected:
            assert isinstance(actual, (int, float)) and isinstance(expected, (int, float))
            assert math.isclose(actual, expected, rel_tol=1e-14, abs_tol=1e-12), path
            rounding_differences.append(dict(field=path, recomputed=actual, parent=expected))
    same_stats(timing["statistics"], parent["statistics"])
    assert timing["raw_sha256"] == parent["raw_sha256"] and timing["parent_timing_gate"] == "PASS"
    archive = Archive()
    for relative, expected in load(SEALED / "manifests/proof-manifest.json").items():
        archive.bound(SEALED, relative, expected)
    for relative, expected in load(SEALED / "manifests/source-manifest.json").items():
        archive.bound(SEALED, "source/" + relative, expected)
    archive.tree(SEALED / "manifests", "sealed-manifests", full=True)
    archive.copy(SEALED / "FINAL-BINDING.json", "FINAL-BINDING.json")
    for library in parent["libraries"].values():
        archive.bound(LANE, library["path"], library["sha256"])
    archive.bound(LANE, str(LANE / "timing-runner"), sha(LANE / "timing-runner"))
    archive.bound(LANE, str(LANE / "api-parity"), sha(LANE / "api-parity"))
    for path in (LANE / "api-transcript.bin", OUT / "api-transcript.bin"):
        archive.bound(LANE, str(path), sha(path))
    for path, expected in parent["raw_sha256"].items():
        archive.copy(Path(path), "raw/" + Path(path).name, expected)
    for side in raw:
        kat = LANE / f"kat-{side}/KAT_SIG_BiT-256.txt"
        archive.copy(kat, f"generated-kat/{side}/{kat.name}", parent["kat_sha256"])
    report_path = OUT / "build/sign-02.build.json"
    report, accepted = load(report_path), load(Path(parent["accepted_build_path"]))
    assert sha(report_path) == verified["build_receipt"]["sha256"]
    assert report["inputs_sha256"] == accepted["inputs_sha256"] == parent["accepted_overlay_sha256"]
    archive.copy(Path(parent["accepted_build_path"]), "accepted-build.json")
    for relative, expected in accepted["inputs_sha256"].items():
        assert sha(REPO / relative) == expected
        archive.copy(Path(accepted["source_snapshot"]) / relative, "accepted-source/" + relative, expected)
        archive.copy(REPO / relative, "parent-source/" + relative, expected)
    for relative, expected in verified["reference_and_adapted_api_sha256"].items():
        path = OUT / "work/api" / relative.removeprefix("adapted-api/") if relative.startswith("adapted-api/") else REPO / relative
        archive.copy(path, "reference-source/" + relative, expected)
    archive.tree(OUT, "parent")
    archive.bound(LANE, verified["module"]["path"], verified["module"]["sha256"])
    tools = ("review_bit.py", "parent_bit.py", "bit_integer_model.py", "prepare_bit_parent.py",
        "build_parent.py", "check_bit_parent.py", "publish_bit.py", "verify_bit_publication.py",
        "verify_bit_index.py", "bit256-parent-review.json")
    for name in tools:
        archive.copy(HERE / name, "parent-tools/" + name)
    for directory, filenames in (
        ("breadth-r06", ("review_api_samples.py", "parent_signature_api.py")),
        ("breadth-r03", ("parent_kem_api.py",))):
        for name in filenames:
            archive.copy(HERE.parent / directory / name, f"parent-tools/{directory}/{name}")
    archive.copy(HERE / "bit256-parent-review.json", "parent-review.json")
    new = []
    for operation in ("keygen", "sign", "verify", "end_to_end"):
        row = dict.fromkeys(fields, "")
        row.update(category="sign", candidate_id="sign-02", algorithm="BiT", parameter="BiT-256",
            backend="AArch64_Assembly", api="reference", operation=operation, samples="90")
        stat = timing["statistics"]["wall"]["candidate"][operation]
        assert stat["samples"] == 90
        for key in ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"):
            row[key] = f"{stat[key]:.6f}"
        assert identity(row) not in {identity(r) for r in old}
        new.append(row)
    stream = io.StringIO(newline="")
    csv.DictWriter(stream, fieldnames=fields, lineterminator="\n").writerows(new)
    after = before + stream.getvalue().encode()
    publication = dict(candidate_id="sign-02", parameter="BiT-256", decision="PROMOTE", rows=new,
        source_table_sha256=START, preserved_rows=2078, published_table_sha256=digest(after),
        baseline_head=parent["baseline_HEAD"], statistics=timing["statistics"],
        kat_records_per_side=100, kat_sha256=parent["kat_sha256"],
        sealed_result_sha256=parent["result_sha256"], reference_bytes_equal=True,
        accepted_source_inputs_sha256=accepted["inputs_sha256"],
        parent_source_inputs_sha256=report["inputs_sha256"],
        cache_only_identities=archive.cache_only, full_cache_proof=str(SEALED),
        parent_verification=verified)
    archive.files["README.md"] = (
        "# BiT-256 AArch64 evidence\n\n"
        "The N=512 incomplete NTT uses an eight-lane AArch64 butterfly for blocks of at least eight; "
        "scalar tails, twiddle tables, reduction cadence and the two-coefficient product are preserved. "
        "BiT128 sources and its default configuration remain byte-exact.\n\n"
        "Complete keygen/sign/verify wall mean and median reductions are 3.66% and 3.38%; "
        "process CPU reductions are 4.14% and 3.62%. Three paired batches retain 30 samples each. "
        "end_to_end sums the three complete operations for each sample.\n\n"
        "100 complete generated KAT records per side match exactly. Official submitted vectors were "
        "not compared. Independent parent checks reconstruct all 90 formal checksums per side from "
        "exact keys, secrets, signatures and DRNG records. The ordinary O2 build passes 202 paired "
        "API checks, 768 independent integer checks and a binary transcript with 12 API cases, "
        "48 cross-verifications, 240 failures and 256 signed NTT pipelines. Exact flags, source "
        "closure, symbols and native dependencies are verified.\n\n"
        "The lane's complete selected C sources and harness pass ASan/UBSan without exclusions; "
        "assembly and system libraries are uninstrumented. See original result.json for the full scope.\n\n"
        "[Parent review](parent-review.json) | [Ordinary build](parent/verified.json) | "
        "[Integer/API records](parent/integer-api.json) | [Raw samples](raw/) | "
        "[Generated KATs](generated-kat/) | [Publication](publication.json)\n\n"
        "Original source and manifest bytes are preserved. artifact-origins.json binds each copied "
        "file to its cache source; manifest.json hashes every archive file except itself. "
        "Binary and transcript identities retained in cache are in publication.json.\n"
    ).encode()
    archive.files["publication.json"] = encode(publication)
    archive.files["artifact-origins.json"] = encode(archive.origins)
    archive.files["manifest.json"] = encode({rel: digest(data) for rel, data in archive.files.items()})
    root = TABLE.parent / "evidence/bit-256"
    assert not root.exists()
    index = TABLE.parent / "README.md"
    index_before = index.read_bytes()
    old_count = "当前包含 111 个候选、518 个参数、2078 行操作统计。".encode()
    assert index_before.count(old_count) == 1
    assert TABLE.read_bytes() == before
    for relative, data in archive.files.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as output:
            output.write(data)
        assert sha(path) == digest(data)
    TABLE.write_bytes(after)
    index.write_bytes(index_before.replace(old_count,
        "当前包含 111 个候选、519 个参数、2082 行操作统计。".encode())
        + b"\n\n[BiT-256 evidence](evidence/bit-256/README.md).\n")
    receipt = dict(status="PASS", added_rows=4, total_rows=2082, preserved_rows=2078,
        existing_table_prefix_bytes_equal=True, reference_bytes_equal=True,
        source_table_sha256=START, published_table_sha256=digest(after),
        evidence={"bit-256": len(archive.files)}, floating_rounding_differences=rounding_differences)
    RECEIPTS.mkdir(exist_ok=True)
    (RECEIPTS / "publication-review.json").write_bytes(encode(receipt))
    print(json.dumps(receipt))

if __name__ == "__main__":
    main()
