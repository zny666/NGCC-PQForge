"""Complete MoFang compiler/reference/prior bindings after independent acceptance."""
import ctypes as CT
import json
import math
from pathlib import Path
import shlex
import sys
from next_pair import H, R, budget, save, sha
from next_mofang_release_adapter import selected
from next_hash_direct_acceptance_resume import dependencies, kat_records
from next_hash_direct_report_evidence import summary
from next_guarded_region import EndRegion


def audit(parameter):
    trial = selected(parameter)
    work = trial.lane/parameter
    original = json.loads((work/"independent-acceptance/acceptance.json").read_text())
    assert original["status"] == "PASS" and original["decision"] == "PROMOTE"
    assert original["audit_coordinator_sha256"] == sha(H/"next_mofang_streaming_audit.py")
    assert original["cohort_receipt_sha256"] == sha(trial.lane/"cohort-completed.json")
    target = work/"release-acceptance"
    target.mkdir(exist_ok=True)
    assert not (target/"acceptance.json").exists()
    runner = json.loads((trial.lane/"runner-freeze.json").read_text())
    assert sha(trial.lane/"timing-runner") == runner["sha256"]
    assert sha(runner["core"]) == runner["core_sha256"]
    review = json.loads((work/"timing-review.json").read_text())
    api = json.loads((work/"api-candidate.json").read_text())
    arrays = {clock: {side: [] for side in ("reference", "current", "candidate")}
              for clock in ("wall", "cpu")}
    fingerprints = original["runner_replay"][0]["fingerprints"]
    assert all(r["fingerprints"] == fingerprints for r in original["runner_replay"])
    for side in ("reference", "current", "candidate"):
        assert api["libraries"][side] == sha(trial.module(parameter, side))
        for batch in range(3):
            tag = f"formal-{side}-{batch}"
            path = work/(tag+".json")
            assert sha(path) == original["raw_sha256"][tag] == review["raw_sha256"][tag]
            raw = json.loads(path.read_text())
            assert raw["id"] == trial.identity and raw["instance"] == parameter.replace("-", "_")
            assert raw["actual_backend"] == ("Reference_Implementation" if side == "reference" else "AArch64_Assembly")
            assert raw["complete"] and raw["validation"] == "pass"
            assert raw["samples"] == 30 and raw["worker_threads"] == 1 and raw["unit"] == "ns"
            assert raw["message_bytes"] == 56 and raw["hash_repetitions"] == 256
            assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
            assert raw["public_case_fnv1a64"] == fingerprints
            for clock, key, elapsed in (("wall", "measurements", "hash_batch_elapsed_ns"),
                                        ("cpu", "cpu_measurements", "hash_batch_cpu_elapsed_ns")):
                assert len(raw[key]) == len(raw[elapsed]) == 30
                for row, total in zip(raw[key], raw[elapsed]):
                    assert set(row) == {"hash"} and math.isfinite(total) and total > 0
                    assert row["hash"] == total/256
                    arrays[clock][side].append(row["hash"])
    statistics = {clock: {side: summary(values) for side, values in sides.items()}
                  for clock, sides in arrays.items()}
    reductions = {}
    for clock, sides in statistics.items():
        reductions[clock] = {}
        for side in ("reference", "current"):
            values = {metric: 100*(1-sides["candidate"][metric+"_us"]/sides[side][metric+"_us"])
                      for metric in ("mean", "median")}
            for metric, value in values.items():
                assert math.isclose(value, review["statistics"][clock]["reductions_percent"][side][metric+"_ns"],
                                    abs_tol=1e-10)
                assert value >= 1 if clock == "wall" else value > 0
            reductions[clock][side] = values
    receipts, closures = {}, {}
    for side in ("current", "candidate", "parent"):
        base = trial.lane/side/parameter
        path = base/"build/hash-19.build.json"
        assert sha(path) == original["compiler_receipts"][side]
        receipt = json.loads(path.read_text())
        assert receipt["build_exit"] == 0 and len(receipt["modules"]) == 1
        assert receipt["modules"][0]["sha256"] == sha(trial.module(parameter, side))
        root = trial.lane/("candidate" if side == "parent" else side)/"project"
        for rel, value in receipt["inputs_sha256"].items():
            assert sha(root/rel) == sha(Path(receipt["source_snapshot"])/rel) == value
        receipts[side] = receipt
        closures[side] = dependencies(target, "dependencies-"+side,
            (base/"build/hash-19.build.log").read_text().splitlines(), base/"work/hash-19")
    assert receipts["candidate"]["inputs_sha256"] == receipts["parent"]["inputs_sha256"]
    for key in ("compile_flags", "cxxflags", "assembly_flags"):
        values = [shlex.split(receipts[s][key].replace(str(
            trial.lane/("candidate" if s == "parent" else s)/"project"), "<PROJECT>"))
                  for s in receipts]
        assert all(v == values[0] for v in values)
    baseline = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202")
    clean = baseline.parent/"bundled-delivery-clean-20261202"
    manifest = baseline/"modules/modules.json"
    matches = [r for r in json.loads(manifest.read_text())["modules"]
               if r["id"] == trial.identity and r["path"] == f"hash-19/lib/lib{parameter}.so"]
    assert len(matches) == 1 and matches[0]["sha256"] == sha(trial.module(parameter, "reference"))
    baseline_receipt = json.loads((baseline/"ngcc-build/build.json").read_text())
    entry = next(r for r in baseline_receipt["candidates"] if r["id"] == trial.identity)
    built_reference = clean/"vendor/ngcc/hash-19/lib"/("lib"+parameter+".so")
    assert entry["build_exit"] == 0 and str(built_reference) in entry["libraries"]
    assert sha(built_reference) == matches[0]["sha256"]
    lines = [line for line in Path(entry["log"]).read_text().splitlines()
             if "-Isrc/"+parameter+" " in line]
    closures["reference"] = dependencies(target, "dependencies-reference", lines, clean/"vendor/ngcc/hash-19")
    for old, new in (("cflags", "compile_flags"), ("cxxflags", "cxxflags")):
        a = shlex.split(baseline_receipt[old].replace(str(clean), "<PROJECT>"))
        b = shlex.split(receipts["candidate"][new].replace(str(trial.lane/"candidate/project"), "<PROJECT>"))
        if old == "cflags":
            assert b.count("-march=armv8.4-a+crypto+sha3") == 1
            b.remove("-march=armv8.4-a+crypto+sha3")
        assert sorted(a) == sorted(b)
    for side in ("reference", "current", "candidate", "parent"):
        out = work/"independent-acceptance"/("kat-"+side)
        assert json.loads((work/"independent-acceptance"/("kat-"+side+".exit.json")).read_text())["exit"] in (0, 2)
        files = sorted(out.glob("KAT_*.txt"))
        assert len(files) == 2 and kat_records(files) == 4100
        assert {p.name: sha(p) for p in files} == original["generated_kat_hashes"]
    prior = work/"prior-preserved"
    for rel, value in json.loads((prior/"manifest.json").read_text()).items():
        assert sha(prior/rel) == value
    assert json.loads((prior/"prior-record.json").read_text())["status"] == "PASS"
    width = int(parameter.split("-")[1])
    expected = None
    with budget.slot():
        abi = CT.CDLL(str(work/"independent-acceptance/abi.dylib")).pqf_check_abi
        abi.argtypes, abi.restype = [CT.c_void_p]*9, CT.c_int
        for side in ("reference", "current", "candidate", "parent"):
            fn = CT.CDLL(str(trial.module(parameter, side))).CryptHash
            fn.argtypes, fn.restype = [CT.c_int, CT.c_void_p, CT.c_ulonglong, CT.c_void_p], CT.c_int
            source, out = EndRegion(bytes(range(56))), EndRegion(b"\xa5"*(width//8))
            try:
                assert fn(width, source.pointer, 448, out.pointer) == 0
                if expected is None:
                    expected = out.bytes()
                assert out.bytes() == expected
                CT.memset(out.pointer, 165, width//8)
                assert abi(CT.cast(fn, CT.c_void_p), CT.c_void_p(width), source.pointer,
                           CT.c_void_p(448), out.pointer, *([None]*4)) == 0
                assert out.bytes() == expected and source.bytes() == bytes(range(56))
            finally:
                source.close()
                out.close()
    trial.frozen()
    save(target/"acceptance.json", dict(status="PASS", decision="PROMOTE",
        identity=trial.identity, parameter=parameter, statistics=statistics,
        reductions_percent=reductions, raw_sha256=review["raw_sha256"],
        compiler_dependencies=closures, reference_flags_equal=True,
        baseline_manifest_sha256=sha(manifest), baseline_module_record=matches[0],
        baseline_build_receipt_sha256=sha(baseline/"ngcc-build/build.json"),
        generated_kat_hashes=original["generated_kat_hashes"], generated_kat_records=4100,
        generated_kat_relative=str((work/"independent-acceptance").relative_to(trial.lane)),
        original_acceptance_sha256=sha(work/"independent-acceptance/acceptance.json"),
        original_acceptance_relative=str((work/"independent-acceptance/acceptance.json").relative_to(trial.lane)),
        abi_fixed_input_digest=expected.hex(), abi_verified=["reference", "current", "candidate", "parent"],
        prior_relative=str(prior.relative_to(trial.lane)), streaming_sha256={},
        helper_sha256=sha(__file__), helper_path=str(Path(__file__).resolve()),
        integer_model_profiles=["MoFang-256", "MoFang-512", "MoFang-256-XOF"],
        runner_sha256=runner["sha256"], publication_pending=True))
    print("MOFANG COMPLETE RELEASE PROOF PASS", parameter, flush=True)


if __name__ == "__main__":
    audit(sys.argv[1])
