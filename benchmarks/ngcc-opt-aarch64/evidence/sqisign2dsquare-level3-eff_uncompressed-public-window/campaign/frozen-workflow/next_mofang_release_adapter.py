"""MoFang frozen-cohort adapter and actual-workspace API replay, no publication."""
import ctypes as CT
import json
from pathlib import Path
from next_pair import H, budget, save, sha
import next_mofang_streaming_trial as original
from next_guarded_region import EndRegion

PARAMETERS = original.PARAMETERS


class Trial:
    identity = "hash-19"
    parameters = PARAMETERS
    lane = original.LANE
    coordinator = H/"next_mofang_streaming_trial.py"

    def module(self, parameter, side):
        assert parameter in PARAMETERS
        return original.module(parameter, side)

    def frozen(self):
        record = dict(original.frozen())
        record["changed_sources"] = [
            "vendor/ngcc-opt-aarch64/hash-19/"+p+".c" for p in PARAMETERS]
        return record


TRIAL = Trial()


def selected(parameter):
    assert parameter in PARAMETERS
    receipt = json.loads((TRIAL.lane/"cohort-completed.json").read_text())
    assert receipt["status"] == "PASS"
    TRIAL.frozen()
    return TRIAL


def actual_api(proxy, parameter):
    """Replay the unchanged bit/XOF/overlap tests against an actual-main module."""
    old_module = original.module
    try:
        original.module = proxy.module
        original.api(parameter, "main")
    finally:
        original.module = old_module
    width = int(parameter.split("-")[1])
    source_data = bytes(range(56))
    abi_path = TRIAL.lane/parameter/"independent-acceptance/abi.dylib"
    records = []
    with budget.slot():
        reference = CT.CDLL(str(proxy.module(parameter, "reference"))).CryptHash
        reference.argtypes, reference.restype = [CT.c_int, CT.c_void_p, CT.c_ulonglong, CT.c_void_p], CT.c_int
        source, expected = EndRegion(source_data), EndRegion(b"\xa5"*(width//8))
        try:
            assert reference(width, source.pointer, 448, expected.pointer) == 0
            full = expected.bytes()
        finally:
            source.close()
            expected.close()
        abi = CT.CDLL(str(abi_path)).pqf_check_abi
        abi.argtypes, abi.restype = [CT.c_void_p]*9, CT.c_int
        for side in ("current", "main"):
            fn = CT.CDLL(str(proxy.module(parameter, side))).CryptHash
            source, output = EndRegion(source_data), EndRegion(b"\xa5"*(width//8))
            try:
                assert abi(CT.cast(fn, CT.c_void_p), CT.c_void_p(width),
                           source.pointer, CT.c_void_p(448), output.pointer, *([None]*4)) == 0
                assert output.bytes() == full and source.bytes() == source_data
                records.append(dict(side=side, digest=full.hex(),
                                    library_sha256=sha(proxy.module(parameter, side))))
            finally:
                source.close()
                output.close()
    save(TRIAL.lane/parameter/"abi-main.json", dict(status="PASS", records=records,
                                                   helper_sha256=sha(__file__)))
    acceptance = json.loads((TRIAL.lane/parameter/"independent-acceptance/acceptance.json").read_text())
    replay = acceptance["runner_replay"]
    assert replay and all(record["fingerprints"] == replay[0]["fingerprints"] for record in replay)
    return replay[0]["fingerprints"]
