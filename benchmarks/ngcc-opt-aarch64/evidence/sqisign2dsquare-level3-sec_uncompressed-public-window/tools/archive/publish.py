"""Parent-only publication of four new hash rows; never build or apply patches.

Run only after parent source/correctness/timing reviews, overlay application,
build_parent.py and check_parent.py have completed for BOTH selected lanes.
All preflight checks and archive assembly precede repository writes.
"""
import csv
import hashlib
import io
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
TABLE = REPO / "benchmarks/ngcc-opt-aarch64/comparison.csv"
START = "4e6a41e5a4bb72a0f14f09e528454fac5f9c14c86da4067dee841041ff3e08b2"
CASES = {
    "vedak512": ("hash-27", "Vedak-512", "Vedak", "vedak-512"),
    "thunder512": ("hash-33", "Thunder-512", "Thunder", "thunder-512"),
}
TEXT_SUFFIXES = {
    ".json", ".py", ".c", ".h", ".S", ".s", ".inc", ".hpp", ".cpp",
    ".patch", ".log", ".stdout", ".stderr", ".txt", ".md", ".mk",
    ".map", ".sha256", ".d", ".sh",
}
BINARY_SUFFIXES = {".so", ".dylib", ".a", ".o", ".tar", ".gz", ".zip", ".xz", ".pyc"}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def digest(content):
    return hashlib.sha256(content).hexdigest()


def sha(path):
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def encode(value):
    return (json.dumps(value, indent=2, ensure_ascii=True) + "\n").encode()


def relative(value):
    path = Path(value)
    require(not path.is_absolute() and ".." not in path.parts, f"Unsafe archive path: {value}")
    return path


def lane_path(lane, value):
    path = Path(value)
    return path if path.is_absolute() else lane / relative(value)


def identity(row):
    return tuple(row[key] for key in ("candidate_id", "parameter", "backend", "api", "operation"))


def archivable(path):
    return path.suffix in TEXT_SUFFIXES or path.name in {"Makefile", "CMakeLists.txt"}


def nonbinary(path):
    if path.suffix.lower() in BINARY_SUFFIXES:
        return False
    with path.open("rb") as stream:
        prefix = stream.read(8192)
    return b"\0" not in prefix and not prefix.startswith(b"\x7fELF")


class Archive:
    def __init__(self):
        self.files = {}
        self.origins = {}
        self.cache_only = {}

    def copy(self, source, destination, expected=None):
        destination = relative(destination).as_posix()
        content = source.read_bytes()
        if expected is not None:
            require(digest(content) == expected, f"Hash mismatch: {source}")
        require(nonbinary(source), f"Binary cannot enter repository archive: {source}")
        if destination in self.files:
            require(self.files[destination] == content, f"Archive collision: {destination}")
            return
        self.files[destination] = content
        self.origins[destination] = {"cache_path": str(source), "sha256": digest(content)}

    def bound(self, lane, value, expected):
        path = lane_path(lane, value)
        require(sha(path) == expected, f"Sealed binding changed: {path}")
        if nonbinary(path):
            destination = (path.relative_to(lane).as_posix() if path.is_relative_to(lane)
                           else "external/" + path.as_posix().lstrip("/"))
            self.copy(path, "lane/" + destination, expected)
        else:
            self.cache_only[str(path)] = expected

    def tree(self, root, destination, full=False):
        require(root.is_dir(), f"Missing source closure: {root}")
        for path in sorted(root.rglob("*")):
            if path.is_file() and nonbinary(path) and (full or archivable(path)):
                self.copy(path, destination + "/" + path.relative_to(root).as_posix())


def vedak_bindings(archive, lane, value):
    if isinstance(value, dict):
        if {"path", "sha256"} <= value.keys():
            archive.bound(lane, value["path"], value["sha256"])
        for child in value.values():
            vedak_bindings(archive, lane, child)
    elif isinstance(value, list):
        for child in value:
            vedak_bindings(archive, lane, child)


