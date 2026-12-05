#include <assert.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#define Q 15361
#define N 256
typedef struct {
    void *h;
    void (*init)(void);
    uint16_t (*mul)(uint16_t,uint16_t);
    void (*fwd)(uint16_t *);
    void (*inv)(uint16_t *);
    void (*point)(const uint16_t *,const uint16_t *,uint16_t *);
} mod;
static mod load(char *p) {
    mod m={0};m.h=dlopen(p,RTLD_NOW|RTLD_LOCAL);assert(m.h);
#define GET(f,s) m.f=dlsym(m.h,s);assert(m.f)
    GET(init,"s256_ntt_ref_init");GET(mul,"s256_ntt_ref_fqmul");
    GET(fwd,"s256_ntt_ref");GET(inv,"s256_invntt_tomont_ref");
    GET(point,"s256_pointwise_ref");m.init();return m;
}
static uint32_t state=0x6e747431;
static uint32_t rng(void) {state^=state<<13;state^=state>>17;state^=state<<5;return state;}
static int inverse(int a) {
    int t=0,nt=1,r=Q,nr=a%Q;
    while(nr) {int q=r/nr,x=t-q*nt;t=nt;nt=x;x=r-q*nr;r=nr;nr=x;}
    assert(r==1);return t<0?t+Q:t;
}
static int powq(int a,int e) {int r=1;while(e--){r=(int)((int64_t)r*a%Q);}return r;}
static unsigned rev(unsigned a) {unsigned b=0;for(int i=0;i<8;i++){b=(b<<1)|(a&1);a>>=1;}return b;}
typedef struct {uint16_t pre[16],v[N],post[16];} guarded;
static guarded make(void) {guarded g;memset(&g,0xa5,sizeof g);return g;}
static void guard(guarded *g) {for(int i=0;i<16;i++)assert(g->pre[i]==0xa5a5 && g->post[i]==0xa5a5);}
int main(int argc,char **argv) {
    assert(argc==3);mod m[2]={load(argv[1]),load(argv[2])};int ri=inverse(65536);
    unsigned long pairs=0;
    const uint16_t edges[]={0,1,2,15360,15361,15362,30721,30722,32767,32768,46082,61443,65534,65535};
    for(unsigned a=0;a<65536;a++)for(unsigned j=0;j<sizeof edges/sizeof *edges;j++) {
        unsigned b=edges[j];uint16_t want=(uint16_t)((uint64_t)a*b*ri%Q);
        for(int s=0;s<2;s++){assert(m[s].mul(a,b)==want);assert(m[s].mul(b,a)==want);}pairs+=2;
    }
    for(int i=0;i<1000000;i++) {
        uint16_t a=rng(),b=rng(),want=(uint16_t)((uint64_t)a*b*ri%Q);
        for(int s=0;s<2;s++)assert(m[s].mul(a,b)==want);pairs++;
    }
    int root=0;
    for(int r=2;r<Q;r++)if(powq(r,256)==Q-1){root=r;break;}
    assert(root && powq(root,512)==1);
    for(int c=0;c<64;c++) {
        uint16_t a[N],b[N],want[N];int64_t accum[N]={0};
        for(int i=0;i<N;i++){a[i]=c==0?0:c==1?Q-1:c==2?(i==0):rng()%Q;b[i]=c<3?Q-1:rng()%Q;}
        for(int k=0;k<N;k++) {
            for(int i=0;i<=k;i++)accum[k]+=(int64_t)a[i]*b[k-i];
            for(int i=k+1;i<N;i++)accum[k]-=(int64_t)a[i]*b[N+k-i];
            int64_t r=accum[k]%Q;want[k]=(uint16_t)(r<0?r+Q:r);
        }
        for(int s=0;s<2;s++) {
            guarded x=make(),y=make(),z=make();memcpy(x.v,a,sizeof a);memcpy(y.v,b,sizeof b);
            m[s].fwd(x.v);m[s].fwd(y.v);
            for(int k=0;k<N;k++) {
                int r=powq(root,2*(int)rev(k)+1),power=1;int64_t value=0;
                for(int i=0;i<N;i++){value+=(int64_t)a[i]*power;power=(int)((int64_t)power*r%Q);}
                assert(x.v[k]==value%Q);
            }
            m[s].point(x.v,y.v,z.v);
            guarded alias=make();memcpy(alias.v,x.v,sizeof x.v);m[s].point(alias.v,y.v,alias.v);
            assert(!memcmp(alias.v,z.v,sizeof z.v));guard(&alias);
            memcpy(alias.v,y.v,sizeof y.v);m[s].point(x.v,alias.v,alias.v);
            assert(!memcmp(alias.v,z.v,sizeof z.v));guard(&alias);
            m[s].inv(z.v);assert(!memcmp(z.v,want,sizeof want));
            m[s].inv(x.v);for(int i=0;i<N;i++)assert(x.v[i]==(uint32_t)a[i]*65536%Q);
            guard(&x);guard(&y);guard(&z);
        }
    }
    puts("PASS operand_pairs=2835008 both_modules=2 DFT_cases=128 convolution_cases=128 roundtrip_cases=128 exact_alias_checks=256 guards=PASS");
    printf("actual_operand_pairs=%lu inverse=%d root=%d\n",pairs,ri,root);
}
