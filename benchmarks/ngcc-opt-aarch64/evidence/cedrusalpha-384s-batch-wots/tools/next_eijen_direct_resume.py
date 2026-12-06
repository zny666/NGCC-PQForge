"""Continue a stopped Eijen cohort without changing its frozen coordinator."""
import ctypes as CT
import json
from pathlib import Path
import sys
from next_pair import budget, save, sha
import next_eijen_direct_trial as original
from next_eijen_model import digest, RATES
from next_guarded_region import EndRegion
from next_hash_trial_verify import verify, kat
from next_hash_direct_acceptance_resume import kat_records

TRIAL = original.TRIAL
PARAMETERS = original.PARAMETERS
Context = original.Context


def checked_build(parameter, side):
    base = TRIAL.lane/side/parameter
    receipt_path = base/"build"/(TRIAL.identity+".build.json")
    if not receipt_path.exists():
        assert not base.exists(), str(base)
        TRIAL.build(parameter, side)
    receipt = json.loads(receipt_path.read_text())
    assert receipt["build_exit"] == 0 and len(receipt["modules"]) == 1
    assert receipt["modules"][0]["sha256"] == sha(TRIAL.module(parameter, side))
    root = TRIAL.lane/("candidate" if side == "parent" else side)/"project"
    for rel, value in receipt["inputs_sha256"].items():
        assert sha(root/rel) == sha(Path(receipt["source_snapshot"])/rel) == value