def prepare(name, entry, baseline, fields, original):
    candidate, parameter, algorithm, folder = CASES[name]
    require((entry["candidate_id"], entry["parameter"]) == (candidate, parameter), name)
    lane = Path(entry["lane"])
    parent_dir = HERE / (name + "-parent-build")
    for filename in ("review_" + name.removesuffix("512") + ".py",
                     name + "-parent-review.json"):
        require((HERE / filename).is_file(), f"Parent must supply {filename}")
    result = load(lane / "result.json")
    parent = load(HERE / (name + "-parent-review.json"))
    verified = load(parent_dir / "verified.json")
    require(result["id"] == candidate and result["parameter"] == parameter, name)
    require(result["baseline_head"] == baseline["head"], "Wrong lane baseline")
    decision = result["status"] if name == "vedak512" else result["decision"]
    require(decision == "PROMOTE", f"{name} is not accepted")
    for gate in ("parent_source_gate", "parent_correctness_gate", "parent_timing_gate"):
        require(parent[gate] == "PASS", f"{name}: {gate}")
    require(parent["candidate_id"] == candidate and parent["parameter"] == parameter,
            "Parent review identity mismatch")
    require(parent["result_sha256"] == sha(lane / "result.json"), "Parent result binding changed")
    require(verified["status"] == "PASS", "Ordinary parent build verification required")
    for gate in ("source_tokens_equal_accepted", "normal_flags_equal", "exports_equal",
                 "undefined_symbols_equal", "native_dependencies_equal"):
        require(verified[gate] is True, f"{name}: {gate}")
    require(verified["commands"] and all(c["exit"] == 0 for c in verified["commands"]),
            "Parent verification commands must pass")
    for command in verified["commands"]:
        require(sha(parent_dir / relative(command["log"])) == command["sha256"],
                "Parent verification log changed")
    api = load(parent_dir / "public-api.json")
    require(api["status"] == "PASS" and api["id"] == candidate, "Parent public API gate")
    require(api["paired_exact_checks"] == verified["independent_api_checks"],
            "Parent public API receipt mismatch")
    require(load(parent_dir / "build-exit.json")["exit"] == 0, "Ordinary build exit required")

    archive = Archive()
    proof = load(lane / "proof-manifest.json")
    sources = load(lane / "source-manifest.json")
    if name == "vedak512":
        seal = load(lane / "sealed.json")
        require(seal["status"] == "PROMOTE" and seal["baseline_head"] == baseline["head"],
                "Vedak seal gate")
        sealed_files = seal["artifacts"]
        proof_files = proof["artifact_hashes"]
        vedak_bindings(archive, lane, sources)
        kats = proof["kat"]["files"]
        require(proof["kat"]["exact_equal"] is True, "Vedak KAT gate")
        child_statistics = result["statistics"]
    else:
        seal = load(lane / "FINAL-BINDING.json")
        require(seal["decision"] == "PROMOTE" and seal["baseline_head"] == baseline["head"],
                "Thunder final binding gate")
        sealed_files = seal["files"]
        proof_files = proof["files"]
        for record in sources["files"].values():
            archive.bound(lane, record["snapshot"], record["sha256"])
        archive.tree(lane / "proof-source", "lane/proof-source", full=True)
        parity = load(lane / "kat-parity.json")
        require(parity["status"] == "PASS", "Thunder KAT gate")
        kats = [{"file": filename, **record} for filename, record in parity["files"].items()]
        require(all(record["exact_equal"] for record in kats), "Thunder exact KAT parity")
        child_statistics = result["performance"]["statistics"]
    for filename, expected in sealed_files.items():
        archive.bound(lane, filename, expected)
    for filename, expected in proof_files.items():
        archive.bound(lane, filename, expected)
    archive.copy(lane / ("sealed.json" if name == "vedak512" else "FINAL-BINDING.json"),
                 "lane/" + ("sealed.json" if name == "vedak512" else "FINAL-BINDING.json"))
    for filename in ("result.json", "proof-manifest.json", "source-manifest.json",
                     "promotion.patch", "RESULT.md"):
        archive.copy(lane / filename, "lane/" + filename)
    for path in sorted(lane.iterdir()):
        if path.is_file() and archivable(path) and nonbinary(path):
            archive.copy(path, "lane/" + path.name)
    archive.tree(lane / "timing-source", "lane/timing-source", full=True)
    if name == "vedak512":
        archive.tree(lane / "dependency-snapshot", "lane/dependency-snapshot", full=True)
        archive.tree(lane / "runner-provenance", "lane/runner-provenance")

    libraries = {}
    for side, backend in (("installed", "Reference_Implementation"),
                          ("candidate", "AArch64_Assembly")):
        info = result["libraries"][side]
        require(info["backend"] == backend, "Actual backend mismatch")
        path = lane_path(lane, info["lane_path"] if name == "vedak512" else info["path"])
        require(sha(path) == info["sha256"] == parent["libraries"][side]["sha256"],
                "Reviewed library changed")
        require(Path(parent["libraries"][side]["path"]) == path, "Reviewed library path mismatch")
        libraries[side] = {"path": str(path), "sha256": info["sha256"], "backend": backend}
        archive.cache_only[str(path)] = info["sha256"]
        receipt = lane / side / "build" / (candidate + ".build.json" if side == "candidate" else "build.json")
        archive.copy(receipt, "lane/" + receipt.relative_to(lane).as_posix())
        log = lane / side / "build" / (candidate + ".build.log")
        archive.copy(log, "lane/" + log.relative_to(lane).as_posix())

    # Recompute retained samples with the existing pure-Python parent reviewer.
    from review_hash_samples import review
    paths = {side: [str(lane / f"formal-{side}-{batch}.json") for batch in range(3)]
             for side in ("installed", "candidate")}
    timing = review(candidate, parameter, paths, 256)
    require(timing["parent_timing_gate"] == "PASS", "Recomputed timing gate")
    require(timing["statistics"] == child_statistics == parent["statistics"],
            "Reviewed statistics differ from retained samples")
    require(timing["raw_sha256"] == parent["raw_sha256"], "Parent raw bindings changed")
    for side in paths:
        for filename in paths[side]:
            path = Path(filename)
            archive.copy(path, "raw/" + path.name, timing["raw_sha256"][filename])
            command_path = path.with_suffix(".command.json")
            exit_path = path.with_suffix(".exit.json")
            require(load(exit_path)["exit"] == 0, "Formal timing exit")
            require(load(command_path)["argv"] == [
                str(lane / "timing-runner"), "speed-cpu", libraries[side]["path"],
                "30", str(path), "56", "256"], "Formal command binding")
    archive.cache_only[str(lane / "timing-runner")] = sha(lane / "timing-runner")

    require(len(kats) == 2 and sum(record["records"] for record in kats) == 4100,
            "Expected both generated KAT files (4097 + 3 records)")
    kat_manifest = {}
    for record in kats:
        filename = relative(record["file"]).as_posix()
        require("/" not in filename, "KAT filename scope")
        installed, optimized = [lane / ("kat-" + side) / filename
                                for side in ("installed", "candidate")]
        require(installed.read_bytes() == optimized.read_bytes(), "Generated KAT bytes differ")
        require(parent["kat_sha256"][filename] == record["sha256"], "Parent KAT binding")
        for side, path in (("installed", installed), ("candidate", optimized)):
            archive.copy(path, f"generated-kat/{side}/{filename}", record["sha256"])
        kat_manifest[filename] = {"sha256": record["sha256"], "records": record["records"],
                                  "exact_equal": True, "archived_sides": ["installed", "candidate"]}
    require(parent["kat_records_per_side"] == 4100, "Parent KAT count")

    accepted = load(lane / f"candidate/build/{candidate}.build.json")
    report_path = parent_dir / f"build/{candidate}.build.json"
    report = load(report_path)
    require(verified["build_receipt"]["path"] == str(report_path) and
            verified["build_receipt"]["sha256"] == sha(report_path), "Parent build binding")
    require(report["build_exit"] == 0 and report["parameters"] == [parameter] and
            report["backend"] == "AArch64_Assembly", "Parent ordinary build identity")
    require(accepted["build_exit"] == 0 and accepted["parameters"] == [parameter] and
            accepted["backend"] == "AArch64_Assembly", "Accepted build identity")
    require(set(report["inputs_sha256"]) == set(accepted["inputs_sha256"]),
            "Parent overlay input scope")
    differences = {}
    for rel, accepted_hash in accepted["inputs_sha256"].items():
        relpath = relative(rel)
        cache_source = Path(accepted["source_snapshot"]) / relpath
        parent_source = Path(report["source_snapshot"]) / relpath
        parent_hash = report["inputs_sha256"][rel]
        archive.copy(cache_source, "accepted-source/" + rel, accepted_hash)
        archive.copy(parent_source, "parent-source/" + rel, parent_hash)
        require(sha(REPO / relpath) == parent_hash, "Parent overlay changed")
        if accepted_hash != parent_hash:
            ending = b"\n" if name == "thunder512" and rel.endswith(".h") else b""
            require((rel.endswith(".c") or ending) and
                    parent_source.read_bytes() == cache_source.read_bytes().replace(b"\r\n", b"\n") + ending,
                    "Only bound line-ending normalization is admitted")
            differences[rel] = {"accepted_sha256": accepted_hash, "parent_sha256": parent_hash,
                                "difference": "CRLF normalized to LF; final LF appended to unused overlay header" if ending else "CRLF normalized to LF only"}
    require(differences == verified["line_ending_equivalence"], "Normalization receipt mismatch")
    require(verified["source_inputs_equal_accepted"] == (not differences), "Byte equality receipt")
    flags = {key: report[key].replace(str(REPO), "<PROJECT>")
             for key in ("compile_flags", "cxxflags", "assembly_flags")}
    require(flags == parent["normalized_flags"], "Parent flags mismatch")
    require(flags == {key: accepted[key].replace(str(lane / "candidate/project"), "<PROJECT>")
                      for key in flags}, "Accepted ordinary flags mismatch")
    for rel, expected in parent["patch_outputs_sha256"].items():
        require(rel.startswith(f"vendor/ngcc-opt-aarch64/{candidate}/"), "Patch scope")
        require(sha(REPO / relative(rel)) == expected, "Applied parent patch changed")
    require(set(parent["patch_outputs_sha256"]) == set(report["inputs_sha256"]), "Patch/input scope")
    for rel, expected in verified["reference_and_adapted_api_sha256"].items():
        source = (parent_dir / "work/api" / relative(rel.removeprefix("adapted-api/"))
                  if rel.startswith("adapted-api/") else REPO / relative(rel))
        archive.copy(source, "reference-source/" + rel, expected)
    require(len(report["modules"]) == 1, "Exactly one parent module required")
    module = parent_dir / "build/modules" / relative(report["modules"][0]["path"])
    require(verified["module"]["path"] == str(module) and
            sha(module) == verified["module"]["sha256"] == report["modules"][0]["sha256"],
            "Parent module binding")
    archive.cache_only[str(module)] = verified["module"]["sha256"]
    for path in sorted(parent_dir.iterdir()):
        if path.is_file() and archivable(path) and nonbinary(path):
            archive.copy(path, "parent/" + path.name)
    archive.copy(report_path, "parent-build.json")
    archive.copy(parent_dir / f"build/{candidate}.build.log", "parent-build-output.txt")
    archive.copy(HERE / (name + "-parent-review.json"), "parent-review.json")
    for filename in ("review_samples.py", "review_hash_samples.py", "check_parent.py",
                     "build_parent.py", "review_vedak.py", "review_thunder.py", "publish.py",
                     "agents.json", "baseline.json"):
        archive.copy(HERE / filename, "parent-tools/" + filename)
    archive.copy(HERE.parent / "breadth-r03/parent_hash_api.py", "parent-tools/parent_hash_api.py")
    archive.copy(HERE.parent / "run_four_native.py", "parent-tools/run_four_native.py")

    rows = []
    for operation in ("hash", "end_to_end"):
        row = dict.fromkeys(fields, "")
        row.update(category="hash", candidate_id=candidate, algorithm=algorithm, parameter=parameter,
                   backend="AArch64_Assembly", api="reference", operation=operation, samples="90")
        stat = timing["statistics"]["wall"]["candidate"][operation]
        require(stat["samples"] == 90, "Published sample count")
        for field in ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"):
            row[field] = f"{stat[field]:.6f}"
        require(identity(row) not in original, "Publication must add NEW rows only")
        rows.append(row)
    wall = timing["statistics"]["wall"]["e2e_reduction_percent"]
    cpu = timing["statistics"]["cpu"]["e2e_reduction_percent"]
    mechanism = ("Bytewise nibble substitution over 40 state words uses an AArch64 leaf; "
                 "the rest of the hash API remains unchanged." if name == "vedak512" else
                 "The PHO permutation uses fixed-immediate scalar AArch64 operations; "
                 "the remaining hash API preserves the accepted reference semantics.")
    ending = ("Vedak accepted cache C source retains its original CRLF bytes. The parent "
              "published C source differs only by CRLF-to-LF normalization. Both source "
              "versions and their distinct SHA-256 receipts are archived separately.\n\n"
              if name == "vedak512" else
              "Thunder parent C normalizes CRLF to LF. Its unused overlay header "
              "also gains a final LF; both accepted and published source bytes "
              "are archived with separate hashes.\n\n")
    archive.files["README.md"] = (
        f"# {parameter} AArch64 Hash Evidence\n\n{mechanism}\n\n"
        "Paired complete hash API measurements use 56-byte messages, 30 samples in each "
        "of three batches per side and 256 calls per sample. All 90 paired public "
        "checksums agree; every sample is retained. The hash and end_to_end rows "
        "describe the same measured complete hash call, not a sum of separate stages.\n\n"
        f"Wall mean/median reductions: {wall['mean']:.2f}% / {wall['median']:.2f}%. "
        f"CPU mean/median reductions: {cpu['mean']:.2f}% / {cpu['median']:.2f}%. "
        "P95 uses linear interpolation; standard deviation is the sample statistic. "
        "Timing is single-threaded without hard CPU affinity.\n\n"
        "Both generated KAT files are archived for each side with SHA-256 hashes: "
        "4097 complete-message records plus three large-message records. Generated "
        "files agree exactly; official submitted-vector comparison was not performed. "
        "NOKAT/exit 2 from generation is distinct from a parity failure. Parent source, "
        "correctness, timing and ordinary-build verification must all pass. "
        "Sanitizer receipts describe only their actual harness scope; assembly is "
        "not sanitizer-instrumented.\n\n" + ending +
        "[Parent review](parent-review.json) | [Ordinary build binding](parent/verified.json) | "
        "[Raw samples](raw/) | [Generated KATs](generated-kat/) | "
        "[Source and proof receipts](lane/) | [Publication](publication.json)\n\n"
        "Archived sealed files are copied byte-for-byte, including original line endings. "
        "Binary modules and full project archives remain at the cache paths recorded "
        "in publication.json; artifact-origins.json maps repository copies to their "
        "original files. manifest.json hashes every archived file except itself.\n"
    ).encode()
    publication = {
        "candidate_id": candidate, "parameter": parameter, "added_rows": 2, "rows": rows,
        "source_table_sha256": START, "preserved_rows": 2050, "samples_per_side": 90,
        "hash_repetitions": 256, "statistics": timing["statistics"],
        "generated_kat": kat_manifest, "kat_scope": parent["kat_scope"],
        "reference_sha256": baseline["reference_hashes"], "reference_bytes_equal": True,
        "parent_module": verified["module"], "line_ending_equivalence": differences,
        "accepted_source_inputs_sha256": accepted["inputs_sha256"],
        "parent_source_inputs_sha256": report["inputs_sha256"],
        "full_cache_proof": {"path": str(lane), "result_sha256": sha(lane / "result.json"),
                             "proof_manifest_sha256": sha(lane / "proof-manifest.json"),
                             "source_manifest_sha256": sha(lane / "source-manifest.json")},
        "cache_only_identities": archive.cache_only,
    }
    return folder, archive, publication


