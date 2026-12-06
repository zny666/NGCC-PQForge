"""Six-row schedule correctness before any performance run."""
from next_pair import H,R,C,budget,run,save,sha
from next_mcube_six import assembly
from next_mcube_model import oracle
import ctypes as CT
import hashlib
import json
import mmap
import random
import statistics
import sys
import time
import subprocess

WORK=H/"mcube-six-screen-01"
BENCH=r'''
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
static double ns(clockid_t c){struct timespec t;clock_gettime(c,&t);return t.tv_sec*1e9+t.tv_nsec;}
int main(int argc,char **argv){
 void *libs[2];void (*f[2])(void*,int);uint64_t states[2][24];
 for(int k=0;k<2;k++){libs[k]=dlopen(argv[k+1],RTLD_NOW);if(!libs[k])return 2;
 f[k]=dlsym(libs[k],argv[3]);if(!f[k])return 3;
 for(int j=0;j<24;j++)states[k][j]=j*1234567ULL+3;}
 int rounds=atoi(argv[4]),reps=10000;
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

def correctness():
    WORK.mkdir()
    source=WORK/"mastercube.S";source.write_text(assembly())
    current=R/"vendor/ngcc-opt-aarch64/hash-17/asm/mastercube.S"
    reference=R/"vendor/ngcc/hash-17/MasterCube/Implementations/Reference_Implementation/MasterCube-512/MasterCube-512.c"
    wrapper=WORK/"reference.c"
    wrapper.write_text(f'#include "{reference}"\nvoid pqf_reference_rounds(void*s,int n,int inv){{if(inv)_core_inverse(s,n);else _core(s,n);}}\n')
    for side,path,extra in (("current",current,[]),("candidate",source,[]),("fallback",source,["-DPQF_MCUBE_FORCE_NEON"])):
        run(WORK,"compile-"+side,["clang","-O2","-march=armv8.4-a+crypto+sha3","-dynamiclib",
            *extra,path,C/"abi8.S","-o",WORK/(side+".dylib")])
    run(WORK,"compile-reference",["clang","-O2","-fwrapv","-fno-strict-aliasing","-dynamiclib",wrapper,"-o",WORK/"reference.dylib"])
    counts=dict(basis=0,random=0,abi=0,pages=0);transcript=hashlib.sha256()
    rng=random.Random(0x4d435542101)
    with budget.slot():
        ref=CT.CDLL(str(WORK/"reference.dylib")).pqf_reference_rounds
        ref.argtypes=[CT.c_void_p,CT.c_int,CT.c_int];ref.restype=None
        libs={side:CT.CDLL(str(WORK/(side+".dylib"))) for side in ("current","candidate","fallback")}
        for lib in libs.values():
            lib.pqf_check_abi.argtypes=[CT.c_void_p]*9;lib.pqf_check_abi.restype=CT.c_int
            for name in ("pqf_mcube_forward","pqf_mcube_inverse"):
                fn=getattr(lib,name);fn.argtypes=[CT.c_void_p,CT.c_int];fn.restype=None
        def case(data,rounds,inverse,offset,tag):
            expected=oracle(data,rounds,bool(inverse))
            prefix=32+offset;image=b"\xa5"*prefix+data+b"\xa5"*32
            actual=(CT.c_ubyte*len(image)).from_buffer_copy(image)
            ref(CT.addressof(actual)+prefix,rounds,inverse)
            want=image[:prefix]+expected+image[prefix+192:]
            assert bytes(actual)==want,("independent-model",rounds,inverse,offset,tag)
            for side,lib in libs.items():
                fn=getattr(lib,"pqf_mcube_inverse" if inverse else "pqf_mcube_forward")
                actual=(CT.c_ubyte*len(image)).from_buffer_copy(image)
                assert lib.pqf_check_abi(CT.cast(fn,CT.c_void_p),CT.addressof(actual)+prefix,
                    CT.c_void_p(rounds&0xffffffff),None,None,None,None,None,None)==0
                assert bytes(actual)==want,(side,rounds,inverse,offset,tag)
                counts["abi"]+=1
            counts[tag]+=1;transcript.update(expected)
        for inverse in (0,1):
            for rounds in (-1,0,1,2,3,8,9,10,17,18,19,32):
                for offset in range(16):
                    for trial in range(4):case(rng.randbytes(192),rounds,inverse,offset,"random")
            for bit in range(1536):case((1<<bit).to_bytes(192,"little"),1,inverse,bit%16,"basis")
        libc=CT.CDLL(None);libc.mprotect.argtypes=[CT.c_void_p,CT.c_size_t,CT.c_int];libc.mprotect.restype=CT.c_int
        for inverse in (0,1):
            for rounds in (-1,0,1,2,9,18,32):
                for end in (False,True):
                    data=rng.randbytes(192);expected=oracle(data,rounds,bool(inverse))
                    for side,lib in libs.items():
                        memory=mmap.mmap(-1,3*mmap.PAGESIZE,prot=3)
                        view=(CT.c_ubyte*(3*mmap.PAGESIZE)).from_buffer(memory);base=CT.addressof(view)
                        assert libc.mprotect(base,mmap.PAGESIZE,0)==0
                        assert libc.mprotect(base+2*mmap.PAGESIZE,mmap.PAGESIZE,0)==0
                        ptr=base+(2*mmap.PAGESIZE-192 if end else mmap.PAGESIZE)
                        CT.memmove(ptr,data,192)
                        getattr(lib,"pqf_mcube_inverse" if inverse else "pqf_mcube_forward")(ptr,rounds)
                        assert CT.string_at(ptr,192)==expected
                        assert libc.mprotect(base,3*mmap.PAGESIZE,3)==0
                        del view;memory.close();counts["pages"]+=1
    save(WORK/"correctness.json",dict(status="PASS",counts=counts,transcript_sha256=transcript.hexdigest(),
        current_source_sha256=sha(current),candidate_source_sha256=sha(source),
        reference_sha256=sha(reference),model_sha256=sha(H/"next_mcube_model.py")))
    print("MCUBE SIX CORRECTNESS PASS",counts,flush=True)

def timing():
    assert json.loads((WORK/"correctness.json").read_text())["status"]=="PASS"
    (WORK/"bench.c").write_text(BENCH)
    run(WORK,"compile-bench",["clang","-O2",WORK/"bench.c","-o",WORK/"bench"])
    stats={}
    for name in ("forward","inverse"):
        for rounds in (9,18):
            tag=f"micro-{name}-{rounds}"
            command=list(map(str,[WORK/"bench",WORK/"current.dylib",WORK/"candidate.dylib",f"pqf_mcube_{name}",rounds]))
            save(WORK/(tag+".command.json"),dict(argv=command,cwd=str(WORK),native_limit=4,
                jobs=1,reserved_slots=4,exclusive_native_measurement=True))
            with budget.slots(4) as leases:
                start=time.monotonic()
                with (WORK/(tag+".log")).open("x") as log:
                    result=budget.ORIGINAL_RUN(command,cwd=WORK,stdout=log,stderr=subprocess.STDOUT,
                        pass_fds=tuple(lease.fileno() for lease in leases))
                save(WORK/(tag+".exit.json"),dict(exit=result.returncode,seconds=time.monotonic()-start))
                assert result.returncode==0
            print(tag,result.returncode,flush=True)
            rows=[json.loads(line) for line in (WORK/(tag+".log")).read_text().splitlines()]
            assert len(rows)==180
            clocks={}
            for clock in ("wall","cpu"):
                values={side:{metric:fn([row[clock] for row in rows if row["side"]==i])
                    for metric,fn in (("mean",statistics.mean),("median",statistics.median))}
                    for i,side in enumerate(("current","candidate"))}
                gain={m:100*(1-values["candidate"][m]/values["current"][m]) for m in ("mean","median")}
                clocks[clock]=dict(statistics=values,gain_percent=gain)
            stats[tag]=clocks
    save(WORK/"summary.json",dict(status="PASS",micro=stats,full_api_verified=False))
    print("MCUBE SIX SCREEN FINISHED",json.dumps(stats),flush=True)

if __name__=="__main__":{"correctness":correctness,"timing":timing}[sys.argv[1]]()