def streaming(parameter, constants, side="candidate", trial=None):
    trial = trial or TRIAL
    target = trial.lane/parameter/("streaming-"+side+".json")
    labels = ("reference", "current", side)
    identities = {label: sha(trial.module(parameter, label)) for label in labels}
    if target.exists():
        receipt = json.loads(target.read_text())
        assert receipt["status"] == "PASS" and receipt["libraries"] == identities
        assert receipt["helper_sha256"] == sha(__file__)
        return
    records = []
    with budget.slot():
        for label in labels:
            lib = CT.CDLL(str(trial.module(parameter, label)))
            for name, args in (
                ("eijen_init", [CT.POINTER(Context), CT.c_int]),
                ("eijen_update", [CT.POINTER(Context), CT.c_void_p, CT.c_size_t]),
                ("eijen_final", [CT.POINTER(Context), CT.c_void_p]),
                ("eijen_hash", [CT.c_int, CT.c_void_p, CT.c_size_t, CT.c_void_p])):
                fn = getattr(lib, name)
                fn.argtypes, fn.restype = args, CT.c_int
            for width, rate in RATES.items():
                for size in (0, 1, 56, rate-1, rate, rate+1, 2*rate, 2*rate+1, 4096):
                    message = bytes((i*37+11)&255 for i in range(size))
                    expected = digest(message, size*8, width, constants)
                    source, out = EndRegion(message), EndRegion(b"\xa5"*(width//8))
                    try:
                        assert lib.eijen_hash(width, source.pointer, size, out.pointer) == 0
                        assert out.bytes() == expected and source.bytes() == message
                        for chunks in ((1,), (rate,), (rate-1, 1, rate+1)):
                            ctx = Context()
                            assert lib.eijen_init(CT.byref(ctx), width) == 0
                            assert lib.eijen_update(CT.byref(ctx), None, 0) == 0
                            offset, index = 0, 0
                            while offset < size:
                                take = min(chunks[index%len(chunks)], size-offset)
                                assert lib.eijen_update(CT.byref(ctx), source.pointer.value+offset, take) == 0
                                offset += take
                                index += 1
                            assert lib.eijen_final(CT.byref(ctx), out.pointer) == 0
                            assert out.bytes() == expected and source.bytes() == message
                        records.append(dict(side=label, width=width, bytes=size, digest=expected.hex()))
                    finally:
                        source.close()
                        out.close()
            out = (CT.c_ubyte*128)(*([165]*128))
            assert lib.eijen_hash(0, None, 0, out) == -1
            assert lib.eijen_hash(256, None, 1, out) == -1
            assert lib.eijen_hash(256, None, 0, None) == -1
            assert bytes(out) == b"\xa5"*128
    save(target, dict(status="PASS", records=records, libraries=identities,
                      helper_sha256=sha(__file__)))
    print("EIJEN RESUMED STREAMING PASS", parameter, side, len(records), flush=True)


def checked_api(parameter, oracle, width, side):
    target = TRIAL.lane/parameter/("api-"+side+".json")
    if not target.exists():
        return verify(TRIAL, parameter, oracle, width, RATES[width]*8, side)
    record = json.loads(target.read_text())
    assert record["status"] == "PASS"
    assert record["helper_sha256"] == sha(original.H/"next_hash_trial_verify.py")
    assert record["libraries"] == {label: sha(TRIAL.module(parameter, label))
                                   for label in ("reference", "current", side)}
    assert record["integer_records"] and record["overlap_checks"] > 0
    return record["runner_fingerprints"]


def checked_kat(parameter, side):
    target = TRIAL.lane/parameter/("kat-"+side)
    if not target.exists():
        kat(TRIAL, parameter, side)
    else:
        assert json.loads((TRIAL.lane/parameter/("kat-"+side+".exit.json")).read_text())["exit"] in (0, 2)
    files = sorted(target.glob("KAT_*.txt"))
    assert len(files) == 2 and kat_records(files) == 4100
    assert {p.name: sha(p) for p in files} == json.loads(
        (TRIAL.lane/parameter/"kat-reference-hashes.json").read_text())


def cohort():
    TRIAL.frozen()
    for path, value in json.loads((TRIAL.lane/"extra-helper-freeze.json").read_text()).items():
        assert sha(path) == value
    constants = json.loads((TRIAL.lane/"oracle-constants.json").read_text())
    assert sha(constants["reference_path"]) == constants["reference_sha256"]
    assert not (TRIAL.lane/"cohort-completed.json").exists()
    for tag, filename in (("kat-compile", "ngcc_kat"), ("abi-compile", "abi.dylib")):
        assert json.loads((TRIAL.lane/(tag+".exit.json")).read_text())["exit"] == 0
        assert (TRIAL.lane/filename).is_file()
    save(TRIAL.lane/"resume-helper-freeze.json", {str(Path(__file__).resolve()): sha(__file__)})
    decisions = {}
    for parameter in PARAMETERS:
        (TRIAL.lane/parameter).mkdir(exist_ok=True)
        width = int(parameter.split("-")[1])
        for side in ("current", "candidate"):
            checked_build(parameter, side)
        oracle = lambda message, bits: digest(message, bits, width, constants)
        fingerprints = checked_api(parameter, oracle, width, "candidate")
        streaming(parameter, constants)
        for side in ("reference", "current", "candidate"):
            checked_kat(parameter, side)
        timing = TRIAL.lane/parameter/"timing-review.json"
        if timing.exists():
            review = json.loads(timing.read_text())
            assert review["status"] == "PASS" and review["fingerprints"] == fingerprints
            for tag, value in review["raw_sha256"].items():
                assert sha(TRIAL.lane/parameter/(tag+".json")) == value
            promote = review["decision"] == "PROMOTE"
        else:
            assert not list((TRIAL.lane/parameter).glob("formal-*.log")), "Partial measurement needs explicit audit"
            promote = TRIAL.timing(parameter, fingerprints)
        decisions[parameter] = "PROMOTE" if promote else "HOLD"
        if promote:
            checked_build(parameter, "parent")
            assert checked_api(parameter, oracle, width, "parent") == fingerprints
            streaming(parameter, constants, "parent")
            checked_kat(parameter, "parent")
    TRIAL.frozen()
    assert json.loads((TRIAL.lane/"resume-helper-freeze.json").read_text())[
        str(Path(__file__).resolve())] == sha(__file__)
    save(TRIAL.lane/"cohort-completed.json", dict(status="PASS", decisions=decisions,
        resume_helper_sha256=sha(__file__), publication_pending=True))
    print("EIJEN RESUMED COHORT FINISHED", decisions, flush=True)


if __name__ == "__main__":
    assert sys.argv[1:] == ["cohort"]
    cohort()
