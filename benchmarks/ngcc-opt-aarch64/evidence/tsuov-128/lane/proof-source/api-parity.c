#include <assert.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "drng.h"
typedef unsigned long long U;
typedef struct {
    void *h;
    U (*pklen)(void), (*sklen)(void), (*siglen)(void);
    int (*seed)(const unsigned char *,U);
    int (*keygen)(unsigned char *,U *,unsigned char *,U *);
    int (*sign)(unsigned char *,U,unsigned char *,U,unsigned char *,U *);
    int (*verify)(unsigned char *,U,unsigned char *,U,unsigned char *,U);
    int (*random)(DRNG_ctx *,unsigned char *,U);
    DRNG_ctx *state;
} API;
static void *sym(void *h,const char *n) { void *p=dlsym(h,n); if(!p) fprintf(stderr,"%s: %s\n",n,dlerror()); assert(p); return p; }
static API load(const char *path) {
    API a={0}; a.h=dlopen(path,RTLD_NOW|RTLD_LOCAL); assert(a.h);
#define S(field,name) a.field=sym(a.h,name)
    S(pklen,"sig_get_pk_len_bytes"); S(sklen,"sig_get_sk_len_bytes");
    S(siglen,"sig_get_sn_len_bytes"); S(seed,"ngcc_seed"); S(keygen,"sig_keygen");
    S(sign,"sig_sign"); S(verify,"sig_verify"); S(random,"get_random_number");
    S(state,"drng_algorithm");
#undef S
    return a;
}
typedef struct { unsigned char *base,*p; size_t n,offset; } Buf;
static Buf buf(size_t n,size_t offset) {
    Buf b={malloc(n+64),NULL,n,offset}; assert(b.base);
    b.p=b.base+offset; memset(b.base,0xA5,n+64); return b;
}
static void guard(Buf b) {
    for(size_t i=0;i<b.offset;i++) assert(b.base[i]==0xA5);
    for(size_t i=b.offset+b.n;i<b.n+64;i++) assert(b.base[i]==0xA5);
}
static void eq(const void *a,const void *b,size_t n) { assert(!memcmp(a,b,n)); }
static void record(FILE *f,const void *p,size_t n) { assert(fwrite(p,1,n,f)==n); }
static void state(API a[2],FILE *f[2],DRNG_ctx expected[2],int draws) {
    unsigned char scratch[16],next[2][64];
    for(int j=0;j<2;j++) {
        for(int k=0;k<draws;k++) assert(!a[j].random(&expected[j],scratch,128));
        eq(a[j].state,&expected[j],sizeof(DRNG_ctx));
        record(f[j],a[j].state,sizeof(DRNG_ctx));
    }
    eq(a[0].state,a[1].state,sizeof(DRNG_ctx));
    /* Probe without advancing the algorithm's live state. */
    for(int j=0;j<2;j++) {
        DRNG_ctx clone=*a[j].state;
        assert(!a[j].random(&clone,next[j],512));
        record(f[j],next[j],64);
    }
    eq(next[0],next[1],64);
}
int main(int argc,char **argv) {
    assert(argc==3); API a[2]={load(argv[1]),load(argv[2])};
    FILE *f[2]={fopen("api-installed.bin","wb"),fopen("api-candidate.bin","wb")};
    assert(f[0] && f[1]);
    U np=a[0].pklen(),ns=a[0].sklen(),nt=a[0].siglen();
    assert(np==a[1].pklen() && ns==a[1].sklen() && nt==a[1].siglen());
    const size_t lengths[]={0,1,15,16,31,32,55,56,63,64,127,128,255,256,511,1024};
    unsigned failures=0;
    for(unsigned c=0;c<16;c++) {
        Buf pk[2],sk[2],sig[2],msg[2];
        U lp[2]={np,np},ls[2]={ns,ns},lt[2]={nt,nt};
        unsigned char seed[48]; DRNG_ctx expected[2];
        for(unsigned i=0;i<48;i++) seed[i]=(unsigned char)(i*7+c*19);
        for(int j=0;j<2;j++) {
            pk[j]=buf(np,c+1); sk[j]=buf(ns,16-c);
            sig[j]=buf(nt,c+1); msg[j]=buf(lengths[c],16-c);
            for(size_t i=0;i<lengths[c];i++) msg[j].p[i]=(unsigned char)(i*23+c);
            assert(!a[j].seed(seed,48)); expected[j]=*a[j].state;
            assert(!a[j].keygen(pk[j].p,&lp[j],sk[j].p,&ls[j]));
            assert(lp[j]==np && ls[j]==ns);
            record(f[j],&lp[j],sizeof(U)); record(f[j],pk[j].p,np);
            record(f[j],&ls[j],sizeof(U)); record(f[j],sk[j].p,ns);
        }
        eq(pk[0].p,pk[1].p,np); eq(sk[0].p,sk[1].p,ns);
        state(a,f,expected,2);
        unsigned char *skcopy=malloc(ns); assert(skcopy); memcpy(skcopy,sk[0].p,ns);
        for(int j=0;j<2;j++) {
            expected[j]=*a[j].state;
            /* Length zero still has fully allocated key backing: reference ignores it. */
            assert(!a[j].sign(sk[j].p,c%2?0:ns,msg[j].p,lengths[c],sig[j].p,&lt[j]));
            assert(lt[j]==nt); eq(sk[j].p,skcopy,ns);
            record(f[j],&lt[j],sizeof(U)); record(f[j],sig[j].p,nt);
        }
        eq(sig[0].p,sig[1].p,nt); state(a,f,expected,3);
        for(int mode=0;mode<5;mode++) {
            int rc[2];
            for(int j=0;j<2;j++) {
                if(mode==2) sig[j].p[0]^=1;
                if(mode==3) pk[j].p[0]^=1;
                if(mode==4 && lengths[c]) msg[j].p[0]^=1;
                unsigned char *p0=malloc(np),*s0=malloc(nt),*m0=malloc(lengths[c]+1);
                assert(p0 && s0 && m0);
                memcpy(p0,pk[j].p,np); memcpy(s0,sig[j].p,nt); memcpy(m0,msg[j].p,lengths[c]);
                expected[j]=*a[j].state;
                /* Cross-verification uses the other library's exact signature. */
                unsigned char *sn=mode==0 ? sig[1-j].p : sig[j].p;
                rc[j]=a[j].verify(pk[j].p,mode==1?0:np,sn,mode==1?0:nt,msg[j].p,lengths[c]);
                eq(p0,pk[j].p,np); eq(s0,sig[j].p,nt); eq(m0,msg[j].p,lengths[c]);
                record(f[j],&rc[j],sizeof(int));
                free(p0);free(s0);free(m0);
                if(mode==2) sig[j].p[0]^=1;
                if(mode==3) pk[j].p[0]^=1;
                if(mode==4 && lengths[c]) msg[j].p[0]^=1;
            }
            assert(rc[0]==rc[1]);
            if(mode<2 || (mode==4 && !lengths[c])) assert(rc[0]==0);
            else { assert(rc[0]==-1); failures++; }
            state(a,f,expected,0);
        }
        for(int j=0;j<2;j++) {
            eq(sk[j].p,skcopy,ns);
            for(size_t i=0;i<lengths[c];i++) assert(msg[j].p[i]==(unsigned char)(i*23+c));
            guard(pk[j]);guard(sk[j]);guard(sig[j]);guard(msg[j]);
            free(pk[j].base);free(sk[j].base);free(sig[j].base);free(msg[j].base);
        }
        free(skcopy);
    }
    assert(!fclose(f[0]) && !fclose(f[1]));
    printf("PASS 16 seeded direct API cases, pk=%llu sk=%llu sig=%llu; exact lengths/bytes, cross verify, offsets 1..16, guards, immutable inputs, ignored length parity; %u actual rejection cases with exact DRNG state and next64 bytes; keygen2/sign3 draws verified\n",np,ns,nt,failures);
}
