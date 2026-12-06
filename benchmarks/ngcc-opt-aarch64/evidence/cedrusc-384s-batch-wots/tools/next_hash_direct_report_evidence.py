"""Validate hash direct-block release evidence using archived text files only."""
import hashlib
import json
import math
from pathlib import Path
import re
import statistics

WORKFLOW = "hash-direct-blocks"
OPS = ("hash", "end_to_end")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(path):
    return json.loads(Path(path).read_text())


def summary(values):
    assert len(values) == 90
    ordered = sorted(values)
    pos = .95*(len(values)-1)
    lo, hi = math.floor(pos), math.ceil(pos)
    return dict(samples=90, mean_us=statistics.mean(values)/1000,
        median_us=statistics.median(values)/1000,
        p95_us=(ordered[lo]+(ordered[hi]-ordered[lo])*(pos-lo))/1000,
        stdev_us=statistics.stdev(values)/1000, min_us=min(values)/1000,
        max_us=max(values)/1000)


def numeric_equal(actual, expected):
    assert set(actual) == set(expected)
    for key in actual:
        if isinstance(actual[key], dict):
            numeric_equal(actual[key], expected[key])
        else:
            assert math.isclose(actual[key], expected[key], rel_tol=1e-12, abs_tol=1e-6), key


def raw_check(raw, identity, parameter, reference):
    instance = parameter.replace("-", "_") if identity == "hash-19" else parameter
    assert (raw["id"], raw["instance"]) == (identity, instance)
    assert raw["actual_backend"] == ("Reference_Implementation" if reference else "AArch64_Assembly")
    assert raw["complete"] is True and raw["validation"] == "pass"
    assert raw["samples"] == 30 and raw["worker_threads"] == 1 and raw["unit"] == "ns"
    assert raw["message_bytes"] == 56
    assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
    assert len(raw["public_case_fnv1a64"]) == 30
    for key in ("measurements", "cpu_measurements"):
        assert len(raw[key]) == 30
        for row in raw[key]:
            assert set(row) == {"hash"} and math.isfinite(row["hash"]) and row["hash"] > 0


