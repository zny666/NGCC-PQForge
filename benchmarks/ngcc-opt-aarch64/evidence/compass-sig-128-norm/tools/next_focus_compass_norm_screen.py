"""Exact signed infinity norm and modulo-2^64 squared norm screen."""
import statistics
from next_pair import R,C,run,save,sha
L=C/"focus-compass-norm-r204"
BODY=r'''
int poly_chknorm(const poly *a, int32_t B)
{
    for (unsigned i=0;i<N;i+=8) {
        int32x4_t x=vabsq_s32(vld1q_s32(a->coeffs+i));
        int32x4_t y=vabsq_s32(vld1q_s32(a->coeffs+i+4));
        if (vmaxvq_s32(vmaxq_s32(x,y))>=B) return 1;
    }
    return 0;
}
uint64_t poly_sqnorm(const poly *a)
{
    uint64x2_t acc=vdupq_n_u64(0);
    for (unsigned i=0;i<N;i+=8) {
        int32x4_t x=vld1q_s32(a->coeffs+i),y=vld1q_s32(a->coeffs+i+4);
        acc=vaddq_u64(acc,vreinterpretq_u64_s64(vmull_s32(vget_low_s32(x),vget_low_s32(x))));
        acc=vaddq_u64(acc,vreinterpretq_u64_s64(vmull_s32(vget_high_s32(x),vget_high_s32(x))));
        acc=vaddq_u64(acc,vreinterpretq_u64_s64(vmull_s32(vget_low_s32(y),vget_low_s32(y))));
        acc=vaddq_u64(acc,vreinterpretq_u64_s64(vmull_s32(vget_high_s32(y),vget_high_s32(y))));
    }
    return vaddvq_u64(acc);
}
'''
TEST=r'''
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include <time.h>
static uint32_t rng=204;
static uint32_t random32(void){rng^=rng<<13;rng^=rng>>17;rng^=rng<<5;return rng;}
static double ns(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec*1e9+t.tv_nsec;}
int main(void) {
    size_t page=sysconf(_SC_PAGESIZE),checks=0;
    char *map=mmap(0,page*3,PROT_NONE,MAP_PRIVATE|MAP_ANON,-1,0);
    assert(map!=MAP_FAILED && !mprotect(map+page,page,PROT_READ|PROT_WRITE));
    for(unsigned trial=0;trial<4096;trial++)for(unsigned edge=0;edge<2;edge++) {
        poly *a=(void *)(map+page+(edge?page-sizeof(poly):0));
        for(unsigned i=0;i<N;i++)a->coeffs[i]=trial<8?(int32_t[]){0,1,-1,INT32_MAX,INT32_MIN,65536,-65536,127}[trial]:(int32_t)random32();
        int32_t bounds[]={INT32_MIN,-1,0,1,128,65536,INT32_MAX};
        for(unsigned j=0;j<7;j++)assert(current_chknorm(a,bounds[j])==poly_chknorm(a,bounds[j]));
        assert(current_sqnorm(a)==poly_sqnorm(a));checks++;
    }
    assert(!munmap(map,page*3));
    printf("PASS %zu exact page/norm cases\n",checks);
    poly bank[64];
    for(unsigned j=0;j<64;j++)for(unsigned i=0;i<N;i++)bank[j].coeffs[i]=(int32_t)(random32()%65535)-32767;
    volatile uint64_t sink=0;
    for(unsigned kind=0;kind<2;kind++)for(unsigned batch=0;batch<90;batch++) {
        double times[2];
        for(unsigned order=0;order<2;order++) {
            unsigned side=(batch+order)%2;double begin=ns();
            for(unsigned j=0;j<1024;j++) {
                if(kind)sink^=(side?poly_sqnorm:current_sqnorm)(&bank[j%64]);
                else sink^=(side?poly_chknorm:current_chknorm)(&bank[j%64],65536);
            }
            times[side]=(ns()-begin)/1024;
        }
        printf("RAW%u %.9f %.9f\n",kind,times[0],times[1]);
    }
    return sink==123456789;
}
'''

def scalar(name):
    text=(R/"vendor/ngcc-opt-aarch64/sign-06/poly_reference.inc").read_text()
    start=text.index(("int " if name=="poly_chknorm" else "uint64_t ")+name+"(")
    pos=text.index("{",start)+1
    depth=1
    while depth:
        depth+=(text[pos]=="{")-(text[pos]=="}");pos+=1
    return text[start:pos].replace("  DBENCH_START();","").replace("      DBENCH_STOP(*tsample);","").replace("  DBENCH_STOP(*tsample);","").replace(name,"current_"+name[5:])

def main():
    L.mkdir()
    (L/"poly_norms.inc").write_text("#include <arm_neon.h>\n"+BODY)
    for n in (256,512):
        d=L/str(n);d.mkdir()
        code=f"#include <stdint.h>\n#include <arm_neon.h>\n#define N {n}\ntypedef struct {{int32_t coeffs[N];}} poly;\n"
        (d/"test.c").write_text(code+scalar("poly_chknorm")+scalar("poly_sqnorm")+BODY+TEST)
        raw=None
        for tag,extra in (("native",[]),("sanitized",["-fsanitize=address,undefined"])):
            run(d,"compile-"+tag,["clang","-O3","-fwrapv","-UNDEBUG",*extra,d/"test.c","-o",d/tag])
            run(d,"test-"+tag,[d/tag])
            log=(d/("test-"+tag+".log")).read_text()
            assert "PASS 8192 exact page/norm cases" in log
            if tag=="native":
                raw={str(kind):[tuple(map(float,line.split()[1:])) for line in log.splitlines() if line.startswith(f"RAW{kind} ")] for kind in (0,1)}
        assert all(len(v)==90 for v in raw.values())
        stats={k:{s:{m:f(row[i] for row in values) for m,f in (("mean_ns",statistics.mean),("median_ns",statistics.median))}
                    for i,s in enumerate(("current","candidate"))} for k,values in raw.items()}
        gains={k:{m:100*(1-v["candidate"][m]/v["current"][m]) for m in v["current"]} for k,v in stats.items()}
        save(d/"screen.json",dict(status="PASS",page_cases=8192,sanitizers=True,raw=raw,
             statistics=stats,reductions_percent=gains,source_sha256=sha(L/"poly_norms.inc"),
             helper_sha256=sha(__file__),full_signature_verified=False))
        print("COMPASS NORM SCREEN",n,gains,flush=True)
    save(L/"completed.json",dict(status="PASS"))

if __name__=="__main__":
    main()
