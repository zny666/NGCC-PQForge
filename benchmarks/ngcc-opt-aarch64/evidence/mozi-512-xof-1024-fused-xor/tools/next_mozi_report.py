"""Sealed MOZI shared-source full-API release validation."""
from next_chash_report import recompute
from next_hash_direct_report_evidence import raw_check, summary
from next_coverage_report import sha, load
from pathlib import Path

WORKFLOW = "hash-mozi-fused-xor"


def validate(dest):
    dest = Path(dest)
    manifest = load(dest/"manifest.json")
    assert set(manifest) == {str(f.relative_to(dest)) for f in dest.rglob("*")
                             if f.is_file() and f != dest/"manifest.json"}
    for rel, value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(dest/rel) == value, rel
    pub = load(dest/"publication.json")
    p = pub["parameter"]
    assert (pub["workflow"], pub["state"], pub["decision"], pub["candidate_id"]) == (
        WORKFLOW, "RELEASED", "PROMOTE", "hash-20")
    cohort = load(dest/"cohort-completed.json")
    assert p in cohort["decisions"] and len(cohort["decisions"]) == 10
    assert cohort["shared_decision"] == "PROMOTE"
    assert all(v == "PROMOTE" for v in cohort["decisions"].values())
    stats, hashes, fp, decision = recompute(dest/"raw", "hash-20", p)
    accepted = load(dest/"acceptance.json")
    assert decision == "PROMOTE" and pub["statistics"] == accepted["statistics"] == stats
    assert accepted["raw_sha256"] == hashes and accepted["fingerprints"] == fp
    assert accepted["actual_main_verified"] and accepted["reference_flags_equal"]
    assert set(accepted["closure_sha256"]) == {"reference", "current", "candidate", "parent", "main"}
    for side, closure in accepted["closure_sha256"].items():
        for name, value in closure.items():
            assert sha(dest/"compiled-closure"/side/name.lstrip("/")) == value
    for side in ("current", "candidate", "parent", "main"):
        build = load(dest/side/"build.json")
        api = load(dest/side/"api.json")
        assert build["build_exit"] == 0 and api["status"] == "PASS"
        assert api["libraries"][side] == build["modules"][0]["sha256"]
        assert api["runner_fingerprints"] == fp and api["drng_records"] == 30
        records = len(api["integer_records"])
        assert records == (147 if p.startswith("MOZI-384-XOF") else 141 if "XOF" in p else 57)
        assert api["overlap_checks"] == records*15 and api["abi_checks"] == records*2
        for rel, value in build["inputs_sha256"].items():
            assert sha(dest/side/"source"/rel) == value
        if side != "current":
            assert build["inputs_sha256"] == load(dest/"candidate/build.json")["inputs_sha256"]
    for side in ("reference", "current", "candidate", "parent", "main"):
        files = list((dest/"generated-kat"/side).glob("KAT_*.txt"))
        assert len(files) == 2 and {f.name: sha(f) for f in files} == accepted["kat_sha256"]
    for tag in hashes:
        assert load(dest/"runner-replay"/(tag+".exit.json"))["exit"] == 0
        argv = load(dest/"runner-replay"/(tag+".command.json"))["argv"]
        assert argv[1] == "speed-cpu" and argv[3] == "30" and argv[5:] == ["56", "256"]
    previous = load(dest/"previous/table-rows.json")
    prior = load(dest/"previous/evidence/prior-record.json")
    assert prior["status"] == "PASS" and prior["prior_table_rows"] == previous
    assert len(previous) == 2 and len(prior["raw_sha256"]) == 6
    arrays = {side: [] for side in ("baseline", "optimized")}
    fingerprints = []
    for value in prior["raw_sha256"].values():
        candidates = [f for f in (dest/"previous/evidence").rglob("*.json") if sha(f) == value]
        assert len(candidates) == 1
        raw = load(candidates[0])
        reference = raw["actual_backend"] == "Reference_Implementation"
        raw_check(raw, "hash-20", p, reference)
        arrays["baseline" if reference else "optimized"].extend(r["hash"] for r in raw["measurements"])
        fingerprints.append(raw["public_case_fnv1a64"])
    assert all(v == fingerprints[0] for v in fingerprints)
    old = {s: summary(v) for s, v in arrays.items()}
    for row in previous:
        for key in ("mean_us", "median_us"):
            assert abs(float(row[key])-old["optimized"][key]) < 1.1e-6
    return dict(status="PASS", parameter=p, raw_records=9, prior_raw_records=6)
