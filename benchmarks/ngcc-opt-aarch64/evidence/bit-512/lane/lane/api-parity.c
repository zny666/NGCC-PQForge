#include <assert.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "drng.h"

typedef unsigned long long ull;
typedef struct {
    void *handle;
    int (*seed)(const unsigned char *, ull);
    int (*random)(unsigned char *, ull);
    int (*keygen)(unsigned char *, ull *, unsigned char *, ull *);
    int (*sign)(unsigned char *, ull, unsigned char *, ull, unsigned char *, ull *);
    int (*verify)(unsigned char *, ull, unsigned char *, ull, unsigned char *, ull);
    DRNG_ctx *state;
    void (*forward)(int32_t *);
    void (*inverse)(int32_t *);
    void (*lift)(int32_t *);
    void (*base)(int32_t *, const int32_t *, const int32_t *);
} api;
static api a[2];
static FILE *transcript;
static unsigned failure_count, cross_count, arithmetic_count;

static void *symbol(void *h, const char *name) {
    void *p = dlsym(h, name);
    if (!p) { fprintf(stderr, "%s: %s\n", name, dlerror()); exit(1); }
    return p;
}
static void load(api *p, const char *path) {
    p->handle = dlopen(path, RTLD_NOW | RTLD_LOCAL);
    if (!p->handle) { fprintf(stderr, "%s\n", dlerror()); exit(1); }
#define LOAD(field, name) *(void **)&p->field = symbol(p->handle, name)
    LOAD(seed, "ngcc_seed"); LOAD(random, "ngcc_random");
    LOAD(keygen, "sig_keygen"); LOAD(sign, "sig_sign"); LOAD(verify, "sig_verify");
    p->state = symbol(p->handle, "drng_algorithm");
    LOAD(forward, "ntt_forward"); LOAD(inverse, "ntt_inverse");
    LOAD(lift, "ntt_montgomery_lift"); LOAD(base, "ntt_basemul_raw");
#undef LOAD
}
static void exact(const void *x, const void *y, size_t n, const char *label) {
    if (memcmp(x, y, n)) {
        const unsigned char *p = x, *q = y;
        for (size_t i = 0; i < n; ++i)
            if (p[i] != q[i]) { fprintf(stderr, "%s mismatch byte %zu: %02x %02x\n",label,i,p[i],q[i]); break; }
        exit(1);
    }
}
static void record(const void *x, size_t n) {
    assert(fwrite(x, 1, n, transcript) == n);
}
static void states(void) {
    exact(a[0].state, a[1].state, sizeof(DRNG_ctx), "DRNG state");
    record(a[0].state, sizeof(DRNG_ctx));
}
typedef struct {
    unsigned char bytes[8192];
    size_t offset, length;
} buffer;
static void init(buffer *b, size_t length, size_t offset) {
    b->offset = 32 + offset; b->length = length;
    memset(b->bytes, 0xa5, sizeof b->bytes);
}
static unsigned char *data(buffer *b) { return b->bytes + b->offset; }
static void guards(buffer *b) {
    for (size_t i = 0; i < b->offset; ++i) assert(b->bytes[i] == 0xa5);
    for (size_t i = b->offset+b->length; i < sizeof b->bytes; ++i) assert(b->bytes[i] == 0xa5);
}
static void failures(buffer pk[2], buffer sk[2], buffer sn[2], buffer msg[2], size_t mlen) {
    for (int test = 0; test < 20; ++test) {
        DRNG_ctx before[2];
        unsigned char saved[2][4][8192];
        ull output[2] = {999,999};
        int rc[2];
        for (int side = 0; side < 2; ++side) {
            before[side] = *a[side].state;
            memcpy(saved[side][0],pk[side].bytes,8192);
            memcpy(saved[side][1],sk[side].bytes,8192);
            memcpy(saved[side][2],sn[side].bytes,8192);
            memcpy(saved[side][3],msg[side].bytes,8192);
            unsigned char *p=data(&pk[side]), *s=data(&sk[side]), *sig=data(&sn[side]), *m=data(&msg[side]);
            switch (test) {
            case 0: rc[side]=a[side].sign(s,7487,m,mlen,sig,&output[side]); break;
            case 1: rc[side]=a[side].sign(s,7489,m,mlen,sig,&output[side]); break;
            case 2: rc[side]=a[side].sign(NULL,7488,m,mlen,sig,&output[side]); break;
            case 3: rc[side]=a[side].sign(s,7488,NULL,1,sig,&output[side]); break;
            case 4: rc[side]=a[side].sign(s,7488,m,mlen,NULL,&output[side]); break;
            case 5: rc[side]=a[side].sign(s,7488,m,mlen,sig,NULL); break;
            case 6: rc[side]=a[side].sign(s,7488,m,~(ull)0,sig,&output[side]); break;
            case 7:
                memset(s+64,0xff,5760);
                rc[side]=a[side].sign(s,7488,m,mlen,sig,&output[side]); break;
            case 8: rc[side]=a[side].verify(p,5823,sig,7474,m,mlen); break;
            case 9: rc[side]=a[side].verify(p,5825,sig,7474,m,mlen); break;
            case 10: rc[side]=a[side].verify(p,5824,sig,7473,m,mlen); break;
            case 11: rc[side]=a[side].verify(p,5824,sig,7475,m,mlen); break;
            case 12: rc[side]=a[side].verify(NULL,5824,sig,7474,m,mlen); break;
            case 13: rc[side]=a[side].verify(p,5824,NULL,7474,m,mlen); break;
            case 14: rc[side]=a[side].verify(p,5824,sig,7474,NULL,1); break;
            case 15: rc[side]=a[side].verify(p,5824,sig,7474,m,~(ull)0); break;
            case 16:
                sig[0]^=1; rc[side]=a[side].verify(p,5824,sig,7474,m,mlen); break;
            case 17:
                memset(p+64,0xff,5760);
                rc[side]=a[side].verify(p,5824,sig,7474,m,mlen); break;
            case 18: rc[side]=a[side].keygen(NULL,&output[side],s,&output[side]); break;
            default: rc[side]=a[side].keygen(p,NULL,s,&output[side]); break;
            }
            assert(rc[side] == -1);
            exact(a[side].state,&before[side],sizeof(DRNG_ctx),"failure DRNG unchanged");
            if (test == 7) memcpy(s,saved[side][1]+sk[side].offset,7488);
            if (test == 16) sig[0]^=1;
            if (test == 17) memcpy(p,saved[side][0]+pk[side].offset,5824);
            exact(pk[side].bytes,saved[side][0],8192,"failure pk immutable");
            exact(sk[side].bytes,saved[side][1],8192,"failure sk immutable");
            exact(sn[side].bytes,saved[side][2],8192,"failure signature unchanged");
            exact(msg[side].bytes,saved[side][3],8192,"failure message immutable");
        }
        assert(rc[0]==rc[1] && output[0]==output[1]);
        assert(output[0] == (test==7 ? 0 : 999));
        record(rc,sizeof rc); record(output,sizeof output); states();
        unsigned char random[2][64];
        for (int side=0;side<2;++side) assert(!a[side].random(random[side],512));
        exact(random[0],random[1],64,"post-failure DRNG output");
        record(random[0],64); states();
        ++failure_count;
    }
}
static void arithmetic(void) {
    int32_t x[2][1024], y[2][1024], r[2][1024];
    for (int test=0;test<256;++test) {
        for (int i=0;i<1024;++i) {
            x[0][i]=x[1][i]=(i*173+test*811)%25601;
            y[0][i]=y[1][i]=(i*83+test*131)%25601;
        }
        for (int side=0;side<2;++side) a[side].forward(x[side]);
        exact(x[0],x[1],sizeof x[0],"full forward exact");
        for (int side=0;side<2;++side) a[side].base(r[side],x[side],y[side]);
        exact(r[0],r[1],sizeof r[0],"full pointwise exact");
        for (int side=0;side<2;++side) {
            for (int i=0;i<1024;++i) r[side][i]=(int32_t)(3*r[side][i]-y[side][i]);
            a[side].lift(r[side]); a[side].inverse(r[side]);
        }
        exact(r[0],r[1],sizeof r[0],"signed dot3/subtract lift inverse exact");
        arithmetic_count++;
    }
}
int main(int argc,char **argv) {
    assert(argc==4);
    load(&a[0],argv[1]); load(&a[1],argv[2]);
    transcript=fopen(argv[3],"wb"); assert(transcript);
    arithmetic();
    size_t lengths[]={0,1,55,56,57,167,168,169,256,512,1024,56};
    for (unsigned test=0;test<sizeof lengths/sizeof lengths[0];++test) {
        size_t mlen=lengths[test];
        buffer pk[2],sk[2],sn[2],msg[2];
        unsigned char seed[48];
        for (int i=0;i<48;++i) seed[i]=(unsigned char)(i+test*19);
        ull pl[2]={0,0},sl[2]={0,0},nl[2]={0,0};
        for (int side=0;side<2;++side) {
            init(&pk[side],5824,test%32); init(&sk[side],7488,(test*3)%32);
            init(&sn[side],7474,(test*7)%32); init(&msg[side],mlen,(test*11)%32);
            for (size_t i=0;i<mlen;++i) data(&msg[side])[i]=(unsigned char)(i*13+test);
            assert(!a[side].seed(seed,48));
            assert(!a[side].keygen(data(&pk[side]),&pl[side],data(&sk[side]),&sl[side]));
            assert(pl[side]==5824 && sl[side]==7488);
            guards(&pk[side]); guards(&sk[side]);
        }
        exact(data(&pk[0]),data(&pk[1]),5824,"pk"); record(data(&pk[0]),5824);
        exact(data(&sk[0]),data(&sk[1]),7488,"sk"); record(data(&sk[0]),7488); states();
        unsigned char savedsk[2][7488];
        for (int side=0;side<2;++side) {
            memcpy(savedsk[side],data(&sk[side]),7488);
            assert(!a[side].sign(data(&sk[side]),7488,
                test==0?NULL:data(&msg[side]),mlen,data(&sn[side]),&nl[side]));
            assert(nl[side]==7474); guards(&sn[side]);
            exact(data(&sk[side]),savedsk[side],7488,"sign sk immutable");
            for (size_t i=0;i<mlen;++i) assert(data(&msg[side])[i]==(unsigned char)(i*13+test));
        }
        exact(data(&sn[0]),data(&sn[1]),7474,"signature"); record(data(&sn[0]),7474); states();
        for (int side=0;side<2;++side)
            for (int other=0;other<2;++other) {
                DRNG_ctx before=*a[side].state;
                assert(!a[side].verify(data(&pk[other]),5824,data(&sn[other]),7474,
                    test==0?NULL:data(&msg[other]),mlen));
                exact(a[side].state,&before,sizeof before,"verify DRNG unchanged");
                exact(data(&pk[other]),data(&pk[0]),5824,"verify pk immutable");
                exact(data(&sn[other]),data(&sn[0]),7474,"verify sig immutable");
                for (size_t i=0;i<mlen;++i) assert(data(&msg[other])[i]==(unsigned char)(i*13+test));
                ++cross_count;
            }
        states();
        failures(pk,sk,sn,msg,mlen);
        for (int side=0;side<2;++side) {
            guards(&pk[side]); guards(&sk[side]); guards(&sn[side]); guards(&msg[side]);
        }
    }
    assert(!fclose(transcript));
    printf("PASS 12 complete API cases; exact pk/sk/signature/lengths; %u cross-verifications; %u failures with unchanged DRNG and exact subsequent draws; %u full NTT comparisons; guards/input immutability/byte offsets\n",cross_count,failure_count,arithmetic_count);
    return 0;
}