def main():
    require(not sys.flags.optimize, "Run without -O: imported reviewers use assertions")
    baseline = load(HERE / "baseline.json")
    agents = load(HERE / "agents.json")
    require(baseline["table_sha256"] == START and agents["baseline_head"] == baseline["head"],
            "Frozen baseline mismatch")
    before = TABLE.read_bytes()
    require(digest(before) == START and before == (HERE / "baseline.csv").read_bytes(),
            "Comparison table is not the frozen r04 table")
    require(before.endswith(b"\n"), "Frozen CSV requires a final newline")
    reader = csv.DictReader(io.StringIO(before.decode()))
    fields, rows = reader.fieldnames, list(reader)
    require(fields == ["category", "candidate_id", "algorithm", "parameter", "backend", "api",
                       "operation", "samples", "mean_us", "median_us", "p95_us", "stdev_us",
                       "min_us", "max_us"], "Unexpected table schema")
    original = {identity(row): row for row in rows}
    require(len(rows) == len(original) == 2050, "Expected 2050 unique existing rows")
    for rel, expected in baseline["reference_hashes"].items():
        require(sha(REPO / relative(rel)) == expected, "Frozen reference changed: " + rel)
    entries = {entry["name"]: entry for entry in agents["agents"]}
    prepared = [prepare(name, entries[name], baseline, fields, original) for name in CASES]
    added = [row for _, _, publication in prepared for row in publication["rows"]]
    require(len(added) == len({identity(row) for row in added}) == 4, "Exactly four new rows")
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writerows(added)
    after = before + stream.getvalue().encode()
    require(after[:len(before)] == before, "Existing CSV bytes must remain unchanged")
    final_rows = list(csv.DictReader(io.StringIO(after.decode())))
    require(len(final_rows) == 2054 and final_rows[:2050] == rows, "Final table preservation")
    final_hash = digest(after)
    readme = TABLE.parent / "README.md"
    readme_before = readme.read_bytes()
    links = []
    for folder, archive, publication in prepared:
        destination = TABLE.parent / "evidence" / folder
        require(not destination.exists(), "Evidence destination already exists: " + str(destination))
        publication["published_table_sha256"] = final_hash
        archive.files["publication.json"] = encode(publication)
        archive.files["artifact-origins.json"] = encode(archive.origins)
        archive.files["manifest.json"] = encode({rel: digest(content)
                                                for rel, content in archive.files.items()})
        links.append(f"[{publication['parameter']} hash evidence](evidence/{folder}/README.md).")
    readme_after = readme_before + b"\n\n" + ("\n\n".join(links) + "\n").encode()

    # Last preflight before any writes; publication does not modify overlay sources.
    require(TABLE.read_bytes() == before and readme.read_bytes() == readme_before,
            "Publication targets changed during preparation")
    for rel, expected in baseline["reference_hashes"].items():
        require(sha(REPO / relative(rel)) == expected, "Reference changed during preparation")
    for folder, archive, publication in prepared:
        for rel, content in archive.files.items():
            path = TABLE.parent / "evidence" / folder / relative(rel)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as output:
                output.write(content)
            require(sha(path) == digest(content), "Archive write verification")
    require(TABLE.read_bytes() == before, "Table changed while writing evidence")
    TABLE.write_bytes(after)
    readme.write_bytes(readme_after)
    require(TABLE.read_bytes() == after, "Published table write verification")
    for rel, expected in baseline["reference_hashes"].items():
        require(sha(REPO / relative(rel)) == expected, "Reference bytes changed")
    receipt = {"source_table_sha256": START, "published_table_sha256": final_hash,
               "added_rows": 4, "changed_existing_rows": 0, "preserved_rows": 2050,
               "total_rows": 2054, "existing_table_prefix_bytes_equal": True,
               "reference_bytes_equal": True,
               "evidence": {folder: len(archive.files) for folder, archive, _ in prepared}}
    (HERE / "publication-review.json").write_bytes(encode(receipt))
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()
