"""Read-only, cache-independent validation of sealed SQISquare release packages."""
import hashlib
import json
import math
from pathlib import Path
import statistics

WORKFLOW = "sqisquare-public-window"
OPS = ("keygen", "sign", "verify", "end_to_end")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(path):
    return json.loads(Path(path).read_text())


def summarize(samples):
    ordered = sorted(samples)
    position = .95 * (len(ordered) - 1)
    lo, hi = math.floor(position), math.ceil(position)
    return dict(samples=len(samples), mean_us=statistics.mean(samples) / 1000,
        median_us=statistics.median(samples) / 1000,
        p95_us=(ordered[lo] + (ordered[hi] - ordered[lo]) * (position - lo)) / 1000,
        stdev_us=statistics.stdev(samples) / 1000,
        min_us=min(samples) / 1000, max_us=max(samples) / 1000)


def raw_check(raw, parameter, backend):
    assert raw["id"] == "sign-25" and raw["instance"] == parameter
    assert raw["actual_backend"] == backend
    assert raw["complete"] is True and raw["validation"] == "pass"
    assert raw["samples"] == 30 and raw["worker_threads"] == 1
    assert raw["unit"] == "ns" and raw["message_bytes"] == 56
    assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
    assert len(raw["public_case_fnv1a64"]) == 30
    for key in ("measurements", "cpu_measurements"):
        assert len(raw[key]) == 30
        for sample in raw[key]:
            assert set(sample) == set(OPS[:-1])
            assert all(isinstance(v, (int, float)) and math.isfinite(v) and v > 0
                       for v in sample.values())


def arrays_summary(arrays):
    return {clock: {side: {op: summarize([
        sum(sample.values()) if op == "end_to_end" else sample[op]
        for sample in clocks[clock]]) for op in OPS}
        for side, clocks in arrays.items()} for clock in ("wall", "cpu")}


def check_equal(actual, expected):
    assert set(actual) == set(expected)
    for key in actual:
        if isinstance(actual[key], dict):
            check_equal(actual[key], expected[key])
        else:
            assert abs(actual[key] - expected[key]) < 1.1e-6, (key, actual[key], expected[key])


