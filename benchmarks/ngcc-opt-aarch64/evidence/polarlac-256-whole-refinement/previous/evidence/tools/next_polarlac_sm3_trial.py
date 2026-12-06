"""Fresh whole-NTT + shared SM3 trial; prior NTT-only HOLD remains immutable."""
from next_pair import H,R,C,PY,budget,run,save,sha
from next_coverage_release import MainTrial
from next_hash_trial_verify import prepare
from next_polarlac_whole_resume import kat
import next_polarlac_whole_trial as whole
import ctypes as CT
import fcntl
import json
from pathlib import Path
import shutil
import sys

PARAMETER=whole.PARAMETER
TRIAL=MainTrial("kem-30",(PARAMETER,),C/"polarlaclight-sm3-whole-r92",C/"feilian512-breadth-r23",__file__)
SHARED=R/"vendor/ngcc-opt-aarch64/_shared/sm3"


def setup():
    t=TRIAL;prior=whole.TRIAL
    assert json.loads((prior.lane/"cohort-completed.json").read_text())["decisions"][PARAMETER]=="HOLD"
    prior.frozen()
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        t.lane.mkdir()
        shutil.copytree(prior.lane/"candidate/project",t.lane/"candidate/project",symlinks=True)
        base=t.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30"
        sm3=base/"sm3";sm3.mkdir()
        names=("kernel.inc","ring.inc","xof.h","aux_helpers.inc","drng_batch.h","drng_helpers.inc")
        for name in names: shutil.copy2(SHARED/name,sm3/name)
        (base/"asm/sm3.S").write_text('#include "../sm3/kernel.inc"\n')
        (base/"glue/auxfunc.c").write_text('#include "auxfunc.h"\n#include "../sm3/xof.h"\n#include "../sm3/aux_helpers.inc"\n_Static_assert(sizeof(unsigned int)==4, "SM3 word ABI");\n')
        (base/"glue/drng.c").write_text('#include "drng.h"\n#if SEEDLEN != 55\n#error "SM3 requires SEEDLEN=55"\n#endif\n_Static_assert(sizeof(DRNG_ctx)==165, "DRNG ABI");\n#include "../sm3/xof.h"\n#include "../sm3/drng_batch.h"\n#include "../sm3/drng_helpers.inc"\n')
        config=json.loads((base/"implementation.json").read_text())
        config["assembly"].append("asm/sm3.S");config["required_features"]=["AdvSIMD","FEAT_SHA3"]
        config["overrides"][PARAMETER]["replace"].update({"auxfunc.c":"glue/auxfunc.c","drng.c":"glue/drng.c"})
        config["description"]="POLARLAC-Light whole exact signed-int16 NTT/INTT plus four-lane AArch64 SM3, prefix reuse and batched DRNG hashing; submitted API and state update retained."
        save(base/"implementation.json",config)
        for name in ("timing-runner","runner-freeze.json","previous-table-rows.json","previous-comparison.csv","kem_api_check.py","api-helper-adaptation.json"):
            shutil.copy2(prior.lane/name,t.lane/name)
        old=json.loads((prior.lane/"frozen-inputs.json").read_text())
        helpers={path:value for path,value in old["helpers"].items() if Path(path).parent!=prior.lane}
        helpers.update({str(Path(__file__)):sha(__file__),str(H/"next_polarlac_whole_resume.py"):sha(H/"next_polarlac_whole_resume.py"),
                        str(t.lane/"kem_api_check.py"):sha(t.lane/"kem_api_check.py")})
        for name in ("test_sm3.py","test_drng.py"):
            shutil.copy2(SHARED/name,t.lane/name)
            helpers[str(t.lane/name)]=sha(t.lane/name)
        save(t.lane/"frozen-inputs.json",dict(identity="kem-30",parameters=[PARAMETER],
            current_control=old["current_control"],reference_receipt=old["reference_receipt"],
            sources={str(p.relative_to(t.lane)):sha(p) for p in (t.lane/"candidate/project").rglob("*") if p.is_file() and not p.is_symlink()},
            baseline_libraries=old["baseline_libraries"],helpers=helpers,prior_hold=str(prior.lane),
            shared_source_hashes={name:sha(SHARED/name) for name in names},publication_pending=True))
    print("POLARLAC SM3 WHOLE STAGED",flush=True)


