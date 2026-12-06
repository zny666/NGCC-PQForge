"""Isolated Duet correctness and rotating native microbenchmarks."""
from next_pair import H,R,budget,run,save,sha
import ctypes as CT
import importlib.util
import json
import random
import statistics

WORK=H/"duet-alternating-screen-01"
SOURCE=H/"duet-alternating-preflight-01/duet.S"

BENCH=r'''
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
static double ns(clockid_t c) {struct timespec t;clock_gettime(c,&t);return t.tv_sec*1e9+t.tv_nsec;}
int main(int argc,char **argv) {
 void *lib=dlopen(argv[1],RTLD_NOW);if(!lib)return 2;
 void (*fn)(void*,void*,unsigned)=dlsym(lib,argv[2]);if(!fn)return 3;
 uint64_t s[30],rc[40];for(int i=0;i<30;i++)s[i]=i*1234567ULL+3;
 for(int i=0;i<40;i++)rc[i]=i*56789ULL+7;
 unsigned rounds=atoi(argv[3]);int reps=20000;
 for(int i=0;i<1000;i++)fn(s,rc,rounds);
 double w=ns(CLOCK_MONOTONIC),c=ns(CLOCK_PROCESS_CPUTIME_ID);
 for(int i=0;i<reps;i++)fn(s,rc,rounds);
 c=ns(CLOCK_PROCESS_CPUTIME_ID)-c;w=ns(CLOCK_MONOTONIC)-w;
 printf("{\"wall\":%.6f,\"cpu\":%.6f,\"sink\":%llu}\n",w/reps,c/reps,(unsigned long long)s[0]);
 return 0;
}
'''

def main():
    WORK.mkdir()
    abi=R/"vendor/ngcc-opt-aarch64/hash-08/tests/abi.S"
    flags=["clang","-O2","-march=armv8.4-a+crypto+sha3","-dynamiclib"]
    for side,source in (("candidate",SOURCE),("current",R/"vendor/ngcc-opt-aarch64/hash-08/asm/duet.S")):
        run(WORK,"compile-"+side,[*flags,source,abi,"-o",WORK/(side+".dylib")])
    (WORK/"bench.c").write_text(BENCH)
    run(WORK,"compile-bench",["clang","-O2",WORK/"bench.c","-o",WORK/"bench"])
    path=R/"vendor/ngcc-opt-aarch64/hash-08/tests/oracle.py"
    spec=importlib.util.spec_from_file_location("duet_oracle",path)
    oracle=importlib.util.module_from_spec(spec);spec.loader.exec_module(oracle)
    counts=dict(basis=0,controls=0,alias=0,abi=0,split=0,pages=0)
    rng=random.Random(0xD0E799)
    with budget.slot():
        libs={side:CT.CDLL(str(WORK/(side+".dylib"))) for side in ("current","candidate")}
        for size,limit in ((120,12),(240,18)):
            fns={side:oracle.bind(lib,f"pqf_duet{size*8}",[CT.c_void_p,CT.c_void_p,CT.c_uint]) for side,lib in libs.items()}
            abis={side:oracle.bind(lib,"pqf_duet_check_abi",[CT.c_void_p]*3+[CT.c_uint],CT.c_int) for side,lib in libs.items()}
            def case(image,start,cp,rounds,tag):
                expected=oracle.memory_oracle(image,start,cp,size,rounds)
                for side,fn in fns.items():
                    actual=(CT.c_ubyte*len(image)).from_buffer_copy(image);addr=CT.addressof(actual)
                    assert abis[side](CT.cast(fn,CT.c_void_p),addr+start,addr+cp if rounds else 0,rounds)==0,(side,size,tag,"ABI")
                    assert bytes(actual)==expected,(side,size,tag)
                    counts["abi"]+=1
                counts[tag]+=1
            for bit in range(size*8):
                image=bytearray(1024);image[128+bit//8]=1<<(bit%8)
                case(image,128,768,1,"basis")
            controls=(0,1,2,3,4,7,11,12,17,18,19,24,31,37)
            for offset in (0,1,7,15):
                for rounds in controls:
                    case(rng.randbytes(2048),512+offset,1536+offset,rounds,"controls")
                    for delta in (-144,-8,-1,0,1,7,8,size-8,size-1,size,size+1):
                        case(rng.randbytes(2048),512+offset,512+offset+delta,rounds,"alias")
            for rounds in (1,2,3,limit):
                image=rng.randbytes(1024);expected=oracle.memory_oracle(image,128,768,size,rounds)
                for split in range(rounds+1):
                    for side,fn in fns.items():
                        actual=(CT.c_ubyte*len(image)).from_buffer_copy(image);addr=CT.addressof(actual)
                        fn(addr+128,addr+768,split);fn(addr+128,addr+768+split*8,rounds-split)
                        assert bytes(actual)==expected
                        counts["split"]+=1
            for side,fn in fns.items():
                fn(None,None,0)
                for rounds in (0,1,2,3,limit):
                    for offset in (0,1,15):
                        state,rc=oracle.Pages(),oracle.Pages()
                        try:
                            sp=state.base+state.size*2-size-offset
                            cp=rc.base+rc.size*2-rounds*8-offset
                            image=rng.randbytes(size);constants=rng.randbytes(rounds*8)
                            CT.memmove(sp,image,size);CT.memmove(cp,constants,len(constants))
                            original=CT.string_at(state.base+state.size,state.size)
                            assert rc.protect(rc.base+rc.size,rc.size,1)==0
                            words=oracle.decode(image)
                            for constant in oracle.decode(constants):words=oracle.round_oracle(words,constant)
                            assert abis[side](CT.cast(fn,CT.c_void_p),sp,cp if rounds else rc.base,rounds)==0
                            position=sp-state.base-state.size
                            assert CT.string_at(state.base+state.size,state.size)==original[:position]+oracle.encode(words)+original[position+size:]
                            assert CT.string_at(cp,len(constants))==constants
                            counts["pages"]+=1
                        finally:state.close();rc.close()
        save(WORK/"correctness.json",dict(status="PASS",counts=counts,oracle_sha256=sha(path),candidate_sha256=sha(SOURCE)))
    print("DUET SCREEN CORRECTNESS PASS",counts,flush=True)
    results={}
    for size,rounds in ((960,12),(1920,18)):
        arrays={clock:{side:[] for side in libs} for clock in ("wall","cpu")}
        for batch in range(3):
            for sample in range(30):
                for side in (("current","candidate") if (batch+sample)%2==0 else ("candidate","current")):
                    tag=f"micro-{size}-{batch}-{sample}-{side}"
                    run(WORK,tag,[WORK/"bench",WORK/(side+".dylib"),f"pqf_duet{size}",rounds])
                    raw=json.loads((WORK/(tag+".log")).read_text())
                    for clock in arrays:arrays[clock][side].append(raw[clock])
        results[str(size)]={}
        for clock,values in arrays.items():
            stats={side:dict(mean=statistics.mean(v),median=statistics.median(v)) for side,v in values.items()}
            gain={metric:100*(1-stats["candidate"][metric]/stats["current"][metric]) for metric in ("mean","median")}
            results[str(size)][clock]=dict(statistics=stats,gain_percent=gain)
    save(WORK/"summary.json",dict(status="PASS",counts=counts,micro=results,full_api_verified=False))
    print("DUET SCREEN FINISHED",json.dumps(results),flush=True)

if __name__=="__main__":main()
