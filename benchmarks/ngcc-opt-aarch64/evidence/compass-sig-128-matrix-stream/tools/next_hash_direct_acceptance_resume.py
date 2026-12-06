"""Resumable independent gate; completed dependency commands are verified and reused."""
import ctypes as CT
import json
import math
from pathlib import Path
import re
import shlex
import statistics
import sys
from next_pair import H, R, budget, run, save, sha
from next_hash_direct_acceptance import selected
from next_guarded_region import EndRegion
from next_hash_tail_prior_archive import collect


def dependencies(target, tag, lines, cwd):
    result, index = {}, 0
    for line in lines:
        if not line.startswith("clang ") or " -c " not in line:
            continue
        argv = shlex.split(line)
        argv.remove("-c")
        i = argv.index("-o")
        del argv[i:i+2]
        argv += ["-M", "-MT", "proof"]
        name = tag+"-"+str(index)
        log = target/(name+".log")
        if log.exists():
            command = json.loads((target/(name+".command.json")).read_text())
            assert command["argv"] == argv and command["cwd"] == str(cwd)
            assert json.loads((target/(name+".exit.json")).read_text())["exit"] == 0
        else:
            run(target, name, argv, cwd)
        text = log.read_text().replace("\\\n", "")
        for rule in re.split(r"(?:^|\n)[^\n:]+:\s*", text)[1:]:
            for item in shlex.split(rule):
                p = Path(item)
                p = (p if p.is_absolute() else cwd/p).resolve()
                assert p.is_file(), str(p)
                result[str(p)] = sha(p)
        index += 1
    assert index and result
    receipt = target/(tag+".json")
    if receipt.exists():
        assert json.loads(receipt.read_text()) == result
    else:
        save(receipt, result)
    return result


def kat_records(files):
    counts = []
    for path in files:
        text = path.read_text()
        lengths = re.findall(r"^Msg_Len = (\d+)$", text, re.M)
        digests = re.findall(r"^Dst = ([0-9A-F]+)$", text, re.M)
        assert len(lengths) == len(digests)
        counts.append(len(lengths))
    assert sorted(counts) == [3, 4097], counts
    return sum(counts)


