"""Independent pair layout model and full clean-build gates for first four."""
import json
import sys
from types import SimpleNamespace
import next_focus_scloud_gates as gate
import next_focus_scloud_transpose as adapter
from next_pair import run,save,sha

t=adapter.trial
gate.final=SimpleNamespace(base=t,L=t.L,PARAMETERS=tuple(
    p for p in t.PARAMETERS if json.loads((t.L/p/"timing-review.json").read_text())["decision"]=="PROMOTE"))
gate.G=gate.C/"focus-scloud-transpose-gates-r158"

MODEL=r'''
#include <arm_neon.h>
#include <assert.h>
#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
static uint32_t rng=158;
static uint16_t word(void) {
    rng ^= rng<<13; rng ^= rng>>17; rng ^= rng<<5; return (uint16_t)rng;
}
static void pair(const uint16_t *rows, uint16_t (*ap)[16][2], size_t N) {
BODY
}
int main(void) {
    size_t page=(size_t)sysconf(_SC_PAGESIZE),checks=0;
    const size_t dims[]={16,32,128,256,512,768,1024,1536,2048,4096};
    for (unsigned d=0;d<sizeof(dims)/sizeof(*dims);++d) {
        size_t n=dims[d],bytes=16*n*2,span=(bytes+page-1)/page*page;
        char *a=mmap(NULL,span+2*page,PROT_NONE,MAP_PRIVATE|MAP_ANON,-1,0);
        char *b=mmap(NULL,span+2*page,PROT_NONE,MAP_PRIVATE|MAP_ANON,-1,0);
        assert(a!=MAP_FAILED&&b!=MAP_FAILED);
        assert(!mprotect(a+page,span,PROT_READ|PROT_WRITE));
        assert(!mprotect(b+page,span,PROT_READ|PROT_WRITE));
        for (unsigned edge=0;edge<2;++edge) {
            uint16_t *in=(uint16_t*)(a+page+(edge?span-bytes:0));
            uint16_t (*out)[16][2]=(void*)(b+page+(edge?span-bytes:0));
            for (unsigned c=0;c<128;++c) {
                for (size_t j=0;j<16*n;++j) in[j]=c==0?0:c==1?65535:c==2?32768:word();
                memset(out,0xa5,bytes);
                pair(in,out,n);
                for (size_t k=0;k<n;++k) for (size_t r=0;r<16;++r)
                    assert(out[k/2][r][k%2]==in[r*n+k]);
                ++checks;
            }
        }
        assert(!munmap(a,span+2*page)&&!munmap(b,span+2*page));
        for(unsigned offset=0;offset<8;++offset) {
            uint16_t *in=malloc(bytes+64),*out=malloc(bytes+64);
            assert(in&&out);
            for(size_t j=0;j<16*n+32;++j) in[j]=word(),out[j]=0xa5a5;
            pair(in+offset,(void*)(out+offset),n);
            for(size_t k=0;k<n;++k) for(size_t r=0;r<16;++r)
                assert(out[offset+(k/2)*32+r*2+k%2]==in[offset+r*n+k]);
            for(size_t j=0;j<offset;++j)assert(out[j]==0xa5a5);
            for(size_t j=offset+16*n;j<16*n+32;++j)assert(out[j]==0xa5a5);
            free(in);free(out);++checks;
        }
    }
    printf("PASS: %zu independent pair-layout cases, signed input bits, offsets and both page boundaries\n",checks);
    return 0;
}
'''

if __name__=="__main__":
    gate.prepare()
    code=MODEL.replace("BODY",adapter.new.replace("scloudplus_n","N"))
    source=gate.G/"pair-layout-model.c"
    source.write_text(code)
    run(gate.G,"compile-pair-model",["clang","-O2","-std=gnu11","-UNDEBUG",
        source,"-o",gate.G/"pair-model"])
    run(gate.G,"pair-model",[gate.G/"pair-model"])
    run(gate.G,"compile-pair-sanitized",["clang","-O2","-std=gnu11","-UNDEBUG",
        "-fsanitize=address,undefined",source,"-o",gate.G/"pair-sanitized"])
    run(gate.G,"pair-sanitized",[gate.G/"pair-sanitized"])
    save(gate.G/"pair-model.json",dict(status="PASS",cases=2640,
        candidate_matrix_sha256=sha(t.L/"candidate/project/vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c"),
        model_sha256=sha(source),page_boundaries=True,offsets=8,sanitizers=True))
    gate.parent()
    gate.finish()
