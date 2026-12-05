#define main parity_main
#include "api-parity.c"
#undef main

static void field(FILE *f, const void *p, U n) {
    record(f,&n,sizeof n);
    record(f,p,(size_t)n);
}
static uint64_t checksum(uint64_t h,const unsigned char *p,U n) {
    for(unsigned j=0;j<8;j++) { h^=(n>>(8*j))&255; h*=UINT64_C(1099511628211); }
    for(U j=0;j<n;j++) { h^=p[j]; h*=UINT64_C(1099511628211); }
    return h;
}
int main(int argc,char **argv) {
    assert(argc==3);
    API a[2]={load(argv[1]),load(argv[2])};
    FILE *f[2]={fopen("full-installed.bin","wb"),fopen("full-candidate.bin","wb")};
    assert(f[0] && f[1]);
    U np=a[0].pklen(),ns=a[0].sklen(),nt=a[0].siglen();
    assert(np==2170 && ns==64 && nt==2412);
    assert(np==a[1].pklen() && ns==a[1].sklen() && nt==a[1].siglen());
    for(unsigned c=0;c<30;c++) {
        unsigned char seed[48],message[56],next[64];
        unsigned char *pk[2],*sk[2],*sn[2];
        uint64_t h[2];
        for(unsigned j=0;j<48;j++) seed[j]=(unsigned char)(j+((uint64_t)c>>((j%8)*8)));
        for(unsigned j=0;j<56;j++) message[j]=(unsigned char)j;
        for(int j=0;j<2;j++) {
            pk[j]=calloc(np,1); sk[j]=calloc(ns,1); sn[j]=calloc(nt,1);
            assert(pk[j] && sk[j] && sn[j]);
            U lp=np,ls=ns,lt=nt;
            field(f[j],seed,48); field(f[j],message,56);
            assert(!a[j].seed(seed,48));
            record(f[j],a[j].state,sizeof(DRNG_ctx));
            assert(!a[j].keygen(pk[j],&lp,sk[j],&ls));
            assert(lp==np && ls==ns);
            field(f[j],pk[j],lp); field(f[j],sk[j],ls);
            record(f[j],a[j].state,sizeof(DRNG_ctx));
            assert(!a[j].sign(sk[j],ns,message,56,sn[j],&lt) && lt==nt);
            field(f[j],sn[j],lt); record(f[j],a[j].state,sizeof(DRNG_ctx));
            assert(!a[j].verify(pk[j],np,sn[j],nt,message,56));
            message[0]^=0x80;
            int rejection=a[j].verify(pk[j],np,sn[j],nt,message,56);
            assert(rejection==-1);
            record(f[j],&rejection,sizeof rejection);
            record(f[j],a[j].state,sizeof(DRNG_ctx));
            DRNG_ctx clone=*a[j].state;
            assert(!a[j].random(&clone,next,512)); field(f[j],next,64);
            h[j]=checksum(UINT64_C(14695981039346656037),pk[j],np);
            h[j]=checksum(h[j],message,56);
            h[j]=checksum(h[j],sn[j],nt);
            h[j]=checksum(h[j],NULL,0);
            message[0]^=0x80;
        }
        eq(pk[0],pk[1],np); eq(sk[0],sk[1],ns); eq(sn[0],sn[1],nt);
        assert(h[0]==h[1]);
        printf("%016llx\n",(unsigned long long)h[0]);
        for(int j=0;j<2;j++) { free(pk[j]);free(sk[j]);free(sn[j]); }
    }
    assert(!fclose(f[0]) && !fclose(f[1]));
}
