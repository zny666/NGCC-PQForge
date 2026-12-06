"""Isolated eight-coefficient butterflies with exact scalar integer semantics."""
import ctypes as CT
import re
import statistics
import time
from next_pair import R, C, budget, run, save, sha
from next_focus_polarlac_pointwise_screen import function

L = C / "focus-polarlac-ntt-r176"
PARAMETERS = ("POLARLAC-512", "POLARLAC-512-Star")

def candidate(p):
    text = (R/"vendor/ngcc-opt-aarch64/kem-30/glue"/p/"ntt.c").read_text()
    text = text.replace('#include "ntt.h"', '#include "ntt.h"\n#include <arm_neon.h>\nstatic inline int16x8_t pqf_polar_mulq(int16x8_t, int16x8_t, int16_t, int16_t);', 1)
    for name in ("mq_poly_ntt", "mq_poly_intt", "con_poly_ntt", "con_poly_intt"):
        inverse = name.endswith("_intt")
        conj = name.startswith("con_")
        roots = ("con_ntt_fn_769" if inverse else "con_ntt_f_769") if conj and not p.endswith("Star") else ("fn" if inverse else "f")
        qi, q = ("-767", "CONJ_NTT_Q") if conj else ("QINV", "RL_KEM_Q")
        body = f"""void {name}(int16_t *a)
{{
    unsigned k={0 if inverse else 1};
    for (unsigned len={8 if inverse else 'RL_KEM_N >> 1'};
         {'len <= RL_KEM_N >> 1' if inverse else 'len >= 8'};
         {'len <<= 1' if inverse else 'len >>= 1'}) {{
        for (unsigned start=0; start<RL_KEM_N; start+=2*len) {{
            int16x8_t z=vdupq_n_s16({roots}[k++]);
            for (unsigned j=start; j<start+len; j+=8) {{
                int16x8_t x=vld1q_s16(a+j), y=vld1q_s16(a+j+len);
"""
        if inverse:
            body += f"""                vst1q_s16(a+j, vaddq_s16(x,y));
                vst1q_s16(a+j+len, pqf_polar_mulq(z,vsubq_s16(x,y),{qi},{q}));
"""
        else:
            body += f"""                int16x8_t t=pqf_polar_mulq(z,y,{qi},{q});
                vst1q_s16(a+j+len,vsubq_s16(x,t));
                vst1q_s16(a+j,vaddq_s16(x,t));
"""
        body += "            }\n        }\n    }\n"
        if inverse:
            body += f"""    int16x8_t z=vdupq_n_s16({roots}[127]);
    for (unsigned j=0;j<RL_KEM_N;j+=8)
        vst1q_s16(a+j,pqf_polar_mulq(vld1q_s16(a+j),z,{qi},{q}));
"""
        body += "}"
        start, end, _ = function(text, name)
        text = text[:start] + body + text[end:]
    return text

TEST = r'''
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <assert.h>
#include <sys/mman.h>
#include <unistd.h>
void mq_poly_ntt(int16_t *);void mq_poly_intt(int16_t *);
void con_poly_ntt(int16_t *);void con_poly_intt(int16_t *);
void ref_mq_poly_ntt(int16_t *);void ref_mq_poly_intt(int16_t *);
void ref_con_poly_ntt(int16_t *);void ref_con_poly_intt(int16_t *);
static uint32_t state=176;
static int16_t word(void){state^=state<<13;state^=state>>17;state^=state<<5;return (int16_t)state;}
int main(void) {
    void (*actual[4])(int16_t *)={mq_poly_ntt,mq_poly_intt,con_poly_ntt,con_poly_intt};
    void (*model[4])(int16_t *)={ref_mq_poly_ntt,ref_mq_poly_intt,ref_con_poly_ntt,ref_con_poly_intt};
    size_t page=(size_t)sysconf(_SC_PAGESIZE),checks=0;
    for(int fn=0;fn<4;++fn) for(int c=0;c<1024;++c) {
        int16_t input[1024],expected[1024],out[1026];
        for(int j=0;j<1024;++j) input[j]=c==0?0:c==1?-32768:c==2?32767:c==3?(j&1?32767:-32768):word();
        memcpy(expected,input,sizeof(input));model[fn](expected);
        memset(out,0xa5,sizeof(out));memcpy(out+1,input,sizeof(input));actual[fn](out+1);
        assert(!memcmp(out+1,expected,sizeof(input))&&out[0]==(int16_t)0xa5a5&&out[1025]==(int16_t)0xa5a5);++checks;
        for(int edge=0;edge<2;++edge){
            char *map=mmap(NULL,page*3,PROT_NONE,MAP_PRIVATE|MAP_ANON,-1,0);assert(map!=MAP_FAILED);
            assert(!mprotect(map+page,page,PROT_READ|PROT_WRITE));
            int16_t *p=(void *)(map+page+(edge?page-sizeof(input):0));
            memcpy(p,input,sizeof(input));actual[fn](p);
            assert(!memcmp(p,expected,sizeof(input)));assert(!munmap(map,page*3));++checks;
        }
    }
    printf("PASS %zu full-int16 transform and page-bound cases\n",checks);
}
'''

