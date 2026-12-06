"""Measure paired loads/stores against the already screened XOR3 draft."""
from next_pair import H,R,C,budget,run,save,sha
from next_mozi_fused import assembly as fused
from next_mozi_pairs import assembly as paired
from next_mozi_screen import BENCH
import ctypes as CT
import importlib.util
import json
import mmap
import statistics
import subprocess
import time

WORK=H/"mozi-paired-screen-01"

def main():
    WORK.mkdir()
    (WORK/"current.S").write_text(fused())
    (WORK/"candidate.S").write_text(paired(fused()))
    for side in ("current","candidate"):
        run(WORK,"compile-"+side,["clang","-O2","-march=armv8.4-a+crypto+sha3","-dynamiclib",
            WORK/(side+".S"),C/"abi8.S","-o",WORK/(side+".dylib")])
    path=R/"vendor/ngcc-opt-aarch64/hash-20/tests/model.py"
    spec=importlib.util.spec_from_file_location("mozi_pairs_model",path)
    model=importlib.util.module_from_spec(spec);spec.loader.exec_module(model)
    counts=dict(abi=0,pages=0);records={}
    with budget.slot():
        libc=CT.CDLL(None);libc.mprotect.argtypes=[CT.c_void_p,CT.c_size_t,CT.c_int];libc.mprotect.restype=CT.c_int
        for side in ("current","candidate"):
            records[side]=model.validate(WORK/(side+".dylib"),trials=2)
            lib=CT.CDLL(str(WORK/(side+".dylib")));fn=lib.pqf_mozi
            fn.argtypes=[CT.c_void_p,CT.c_int,CT.c_void_p];fn.restype=None
            probe=lib.pqf_check_abi;probe.argtypes=[CT.c_void_p]*9;probe.restype=CT.c_int
            constants=(CT.c_uint64*24)(*model.RCON)
            for rounds in range(25):
                for end in (False,True):
                    memory=mmap.mmap(-1,3*mmap.PAGESIZE,prot=3)
                    view=(CT.c_ubyte*(3*mmap.PAGESIZE)).from_buffer(memory);base=CT.addressof(view)
                    assert libc.mprotect(base,mmap.PAGESIZE,0)==0
                    assert libc.mprotect(base+2*mmap.PAGESIZE,mmap.PAGESIZE,0)==0
                    ptr=base+(2*mmap.PAGESIZE-256 if end else mmap.PAGESIZE)
                    data=bytes((i*17+rounds)&255 for i in range(256));CT.memmove(ptr,data,256)
                    assert probe(CT.cast(fn,CT.c_void_p),ptr,CT.c_void_p(rounds),constants,None,None,None,None,None)==0
                    assert CT.string_at(ptr,256)==model.oracle(data,rounds,model.RCON)
                    assert libc.mprotect(base,3*mmap.PAGESIZE,3)==0
                    del view;memory.close();counts["abi"]+=1;counts["pages"]+=1
        assert records["current"]["transcript_sha256"]==records["candidate"]["transcript_sha256"]
    save(WORK/"correctness.json",dict(status="PASS",model=records,counts=counts,
        comparison_scope="XOR3 draft -> XOR3 draft with paired state loads/stores",
        sources={side:sha(WORK/(side+".S")) for side in ("current","candidate")}))
    print("MOZI PAIRED MODEL/ABI/PAGES PASS",counts,flush=True)
    (WORK/"bench.c").write_text(BENCH)
    run(WORK,"compile-bench",["clang","-O2",WORK/"bench.c","-o",WORK/"bench"])
    results={}
    for rounds in (20,24):
        tag=f"micro-{rounds}"
        command=list(map(str,[WORK/"bench",WORK/"current.dylib",WORK/"candidate.dylib",rounds]))
        save(WORK/(tag+".command.json"),dict(argv=command,cwd=str(WORK),native_limit=4,jobs=1,
            reserved_slots=4,exclusive_native_measurement=True))
        with budget.slots(4) as leases:
            start=time.monotonic()
            with (WORK/(tag+".log")).open("x") as log:
                result=budget.ORIGINAL_RUN(command,cwd=WORK,stdout=log,stderr=subprocess.STDOUT,
                    pass_fds=tuple(lease.fileno() for lease in leases))
            save(WORK/(tag+".exit.json"),dict(exit=result.returncode,seconds=time.monotonic()-start))
            assert result.returncode==0
        rows=[json.loads(line) for line in (WORK/(tag+".log")).read_text().splitlines()]
        assert len(rows)==180;clocks={}
        for clock in ("wall","cpu"):
            stats={side:{metric:fn([row[clock] for row in rows if row["side"]==i])
                for metric,fn in (("mean",statistics.mean),("median",statistics.median))}
                for i,side in enumerate(("current","candidate"))}
            gain={m:100*(1-stats["candidate"][m]/stats["current"][m]) for m in ("mean","median")}
            clocks[clock]=dict(statistics=stats,gain_percent=gain)
        results[str(rounds)]=clocks
    save(WORK/"summary.json",dict(status="PASS",micro=results,full_api_verified=False,
        comparison_scope="XOR3 draft -> paired loads/stores",native_limit=4))
    print("MOZI PAIRED SCREEN FINISHED",json.dumps(results),flush=True)

if __name__=="__main__":main()
