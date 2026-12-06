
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
        for (size_t k = 0; k < N; k += 8)
            for (size_t r = 0; r < 16; r += 4) {
                uint32x4_t a = vreinterpretq_u32_u16(vld1q_u16(rows+(r+0)*N+k));
                uint32x4_t b0 = vreinterpretq_u32_u16(vld1q_u16(rows+(r+1)*N+k));
                uint32x4_t c = vreinterpretq_u32_u16(vld1q_u16(rows+(r+2)*N+k));
                uint32x4_t d = vreinterpretq_u32_u16(vld1q_u16(rows+(r+3)*N+k));
                uint64x2_t ab0 = vreinterpretq_u64_u32(vzip1q_u32(a,b0));
                uint64x2_t cd0 = vreinterpretq_u64_u32(vzip1q_u32(c,d));
                uint64x2_t ab1 = vreinterpretq_u64_u32(vzip2q_u32(a,b0));
                uint64x2_t cd1 = vreinterpretq_u64_u32(vzip2q_u32(c,d));
                vst1q_u16(&ap[k/2+0][r][0], vreinterpretq_u16_u64(vzip1q_u64(ab0,cd0)));
                vst1q_u16(&ap[k/2+1][r][0], vreinterpretq_u16_u64(vzip2q_u64(ab0,cd0)));
                vst1q_u16(&ap[k/2+2][r][0], vreinterpretq_u16_u64(vzip1q_u64(ab1,cd1)));
                vst1q_u16(&ap[k/2+3][r][0], vreinterpretq_u16_u64(vzip2q_u64(ab1,cd1)));
            }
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
