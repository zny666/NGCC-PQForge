"""Compare direct and ABI calls to the independent fixed-input LLH integer oracle."""
import ctypes as CT
from next_pair import budget, save, sha
from next_llh_direct_tail_trial import TRIAL
from next_llh_model import digest
from next_guarded_region import EndRegion

parameter = "LLH-512"
work = TRIAL.lane/parameter
abi_path = work/"release-acceptance/abi.dylib"
message = bytes(range(56))
expected = digest(message, 448, 64)
records = []
TRIAL.frozen()
with budget.slot():
    abi = CT.CDLL(str(abi_path)).pqf_check_abi
    abi.argtypes, abi.restype = [CT.c_void_p]*9, CT.c_int
    for side in ("current", "candidate", "parent"):
        fn = CT.CDLL(str(TRIAL.module(parameter, side))).CryptHash
        fn.argtypes, fn.restype = [CT.c_int, CT.c_void_p, CT.c_ulonglong, CT.c_void_p], CT.c_int
        source, out = EndRegion(message), EndRegion(b"\xa5"*64)
        try:
            direct_rc = fn(512, source.pointer, 448, out.pointer)
            direct = out.bytes()
            CT.memset(out.pointer, 165, 64)
            abi_rc = abi(CT.cast(fn, CT.c_void_p), CT.c_void_p(512),
                         source.pointer, CT.c_void_p(448), out.pointer, *([None]*4))
            assert direct_rc == abi_rc == 0
            assert direct == out.bytes() == expected and source.bytes() == message
            records.append(dict(side=side, direct_return=direct_rc, abi_return=abi_rc,
                                digest=expected.hex(), library_sha256=sha(TRIAL.module(parameter, side))))
            print("LLH512 DIRECT/ABI INTEGER ORACLE PASS", side, flush=True)
        finally:
            source.close()
            out.close()
save(work/"release-acceptance/abi-fixed-input-replay.json",
     dict(status="PASS", records=records, helper_sha256=sha(__file__)))
