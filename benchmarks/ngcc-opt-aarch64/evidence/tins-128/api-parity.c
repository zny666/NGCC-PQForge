#include <assert.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "link_sig.h"
typedef struct { unsigned char *raw,*p;size_t n; } buf;
static buf alloc(size_t n) {
  buf b={malloc(n+128),NULL,n};assert(b.raw);memset(b.raw,0xa5,n+128);b.p=b.raw+64;return b;
}
static void guard(buf b) {
  for(int i=0;i<64;i++) assert(b.raw[i]==0xa5 && b.p[b.n+i]==0xa5);
}
typedef struct {
  void *h;ngcc_sig_api_t api;
  int (*seed)(const unsigned char *,unsigned long long);
} module;
static module load(char *path) {
  module m={0};m.h=dlopen(path,RTLD_NOW|RTLD_LOCAL);if(!m.h){puts(dlerror());exit(1);}
#define X(field,name) m.api.field=dlsym(m.h,name);assert(m.api.field);
  NGCC_SIG_SYMBOLS
#undef X
  m.seed=dlsym(m.h,"ngcc_seed");assert(m.seed);return m;
}
int main(int argc,char **argv) {
  assert(argc==3);module m[2]={load(argv[1]),load(argv[2])};
  size_t pklen=m[0].api.get_pk_len_bytes(),sklen=m[0].api.get_sk_len_bytes(),siglen=m[0].api.get_sn_len_bytes();
  assert(pklen==m[1].api.get_pk_len_bytes() && sklen==m[1].api.get_sk_len_bytes() && siglen==m[1].api.get_sn_len_bytes());
  buf pk[2]={alloc(pklen),alloc(pklen)},sk[2]={alloc(sklen),alloc(sklen)},sig[2]={alloc(siglen),alloc(siglen)},msg=alloc(4096);
  const size_t lens[]={0,1,31,56,64,65,255,4096};
  unsigned rejects=0;
  for(int c=0;c<6;c++) {
    unsigned char seed[64];for(int j=0;j<64;j++)seed[j]=(unsigned char)(c*73+j*29);
    size_t len=lens[c%8];for(size_t j=0;j<len;j++)msg.p[j]=(unsigned char)(c+j*17);
    unsigned long long pl[2],sl[2],nl[2];
    for(int s=0;s<2;s++) {
      assert(!m[s].seed(seed,64));
      pl[s]=pklen;sl[s]=sklen;nl[s]=siglen;
      assert(!m[s].api.keygen(pk[s].p,&pl[s],sk[s].p,&sl[s]));
      assert(!m[s].api.sign(sk[s].p,sl[s],msg.p,len,sig[s].p,&nl[s]));
      assert(pl[s]==pklen && sl[s]==sklen && nl[s]>0 && nl[s]<=siglen);
      guard(pk[s]);guard(sk[s]);guard(sig[s]);guard(msg);
    }
    assert(nl[0]==nl[1]);
    assert(!memcmp(pk[0].p,pk[1].p,pklen) && !memcmp(sk[0].p,sk[1].p,sklen) && !memcmp(sig[0].p,sig[1].p,nl[0]));
    for(int s=0;s<2;s++) {
      assert(!m[s].api.verify(pk[1-s].p,pklen,sig[1-s].p,nl[1-s],msg.p,len));
      if(len) {
        msg.p[len/2]^=1;
        assert(m[s].api.verify(pk[s].p,pklen,sig[s].p,nl[s],msg.p,len)!=0);
        msg.p[len/2]^=1;rejects++;
      }
      sig[s].p[0]^=1;
      assert(m[s].api.verify(pk[s].p,pklen,sig[s].p,nl[s],msg.p,len)!=0);
      sig[s].p[0]^=1;rejects++;
      assert(m[s].api.verify(pk[s].p,pklen,sig[s].p,nl[s]-1,msg.p,len)!=0);rejects++;
      assert(m[s].api.verify(pk[s].p,pklen-1,sig[s].p,nl[s],msg.p,len)!=0);rejects++;
      assert(m[s].api.sign(sk[s].p,sklen-1,msg.p,len,sig[s].p,&nl[s])!=0);rejects++;
      guard(pk[s]);guard(sk[s]);guard(sig[s]);guard(msg);
    }
  }
  printf("PASS full API exact pk/sk/signature/length parity cases=6 cross-verifications=12 rejection_checks=%u canaries=PASS\n",rejects);
  for(int s=0;s<2;s++){free(pk[s].raw);free(sk[s].raw);free(sig[s].raw);dlclose(m[s].h);}free(msg.raw);
}
