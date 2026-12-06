#include "/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/llh512-breadth-r20/candidate/project/vendor/ngcc-opt-aarch64/hash-16/LLH-512/hash.c"

#include <assert.h>
#include <stdio.h>
int main(void){
 uint64_t seed=0x1632; word_t state[32],want[24];
 for(unsigned c=0;c<1024;c++){
  unsigned rounds=c%(NR_DEFAULT+1);
  for(unsigned i=0;i<32;i++)state[i]=(word_t)-1;
  for(unsigned i=0;i<24;i++){
   seed^=seed<<13;seed^=seed>>7;seed^=seed<<17;
   state[i+4]=want[i]=c<24?(i==c?(word_t)-1:0):(word_t)seed;
  }
  for(unsigned r=0;r<rounds;r++)llh_round(want,RC[r]);
  pqf_llh64(state+4,RC,rounds);
  assert(!memcmp(state+4,want,sizeof(want)));
  for(unsigned i=0;i<4;i++)assert(state[i]==(word_t)-1&&state[28+i]==(word_t)-1);
 }
 puts("PASS 1024 independent scalar LLH32 permutation cases and guards");
}
