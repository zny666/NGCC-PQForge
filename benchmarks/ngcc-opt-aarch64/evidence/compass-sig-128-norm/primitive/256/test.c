#include <stdint.h>
#include <arm_neon.h>
#define N 256
typedef struct {int32_t coeffs[N];} poly;
int current_chknorm(const poly *a, int32_t B) {
  unsigned int i;
  int32_t t;


  // if(B > (Q-1)/8)
  //   return 1;

  /* It is ok to leak which coefficient violates the bound since
     the probability for each coefficient is independent of secret
     data but we must not leak the sign of the centralized representative. */
  for(i = 0; i < N; ++i) {
    /* Absolute value */
    t = a->coeffs[i] >> 31;
    t = a->coeffs[i] - (t & 2*a->coeffs[i]);

    if(t >= B) {

      return 1;
    }
  }


  return 0;
}uint64_t current_sqnorm(const poly *a) {
  unsigned int i;
  uint64_t sum_sq = 0;
  for(i = 0; i < N; ++i) {
    sum_sq += (uint64_t)a->coeffs[i] * a->coeffs[i];
  }
  return sum_sq;
}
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