def audit(kind, parameter):
    _, trial = selected(kind, parameter)
    work = trial.lane/parameter
    target = work/"release-acceptance"
    target.mkdir(exist_ok=True)
    assert not (target/"acceptance.json").exists()
    runner = json.loads((trial.lane/"runner-freeze.json").read_text())
    assert sha(trial.lane/"timing-runner") == runner["sha256"]
    assert sha(runner["core"]) == runner["core_sha256"]
    api = json.loads((work/"api-candidate.json").read_text())
    review = json.loads((work/"timing-review.json").read_text())
    assert api["status"] == review["status"] == "PASS"
    arrays = {clock: {s: [] for s in ("reference", "current", "candidate")}
              for clock in ("wall", "cpu")}
    raw_hashes = {}
    for side in ("reference", "current", "candidate"):
        assert api["libraries"][side] == sha(trial.module(parameter, side))
        for batch in range(3):
            tag = f"formal-{side}-{batch}"
            path = work/(tag+".json")
            raw_hashes[tag] = sha(path)
            assert raw_hashes[tag] == review["raw_sha256"][tag]
            assert json.loads((work/(tag+".exit.json")).read_text())["exit"] == 0
            assert json.loads((work/(tag+".command.json")).read_text())["argv"] == list(map(str, [
                trial.lane/"timing-runner", "speed-cpu", trial.module(parameter, side),
                "30", path, "56", "256"]))
            raw = json.loads(path.read_text())
            assert (raw["id"], raw["instance"]) == (trial.identity, parameter)
            assert raw["actual_backend"] == ("Reference_Implementation" if side == "reference" else "AArch64_Assembly")
            assert raw["complete"] and raw["validation"] == "pass"
            assert raw["samples"] == 30 and raw["worker_threads"] == 1 and raw["unit"] == "ns"
            assert raw["hash_repetitions"] == 256 and raw["message_bytes"] == 56
            assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
            assert raw["public_case_fnv1a64"] == api["runner_fingerprints"]
            for clock, key, elapsed in (("wall", "measurements", "hash_batch_elapsed_ns"),
                                        ("cpu", "cpu_measurements", "hash_batch_cpu_elapsed_ns")):
                assert len(raw[key]) == len(raw[elapsed]) == 30
                for row, total in zip(raw[key], raw[elapsed]):
                    assert set(row) == {"hash"} and math.isfinite(total) and total > 0
                    assert row["hash"] == total/256
                    arrays[clock][side].append(row["hash"])
    stats, reductions, promote = {}, {}, True
    for clock, sides in arrays.items():
        stats[clock], reductions[clock] = {}, {}
        for side, values in sides.items():
            assert len(values) == 90
            ordered = sorted(values)
            pos = .95*(len(values)-1)
            lo = int(pos)
            p95 = ordered[lo]+(ordered[lo+1]-ordered[lo])*(pos-lo)
            stats[clock][side] = dict(mean_us=statistics.mean(values)/1000,
                median_us=statistics.median(values)/1000, p95_us=p95/1000,
                stdev_us=statistics.stdev(values)/1000, min_us=min(values)/1000,
                max_us=max(values)/1000, samples=90)
        for side in ("reference", "current"):
            reductions[clock][side] = {}
            for metric in ("mean", "median"):
                value = 100*(1-stats[clock]["candidate"][metric+"_us"]/stats[clock][side][metric+"_us"])
                assert math.isclose(value, review["statistics"][clock]["reductions_percent"][side][metric+"_ns"],
                                    abs_tol=1e-10)
                reductions[clock][side][metric] = value
                promote &= value >= 1 if clock == "wall" else value > 0
    assert review["decision"] == ("PROMOTE" if promote else "HOLD")
    sides = ("current", "candidate", "parent") if promote else ("current", "candidate")
    receipts, closures = {}, {}
    for side in sides:
        base = trial.lane/side/parameter
        receipt = json.loads((base/"build"/(trial.identity+".build.json")).read_text())
        assert receipt["build_exit"] == 0 and len(receipt["modules"]) == 1
        assert receipt["modules"][0]["sha256"] == sha(trial.module(parameter, side))
        root = trial.lane/("candidate" if side == "parent" else side)/"project"
        for rel, value in receipt["inputs_sha256"].items():
            assert sha(root/rel) == sha(Path(receipt["source_snapshot"])/rel) == value
        receipts[side] = receipt
        closures[side] = dependencies(target, "dependencies-"+side,
            (base/"build"/(trial.identity+".build.log")).read_text().splitlines(), base/"work"/trial.identity)
    for key in ("compile_flags", "cxxflags", "assembly_flags"):
        values = [shlex.split(receipts[s][key].replace(str(
            trial.lane/("candidate" if s == "parent" else s)/"project"), "<PROJECT>")) for s in sides]
        assert all(v == values[0] for v in values)
    if promote:
        assert receipts["candidate"]["inputs_sha256"] == receipts["parent"]["inputs_sha256"]
        assert json.loads((work/"api-parent.json").read_text())["libraries"]["parent"] == sha(trial.module(parameter, "parent"))
    baseline = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202")
    clean = baseline.parent/"bundled-delivery-clean-20261202"
    baseline_receipt = json.loads((baseline/"ngcc-build/build.json").read_text())
    entry = next(c for c in baseline_receipt["candidates"] if c["id"] == trial.identity)
    assert entry["build_exit"] == 0
    manifest = baseline/"modules/modules.json"
    original = json.loads(manifest.read_text())
    relative = str(trial.module(parameter, "reference").relative_to(baseline/"modules"))
    matches = [r for r in original["modules"] if r["id"] == trial.identity and r["path"] == relative]
    assert len(matches) == 1 and matches[0]["sha256"] == sha(trial.module(parameter, "reference"))
    built_reference = clean/"vendor/ngcc"/trial.identity/"lib"/("lib"+parameter+".so")
    assert str(built_reference) in entry["libraries"]
    assert sha(built_reference) == matches[0]["sha256"]
    ref_lines = [line for line in Path(entry["log"]).read_text().splitlines()
                 if "-Isrc/"+parameter+" " in line]
    closures["reference"] = dependencies(target, "dependencies-reference", ref_lines,
                                         clean/"vendor/ngcc"/trial.identity)
    for a, b in (("cflags", "compile_flags"), ("cxxflags", "cxxflags")):
        x = shlex.split(baseline_receipt[a].replace(str(clean), "<PROJECT>"))
        y = shlex.split(receipts["candidate"][b].replace(str(trial.lane/"candidate/project"), "<PROJECT>"))
        if a == "cflags":
            assert y.count("-march=armv8.4-a+crypto+sha3") == 1
            y.remove("-march=armv8.4-a+crypto+sha3")
        assert sorted(x) == sorted(y)
    streaming_hashes = {}
    if kind == "eijen":
        resume_helper = H/"next_eijen_direct_resume.py"
        assert json.loads((trial.lane/"resume-helper-freeze.json").read_text())[
            str(resume_helper)] == sha(resume_helper)
        for side in ("candidate", "parent") if promote else ("candidate",):
            path = work/("streaming-"+side+".json")
            streaming = json.loads(path.read_text())
            assert streaming["status"] == "PASS" and len(streaming["records"]) == 135
            assert streaming["helper_sha256"] == sha(resume_helper)
            assert streaming["libraries"] == {label: sha(trial.module(parameter, label))
                                               for label in ("reference", "current", side)}
            streaming_hashes[path.name] = sha(path)
    kat_hashes = {}
    for side in ("reference", *sides):
        files = sorted((work/("kat-"+side)).glob("KAT_*.txt"))
        assert len(files) == 2 and kat_records(files) == 4100
        hashes = {p.name: sha(p) for p in files}
        if not kat_hashes:
            kat_hashes = hashes
        assert hashes == kat_hashes
    abi_path = trial.lane/"abi.dylib"
    if not abi_path.exists():
        abi_path = target/"abi.dylib"
        if not abi_path.exists():
            from next_pair import C
            run(target, "abi-compile-resume", ["clang", "-dynamiclib", C/"abi8.S", "-o", abi_path])
    abi = CT.CDLL(str(abi_path)).pqf_check_abi
    abi.argtypes, abi.restype = [CT.c_void_p]*9, CT.c_int
    width = int(parameter.split("-")[1])
    message = bytes(range(56))
    with budget.slot():
        if kind == "llhshort":
            from next_llh_model import digest
            abi_expected = digest(message, 448, width//8)
        elif kind == "llhwide":
            from next_llh_wide_model import digest
            constants = json.loads((trial.lane/"oracle-constants.json").read_text())
            abi_expected = digest(message, 448, width//8, constants[parameter])
        else:
            from next_eijen_model import digest
            constants = json.loads((trial.lane/"oracle-constants.json").read_text())
            abi_expected = digest(message, 448, width, constants)
    with budget.slot():
        for side in sides:
            lib = CT.CDLL(str(trial.module(parameter, side)))
            source, out = EndRegion(bytes(range(56))), EndRegion(b"\xa5"*(width//8))
            try:
                assert abi(CT.cast(lib.CryptHash, CT.c_void_p), CT.c_void_p(width),
                    source.pointer, CT.c_void_p(448), out.pointer, *([None]*4)) == 0
                assert source.bytes() == bytes(range(56))
                assert out.bytes() == abi_expected
            finally:
                source.close()
                out.close()
        # The broad wave owns work/prior-preserved for LLH. Keep this gate's
        # archival output separate so both coordinators can finish independently.
        prior_lane = target/"prior-proof"
        prior_lane.mkdir(exist_ok=True)
        previous_rows = json.loads((trial.lane/"previous-table-rows.json").read_text())
        rows_path = prior_lane/"previous-table-rows.json"
        if rows_path.exists():
            assert json.loads(rows_path.read_text()) == previous_rows
        else:
            save(rows_path, previous_rows)
        prior = prior_lane/parameter/"prior-preserved"
        if not prior.exists():
            collect(prior_lane, trial.identity, parameter, previous_rows)
        for rel, value in json.loads((prior/"manifest.json").read_text()).items():
            assert sha(prior/rel) == value
    trial.frozen()
    save(target/"acceptance.json", dict(status="PASS", decision=review["decision"],
        identity=trial.identity, parameter=parameter, statistics=stats, reductions_percent=reductions,
        raw_sha256=raw_hashes, compiler_dependencies=closures, reference_flags_equal=True,
        baseline_manifest_sha256=sha(manifest), baseline_module_record=matches[0],
        baseline_build_receipt_sha256=sha(baseline/"ngcc-build/build.json"),
        generated_kat_hashes=kat_hashes, generated_kat_records=4100,
        streaming_sha256=streaming_hashes, runner_sha256=runner["sha256"],
        prior_relative=str(prior.relative_to(trial.lane)),
        abi_verified=list(sides), helper_sha256=sha(__file__),
        abi_fixed_input_digest=abi_expected.hex(),
        helper_path=str(Path(__file__).resolve()), publication_pending=True))
    print("HASH DIRECT RESUMED ACCEPTANCE PASS", parameter, review["decision"], flush=True)


if __name__ == "__main__":
    audit(*sys.argv[1:])
