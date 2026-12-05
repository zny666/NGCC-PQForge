#include <assert.h>
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "link_kem.h"
#include "drng.h"
typedef unsigned long long U;
typedef struct {
  void *h;
  ngcc_kem_api_t api;
  DRNG_ctx *ctx;
  int (*init)(DRNG_ctx *, const unsigned char *, U);
  int (*rng)(DRNG_ctx *, unsigned char *, U);
  void (*rkprf)(unsigned char *, const unsigned char *, const unsigned char *);
} Mod;
static void *sym(void *h, const char *n) {
  void *p = dlsym(h, n);
  if (!p) { fprintf(stderr, "%s: %s\n", n, dlerror()); abort(); }
  return p;
}
static Mod load(const char *p) {
  Mod m = {0}; m.h = dlopen(p, RTLD_NOW|RTLD_LOCAL); assert(m.h);
#define X(field, name) m.api.field = sym(m.h, name);
  NGCC_KEM_SYMBOLS
#undef X
  m.ctx = sym(m.h,"drng_algorithm");
  m.init = sym(m.h,"init_random_number");
  m.rng = sym(m.h,"get_random_number");
  m.rkprf = sym(m.h,"bwkem128_iccs_rkprf");
  return m;
}
typedef struct { unsigned char *base, *p; size_t n; } Buf;
static Buf buf(size_t n, unsigned off) {
  Buf b; b.base = malloc(n+64); assert(b.base); memset(b.base,0xa5,n+64);
  b.p = b.base+16+off; b.n = n; return b;
}
static void guard(Buf b) {
  for (unsigned char *p=b.base;p<b.p;p++) assert(*p==0xa5);
  for (unsigned char *p=b.p+b.n;p<b.base+b.n+64;p++) assert(*p==0xa5);
}
static void exact(Buf a, Buf b) {
  assert(a.n==b.n && !memcmp(a.p,b.p,a.n)); guard(a); guard(b);
}
int main(int argc, char **argv) {
  assert(argc==3); Mod m[2] = {load(argv[1]),load(argv[2])};
  U pk=m[0].api.get_pk_len_bytes(), sk=m[0].api.get_sk_len_bytes();
  U ct=m[0].api.get_ct_len_bytes(), ss=m[0].api.get_ss_len_bytes();
  assert(pk==784 && sk==1585 && ct==768 && ss==16);
  for(int s=0;s<2;s++) {
    assert(m[s].api.get_pk_len_bytes()==pk && m[s].api.get_sk_len_bytes()==sk);
    assert(m[s].api.get_ct_len_bytes()==ct && m[s].api.get_ss_len_bytes()==ss);
  }
  for (unsigned trial=0;trial<12;trial++) {
    unsigned char seed[48]; for(unsigned j=0;j<48;j++) seed[j]=j+trial*13;
    Buf p[2], k[2], c[2], e[2], d[2];
    for(int s=0;s<2;s++) {
      p[s]=buf(pk,trial%16);k[s]=buf(sk,trial%16);
      c[s]=buf(ct,trial%16);e[s]=buf(ss,trial%16);d[s]=buf(ss,trial%16);
      assert(!m[s].init(m[s].ctx,seed,48));
      U pl=7,kl=9,sl=11,cl=13;
      assert(!m[s].api.keygen(p[s].p,&pl,k[s].p,&kl)); assert(pl==pk&&kl==sk);
      assert(!m[s].api.enc(p[s].p,pk,e[s].p,&sl,c[s].p,&cl)); assert(sl==ss&&cl==ct);
      assert(!m[s].api.dec(k[s].p,sk,c[s].p,ct,d[s].p,&sl)); assert(sl==ss);
      exact(e[s],d[s]);
    }
    exact(p[0],p[1]);exact(k[0],k[1]);exact(c[0],c[1]);exact(e[0],e[1]);
    for(int s=0;s<2;s++) {
      U sl=99; assert(!m[s].api.dec(k[1-s].p,sk,c[1-s].p,ct,d[s].p,&sl));
      assert(sl==ss);exact(d[s],e[0]);
    }
    for (unsigned bad=0;bad<5;bad++) {
      unsigned idx=(trial*61+bad*157)%ct;
      c[0].p[idx]^=(1u<<(bad%8)); memcpy(c[1].p,c[0].p,ct);
      int rc[2]; unsigned char fallback[2][16];
      for(int s=0;s<2;s++) {
        U sl=99; rc[s]=m[s].api.dec(k[s].p,sk,c[s].p,ct,d[s].p,&sl);
        assert(sl==ss);m[s].rkprf(fallback[s],k[s].p+sk-16,c[s].p);
        assert(rc[s]==-1 && !memcmp(d[s].p,fallback[s],ss));
      }
      assert(rc[0]==rc[1]);exact(d[0],d[1]);exact(c[0],c[1]);
      c[0].p[idx]^=(1u<<(bad%8));memcpy(c[1].p,c[0].p,ct);
    }
    for(int s=0;s<2;s++) {
      DRNG_ctx before=*m[s].ctx; U sl=77,cl=88,pl=66,kl=55;
      memset(d[s].p,0x6c,ss);
      assert(m[s].api.dec(k[s].p,sk-1,c[s].p,ct,d[s].p,&sl)==-3 && sl==77);
      assert(m[s].api.dec(k[s].p,sk,c[s].p,ct-1,d[s].p,&sl)==-3 && sl==77);
      assert(m[s].api.dec(NULL,sk,c[s].p,ct,d[s].p,&sl)==-2 && sl==77);
      assert(m[s].api.enc(p[s].p,pk-1,d[s].p,&sl,c[s].p,&cl)==-3 && sl==77&&cl==88);
      assert(m[s].api.enc(NULL,pk,d[s].p,&sl,c[s].p,&cl)==-2);
      assert(m[s].api.keygen(NULL,&pl,k[s].p,&kl)==-2 && pl==66&&kl==55);
      for(U j=0;j<ss;j++) assert(d[s].p[j]==0x6c);
      assert(!memcmp(&before,m[s].ctx,sizeof before));
      guard(p[s]);guard(k[s]);guard(c[s]);guard(e[s]);guard(d[s]);
    }
    unsigned char tail[2][64];for(int s=0;s<2;s++) assert(!m[s].rng(m[s].ctx,tail[s],512));
    assert(!memcmp(tail[0],tail[1],64));
    Buf all[]={p[0],p[1],k[0],k[1],c[0],c[1],e[0],e[1],d[0],d[1]};
    for(unsigned j=0;j<10;j++)free(all[j].base);
  }
  puts("PASS 12 exact pk/sk/ct/ss cases, 24 cross-decaps, 120 malformed decaps with exact rkprf fallback and rc=-1, 144 invalid-argument/length calls, all guards and post-failure DRNG parity.");
  return 0;
}