def symmetric_check(t,p,side):
    work=t.lane/p
    sys.path.insert(0,str(t.lane))
    import test_sm3
    with budget.slot():
        ref=test_sm3.library(t.module(p,"reference"));opt=test_sm3.library(t.module(p,side))
        count=test_sm3.differential(ref,opt)
        drng_count=test_sm3.differential_drng(ref,opt)+test_sm3.drng_differential(ref,opt)
        abi=CT.CDLL(str(t.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        scalar=(CT.c_uint32*8)(*[0x12345678+i for i in range(8)])
        message=(CT.c_ubyte*64)(*range(64))
        assert abi(CT.cast(opt.pqf_sm3_compress,CT.c_void_p),scalar,message,CT.c_void_p(1),*([None]*5))==0
        state4=(CT.c_uint32*32)(*range(32));words=(CT.c_uint32*64)(*range(64))
        assert abi(CT.cast(opt.pqf_sm3_compress4,CT.c_void_p),state4,words,*([None]*6))==0
    save(work/("symmetric-"+side+".json"),dict(status="PASS",differential_cases=count,
        drng_cases=drng_count,scalar_and_vector_abi=True,library_sha256=sha(t.module(p,side)),
        helper_sha256={name:sha(t.lane/name) for name in ("test_sm3.py","test_drng.py")}))
    print("POLARLAC SYMMETRIC PASS",side,count,drng_count,flush=True)


def native_checks(t,p):
    base=t.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30"
    shared=base/"sm3";work=t.lane/p
    for name in ("test_native.c","test_alloc.c"):
        shutil.copy2(SHARED/name,t.lane/name)
    run(work,"native-sanitized-compile",["clang","-O2","-std=gnu11","-fwrapv","-fno-strict-aliasing",
        "-march=armv8.4-a+crypto+sha3","-DPQF_SM3_TRACE","-fsanitize=address,undefined",
        "-fno-sanitize-recover=all","-I"+str(base/"glue"),t.lane/"test_native.c",
        base/"glue/auxfunc.c",base/"glue/drng.c",base/"asm/sm3.S","-o",work/"sanitized-native"])
    run(work,"native-sanitized",[work/"sanitized-native",t.module(p,"reference")])
    run(work,"allocation-compile",["clang","-O2","-std=gnu11","-fwrapv","-march=armv8.4-a+crypto+sha3",
        "-I"+str(shared),"-I"+str(base/"glue"),t.lane/"test_alloc.c",base/"asm/sm3.S","-o",work/"allocation"])
    run(work,"allocation",[work/"allocation"])
    save(work/"native-symmetric.json",dict(status="PASS",sanitized_glue=True,
        actual_scalar_vector_trace=True,xof_first_second_allocation_failures=True,
        assembly_instrumentation=False))


def cohort():
    t=TRIAL;p=PARAMETER;t.frozen();prepare(t);(t.lane/p).mkdir()
    overlay=t.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30"
    run(t.lane,"transform-compile",["clang","-O2","-std=gnu11","-fwrapv",H/"next_polarlac_whole_micro.c",overlay/"asm/whole.S","-o",t.lane/"transform-runner"])
    t.build(p,"candidate")
    fp=whole.verify(t,p,"candidate")
    symmetric_check(t,p,"candidate")
    native_checks(t,p)
    for side in ("reference","current","candidate"):kat(t,p,side)
    accept=whole.timing(t,p,fp)
    if accept:
        t.build(p,"parent")
        assert whole.verify(t,p,"parent")==fp
        symmetric_check(t,p,"parent")
        kat(t,p,"parent")
    t.frozen()
    save(t.lane/"cohort-completed.json",dict(status="PASS",decisions={p:"PROMOTE" if accept else "HOLD"},
        publication_pending=True))
    print("POLARLAC SM3 WHOLE COHORT FINISHED",accept,flush=True)


if __name__=="__main__":
    if sys.argv[1]=="setup":setup()
    else: assert sys.argv[1]=="cohort";cohort()