def validate(dest, released=True):
    dest = Path(dest)
    manifest = load(dest / "manifest.json")
    assert manifest
    for rel, value in manifest.items():
        path = Path(rel)
        assert not path.is_absolute() and ".." not in path.parts
        assert digest(dest / rel) == value, rel
    publication = load(dest / "publication.json")
    assert publication["workflow"] == WORKFLOW and publication["decision"] == "PROMOTE"
    assert publication["candidate_id"] == "sign-25"
    parameter = publication["parameter"]
    assert parameter.startswith("SQISign2Dsquare-Level")
    assert publication["state"] == ("RELEASED" if released else "SOURCE_STAGED")
    review = load(dest / "parent-review.json")
    assert review["parameter"] == parameter and review["decision"] == "PROMOTE"
    assert publication["statistics"] == review["statistics"]
    assert len(review["raw_sha256"]) == 9
    arrays, fingerprints = {}, {}
    bound = {}
    for side in ("installed", "candidate", "current"):
        arrays[side] = {"wall": [], "cpu": []}
        for batch in range(3):
            filename = (f"incremental-current-{batch}.json" if side == "current"
                        else f"formal-{side}-{batch}.json")
            raw_path = dest / "raw" / filename
            raw = load(raw_path)
            raw_check(raw, parameter, "Reference_Implementation" if side == "installed"
                      else "AArch64_Assembly")
            hashes = [key for key in review["raw_sha256"] if Path(key).name == filename]
            assert len(hashes) == 1
            bound[hashes[0]] = digest(raw_path)
            assert review["raw_sha256"][hashes[0]] == digest(raw_path)
            fingerprints[side, batch] = raw["public_case_fnv1a64"]
            arrays[side]["wall"].extend(raw["measurements"])
            arrays[side]["cpu"].extend(raw["cpu_measurements"])
    for batch in range(3):
        assert all(fingerprints[side, batch] == fingerprints["installed", batch]
                   for side in arrays)
    computed = arrays_summary(arrays)
    for clock in computed:
        for side in arrays:
            check_equal(computed[clock][side], publication["statistics"][clock][side])
        for baseline, field in (("installed", "e2e_reduction_percent"),
                                ("current", "incremental_reduction_percent")):
            reductions = {metric: 100 * (1 -
                computed[clock]["candidate"]["end_to_end"][metric + "_us"] /
                computed[clock][baseline]["end_to_end"][metric + "_us"])
                for metric in ("mean", "median")}
            check_equal(reductions, publication["statistics"][clock][field])
            assert min(reductions.values()) >= 1 if clock == "wall" else min(reductions.values()) > 0
    assert load(dest / "campaign/parent-verification.json")["status"] == "PASS"
    assert load(dest / "campaign/current-baseline-verification.json")["status"] == "PASS"
    assert load(dest / "campaign/reference-flags-parity.json")["status"] == "PASS"
    kat = load(dest / "campaign/kat-parity.json")
    assert kat["status"] == "PASS" and kat["records_per_side"] == 100
    kat_files = [list((dest / "generated-kat" / side).glob("KAT_*.txt"))
                 for side in ("installed", "candidate")]
    assert all(len(files) == 1 for files in kat_files)
    assert kat_files[0][0].read_bytes() == kat_files[1][0].read_bytes()
    assert digest(kat_files[0][0]) == kat["sha256"]
    assert kat_files[0][0].read_text().count("Count = ") == 100
    for side in ("candidate", "parent", "current", "main"):
        api = load(dest / ("main-workspace/api.json" if side == "main"
                          else "campaign/api-" + side + "-bound.json"))
        assert api["status"] == "PASS" and api["parameter"] == parameter
        assert api["integer_checks"] == 192 and api["paired_exact_checks"] == 108
        assert api["cross_verifications"] == 72 and api["altered_message_rejections"] == 30
        assert api["malformed_length_rejections"] == 24 and api["raw_sha256"] == bound
        assert api["coordinator_sha256"] == digest(dest / "tools/frozen/next_sqisquare_full_verify.py")
        assert api["api_wrapper_sha256"] == digest(
            dest / "tools/api-dependencies/parent_signature_api.py")
        assert api["guarded_allocator_sha256"] == digest(dest / "tools/frozen/next_guarded_region.py")
        assert [item["public_case_fnv1a64"] for item in api["formal_full_records"]] == (
            fingerprints["installed", 0])
        build = load(dest / ("main-workspace/build.json" if side == "main" else side + "/build.json"))
        assert build["build_exit"] == 0 and len(build["modules"]) == 1
        assert api["libraries"][1]["sha256"] == build["modules"][0]["sha256"]
        prefix = "main-workspace/source/" if side == "main" else side + "/source/"
        for rel, value in build["inputs_sha256"].items():
            assert digest(dest / prefix / rel) == value
    main = load(dest / "main-workspace/verified.json")
    assert main["status"] == "PASS" and main["workflow"] == WORKFLOW
    assert main["parameter"] == parameter and main["raw_sha256"] == bound
    assert main["compiled_source_inputs_equal_accepted"] is True
    assert main["normal_flags_equal"] is True and main["main_dependency_closure"]
    trial_dependencies = load(dest / "campaign/dependency-closure.json")
    assert set(main["accepted_dependency_bindings"]) == set(main["main_dependency_closure"])
    for path, value in main["main_dependency_closure"].items():
        binding = main["accepted_dependency_bindings"][path]
        assert binding["sha256"] == value == trial_dependencies[binding["accepted_dependency"]]
    assert main["integer_checks"] == 192 and main["api_checks"] == 108
    assert main["library"]["sha256"] == load(dest / "main-workspace/build.json")["modules"][0]["sha256"]
    previous = load(dest / "previous/table-rows.json")
    record = load(dest / "previous/measurement-record.json")
    assert publication["replaced_rows"] == previous == record["previous_table_rows"]
    assert record["parameter"] == parameter and len(record["raw_sha256"]) == 6
    assert len(previous) == 4 and {row["operation"] for row in previous} == set(OPS)
    prior_arrays = {side: {"wall": [], "cpu": []} for side in ("baseline", "optimized")}
    prior_fingerprints = {}
    for file, value in record["raw_sha256"].items():
        path = dest / "previous/raw" / Path(file).name
        assert digest(path) == value
        side, batch_text = path.stem.rsplit("-", 1)
        assert side in prior_arrays and batch_text in ("0", "1", "2")
        batch = int(batch_text)
        assert (side, batch) not in prior_fingerprints
        raw = load(path)
        raw_check(raw, parameter, "Reference_Implementation" if side == "baseline"
                  else "AArch64_Assembly")
        prior_fingerprints[side, batch] = raw["public_case_fnv1a64"]
        prior_arrays[side]["wall"].extend(raw["measurements"])
        prior_arrays[side]["cpu"].extend(raw["cpu_measurements"])
    assert len(prior_fingerprints) == 6
    for batch in range(3):
        assert prior_fingerprints["baseline", batch] == prior_fingerprints["optimized", batch]
    prior_stats = arrays_summary(prior_arrays)
    for row in previous:
        for key in ("mean_us", "median_us"):
            assert abs(float(row[key]) - prior_stats["wall"]["optimized"][row["operation"]][key]) < 1.1e-6
    prior_audit = load(dest / "previous/evidence-audit.json")
    assert digest(dest / "previous/original_plan.json") == prior_audit["original_plan_sha256"]
    assert digest(dest / "previous/original_results.json") == prior_audit["original_results_sha256"]
    plan = load(dest / "previous/original_plan.json")
    assert digest(dest / "previous/baseline-manifest.json") == plan["baseline_manifest_sha256"]
    for index, (_, value) in enumerate(plan["build_reports_sha256"].items()):
        path = dest / f"previous/build-{index}.json"
        assert digest(path) == value
        for rel, source_digest in load(path)["inputs_sha256"].items():
            assert digest(dest / f"previous/original-build-{index}/source" / rel) == source_digest
    if released:
        receipt = load(dest / "release-receipt.json")
        assert receipt["status"] == "PASS" and receipt["workflow"] == WORKFLOW
        assert receipt["main_workspace_verified"] and receipt["prior_raw_preserved"]
        assert receipt["parameter"] == parameter and receipt["replaced_rows"] == 4
        assert receipt["published_table_sha256"] == publication["published_table_sha256"]
        assert len(publication["rows"]) == 4
        for row in publication["rows"]:
            for key in ("mean_us", "median_us"):
                assert abs(float(row[key]) - computed["wall"]["candidate"][row["operation"]][key]) < 1.1e-6
    return dict(status="PASS", parameter=parameter, raw_records=9, prior_raw_records=6,
                manifest_files=len(manifest), statistics=computed)
