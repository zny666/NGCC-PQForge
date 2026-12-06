#include <stdint.h>
#include <string.h>
#include <arm_neon.h>
#define Q 3329
#define COMPASS_KEM_Q Q
static unsigned int model(int16_t *r,
                                unsigned int len,
                                const uint8_t *buf,
                                unsigned int buflen)
{
  unsigned int ctr = 0;
  unsigned int pos = 0;

#if (COMPASS_KEM_Q == 3329)
  // --- 128/256-bit security (q=3329): 12-bit extraction (2 values per 3 bytes) ---
  uint16_t val0, val1;
  while(ctr < len && pos + 3 <= buflen) {
    val0 = ((buf[pos+0] >> 0) | ((uint16_t)buf[pos+1] << 8)) & 0xFFF;
    val1 = ((buf[pos+1] >> 4) | ((uint16_t)buf[pos+2] << 4)) & 0xFFF;
    pos += 3;

    if(val0 < COMPASS_KEM_Q)
      r[ctr++] = val0;
    if(ctr < len && val1 < COMPASS_KEM_Q)
      r[ctr++] = val1;
  }

#elif (COMPASS_KEM_Q == 7681)
  // --- 384/512-bit security (q=7681): 13-bit zero-waste extraction (sliding window) ---
  uint32_t bit_buf = 0;        // Bit reservoir
  unsigned int bit_pos = 0;    // Number of valid bits in reservoir

  while(ctr < len) {
    // 1. Fill: while reservoir has < 13 bits and buffer has data, feed one byte at a time
    while (bit_pos < 13 && pos < buflen) {
      bit_buf |= ((uint32_t)buf[pos++]) << bit_pos;
      bit_pos += 8;
    }

    // 2. If buffer exhausted and reservoir still lacks 13 bits, exit
    if (bit_pos < 13) {
      break;
    }

    // 3. Drain: extract 13 bits from bottom of reservoir
    uint16_t val = bit_buf & 0x1FFF;
    
    // 4. Consume: drop water level by 13 bits
    bit_buf >>= 13;
    bit_pos -= 13;

    // 5. Rejection sampling check (valid range 0 ~ 7680)
    if (val < COMPASS_KEM_Q) {
      r[ctr++] = val;
    }
  }
#else
  #error "Unsupported COMPASS_KEM_Q in model"
#endif

  return ctr;
}

#define gen_a(A,B)  gen_matrix(A,B,0)
#define gen_at(A,B) gen_matrix(A,B,1)


static unsigned int rej_uniform(int16_t *r,unsigned int len,const uint8_t *buf,unsigned int buflen)
{
    unsigned ctr=0,pos=0;
#if COMPASS_KEM_Q == 3329
    while(len-ctr>=16 && buflen-pos>=24) {
        uint8x8x3_t b=vld3_u8(buf+pos);
        uint16x8_t mid=vmovl_u8(b.val[1]);
        uint16x8_t x=vandq_u16(vorrq_u16(vmovl_u8(b.val[0]),vshlq_n_u16(mid,8)),vdupq_n_u16(4095));
        uint16x8_t y=vorrq_u16(vshrq_n_u16(mid,4),vshlq_n_u16(vmovl_u8(b.val[2]),4));
        if(vmaxvq_u16(vmaxq_u16(x,y))<COMPASS_KEM_Q) {
            uint16x8x2_t pair={{x,y}};vst2q_u16((uint16_t *)(r+ctr),pair);ctr+=16;
        } else {
            uint16_t a[8],b[8];vst1q_u16(a,x);vst1q_u16(b,y);
            for(unsigned i=0;i<8;++i) {
                if(a[i]<COMPASS_KEM_Q)r[ctr++]=a[i];
                if(b[i]<COMPASS_KEM_Q)r[ctr++]=b[i];
            }
        }
        pos+=24;
    }
    while(ctr<len && buflen-pos>=3) {
        uint16_t x=(buf[pos]|((uint16_t)buf[pos+1]<<8))&4095;
        uint16_t y=(buf[pos+1]>>4)|((uint16_t)buf[pos+2]<<4);pos+=3;
        if(x<COMPASS_KEM_Q)r[ctr++]=x;
        if(ctr<len && y<COMPASS_KEM_Q)r[ctr++]=y;
    }
#elif COMPASS_KEM_Q == 7681
    while(len-ctr>=8 && buflen-pos>=13) {
        uint64_t lo,hi=0;memcpy(&lo,buf+pos,8);memcpy(&hi,buf+pos+8,5);
        uint16_t a[8]={(lo>>0)&8191,(lo>>13)&8191,(lo>>26)&8191,(lo>>39)&8191,
                      ((lo>>52)|(hi<<12))&8191,(hi>>1)&8191,(hi>>14)&8191,(hi>>27)&8191};
        uint16x8_t v=vld1q_u16(a);
        if(vmaxvq_u16(v)<COMPASS_KEM_Q){vst1q_s16(r+ctr,vreinterpretq_s16_u16(v));ctr+=8;}
        else for(unsigned i=0;i<8;++i)if(a[i]<COMPASS_KEM_Q)r[ctr++]=a[i];
        pos+=13;
    }
    uint32_t bits=0;unsigned active=0;
    while(ctr<len) {
        while(active<13 && pos<buflen){bits|=(uint32_t)buf[pos++]<<active;active+=8;}
        if(active<13)break;
        uint16_t x=bits&8191;bits>>=13;active-=13;
        if(x<COMPASS_KEM_Q)r[ctr++]=x;
    }
#endif
    return ctr;
}

#include <assert.h>
#include <stdlib.h>
#include <stdio.h>
#include <sys/mman.h>
#include <unistd.h>
static unsigned model(int16_t *,unsigned,const uint8_t *,unsigned);
static uint16_t rng=182;
static uint8_t word(void){rng^=rng<<13;rng^=rng>>17;rng^=rng<<5;return rng;}
int main(void){
    size_t page=sysconf(_SC_PAGESIZE),checks=0;
    char *map=mmap(NULL,page*3,PROT_NONE,MAP_PRIVATE|MAP_ANON,-1,0);
    assert(map!=MAP_FAILED&&!mprotect(map+page,page,PROT_READ|PROT_WRITE));
    for(unsigned c=0;c<4096;++c){
        unsigned len=c%1025,bytes=(c*31)%3073;
        uint8_t input[3072];int16_t expected[1026],actual[1026];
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
