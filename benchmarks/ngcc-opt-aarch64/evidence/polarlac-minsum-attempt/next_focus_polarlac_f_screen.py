"""Isolated exact polar min-sum rewrite, including signed-wrap edge cases."""
import ctypes as CT
import json
import random
import statistics
import time
from next_pair import R, C, budget, run, save, sha
from next_guarded_region import EndRegion

L = C/"focus-polarlac-minsum-r154"
REF = R/"vendor/ngcc/kem-30/Implementations/Reference_Implementation/x86"
BASE = C.parent.parent/"pqforge/bundled-delivery-verification-20261202/modules"
PARAMETERS = ("POLARLAC-512", "POLARLAC-512-Star")
OLD = "#define f_macro(L1, L2) sign_macro(L1) * sign_macro(L2) * mini_macro(absl_macro(L1), absl_macro(L2))"
NEW = """/* Same min-sum and zero convention, with unsigned negation for wrapping. */
static inline int64_t pqf_polar_f(int64_t a, int64_t b)
{
    int64_t aa = a < 0 ? (int64_t)(0-(uint64_t)a) : a;
    int64_t bb = b < 0 ? (int64_t)(0-(uint64_t)b) : b;
    int64_t m = aa < bb ? aa : bb;
    if (a == 0 || b == 0) return 0;
    return (a < 0) != (b < 0) ? (int64_t)(0-(uint64_t)m) : m;
}
#define f_macro(L1, L2) pqf_polar_f((L1), (L2))
int64_t pqf_polar_f_check(int64_t a, int64_t b) { return pqf_polar_f(a,b); }
"""


def wrap(x):
    return (x+(1<<63)) % (1<<64) - (1<<63)


def main():
    L.mkdir()
    save(L/"freeze.json",dict(helper_sha256=sha(__file__),native_limit=4,
        parameters=PARAMETERS,scope="decoder-only screen; no full KEM claim"))
    for p in PARAMETERS:
        work = L/p
        work.mkdir()
        text = (REF/p/"polar.c").read_text()
        assert text.count(OLD) == 1
        (work/"polar.c").write_text(text.replace(OLD, NEW))
        run(work,"compile",["clang","-O3","-fwrapv","-fno-strict-aliasing",
            "-shared","-I"+str(REF/p),work/"polar.c","-o",work/"candidate.dylib"])
        libs = {s:CT.CDLL(str((work/"candidate.dylib") if s=="candidate" else
                BASE/"kem-30/lib"/("lib"+p+".so")))
                for s in ("reference","candidate")}
        # Reference library location is shared with the other focused cohorts.
        funcs = {s:lib.decode_polar for s,lib in libs.items()}
        for fn in funcs.values():
            fn.argtypes = [CT.c_void_p, CT.c_void_p]
            fn.restype = None
        f = libs["candidate"].pqf_polar_f_check
        f.argtypes = [CT.c_int64,CT.c_int64]
        f.restype = CT.c_int64
        rng = random.Random(154)
        edges = [-(1<<63),-(1<<63)+1,-9007199254740992,-2,-1,0,1,2,
                 9007199254740992,(1<<63)-1]
        checks = 0
        with budget.slot():
            for a in edges + [wrap(rng.getrandbits(64)) for _ in range(1024)]:
                for b in edges:
                    signa = (a>0)-(a<0)
                    signb = (b>0)-(b<0)
                    expected = wrap(signa*signb*min(wrap(signa*a),wrap(signb*b)))
                    assert f(a,b) == expected
                    checks += 1
            inputs = []
            for case in range(512):
                values = ([0]*1024 if case==0 else
                          [(case%3-1)*9007199254740992]*1024 if case<4 else
                          [rng.choice((-1,0,1))*rng.randrange(9007199254740993)
                           for _ in range(1024)])
                data = bytes((CT.c_int64*1024)(*values))
                src = EndRegion(data)
                outputs = []
                try:
                    for fn in funcs.values():
                        dst = EndRegion(b"\xa5"*64)
                        try:
                            fn(dst.pointer,src.pointer)
                            outputs.append(dst.bytes())
                            assert src.bytes() == data
                        finally:
                            dst.close()
                    assert outputs[0] == outputs[1],case
                    inputs.append(data)
                finally:
                    src.close()
            samples = {clock:{s:[] for s in funcs} for clock in ("wall","cpu")}
            # Preallocated identical input banks; exclude Python setup from timing.
            bank = [(CT.c_int64*1024).from_buffer_copy(data) for data in inputs[:64]]
            out = (CT.c_ubyte*64)()
            for batch in range(90):
                for side in (("reference","candidate") if batch%2==0 else ("candidate","reference")):
                    fn = funcs[side]
                    fn(out,bank[0])
                    c,w = time.thread_time_ns(),time.perf_counter_ns()
                    for data in bank:
                        fn(out,data)
                    samples["wall"][side].append((time.perf_counter_ns()-w)/64)
                    samples["cpu"][side].append((time.thread_time_ns()-c)/64)
        stats = {clock:{s:dict(mean_ns=statistics.mean(v),median_ns=statistics.median(v))
                 for s,v in sides.items()} for clock,sides in samples.items()}
        gains = {clock:{m:100*(1-st["candidate"][m]/st["reference"][m])
                 for m in ("mean_ns","median_ns")} for clock,st in stats.items()}
        save(work/"screen.json",dict(status="PASS",decoder_cases=512,minsum_cases=checks,
             all_zero_and_ties=True,page_guards=True,raw=samples,statistics=stats,
             reductions_percent=gains,full_kem_verified=False,candidate_sha256=sha(work/"polar.c")))
        print("POLAR MINSUM SCREEN",p,gains,flush=True)
    save(L/"completed.json",dict(status="PASS",parameters=PARAMETERS))


if __name__ == "__main__":
    main()
