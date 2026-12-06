#include "/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/feilian512-breadth-r22/candidate/project/vendor/ngcc-opt-aarch64/hash-10/glue/FEILIAN512/CryptHash_AlgorithmInstance.c"

#include <assert.h>
#include <stdio.h>
int main(void){
 uint64_t seed=0x1020, state[20], msg[20], flags[8], rc[4][4], want[4][4];
 for(unsigned c=0;c<1024;c++){
  for(unsigned i=0;i<20;i++)state[i]=msg[i]=UINT64_MAX;
  for(unsigned i=0;i<8;i++)flags[i]=UINT64_MAX;
  for(unsigned i=0;i<36;i++){
   seed^=seed<<13;seed^=seed>>7;seed^=seed<<17;
   uint64_t value=c<32?(i==c?UINT64_MAX:0):seed;
   if(i<16)state[i+2]=((uint64_t*)want)[i]=value;
   else if(i<32)msg[i-14]=value;
   else flags[i-30]=value;
  }
  memcpy(rc[0],RC1,32);memcpy(rc[1],RC2,32);memcpy(rc[2],RC3,32);memcpy(rc[3],RC4,32);
  for(unsigned g=0;g<5;g++){
   const uint64_t *constants=rc[g%4];
   round_with_msg(want,msg+2,constants,flags+2);
   round_without_msg(want,constants,flags+2);
   round_without_msg(want,constants,flags+2);
   round_without_msg(want,constants,flags+2);
  }
  pqf_feilian(state+2,msg+2,flags+2,rc);
  assert(!memcmp(state+2,want,128));
  for(unsigned i=0;i<2;i++)assert(state[i]==UINT64_MAX&&state[18+i]==UINT64_MAX);
 }
 for(unsigned bits=0;bits<=4104;bits++){
  uint8_t msgbuf[514],a[HASH_BYTES],b[HASH_BYTES],*padded=NULL;size_t plen=0;
  for(unsigned j=0;j<sizeof(msgbuf);j++)msgbuf[j]=(uint8_t)(j*37+bits);
  size_t blocks=pad_message(msgbuf,bits,&padded,&plen);
  uint64_t state[4][4],next[4][4],words[16],counter[2];
  copy_state(state,FEILIAN_IV);
  for(size_t i=0;i<blocks;i++){
   load_block(padded+i*128,words);
   set_hash_bits(counter,i==blocks-1?bits:(i+1)*1024,0);
   feilian_compress(next,state,words,i==blocks-1,counter);
   copy_state(state,next);
  }
  free(padded);store_state(a,state);
  feilian_hash_internal(msgbuf,bits,b);
  assert(!memcmp(a,b,HASH_BYTES));
 }
 puts("PASS 1024 scalar permutation cases and 4105 original padding versus stack cases");
}
