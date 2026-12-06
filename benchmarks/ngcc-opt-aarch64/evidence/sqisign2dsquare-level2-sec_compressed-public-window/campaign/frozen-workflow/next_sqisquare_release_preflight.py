"""Synthetic release-contract tests; never builds, edits source, or reports gains."""
import ast
import copy
import csv
import io
import json
from pathlib import Path
import tempfile

from next_pair import H, save, sha
from next_parameter_descriptor import merge
from next_sqisquare_build_support import PARAMETERS
from next_sqisquare_release import replace_rows, destination
from next_sqisquare_report_evidence import validate, arrays_summary, WORKFLOW

scripts = ("next_sqisquare_release.py", "next_sqisquare_report_evidence.py",
           "next_sqisquare_release_preflight.py")
for filename in scripts:
    ast.parse((H / filename).read_text(), filename=filename)
assert len({destination(parameter) for parameter in PARAMETERS}) == 16
parameter = PARAMETERS[0]
checks = []


def fixture(dest):
    files = {}

    def put(rel, value):
        files[rel] = (json.dumps(value, indent=2) + "\n").encode() if not isinstance(
            value, bytes) else value

    fingerprint = list(range(30))
    arrays = {}
    bound = {}
    for side, duration in (("installed", 1000), ("candidate", 700), ("current", 800)):
        arrays[side] = {"wall": [], "cpu": []}
        for batch in range(3):
            name = (f"incremental-current-{batch}.json" if side == "current"
                    else f"formal-{side}-{batch}.json")
            raw = dict(id="sign-25", instance=parameter,
                       actual_backend="Reference_Implementation" if side == "installed"
                       else "AArch64_Assembly", complete=True, validation="pass",
                       samples=30, worker_threads=1, unit="ns", message_bytes=56,
                       seed_schedule="original-48-byte-sample-index-v1",
                       public_case_fnv1a64=fingerprint,
                       measurements=[dict(keygen=duration, sign=duration, verify=duration)] * 30,
                       cpu_measurements=[dict(keygen=duration, sign=duration, verify=duration)] * 30)
            put("raw/" + name, raw)
            import hashlib
            bound["/synthetic/" + name] = hashlib.sha256(files["raw/" + name]).hexdigest()
            arrays[side]["wall"].extend(raw["measurements"])
            arrays[side]["cpu"].extend(raw["cpu_measurements"])
    stats = arrays_summary(arrays)
    for clock in stats:
        for baseline, field in (("installed", "e2e_reduction_percent"),
                                ("current", "incremental_reduction_percent")):
            stats[clock][field] = {metric: 100 * (1 -
                stats[clock]["candidate"]["end_to_end"][metric + "_us"] /
                stats[clock][baseline]["end_to_end"][metric + "_us"])
                for metric in ("mean", "median")}
    prior_hashes = {}
    for side in ("baseline", "optimized"):
        for batch in range(3):
            raw = json.loads(files["raw/formal-installed-0.json"])
            raw["actual_backend"] = ("Reference_Implementation" if side == "baseline"
                                     else "AArch64_Assembly")
            name = f"{side}-{batch}.json"
            put("previous/raw/" + name, raw)
            prior_hashes["/synthetic/prior/" + name] = hashlib.sha256(
                files["previous/raw/" + name]).hexdigest()
    previous = [dict(category="sign", candidate_id="sign-25", algorithm="SQISign2Dsquare",
        parameter=parameter, backend="AArch64_Assembly", api="reference", operation=op,
        samples="90", **{key: f"{value:.6f}" for key, value in
        stats["wall"]["installed"][op].items() if key != "samples"}) for op in (
            "keygen", "sign", "verify", "end_to_end")]
    put("previous/table-rows.json", previous)
    put("previous/measurement-record.json", dict(parameter=parameter,
        previous_table_rows=previous, raw_sha256=prior_hashes))
    put("previous/baseline-manifest.json", {})
    put("previous/build-0.json", dict(inputs_sha256={}))
    put("previous/original_plan.json", dict(
        baseline_manifest_sha256=hashlib.sha256(files["previous/baseline-manifest.json"]).hexdigest(),
        build_reports_sha256={"/synthetic/build.json": hashlib.sha256(files["previous/build-0.json"]).hexdigest()}))
    put("previous/original_results.json", {})
    put("previous/evidence-audit.json", dict(
        original_plan_sha256=hashlib.sha256(files["previous/original_plan.json"]).hexdigest(),
        original_results_sha256=hashlib.sha256(files["previous/original_results.json"]).hexdigest()))
    review = dict(parameter=parameter, decision="PROMOTE", statistics=stats, raw_sha256=bound)
    put("parent-review.json", review)
    for gate in ("parent-verification", "current-baseline-verification", "reference-flags-parity"):
        put("campaign/" + gate + ".json", dict(status="PASS"))
    kat = ("Count = 0\n" * 100).encode()
    for side in ("installed", "candidate"):
        put("generated-kat/" + side + "/KAT_fixture.txt", kat)
    put("campaign/kat-parity.json", dict(status="PASS", records_per_side=100,
                                       sha256=hashlib.sha256(kat).hexdigest()))
    for filename in ("next_sqisquare_full_verify.py", "next_guarded_region.py"):
        put("tools/frozen/" + filename, (H / filename).read_bytes())
    put("tools/api-dependencies/parent_signature_api.py",
        (H.parent / "breadth-r06/parent_signature_api.py").read_bytes())
    for side in ("candidate", "parent", "current", "main"):
        api = dict(status="PASS", parameter=parameter, integer_checks=192,
            paired_exact_checks=108, cross_verifications=72, altered_message_rejections=30,
            malformed_length_rejections=24, raw_sha256=bound,
            coordinator_sha256=sha(H / "next_sqisquare_full_verify.py"),
            guarded_allocator_sha256=sha(H / "next_guarded_region.py"),
            api_wrapper_sha256=sha(H.parent / "breadth-r06/parent_signature_api.py"),
            formal_full_records=[dict(public_case_fnv1a64=value) for value in fingerprint],
            libraries=[dict(sha256="reference"), dict(sha256=side)])
        put("main-workspace/api.json" if side == "main" else
            "campaign/api-" + side + "-bound.json", api)
        put("main-workspace/build.json" if side == "main" else side + "/build.json",
            dict(build_exit=0, modules=[dict(sha256=side)], inputs_sha256={}))
    put("main-workspace/verified.json", dict(status="PASS", workflow=WORKFLOW,
        parameter=parameter, raw_sha256=bound, compiled_source_inputs_equal_accepted=True,
        normal_flags_equal=True, main_dependency_closure={"/synthetic/compiled.c": "digest"},
        accepted_dependency_bindings={"/synthetic/compiled.c":
            dict(accepted_dependency="/synthetic/accepted.c", sha256="digest")},
        integer_checks=192, api_checks=108, library=dict(sha256="main")))
    put("campaign/dependency-closure.json", {"/synthetic/accepted.c": "digest"})
    fields = list(previous[0])
    peer = dict(previous[0], candidate_id="sign-99", parameter="other")
    original_rows = [previous[0], peer, *previous[1:]]
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(original_rows)
    after, rows = replace_rows(stream.getvalue().encode(), parameter, previous, stats)
    parsed = list(csv.DictReader(io.StringIO(after.decode())))
    assert len(parsed) == 5 and parsed[1] == peer
    assert all(parsed[index]["operation"] == original_rows[index]["operation"]
               for index in range(5))
    checks.append("four selected rows replaced in place; peer bytes preserved")
    put("publication.json", dict(workflow=WORKFLOW, decision="PROMOTE",
        candidate_id="sign-25", parameter=parameter, state="RELEASED", statistics=stats,
        replaced_rows=previous, rows=rows, published_table_sha256="table"))
    put("release-receipt.json", dict(status="PASS", workflow=WORKFLOW, parameter=parameter,
        main_workspace_verified=True, prior_raw_preserved=True, replaced_rows=4,
        published_table_sha256="table"))
    return files


