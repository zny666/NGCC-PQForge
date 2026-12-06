"""WChain V1 whole compression: full API gates in a frozen isolated project."""
from next_pair import H, R, C, budget, run, save, sha
from next_zc_coverage import Coverage
from next_hash_trial_verify import prepare, verify, kat
from next_wchain_fused_v2 import assembly
import csv
import ctypes as CT
import fcntl
import json
import shutil
import sys
sys.path.insert(0,str(H.parent/"breadth-r05"))
from parent_wchain_oracle import digest, compress

PARAMETER="WChain-V1-512"
TRIAL=Coverage("hash-34",(PARAMETER,),C/"wchain-fused-r90",C/"feilian512-breadth-r23",__file__)
REF=R/"vendor/ngcc/hash-34/WChain/Implementations and Test_Vectors/Implementations/Reference_Implementation"/PARAMETER


def loaded_assembly():
    text=assembly().replace("pqf_wchain_fused","pqf_wchain_v1_loaded")
    text=text.replace("stp x0, x1, [sp, #192]","stp x0, x1, [sp, #192]\nmov x24, x3")
    for i in range(18):
        old=f"ldr x22, [x2, #{i*8}]\nrev x22, x22\nstr x22, [sp, #{i*8}]"
        new=f"ldr x22, [{'x2' if i<9 else 'x24'}, #{(i%9)*8}]\nstr x22, [sp, #{i*8}]"
        assert text.count(old)==1
        text=text.replace(old,new)
    return text


def setup():
    t=TRIAL
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        t.lane.mkdir()
        root=t.lane/"candidate/project";root.mkdir(parents=True)
        for folder in ("tools","metadata"):
            shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        (root/"vendor").mkdir()
        (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
        overlay=root/"vendor/ngcc-opt-aarch64/hash-34"
        (overlay/"asm").mkdir(parents=True);(overlay/"glue").mkdir()
        (overlay/"asm/compression.S").write_text(loaded_assembly())
        for header in REF.glob("*.h"): shutil.copy2(header,overlay/"glue"/header.name)
        text=(REF/"wchain_c.c").read_text()
        start=text.index("static inline void wchain_v1_compress_loaded(")
        end=text.index("\nvoid wchain_v1_compress_c",start)
        body="""extern void pqf_wchain_v1_loaded(uint64_t *, const uint64_t *, const uint64_t *, const uint64_t *);
static inline void wchain_v1_compress_loaded(uint64_t out[9], const uint64_t v[9], uint64_t b0[9], uint64_t b1[9]) {
    pqf_wchain_v1_loaded(out, v, b0, b1);
}
"""
        (overlay/"glue/wchain_c.c").write_text(text[:start]+body+text[end:])
        save(overlay/"implementation.json",{
            "schema":1,"id":"hash-34","parameters":[PARAMETER],
            "assembly":["asm/compression.S"],
            "overrides":{PARAMETER:{"replace":{"wchain_c.c":"glue/wchain_c.c"}}},
            "required_features":[],
            "description":"WChain V1 scalar AArch64 whole compression with persistent working state and fused message recurrence; submitted padding and hash API retained."})
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        shutil.copy2(table,t.lane/"previous-comparison.csv")
        rows=[r for r in csv.DictReader(table.open()) if r["candidate_id"]=="hash-34"]
        assert not rows
        save(t.lane/"previous-table-rows.json",rows)
        runner=json.loads((t.runner_lane/"runner-freeze.json").read_text())
        assert sha(t.runner_lane/"timing-runner")==runner["sha256"] and sha(runner["core"])==runner["core_sha256"]
        shutil.copy2(t.runner_lane/"timing-runner",t.lane/"timing-runner")
        save(t.lane/"runner-freeze.json",runner)
        helpers=[__file__,H/"next_wchain_fused_v2.py",H/"next_zc_coverage.py",
                 H/"next_pair.py",H/"next_small_hash_trial.py",H/"next_hash_trial_verify.py",
                 H.parent/"breadth-r05/parent_wchain_oracle.py"]
        save(t.lane/"frozen-inputs.json",{
            "identity":"hash-34","parameters":[PARAMETER],
            "current_control":"No prior assembly coverage; frozen current equals exact reference.",
            "reference_receipt":sha(R/"vendor/ngcc/upstream.json"),
            "sources":{str(p.relative_to(t.lane)):sha(p) for p in root.rglob("*") if p.is_file() and not p.is_symlink()},
            "baseline_libraries":{PARAMETER:sha(t.module(PARAMETER,"reference"))},
            "helpers":{str(p):sha(p) for p in helpers},"publication_pending":True})
        for p in helpers: shutil.copy2(p,t.lane/str(p).split("/")[-1])
    print("WCHAIN FUSED STAGED",flush=True)


def kernel_check(side):
    t=TRIAL;overlay=t.lane/"candidate/project/vendor/ngcc-opt-aarch64/hash-34"
    run(t.lane,"kernel-compile-"+side,["clang","-O2","-dynamiclib",overlay/"asm/compression.S","-o",t.lane/("kernel-"+side+".dylib")])
    with budget.slot():
        lib=CT.CDLL(str(t.lane/("kernel-"+side+".dylib")));fn=lib.pqf_wchain_v1_loaded
        fn.argtypes=[CT.c_void_p]*4;fn.restype=None
        abi=CT.CDLL(str(t.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        state=[i*0x123456789abcdef for i in range(9)]
        block=bytes((i*37)%256 for i in range(144))
        a=(CT.c_uint64*9)(*[int.from_bytes(block[i:i+8],"big") for i in range(0,72,8)])
        b=(CT.c_uint64*9)(*[int.from_bytes(block[i:i+8],"big") for i in range(72,144,8)])
        st=(CT.c_uint64*9)(*state);out=(CT.c_uint64*9)()
        assert abi(CT.cast(fn,CT.c_void_p),out,st,a,b,*([None]*4))==0
        assert list(out)==compress(state,block)
        assert list(st)==state
    save(t.lane/("kernel-abi-"+side+".json"),dict(status="PASS",direct_kernel_abi=True))


def cohort():
    t=TRIAL;p=PARAMETER;t.frozen();prepare(t);(t.lane/p).mkdir()
    t.build(p,"candidate");kernel_check("candidate")
    fingerprints=verify(t,p,digest,512,1152)
    for side in ("reference","current","candidate"):kat(t,p,side)
    accept=t.timing(p,fingerprints)
    if accept:
        t.build(p,"parent")
        assert verify(t,p,digest,512,1152,side="parent")==fingerprints
        kat(t,p,"parent")
    t.frozen()
    save(t.lane/p/"parameter-completed.json",dict(status="PASS",decision="PROMOTE" if accept else "HOLD",publication_pending=True))
    save(t.lane/"cohort-completed.json",dict(status="PASS",decisions={p:"PROMOTE" if accept else "HOLD"},publication_pending=True))
    print("WCHAIN FUSED COHORT FINISHED",accept,flush=True)


if __name__=="__main__":
    if sys.argv[1]=="setup":setup()
    else:
        assert sys.argv[1]=="cohort";cohort()
