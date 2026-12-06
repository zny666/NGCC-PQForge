#include <stdint.h>
#include <string.h>
#include <arm_neon.h>
#define Q 2081281
static unsigned int model(int32_t *a,
                                unsigned int len,
                                const uint8_t *buf,
                                unsigned int buflen)
{
  unsigned int ctr, pos;
  uint32_t t;


  ctr = pos = 0;
  while(ctr < len && pos + 3 <= buflen) {
    t  = buf[pos++];
    t |= (uint32_t)buf[pos++] << 8;
    t |= (uint32_t)buf[pos++] << 16;
#if Q == 2081281
  t &= 0x1FFFFF; // 保留 21 位 (最大值 2,097,151)
                 // 接受率: 2081281 / 2097152 = 99.2% !!
#elif Q == 8380417
  t &= 0x7FFFFF; // 保留 23 位 (最大值 8,388,607)
                 // 接受率: 99.9%
#else
  #error "Missing mask for current Q"
#endif

    if(t < Q)
      a[ctr++] = t;
  }


  return ctr;
}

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
