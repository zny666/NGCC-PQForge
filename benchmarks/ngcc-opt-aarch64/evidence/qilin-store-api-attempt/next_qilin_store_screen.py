"""Guarded independent QILIN rotation screening, native admission <=4."""
from next_pair import H, R, C, budget, run, save, sha
from next_qilin_store import assembly
from next_qilin_model import permute
from next_guarded_region import EndRegion
import ctypes as CT
import hashlib
import json
import random
import statistics
import subprocess
import time

WORK = H/"qilin-store-screen-01"
BENCH = r'''
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
static double ns(clockid_t c){struct timespec t;clock_gettime(c,&t);return t.tv_sec*1e9+t.tv_nsec;}
int main(int argc,char **argv){
 void *libs[2];void (*f[2])(void*,int);uint64_t states[2][49];
 for(int k=0;k<2;k++){libs[k]=dlopen(argv[k+1],RTLD_NOW);if(!libs[k])return 2;
 f[k]=dlsym(libs[k],"pqf_qilin_permute");if(!f[k])return 3;
 for(int j=0;j<49;j++)states[k][j]=j*1234567ULL+3;}
 int rounds=atoi(argv[3]),reps=10000;
 for(int k=0;k<2;k++)for(int j=0;j<1000;j++)f[k](states[k],rounds);
 for(int b=0;b<3;b++)for(int s=0;s<30;s++)for(int p=0;p<2;p++){
 int k=(b+s+p)%2;double w=ns(CLOCK_MONOTONIC),c=ns(CLOCK_PROCESS_CPUTIME_ID);
 for(int j=0;j<reps;j++)f[k](states[k],rounds);
 c=ns(CLOCK_PROCESS_CPUTIME_ID)-c;w=ns(CLOCK_MONOTONIC)-w;
 printf("{\"batch\":%d,\"sample\":%d,\"side\":%d,\"wall\":%.6f,\"cpu\":%.6f,\"sink\":%llu}\n",
 b,s,k,w/reps,c/reps,(unsigned long long)states[k][0]);
 }return 0;
}
'''


def main():
    WORK.mkdir()
    old = R/"vendor/ngcc-opt-aarch64/hash-23/asm/permutation.S"
    oldhash = sha(old)
    (WORK/"current.S").write_text(old.read_text())
    (WORK/"candidate.S").write_text(assembly())
    save(WORK/"freeze.json", dict(source_sha256=oldhash, native_limit=4, rotations_per_round=64,
        helpers={str(f):sha(f) for f in (H/"next_qilin_store.py", H/"next_qilin_fold.py", H/"next_qilin_model.py", H/"next_qilin_store_screen.py")}))
    for side, source, extra in (("current", "current.S", []), ("candidate", "candidate.S", []),
                                ("fallback", "candidate.S", ["-DPQF_QILIN_FORCE_NEON"])):
        run(WORK, "compile-"+side, ["clang", "-O2", "-march=armv8.4-a+crypto+sha3",
            "-dynamiclib", *extra, WORK/source, C/"abi8.S", "-o", WORK/(side+".dylib")])
    rng = random.Random(0x51494c494e101)
    transcript = hashlib.sha256()
    checks = abis = pages = 0
    with budget.slot():
        libs = {side:CT.CDLL(str(WORK/(side+".dylib"))) for side in ("current", "candidate", "fallback")}
        for lib in libs.values():
            lib.pqf_qilin_permute.argtypes = [CT.c_void_p, CT.c_int]
            lib.pqf_qilin_permute.restype = None
            lib.pqf_check_abi.argtypes = [CT.c_void_p]*9
            lib.pqf_check_abi.restype = CT.c_int
        for rounds in range(17):
            cases = [bytes([v])*392 for v in (0,255,0x55,0xaa)]
            cases += [rng.randbytes(392) for _ in range(12)]
            if rounds in (1,16):
                for word in range(49):
                    for bit in (0,63):
                        v = bytearray(392)
                        v[word*8+bit//8] = 1 << (bit%8)
                        cases.append(bytes(v))
            for data in cases:
                expected = permute(data, rounds)
                transcript.update(expected)
                for side, lib in libs.items():
                    for offset in (0,1,7,15):
                        guard = b"\xa5"*(32+offset)
                        buf = CT.create_string_buffer(guard+data+b"\x5a"*32, len(guard)+392+32)
                        ptr = CT.addressof(buf)+len(guard)
                        assert lib.pqf_check_abi(CT.cast(lib.pqf_qilin_permute, CT.c_void_p),
                            ptr, CT.c_void_p(rounds), None, None, None, None, None, None) == 0
                        assert buf.raw == guard+expected+b"\x5a"*32, (side, rounds, offset)
                        abis += 1
                    region = EndRegion(data)
                    try:
                        lib.pqf_qilin_permute(region.pointer, rounds)
                        assert region.bytes() == expected, (side, rounds)
                        pages += 1
                    finally:
                        region.close()
                checks += 1
    save(WORK/"correctness.json", dict(status="PASS", cases=checks, abi_checks=abis,
        guarded_page_checks=pages, transcript_sha256=transcript.hexdigest(),
        model_sha256=sha(H/"next_qilin_model.py"), candidate_source_sha256=sha(WORK/"candidate.S")))
    print("QILIN INDEPENDENT MODEL/ABI/PAGES PASS", checks, abis, pages, flush=True)
    (WORK/"bench.c").write_text(BENCH)
    run(WORK, "compile-bench", ["clang", "-O2", WORK/"bench.c", "-o", WORK/"bench"])
    results = {}
    for rounds in (12,14,16):
        tag = f"micro-{rounds}"
        command = list(map(str, [WORK/"bench", WORK/"current.dylib", WORK/"candidate.dylib", rounds]))
        save(WORK/(tag+".command.json"), dict(argv=command, cwd=str(WORK),
            native_limit=4, reserved_slots=4, exclusive_native_measurement=True))
        with budget.slots(4) as leases:
            start = time.monotonic()
            with (WORK/(tag+".log")).open("x") as log:
                result = budget.ORIGINAL_RUN(command, cwd=WORK, stdout=log, stderr=subprocess.STDOUT,
                    pass_fds=tuple(lease.fileno() for lease in leases))
            save(WORK/(tag+".exit.json"), dict(exit=result.returncode, seconds=time.monotonic()-start))
            assert result.returncode == 0
        rows = [json.loads(line) for line in (WORK/(tag+".log")).read_text().splitlines()]
        assert len(rows) == 180
        clocks = {}
        for clock in ("wall", "cpu"):
            stats = {side:{metric:fn([row[clock] for row in rows if row["side"] == i])
                for metric, fn in (("mean", statistics.mean), ("median", statistics.median))}
                for i, side in enumerate(("current", "candidate"))}
            gain = {m:100*(1-stats["candidate"][m]/stats["current"][m]) for m in ("mean","median")}
            clocks[clock] = dict(statistics=stats, gain_percent=gain)
        results[str(rounds)] = clocks
        print("QILIN MICRO PASS", rounds, json.dumps(clocks), flush=True)
    assert sha(old) == oldhash
    save(WORK/"summary.json", dict(status="PASS", micro=results, full_api_verified=False,
        raw_sha256={str(n):sha(WORK/f"micro-{n}.log") for n in (12,14,16)}))
    print("QILIN DIRECT STORE SCREEN FINISHED", flush=True)


if __name__ == "__main__":
    main()