def validate(dest, released=True):
    dest = Path(dest)
    manifest = load(dest/"manifest.json")
    assert manifest and set(manifest) == {str(p.relative_to(dest)) for p in dest.rglob("*")
                                         if p.is_file() and p != dest/"manifest.json"}
    for rel, value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert digest(dest/rel) == value, rel
    publication = load(dest/"publication.json")
    identity, parameter = publication["candidate_id"], publication["parameter"]
    assert publication["workflow"] == WORKFLOW and publication["decision"] == "PROMOTE"
    assert publication["state"] == ("RELEASED" if released else "SOURCE_STAGED")
    assert (identity == "hash-16" and parameter.startswith("LLH-")) or (
        identity == "hash-09" and parameter.startswith("Eijen-")) or (
        identity == "hash-19" and parameter.startswith("MoFang-"))
    acceptance = load(dest/"acceptance.json")
    assert acceptance["status"] == "PASS" and acceptance["decision"] == "PROMOTE"
    assert (acceptance["identity"], acceptance["parameter"]) == (identity, parameter)
    assert acceptance["helper_sha256"] == digest(dest/"tools"/Path(acceptance["helper_path"]).name)
    if identity == "hash-19":
        original = load(dest/"independent-acceptance/acceptance.json")
        assert acceptance["original_acceptance_sha256"] == digest(dest/"independent-acceptance/acceptance.json")
        assert original["status"] == "PASS" and original["decision"] == "PROMOTE"
        assert original["audit_coordinator_sha256"] == digest(dest/"tools/next_mofang_streaming_audit.py")
        assert original["cohort_receipt_sha256"] == digest(dest/"campaign/cohort-completed.json")
        assert original["raw_sha256"] == acceptance["raw_sha256"]
        assert original["generated_kat_hashes"] == acceptance["generated_kat_hashes"]
        assert acceptance["abi_verified"] == ["reference","current","candidate","parent"]
        assert all(r["fingerprints"] == original["runner_replay"][0]["fingerprints"]
                   for r in original["runner_replay"])
    assert acceptance["baseline_manifest_sha256"] == digest(dest/"reference/modules.json")
    assert acceptance["baseline_build_receipt_sha256"] == digest(dest/"reference/build.json")
    baseline = acceptance["baseline_module_record"]
    assert baseline in load(dest/"reference/modules.json")["modules"]
    assert baseline["sha256"] == next(value for path, value in publication["cache_only_identities"].items()
                                    if "/modules/"+identity+"/lib/" in path)
    review = load(dest/"parent-review.json")
    assert review["status"] == "PASS" and review["decision"] == "PROMOTE"
    assert review["statistics"] == publication["statistics"]
    assert len(acceptance["raw_sha256"]) == len(review["raw_sha256"]) == 9
    arrays = {clock: {side: [] for side in ("reference", "current", "candidate")}
              for clock in ("wall", "cpu")}
    fingerprints = {}
    for side in ("reference", "current", "candidate"):
        for batch in range(3):
            tag = f"formal-{side}-{batch}"
            path = dest/"raw"/(tag+".json")
            raw = load(path)
            raw_check(raw, identity, parameter, side == "reference")
            assert digest(path) == acceptance["raw_sha256"][tag]
            keys = [k for k in review["raw_sha256"] if Path(k).name == path.name]
            assert len(keys) == 1 and review["raw_sha256"][keys[0]] == digest(path)
            command = load(dest/"runner-replay"/(tag+".command.json"))["argv"]
            assert len(command) == 7 and command[1] == "speed-cpu"
            assert command[2] in publication["cache_only_identities"]
            assert command[3] == "30" and Path(command[4]).name == path.name and command[5:] == ["56", "256"]
            assert load(dest/"runner-replay"/(tag+".exit.json"))["exit"] == 0
            assert raw["hash_repetitions"] == 256
            fingerprints[side, batch] = raw["public_case_fnv1a64"]
            for clock, key, elapsed in (("wall", "measurements", "hash_batch_elapsed_ns"),
                                        ("cpu", "cpu_measurements", "hash_batch_cpu_elapsed_ns")):
                assert len(raw[elapsed]) == 30
                for row, total in zip(raw[key], raw[elapsed]):
                    assert math.isfinite(total) and total > 0 and row["hash"] == total/256
                    arrays[clock][side].append(row["hash"])
    assert all(v == fingerprints["reference", 0] for v in fingerprints.values())
    computed = {clock: {side: summary(values) for side, values in sides.items()}
                for clock, sides in arrays.items()}
    numeric_equal(computed, acceptance["statistics"])
    for clock, sides in computed.items():
        for side, label in (("reference", "installed"), ("current", "current"), ("candidate", "candidate")):
            for op in OPS:
                numeric_equal(sides[side], publication["statistics"][clock][label][op])
        for side, field in (("reference", "e2e_reduction_percent"), ("current", "incremental_reduction_percent")):
            reductions = {m: 100*(1-sides["candidate"][m+"_us"]/sides[side][m+"_us"]) for m in ("mean", "median")}
            numeric_equal(reductions, acceptance["reductions_percent"][clock][side])
            numeric_equal(reductions, publication["statistics"][clock][field])
            assert min(reductions.values()) >= 1 if clock == "wall" else min(reductions.values()) > 0
    for side, closure in acceptance["compiler_dependencies"].items():
        for path, value in closure.items():
            assert digest(dest/"compiled-closure"/side/str(Path(path)).lstrip("/")) == value
    main = load(dest/"main-workspace/verified.json")
    assert main["status"] == "PASS" and main["workflow"] == WORKFLOW
    assert main["helper_sha256"] == digest(dest/"tools/next_hash_direct_release.py")
    if "resume_helper_sha256" in main:
        assert main["resume_helper_sha256"] == digest(dest/"tools"/main["resume_helper_name"])
        assert main["build_source_snapshot_locked"] is True
    assert main["accepted_compiled_dependencies_equal"] and main["flags_equal"]
    assert main["bindings"]
    for binding in main["bindings"].values():
        assert binding["sha256"] == acceptance["compiler_dependencies"]["candidate"][binding["accepted"]]
    api_records = {}
    for side in ("current", "candidate", "parent", "main"):
        prefix = dest/("main-workspace" if side == "main" else side)
        build, api = load(prefix/"build.json"), load(prefix/"api.json")
        assert build["build_exit"] == 0 and len(build["modules"]) == 1 and api["status"] == "PASS"
        assert api["libraries"][side] == build["modules"][0]["sha256"]
        if identity == "hash-19":
            assert api["parameter"] == parameter and api["checks"] and api["overlap_checks"] > 0
            assert api["integer_checks"] > 0 if parameter in (
                "MoFang-256","MoFang-512","MoFang-256-XOF") else api["integer_checks"] == 0
            api_records[side] = {(r["bits"],r["requested"]):r["output_sha256"] for r in api["checks"]}
            assert len(api_records[side]) == len(api["checks"])
        else:
            assert api["runner_fingerprints"] == fingerprints["reference", 0]
            assert api["drng_records"] == 30 and api["overlap_checks"] > 0 and api["integer_records"]
            api_records[side] = {r["bits"]: r.get("expected", r.get("output")) for r in api["integer_records"]}
        for rel, value in build["inputs_sha256"].items():
            assert digest(prefix/"source"/rel) == value
        files = sorted((dest/"generated-kat"/side).glob("KAT_*.txt"))
        assert len(files) == 2
        assert {p.name: digest(p) for p in files} == acceptance["generated_kat_hashes"]
        assert sorted(len(re.findall(r"^Msg_Len = \d+$", p.read_text(), re.M)) for p in files) == [3, 4097]
    # The actual-main verifier uses its own random-message schedule. Compare
    # candidate and parent records, and bind all sides to fixed runner cases.
    assert api_records["candidate"] == api_records["parent"]
    if identity == "hash-19":
        assert all(records == api_records["candidate"] for records in api_records.values())
        assert all((448,int(parameter.split("-")[1])) in records for records in api_records.values())
        abi = load(dest/"main-workspace/abi.json")
        assert abi["status"] == "PASS"
        assert abi["helper_sha256"] == digest(dest/"tools/next_mofang_release_adapter.py")
        assert [r["side"] for r in abi["records"]] == ["current","main"]
        for record in abi["records"]:
            prefix = "main-workspace" if record["side"] == "main" else "current"
            assert record["library_sha256"] == load(dest/prefix/"build.json")["modules"][0]["sha256"]
            assert record["digest"] == acceptance["abi_fixed_input_digest"]
        assert original["runner_replay"][0]["fingerprints"] == fingerprints["reference",0]
    else:
        assert all(448 in records for records in api_records.values())
    reference_kat = sorted((dest/"generated-kat/reference").glob("KAT_*.txt"))
    assert len(reference_kat) == 2
    assert {p.name: digest(p) for p in reference_kat} == acceptance["generated_kat_hashes"]
    assert main["library_sha256"] == load(dest/"main-workspace/build.json")["modules"][0]["sha256"]
    for rel, value in publication["staged_source_sha256"].items():
        assert digest(dest/"candidate/source"/rel) == value == digest(dest/"main-workspace/source"/rel)
    if identity == "hash-09":
        for side in ("candidate", "parent", "main"):
            path = dest/"streaming"/("streaming-"+side+".json")
            streaming = load(path)
            assert streaming["status"] == "PASS" and len(streaming["records"]) == 135
            assert streaming["helper_sha256"] == digest(dest/"tools/next_eijen_direct_resume.py")
            assert streaming["libraries"][side] == load(dest/(
                "main-workspace" if side == "main" else side)/"build.json")["modules"][0]["sha256"]
    previous = load(dest/"previous/table-rows.json")
    prior_root = dest/"previous/evidence"
    prior = load(prior_root/"prior-record.json")
    assert prior["status"] == "PASS" and prior["prior_table_rows"] == previous == publication["replaced_rows"]
    assert len(previous) == 2 and {r["operation"] for r in previous} == set(OPS)
    prior_arrays = {s: {c: [] for c in ("wall", "cpu")} for s in ("baseline", "optimized")}
    cases = {}
    for old_path, value in prior["raw_sha256"].items():
        candidates = [p for p in prior_root.rglob("*.json")
                      if p.name == Path(old_path).name or p.name.endswith("-"+Path(old_path).name)]
        matches = [p for p in candidates if digest(p) == value]
        assert len(matches) == 1
        raw = load(matches[0])
        reference = raw["actual_backend"] == "Reference_Implementation"
        if "formal-current-" in Path(old_path).name or "incremental-current-" in Path(old_path).name:
            continue
        side = "baseline" if reference else "optimized"
        raw_check(raw, identity, parameter, reference)
        cases.setdefault(side, []).append(raw["public_case_fnv1a64"])
        for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
            prior_arrays[side][clock].extend(r["hash"] for r in raw[key])
    assert len(cases["baseline"]) == len(cases["optimized"]) == 3
    assert all(v == cases["baseline"][0] for values in cases.values() for v in values)
    for clock in ("wall", "cpu"):
        for side in ("baseline", "optimized"):
            stats = summary(prior_arrays[side][clock])
            for key in ("mean_us", "median_us"):
                assert abs(stats[key]-prior["statistics"][side][clock][key]) < 1e-6
                if side == "optimized" and clock == "wall":
                    assert all(abs(stats[key]-float(row[key])) < 1.1e-6 for row in previous)
    if released:
        receipt = load(dest/"release-receipt.json")
        assert receipt["status"] == "PASS" and receipt["workflow"] == WORKFLOW
        assert receipt["actual_main_verified"] and receipt["prior_raw_preserved"]
        assert receipt["replaced_rows"] == 2 and receipt["added_rows"] == 0
        assert len(publication["rows"]) == 2
        for row in publication["rows"]:
            assert row["operation"] in OPS and row["samples"] == "90"
            for key in ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"):
                assert abs(float(row[key])-computed["wall"]["candidate"][key]) < 1.1e-6
    return dict(status="PASS", parameter=parameter, raw_records=9, prior_raw_records=6,
                manifest_files=len(manifest), statistics=computed)