with tempfile.TemporaryDirectory(prefix="sqisquare-release-contract-") as temporary:
    dest = Path(temporary)
    base = fixture(dest)

    def seal(files):
        # Every rejection reseals intentionally, so tests exercise semantic gates.
        for path in dest.rglob("*"):
            if path.is_file():
                path.unlink()
        import hashlib
        for rel, data in files.items():
            path = dest / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        save(dest / "manifest.json", {rel: hashlib.sha256(data).hexdigest()
                                     for rel, data in files.items()})

    seal(base)
    assert validate(dest)["status"] == "PASS"
    checks.append("complete synthetic sealed release accepted")

    def reject(label, change):
        altered = copy.deepcopy(base)
        change(altered)
        seal(altered)
        try:
            validate(dest)
        except (AssertionError, FileNotFoundError, KeyError):
            checks.append(label + " rejected")
        else:
            raise AssertionError(label + " accepted")

    def edit(files, rel, key, value):
        data = json.loads(files[rel])
        data[key] = value
        files[rel] = (json.dumps(data) + "\n").encode()

    reject("main verification absent", lambda files: files.pop("main-workspace/verified.json"))
    reject("prior raw absent", lambda files: files.pop("previous/raw/optimized-2.json"))
    reject("release receipt absent", lambda files: files.pop("release-receipt.json"))
    reject("API unbound", lambda files: edit(files, "main-workspace/api.json", "raw_sha256", {}))
    reject("main compiled sources differ", lambda files: edit(
        files, "main-workspace/verified.json", "compiled_source_inputs_equal_accepted", False))
    reject("main compiler dependency binding absent", lambda files: edit(
        files, "main-workspace/verified.json", "accepted_dependency_bindings", {}))
    reject("candidate raw identity differs", lambda files: edit(
        files, "raw/formal-candidate-0.json", "instance", PARAMETERS[1]))
    reject("current fingerprint differs", lambda files: edit(
        files, "raw/incremental-current-0.json", "public_case_fnv1a64", [999] * 30))
    reject("prior row statistic differs", lambda files: edit(
        files, "previous/measurement-record.json", "previous_table_rows", []))
    reject("staged package treated as release", lambda files: edit(
        files, "publication.json", "state", "SOURCE_STAGED"))
    seal(base)
    path = dest / "raw/formal-candidate-0.json"
    path.write_bytes(path.read_bytes() + b" ")
    try:
        validate(dest)
    except AssertionError:
        checks.append("unsealed byte mutation rejected")
    else:
        raise AssertionError("unsealed byte mutation accepted")

baseline = dict(id="sign-25", overrides={parameter: dict(replace={}), PARAMETERS[1]: dict(replace={})})
accepted = copy.deepcopy(baseline)
accepted["overrides"][parameter]["replace"]["fp.c"] = "selected"
current = copy.deepcopy(baseline)
current["overrides"][PARAMETERS[1]]["replace"]["fp.c"] = "peer"
merged, peers = merge(accepted, baseline, current, parameter)
assert peers == [PARAMETERS[1]] and merged["overrides"][PARAMETERS[1]] == current["overrides"][PARAMETERS[1]]
checks.append("disjoint peer override retained")
current["overrides"][parameter]["replace"]["fp.c"] = "conflict"
try:
    merge(accepted, baseline, current, parameter)
except AssertionError:
    checks.append("same profile overwrite rejected")
else:
    raise AssertionError("same profile overwrite accepted")

save(H / "sqisquare-release-static-preflight.json", dict(status="PASS", routes=16,
    synthetic_contract_checks=checks, helper_sha256={str(H / name): sha(H / name) for name in scripts},
    native_release_pending=True, scope="Synthetic temporary packages and source/table contracts only."))
print("SQISQUARE RELEASE STATIC PREFLIGHT PASS", 16, len(checks), flush=True)
