"""Screen exact eight-coefficient rejection sampling and byte boundaries."""
import ctypes as CT
import random
import statistics
import time
from next_pair import R, C, budget, run, save, sha

L = C / "focus-compass-sig-rejection-r182"

BODY = r'''
static unsigned int rej_uniform(int32_t *a,unsigned int len,const uint8_t *buf,unsigned int buflen)
{
    unsigned ctr=0,pos=0;
    const uint32_t mask=Q==2081281?0x1fffff:0x7fffff;
    while (len-ctr>=8 && buflen-pos>=24) {
        uint8x8x3_t bytes=vld3_u8(buf+pos);
        uint16x8_t low=vmovl_u8(bytes.val[0]), mid=vmovl_u8(bytes.val[1]), high=vmovl_u8(bytes.val[2]);
        uint32x4_t a0=vsliq_n_u32(vmovl_u16(vget_low_u16(low)),vmovl_u16(vget_low_u16(mid)),8);
        uint32x4_t a1=vsliq_n_u32(vmovl_u16(vget_high_u16(low)),vmovl_u16(vget_high_u16(mid)),8);
        a0=vandq_u32(vsliq_n_u32(a0,vmovl_u16(vget_low_u16(high)),16),vdupq_n_u32(mask));
        a1=vandq_u32(vsliq_n_u32(a1,vmovl_u16(vget_high_u16(high)),16),vdupq_n_u32(mask));
        if (vmaxvq_u32(vmaxq_u32(a0,a1))<Q) {
            vst1q_s32(a+ctr,vreinterpretq_s32_u32(a0));
            vst1q_s32(a+ctr+4,vreinterpretq_s32_u32(a1));
            ctr+=8;
        } else {
            uint32_t values[8];
            vst1q_u32(values,a0);vst1q_u32(values+4,a1);
            for(unsigned i=0;i<8;++i)if(values[i]<Q)a[ctr++]=(int32_t)values[i];
        }
        pos+=24;
    }
    while(ctr<len && buflen-pos>=3) {
        uint32_t t=(buf[pos]|((uint32_t)buf[pos+1]<<8)|((uint32_t)buf[pos+2]<<16))&mask;
        pos+=3;
        if(t<Q)a[ctr++]=(int32_t)t;
    }
    return ctr;
}
'''

def reference():
    text=(R/"vendor/ngcc-opt-aarch64/sign-06/poly_reference.inc").read_text()
    start=text.index("static unsigned int rej_uniform(")
    body=text.index("{",start)
    end,depth=body+1,1
    while depth:
        depth+=(text[end]=="{")-(text[end]=="}")
        end+=1
    return text[start:end]

def candidate():
    source=(R/"vendor/ngcc-opt-aarch64/sign-06/poly_stream_asm.c").read_text()
    source=source.replace('#include "poly_reference.inc"',
        '#define rej_uniform pqf_compass_reference_rej_uniform\n#include "poly_reference.inc"\n#undef rej_uniform\n#include <arm_neon.h>\n'+BODY)
    return source

TEST = r'''
#include <assert.h>
#include <stdlib.h>
#include <stdio.h>
#include <sys/mman.h>
#include <unistd.h>
static unsigned model(int32_t *,unsigned,const uint8_t *,unsigned);
static uint32_t rng=182;
static uint8_t word(void){rng^=rng<<13;rng^=rng>>17;rng^=rng<<5;return rng;}
int main(void){
    size_t page=sysconf(_SC_PAGESIZE),checks=0;
    char *map=mmap(NULL,page*3,PROT_NONE,MAP_PRIVATE|MAP_ANON,-1,0);
    assert(map!=MAP_FAILED&&!mprotect(map+page,page,PROT_READ|PROT_WRITE));
    for(unsigned c=0;c<4096;++c){
        unsigned len=c%1025,bytes=(c*31)%3073;
        uint8_t input[3072];int32_t expected[1026],actual[1026];
        for(unsigned i=0;i<bytes;++i)input[i]=c<32?255:c<64?0:word();
        for(int edge=0;edge<2;++edge){
            uint8_t *p=(void *)(map+page+(edge?page-bytes:0));
            memcpy(p,input,bytes);memset(expected,0xa5,sizeof(expected));memset(actual,0xa5,sizeof(actual));
            unsigned want=model(expected+1,len,p,bytes),got=rej_uniform(actual+1,len,p,bytes);
            assert(want==got&&!memcmp(expected,actual,sizeof(actual)));++checks;
        }
    }
    assert(!munmap(map,page*3));printf("PASS %zu sampler count/bytes/page cases\n",checks);
}
'''

def main():
    L.mkdir()
    (L/"poly_stream_asm.c").write_text(candidate())
    scalar=reference().replace("rej_uniform","model").replace("  DBENCH_START();","").replace("  DBENCH_STOP(*tsample);","")
    for q in (2081281,8380417):
        d=L/str(q);d.mkdir()
        prefix=f"#include <stdint.h>\n#include <string.h>\n#include <arm_neon.h>\n#define Q {q}\n"
        code=prefix+scalar+"\n"+BODY
        (d/"test.c").write_text(code+TEST)
        for tag,flags in (("native",[]),("sanitized",["-fsanitize=address,undefined"])):
            run(d,"compile-"+tag,["clang","-O3","-UNDEBUG",*flags,d/"test.c","-o",d/tag])
            run(d,"test-"+tag,[d/tag])
        (d/"library.c").write_text(code+"\nunsigned actual(int32_t *a,unsigned n,const uint8_t *b,unsigned l){return rej_uniform(a,n,b,l);}\nunsigned current(int32_t *a,unsigned n,const uint8_t *b,unsigned l){return model(a,n,b,l);}")
        run(d,"library",["clang","-O3","-shared",d/"library.c","-o",d/"sampler.dylib"])
        lib=CT.CDLL(str(d/"sampler.dylib"))
        funcs={s:getattr(lib,n) for s,n in (("current","current"),("candidate","actual"))}
        for fn in funcs.values():fn.argtypes=[CT.c_void_p,CT.c_uint,CT.c_void_p,CT.c_uint];fn.restype=CT.c_uint
        rng=random.Random(182)
        input=(CT.c_uint8*1536)(*rng.randbytes(1536));out=(CT.c_int32*512)()
        raw={s:[] for s in funcs}
        with budget.slot():
            for batch in range(90):
                for s in (("current","candidate") if batch%2==0 else ("candidate","current")):
                    begin=time.perf_counter_ns()
                    for _ in range(512):funcs[s](out,512,input,1536)
                    raw[s].append((time.perf_counter_ns()-begin)/512)
        stats={s:dict(mean_ns=statistics.mean(v),median_ns=statistics.median(v)) for s,v in raw.items()}
        gains={m:100*(1-stats["candidate"][m]/stats["current"][m]) for m in ("mean_ns","median_ns")}
        save(d/"screen.json",dict(status="PASS",model_cases=8192,sanitizers=True,exact_page_bounds=True,
             output_sentinels=True,exact_count=True,q=q,raw=raw,statistics=stats,reductions_percent=gains,
             source_sha256=sha(L/"poly_stream_asm.c"),helper_sha256=sha(__file__),full_signature_verified=False))
        print("COMPASS SIG REJECTION SCREEN",q,gains,flush=True)
    save(L/"completed.json",dict(status="PASS",native_limit=4))

if __name__=="__main__":
    main()