def main():
    L.mkdir()
    for p in PARAMETERS:
        d=L/p
        d.mkdir()
        current=R/"vendor/ngcc-opt-aarch64/kem-30/glue"/p/"ntt.c"
        ref=R/"vendor/ngcc/kem-30/Implementations/Reference_Implementation/x86"/p
        (d/"ntt.c").write_text(candidate(p))
        (d/"test.c").write_text(TEST)
        names=re.findall(r"^(?:void|int32_t|int)\s+(\w+)\(",current.read_text(),re.M)
        flags=["clang","-O3","-fwrapv","-fno-strict-aliasing","-I"+str(ref)]
        rename=["-D"+n+"=ref_"+n for n in names]
        for tag,sanitizer in (("native",[]),("sanitized",["-fsanitize=address,undefined"])):
            run(d,"compile-ref-"+tag,flags+sanitizer+rename+["-c",current,"-o",d/("ref-"+tag+".o")])
            run(d,"compile-"+tag,flags+sanitizer+["-UNDEBUG",d/"ntt.c",d/"test.c",d/("ref-"+tag+".o"),"-o",d/tag])
            run(d,"test-"+tag,[d/tag])
        for side,src in (("current",current),("candidate",d/"ntt.c")):
            run(d,"compile-"+side+"-library",flags+["-shared",src,"-o",d/(side+".dylib")])
        libs={s:CT.CDLL(str(d/(s+".dylib"))) for s in ("current","candidate")}
        results={}
        with budget.slot():
            for name in ("mq_poly_ntt","mq_poly_intt","con_poly_ntt","con_poly_intt"):
                funcs={s:getattr(lib,name) for s,lib in libs.items()}
                for fn in funcs.values():
                    fn.argtypes=[CT.c_void_p];fn.restype=None
                arrays={s:(CT.c_int16*1024)(*[(j*17)%257-128 for j in range(1024)]) for s in funcs}
                raw={s:[] for s in funcs}
                for batch in range(90):
                    for side in (("current","candidate") if batch%2==0 else ("candidate","current")):
                        begin=time.perf_counter_ns()
                        for _ in range(256):funcs[side](arrays[side])
                        raw[side].append((time.perf_counter_ns()-begin)/256)
                stats={s:dict(mean_ns=statistics.mean(v),median_ns=statistics.median(v)) for s,v in raw.items()}
                gains={m:100*(1-stats["candidate"][m]/stats["current"][m]) for m in ("mean_ns","median_ns")}
                results[name]=dict(raw=raw,statistics=stats,reductions_percent=gains)
                print("POLAR NTT SCREEN",p,name,gains,flush=True)
        save(d/"screen.json",dict(status="PASS",source_sha256=sha(d/"ntt.c"),current_sha256=sha(current),
             helper_sha256=sha(__file__),model_cases=12288,sanitizers=True,exact_int16_wrap=True,
             exact_page_bounds=True,unaligned_coefficients=True,statistics=results,full_kem_verified=False))
    save(L/"completed.json",dict(status="PASS",parameters=PARAMETERS,native_limit=4))

if __name__ == "__main__":
    main()
