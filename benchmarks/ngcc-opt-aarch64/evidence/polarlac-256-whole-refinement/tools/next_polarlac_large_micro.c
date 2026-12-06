/* Independent exact int16 model and protected allocation edges for N=512/1024. */
#include <assert.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <time.h>
#include <unistd.h>
extern void pqf_polarlac_ntt(int16_t *);
extern void pqf_polarlac_intt(int16_t *);
typedef void (*transform_fn)(int16_t *);
static uint32_t state=0x9c425713;
static uint32_t random_word(void) {
    state^=state<<13;state^=state>>17;state^=state<<5;return state;
}
static int16_t wrap(int64_t x) {
    uint32_t u=(uint32_t)x&65535;
    return (int16_t)(u<32768?(int32_t)u:(int32_t)u-65536);
}
static int16_t product(int16_t a,int16_t b) {
    int64_t p=(int32_t)a*(int32_t)b,u=wrap(p*QINV),v=p-Q*u;
    assert(v%65536==0);return wrap(v/65536);
}
static int16_t root(unsigned k) {
    unsigned e=0,v=ROOTFACTOR;
    for(unsigned i=0;i<7;++i){e=2*e+(k&1);k>>=1;}
    for(unsigned i=0;i<e;++i)v=v*GENERATOR%Q;
    return (int16_t)v;
}
static void oracle(int16_t *a,unsigned inv) {
    unsigned k=inv?0:1;
    for(unsigned stage=0;stage<7;++stage){
        unsigned len=inv?MINLEN<<stage:(N/2)>>stage;
        for(unsigned start=0;start<N;start+=2*len){
            int16_t z=inv?Q-root(127-k++):root(k++);
            for(unsigned j=start;j<start+len;++j){
                int16_t lo=a[j],hi=a[j+len];
                if(inv){a[j]=wrap((int32_t)lo+hi);a[j+len]=product(z,wrap((int32_t)lo-hi));}
                else{int16_t t=product(z,hi);a[j]=wrap((int32_t)lo+t);a[j+len]=wrap((int32_t)lo-t);}
            }
        }
    }
    assert(k==(inv?127:128));
    if(inv)for(unsigned j=0;j<N;++j)a[j]=product(a[j],SCALE);
}
static void check(transform_fn ref[2],transform_fn cand[2]) {
    int16_t storage[N+32],expected[N],reference[N];
    const int16_t edges[]={-32768,-32767,-769,-257,-256,-1,0,1,256,257,769,32766,32767};
    unsigned checks=0;
    for(unsigned inv=0;inv<2;++inv)for(unsigned off=0;off<8;++off)for(unsigned c=0;c<512+N;++c){
        for(unsigned j=0;j<N+32;++j)storage[j]=12345;
        int16_t *a=storage+8+off;
        for(unsigned j=0;j<N;++j)a[j]=c<13?edges[c]:wrap(random_word());
        if(c>=512){memset(a,0,2*N);a[c-512]=(c&1)?-32768:1;}
        memcpy(expected,a,2*N);memcpy(reference,a,2*N);
        oracle(expected,inv);ref[inv](reference);cand[inv](a);
        assert(!memcmp(a,expected,2*N)&&!memcmp(reference,expected,2*N));
        for(unsigned j=0;j<8+off;++j)assert(storage[j]==12345);
        for(unsigned j=N+8+off;j<N+32;++j)assert(storage[j]==12345);
        ++checks;
    }
    long page=sysconf(_SC_PAGESIZE);assert(page>=2*N);
    char *m=mmap(NULL,3*page,PROT_NONE,MAP_PRIVATE|MAP_ANON,-1,0);assert(m!=MAP_FAILED);
    assert(!mprotect(m+page,page,PROT_READ|PROT_WRITE));
    for(unsigned inv=0;inv<2;++inv)for(unsigned end=0;end<2;++end){
        int16_t *a=(int16_t *)(m+page+(end?page-2*N:0));
        for(unsigned j=0;j<N;++j)a[j]=wrap(random_word());
        memcpy(expected,a,2*N);oracle(expected,inv);cand[inv](a);
        assert(!memcmp(a,expected,2*N));++checks;
    }
    assert(!munmap(m,3*page));
    printf("{\"status\":\"PASS\",\"checks\":%u,\"basis_per_direction\":%u,\"offsets\":8,\"page_boundaries\":4}\n",checks,N);
}
static uint64_t now(clockid_t id) {
    struct timespec t;assert(!clock_gettime(id,&t));return(uint64_t)t.tv_sec*1000000000+t.tv_nsec;
}
static int16_t bank[1024][N];
static void fill(unsigned seed) {
    state=seed;
    for(unsigned i=0;i<1024;++i)for(unsigned j=0;j<N;++j)bank[i][j]=wrap(random_word()%(2*Q-1)-(Q-1));
}
int main(int argc,char **argv) {
    assert(argc==3||argc==4);void *lib=dlopen(argv[1],RTLD_LOCAL|RTLD_NOW);
    if(!lib){fprintf(stderr,"%s\n",dlerror());return 1;}
    transform_fn ref[2]={dlsym(lib,"mq_poly_ntt"),dlsym(lib,"mq_poly_intt")};
    transform_fn cand[2]={pqf_polarlac_ntt,pqf_polarlac_intt};
    if(argc==4){void *d=dlopen(argv[3],RTLD_LOCAL|RTLD_NOW);assert(d);
        cand[0]=dlsym(d,"mq_poly_ntt");cand[1]=dlsym(d,"mq_poly_intt");}
    assert(ref[0]&&ref[1]&&cand[0]&&cand[1]);
    if(!strcmp(argv[2],"check")){check(ref,cand);return 0;}
    printf("{\"records\":[");unsigned record=0;
    for(unsigned batch=0;batch<90;++batch)for(unsigned inv=0;inv<2;++inv)for(unsigned order=0;order<2;++order){
        unsigned side=(batch+order)%2;transform_fn fn=side?cand[inv]:ref[inv];
        fill(0x731cd984+batch*97+inv);fn(bank[0]);fill(0x731cd984+batch*97+inv);
        uint64_t c=now(CLOCK_THREAD_CPUTIME_ID),w=now(CLOCK_MONOTONIC);
        for(unsigned i=0;i<1024;++i)fn(bank[i]);
        w=now(CLOCK_MONOTONIC)-w;c=now(CLOCK_THREAD_CPUTIME_ID)-c;
        uint64_t sum=1469598103934665603ULL;
        for(unsigned i=0;i<1024;++i)for(unsigned j=0;j<N;++j)sum=(sum^(uint16_t)bank[i][j])*1099511628211ULL;
        printf("%s{\"batch\":%u,\"inverse\":%u,\"side\":\"%s\",\"wall_ns\":%llu,\"cpu_ns\":%llu,\"checksum\":\"%016llx\"}",
            record++?",":"",batch,inv,side?"candidate":"reference",(unsigned long long)w,(unsigned long long)c,(unsigned long long)sum);
    }
    puts("]}");assert(!dlclose(lib));return 0;
}
