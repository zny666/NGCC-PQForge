"""Sealed CHAMP XAR full-API refinement validator."""
from next_chash_report import recompute
from next_hash_direct_report_evidence import raw_check, summary
from next_coverage_report import sha, load
from pathlib import Path

WORKFLOW = "hash-champ-first-byte"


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
        WORKFLOW, "RELEASED", "PROMOTE", "hash-04")
    cohort = load(dest/"cohort-completed.json")
    assert set(cohort["decisions"]) == {"CHAMP-512", "CHAMP-1024"}
    assert p in cohort["decisions"] and cohort["shared_decision"] == "PROMOTE"
    assert all(v == "PROMOTE" for v in cohort["decisions"].values())
    stats, hashes, fp, decision = recompute(dest/"raw", "hash-04", p)
    accepted = load(dest/"acceptance.json")
    assert decision == "PROMOTE" and pub["statistics"] == accepted["statistics"] == stats
    assert accepted["raw_sha256"] == hashes and accepted["fingerprints"] == fp
    assert accepted["actual_main_verified"] and accepted["reference_flags_equal"]
    assert set(accepted["closure_sha256"]) == {"reference", "current", "candidate", "parent", "main"}
    for side, closure in accepted["closure_sha256"].items():
        for name, value in closure.items():
            assert sha(dest/"compiled-closure"/side/name.lstrip("/")) == value
    for side in ("current", "candidate", "parent", "main"):
        build, api = load(dest/side/"build.json"), load(dest/side/"api.json")
        assert build["build_exit"] == 0 and api["status"] == "PASS"
        assert api["libraries"][side] == build["modules"][0]["sha256"]
        assert api["runner_fingerprints"] == fp and api["drng_records"] == 30
        count = 64
        assert len(api["integer_records"]) == count
        assert api["overlap_checks"] == count*15 and api["abi_checks"] == count*2
        for rel, value in build["inputs_sha256"].items():
            assert sha(dest/side/"source"/rel) == value
        if side != "current":
            assert build["inputs_sha256"] == load(dest/"candidate/build.json")["inputs_sha256"]
    for side in ("reference", "current", "candidate", "parent", "main"):
        files = list((dest/"generated-kat"/side).glob("KAT_*.txt"))
        assert len(files) == 2 and {f.name:sha(f) for f in files} == accepted["kat_sha256"]
    for tag in hashes:
        assert load(dest/"runner-replay"/(tag+".exit.json"))["exit"] == 0
        argv = load(dest/"runner-replay"/(tag+".command.json"))["argv"]
        assert argv[1] == "speed-cpu" and argv[3] == "30" and argv[5:] == ["56", "256"]
    previous = load(dest/"previous/table-rows.json")
    prior = load(dest/"previous/evidence/prior-record.json")
    assert prior["status"] == "PASS" and prior["prior_table_rows"] == previous
    assert len(previous) == 2 and len(prior["raw_sha256"]) == 6
    root = dest/"previous/evidence"
    preserved_manifest = load(root/"manifest.json")
    assert set(preserved_manifest) == {str(f.relative_to(root)) for f in root.rglob("*")
                                     if f.is_file() and f != root/"manifest.json"}
    for rel, value in preserved_manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(root/rel) == value
    arrays = {s:{c:[] for c in ("wall", "cpu")} for s in ("baseline", "optimized")}
    fingerprints = []
    for value in prior["raw_sha256"].values():
        files = [f for f in root.rglob("*.json") if sha(f) == value]
        assert len(files) == 1
        raw = load(files[0])
        reference = raw["actual_backend"] == "Reference_Implementation"
        raw_check(raw, "hash-04", p, reference)
        assert raw["hash_repetitions"] == 1
        side = "baseline" if reference else "optimized"
        for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
            arrays[side][clock].extend(r["hash"] for r in raw[key])
        fingerprints.append(raw["public_case_fnv1a64"])
    assert all(v == fingerprints[0] for v in fingerprints)
    for side, clocks in arrays.items():
        for clock, values in clocks.items():
            stats = summary(values)
            for key in ("mean_us", "median_us"):
                assert abs(prior["statistics"][side][clock][key]-stats[key]) < 1.1e-6
                if side == "optimized" and clock == "wall":
                    assert all(abs(float(row[key])-stats[key]) < 1.1e-6 for row in previous)
    return dict(status="PASS", parameter=p, raw_records=9, prior_raw_records=6)
