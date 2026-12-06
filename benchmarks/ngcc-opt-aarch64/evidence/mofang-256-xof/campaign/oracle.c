#include "/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/mofang256xof-breadth-r19/candidate/project/vendor/ngcc-opt-aarch64/hash-19/MoFang-256-XOF.c"

#include <assert.h>
int main(void){
 uint64_t seed=0x19444d, state[13],key[22],original[9],want[3][3],schedule[2][3][3];
 for(unsigned c=0;c<1024;c++){
  for(unsigned i=0;i<13;i++)state[i]=UINT64_MAX;
  for(unsigned i=0;i<22;i++)key[i]=UINT64_MAX;
  for(unsigned i=0;i<27;i++){
   seed^=seed<<13;seed^=seed>>7;seed^=seed<<17;
   uint64_t value=c<27?(i==c?UINT64_MAX:0):seed;
   if(i<9)state[i+2]=original[i]=((uint64_t*)want)[i]=value;
   else key[i-7]=((uint64_t*)schedule)[i-9]=value;
  }
  encrypt1(want,schedule[0],schedule[1]);
  for(unsigned i=0;i<9;i++)((uint64_t*)want)[i]^=original[i];
  pqf_mofang_dm(state+2,key+2,ct);
  assert(!memcmp(state+2,want,72));
  assert(state[0]==UINT64_MAX&&state[1]==UINT64_MAX&&state[11]==UINT64_MAX&&state[12]==UINT64_MAX);
  assert(key[0]==UINT64_MAX&&key[1]==UINT64_MAX&&key[20]==UINT64_MAX&&key[21]==UINT64_MAX);
 }
 puts("PASS 1024 scalar-C versus mixed-register DM cases with sentinels");
}
