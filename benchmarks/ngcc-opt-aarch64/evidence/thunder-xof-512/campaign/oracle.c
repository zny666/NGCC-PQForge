
#include <stdint.h>
#include <stdio.h>
#include <assert.h>
extern void pho_step(uint64_t*);
static const unsigned r[25]={45,33,13,1,27,40,52,19,47,9,34,5,0,2,37,48,30,61,8,38,6,18,49,17,43};
static uint64_t rot(uint64_t x,unsigned n){return n ? (x>>n)|(x<<(64-n)):x;}
int main(void){
 uint64_t s=0x33584f46, a[29],e[25];
 for(unsigned c=0;c<1024;c++){
  for(unsigned i=0;i<29;i++)a[i]=UINT64_MAX;
  for(unsigned i=0;i<25;i++){
   s^=s<<13;s^=s>>7;s^=s<<17;
   a[2+i]= c<25 ? (i==c?UINT64_MAX:0):s;e[i]=rot(a[2+i],r[i]);
  }
  pho_step(a+2);
  for(unsigned i=0;i<25;i++)assert(a[2+i]==e[i]);
  assert(a[0]==UINT64_MAX&&a[1]==UINT64_MAX&&a[27]==UINT64_MAX&&a[28]==UINT64_MAX);
 }
 puts("PASS 1024 independent PHO rotations and boundary sentinels");
}
