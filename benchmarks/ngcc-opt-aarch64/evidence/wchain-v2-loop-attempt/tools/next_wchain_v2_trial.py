"""Frozen V2 new coverage; exact frozen current module has no V2 overlay."""
from next_pair import H, R, C, budget, run, save, sha
from next_zc_coverage import Coverage
from next_hash_trial_verify import prepare, verify, kat
from next_wchain_v2_neon_screen import assembly
from next_wchain_v2_model import compress, digest
import ctypes as CT
import csv
import fcntl
import json
import shutil
import sys
from pathlib import Path

PARAMETER="WChain-V2-1024"


class V2Trial(Coverage):
    def module(self,p,side):
        if side=="current":return self.lane/"current"/("lib"+p+".so")
        if side=="main":return self.lane/"main"/p/"build/modules"/self.identity/"lib"/("lib"+p+".so")
        return super().module(p,side)


TRIAL=V2Trial("hash-34",(PARAMETER,),C/"wchain-v2-neon-r96",C/"feilian512-breadth-r23",__file__)
REF=R/"vendor/ngcc/hash-34/WChain/Implementations and Test_Vectors/Implementations/Reference_Implementation"/PARAMETER


def setup():
    t=TRIAL
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        t.lane.mkdir()
        root=t.lane/"candidate/project";root.mkdir(parents=True)
        for folder in ("tools","metadata"):
            shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        (root/"vendor").mkdir();(root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
        original=R/"vendor/ngcc-opt-aarch64/hash-34"
        overlay=root/"vendor/ngcc-opt-aarch64/hash-34";overlay.parent.mkdir()
        shutil.copytree(original,overlay);shutil.copytree(original,t.lane/"prior-overlay")
        config=json.loads((overlay/"implementation.json").read_text())
        assert PARAMETER not in config["parameters"]
        config["parameters"].append(PARAMETER);config["assembly"].append("asm/compression-v2.S")
        config["overrides"][PARAMETER]={"replace":{"wchain_c.c":"glue/v2/wchain_c.c"}}
        config["description"]+=" WChain V2 pairs independent 64-bit halves in NEON lanes and fuses message recurrence."
        save(overlay/"implementation.json",config)
        (overlay/"asm/compression-v2.S").write_text(assembly(loaded=True))
        glue=overlay/"glue/v2";glue.mkdir()
        for header in REF.glob("*.h"):shutil.copy2(header,glue/header.name)
        text=(REF/"wchain_c.c").read_text();start=text.index("static inline void wchain_v2_compress_loaded(")
        end=text.index("\nvoid wchain_v2_compress_c",start)
        body="""extern void pqf_wchain_v2_loaded(uint64_t *, const uint64_t *, const uint64_t *, const uint64_t *);
static inline void wchain_v2_compress_loaded(uint64_t out[18], const uint64_t v[18], uint64_t b0[18], uint64_t b1[18]) {
    pqf_wchain_v2_loaded(out, v, b0, b1);
}
"""
        (glue/"wchain_c.c").write_text(text[:start]+body+text[end:])
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv";shutil.copy2(table,t.lane/"previous-comparison.csv")
        rows=[r for r in csv.DictReader(table.open()) if r["candidate_id"]==t.identity and r["parameter"]==PARAMETER]
        assert not rows;save(t.lane/"previous-table-rows.json",rows)
        (t.lane/"current").mkdir();shutil.copy2(t.module(PARAMETER,"reference"),t.module(PARAMETER,"current"))
        runner=json.loads((t.runner_lane/"runner-freeze.json").read_text())
        assert sha(t.runner_lane/"timing-runner")==runner["sha256"] and sha(runner["core"])==runner["core_sha256"]
        shutil.copy2(t.runner_lane/"timing-runner",t.lane/"timing-runner");save(t.lane/"runner-freeze.json",runner)
        helpers=[Path(__file__),H/"next_wchain_v2_neon_screen.py",H/"next_wchain_v2_model.py",
                 H/"next_pair.py",H/"next_small_hash_trial.py",H/"next_zc_coverage.py",
                 H/"next_hash_trial_verify.py",H.parent/"breadth-r05/parent_wchain_oracle.py"]
        save(t.lane/"frozen-inputs.json",dict(
            identity=t.identity,parameters=[PARAMETER],reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
            current_control="No prior V2 overlay; copied exact reference module is frozen current.",
            sources={str(p.relative_to(t.lane)):sha(p) for p in root.rglob("*") if p.is_file() and not p.is_symlink()} |
                    {str(t.module(PARAMETER,"current").relative_to(t.lane)):sha(t.module(PARAMETER,"current"))},
            baseline_libraries={PARAMETER:sha(t.module(PARAMETER,"reference"))},
            helpers={str(p):sha(p) for p in helpers},
            prior_overlay={str(p.relative_to(t.lane/"prior-overlay")):sha(p) for p in (t.lane/"prior-overlay").rglob("*") if p.is_file()},
            publication_pending=True))
        for p in helpers:shutil.copy2(p,t.lane/p.name)
    print("WCHAIN V2 STAGED",flush=True)


def kernel_check(t,side):
    p=PARAMETER;work=t.lane/p
    with budget.slot():
        lib=CT.CDLL(str(t.module(p,side)));fn=lib.pqf_wchain_v2_loaded
        fn.argtypes=[CT.c_void_p]*4;fn.restype=None
        abi=CT.CDLL(str(t.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        for bit in range(3456):
            state=[0]*18;block=bytearray(288)
            if bit<1152:state[bit//64]=1<<(bit%64)
            else:block[(bit-1152)//8]=1<<((bit-1152)%8)
            st=(CT.c_uint64*18)(*state);out=(CT.c_uint64*18)()
            a=(CT.c_uint64*18)(*[int.from_bytes(block[i:i+8],"big") for i in range(0,144,8)])
            b=(CT.c_uint64*18)(*[int.from_bytes(block[i:i+8],"big") for i in range(144,288,8)])
            for alias in (False,True):
                st=(CT.c_uint64*18)(*state)
                fn(st if alias else out,st,a,b)
                assert list(st if alias else out)==compress(state,bytes(block)),(side,bit,alias)
        st=(CT.c_uint64*18)(*range(18));out=(CT.c_uint64*18)()
        a=(CT.c_uint64*18)(*range(18));b=(CT.c_uint64*18)(*range(18,36))
        assert abi(CT.cast(fn,CT.c_void_p),out,st,a,b,*([None]*4))==0
        assert list(out)==compress(list(range(18)),b"".join(i.to_bytes(8,"big") for i in range(36)))
    save(work/("loaded-basis-"+side+".json"),dict(status="PASS",basis_bits=3456,checks=6913,abi=True))


def cohort():
    t=TRIAL;p=PARAMETER;t.frozen();prepare(t);(t.lane/p).mkdir()
    t.build(p,"candidate");kernel_check(t,"candidate")
    fingerprints=verify(t,p,digest,1024,2304)
    for side in ("reference","current","candidate"):kat(t,p,side)
    promote=t.timing(p,fingerprints)
    if promote:
        t.build(p,"parent");kernel_check(t,"parent")
        assert verify(t,p,digest,1024,2304,side="parent")==fingerprints
        kat(t,p,"parent")
    t.frozen()
    save(t.lane/"cohort-completed.json",dict(status="PASS",decisions={p:"PROMOTE" if promote else "HOLD"},publication_pending=True))
    print("WCHAIN V2 COHORT FINISHED",promote,flush=True)


if __name__=="__main__":
    if sys.argv[1]=="setup":setup()
    else:assert sys.argv[1]=="cohort";cohort()
