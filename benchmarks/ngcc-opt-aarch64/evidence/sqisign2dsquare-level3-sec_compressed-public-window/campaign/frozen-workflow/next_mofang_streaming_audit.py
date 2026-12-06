"""Independent completed-cohort audit and KAT/ABI gates; no publication."""
import ctypes as CT
import json
import math
from pathlib import Path
import shlex
import statistics
import sys

from next_pair import H, R, C, PY, budget, run, save, sha
from next_guarded_region import EndRegion
from next_mofang_streaming_trial import PARAMETERS, LANE, module, frozen
from next_mofang_model import digest
sys.path.insert(0, str(H.parent / "breadth-r06"))
from parent_signature_api import checksum


def audit(parameter):
    assert parameter in PARAMETERS
    complete = json.loads((LANE / "cohort-completed.json").read_text())
    assert complete["status"] == "PASS" and complete["parameters"] == list(PARAMETERS)
    frozen()
    work = LANE / parameter
    target = work / "independent-acceptance"
    target.mkdir()
    review = json.loads((work / "timing-review.json").read_text())
    arrays = {clock: {side: [] for side in ("reference", "current", "candidate")}
              for clock in ("wall", "cpu")}
    fingerprints = []
    width = int(parameter.split("-")[1])
    for side in ("reference", "current", "candidate"):
        api = json.loads((work / "api-candidate.json").read_text())
        assert api["status"] == "PASS" and api["libraries"][side] == sha(module(parameter, side))
        for batch in range(3):
            tag = f"formal-{side}-{batch}"
            path = work / (tag + ".json")
            assert sha(path) == review["raw_sha256"][tag]
            command = json.loads((work / (tag+".command.json")).read_text())["argv"]
            assert command == list(map(str, [LANE/"timing-runner", "speed-cpu", module(parameter, side),
                                            "30", path, "56", "256"]))
            assert json.loads((work / (tag+".exit.json")).read_text())["exit"] == 0
            raw = json.loads(path.read_text())
            assert raw["id"] == "hash-19" and raw["instance"] == parameter.replace("-", "_")
            assert raw["actual_backend"] == ("Reference_Implementation" if side == "reference" else "AArch64_Assembly")
            assert raw["validation"] == "pass" and raw["complete"] is True
            assert raw["worker_threads"] == 1 and raw["unit"] == "ns"
            assert raw["samples"] == 30 and raw["message_bytes"] == 56
            assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
            assert raw["hash_repetitions"] == 256
            keys = raw["public_case_fnv1a64"]
            assert len(keys) == 30
            if not fingerprints:
                fingerprints = keys
            assert keys == fingerprints
            for clock, key, elapsed in (("wall", "measurements", "hash_batch_elapsed_ns"),
                                        ("cpu", "cpu_measurements", "hash_batch_cpu_elapsed_ns")):
                assert len(raw[key]) == len(raw[elapsed]) == 30
                for row, total in zip(raw[key], raw[elapsed]):
                    assert set(row) == {"hash"} and row["hash"] == total / 256
                    assert math.isfinite(row["hash"]) and row["hash"] > 0
                arrays[clock][side].extend(row["hash"] for row in raw[key])
    reductions, accept = {}, True
    for clock, sides in arrays.items():
        stats = {side: (statistics.mean(values), statistics.median(values))
                 for side, values in sides.items()}
        reductions[clock] = {side: [100*(1-a/b) for a, b in zip(stats["candidate"], stats[side])]
                             for side in ("reference", "current")}
        for side in ("reference", "current"):
            claimed = review["statistics"][clock]["reductions_percent"][side]
            for metric, value in zip(("mean_ns", "median_ns"), reductions[clock][side]):
                assert math.isclose(value, claimed[metric], rel_tol=1e-12, abs_tol=1e-12)
                accept &= value >= 1 if clock == "wall" else value > 0
    assert review["decision"] == ("PROMOTE" if accept else "HOLD")
    assert complete["decisions"][parameter] == review["decision"]

    sides = ("current", "candidate", "parent") if accept else ("current", "candidate")
    receipts = {}
    for side in sides:
        path = LANE / side / parameter / "build/hash-19.build.json"
        receipt = json.loads(path.read_text())
        assert receipt["build_exit"] == 0
        assert len(receipt["modules"]) == 1 and receipt["modules"][0]["sha256"] == sha(module(parameter, side))
        root = LANE / ("candidate" if side == "parent" else side) / "project"
        for relative, value in receipt["inputs_sha256"].items():
            assert sha(root / relative) == value
            assert sha(Path(receipt["source_snapshot"]) / relative) == value
        receipts[side] = receipt
    for key in ("compile_flags", "cxxflags", "assembly_flags"):
        flagsets = [shlex.split(receipts[side][key].replace(
            str(LANE / ("candidate" if side == "parent" else side) / "project"), "<PROJECT>"))
                    for side in sides]
        assert all(values == flagsets[0] for values in flagsets)
    if accept:
        assert receipts["candidate"]["inputs_sha256"] == receipts["parent"]["inputs_sha256"]
        parent = json.loads((work / "api-parent.json").read_text())
        assert parent["status"] == "PASS" and parent["libraries"]["parent"] == sha(module(parameter, "parent"))

    # Reconstruct all runner fingerprints from full native API output.
    reconstructed = []
    with budget.slot():
        for side in ("reference", *sides):
            lib = CT.CDLL(str(module(parameter, side)))
            fn = lib.CryptHash
            fn.argtypes, fn.restype = [CT.c_int, CT.c_void_p, CT.c_ulonglong, CT.c_void_p], CT.c_int
            observed = []
            for case in range(30):
                message = bytes(range(56))
                altered = bytes([128]) + bytes(range(1, 56))
                source, output = EndRegion(message), EndRegion(b"\xa5"*(width//8))
                try:
                    assert fn(width, source.pointer, 448, output.pointer) == 0
                    value = output.bytes()
                    if parameter in ("MoFang-256", "MoFang-512", "MoFang-256-XOF"):
                        assert value == digest(message, 448, parameter, width)
                    observed.append(checksum((altered, value)))
                finally:
                    source.close()
                    output.close()
            assert observed == fingerprints, (parameter, side, "runner replay")
            reconstructed.append({"side": side, "fingerprints": observed})

    # Complete generated hash KAT has 4100 records, rather than a signature
    # driver's interpretation of --count. All artifacts stay in this cache.
    api_root = R / "vendor/ngcc/api"
    run(target, "kat-compile", ["clang", "-O2", "-std=gnu11", "-I"+str(api_root),
        api_root/"ngcc_kat.c", api_root/"drng.c", "-o", target/"ngcc_kat"])
    run(target, "abi-compile", ["clang", "-dynamiclib", C/"abi8.S", "-o", target/"abi.dylib"])
    kat_hashes = {}
    for side in ("reference", *sides):
        out = target / ("kat-" + side)
        out.mkdir()
        run(target, "kat-" + side, [target/"ngcc_kat", "--out-dir", out, "--count", "100",
                                   "--timeout", "0", module(parameter, side)], allowed=(0, 2))
        files = sorted(out.glob("KAT_*.txt"))
        assert len(files) == 2
        current = {p.name: sha(p) for p in files}
        if not kat_hashes:
            kat_hashes = current
        assert current == kat_hashes
    abi = CT.CDLL(str(target/"abi.dylib")).pqf_check_abi
    abi.argtypes, abi.restype = [CT.c_void_p]*9, CT.c_int
    with budget.slot():
        for side in sides:
            lib = CT.CDLL(str(module(parameter, side)))
            source, output = EndRegion(bytes(range(56))), EndRegion(b"\xa5"*(width//8))
            try:
                assert abi(CT.cast(lib.CryptHash, CT.c_void_p), CT.c_void_p(width),
                           source.pointer, CT.c_void_p(448), output.pointer,
                           *([None]*4)) == 0
            finally:
                source.close()
                output.close()
    save(target/"acceptance.json", {
        "status": "PASS", "decision": review["decision"], "parameter": parameter,
        "audit_coordinator_sha256": sha(__file__),
        "cohort_receipt_sha256": sha(LANE/"cohort-completed.json"),
        "dual_baseline_reductions_percent": reductions,
        "runner_replay": reconstructed, "generated_kat_hashes": kat_hashes,
        "generated_kat_records_per_side": 4100, "official_vectors_checked": False,
        "compiler_receipts": {side: sha(LANE/side/parameter/"build/hash-19.build.json") for side in sides},
        "raw_sha256": review["raw_sha256"], "api_abi_verified": list(sides),
        "publication_pending": True,
        "remaining_release_gates": "Actual compiler dependency replay, reference flags/source closure, prior raw archival and staged actual-main verification."})
    print("MOFANG STREAMING INDEPENDENT ACCEPTANCE PASS", parameter, review["decision"], flush=True)


if __name__ == "__main__":
    assert len(sys.argv) == 2
    audit(sys.argv[1])
