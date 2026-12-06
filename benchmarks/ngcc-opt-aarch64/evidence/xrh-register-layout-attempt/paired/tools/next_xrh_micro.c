#include <dlfcn.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
typedef void (*ref_fn)(int,int,void *);
typedef void (*asm_fn)(int,int,void *,const uint64_t *);
static uint64_t ns(clockid_t id) {
    struct timespec t; if(clock_gettime(id,&t)) abort();
    return (uint64_t)t.tv_sec*1000000000ULL+t.tv_nsec;
}
int main(int argc,char **argv) {
    if(argc!=5) return 2;
    void *r=dlopen(argv[1],RTLD_NOW|RTLD_LOCAL),*a=dlopen(argv[2],RTLD_NOW|RTLD_LOCAL);
    if(!r||!a) {fprintf(stderr,"%s\n",dlerror());return 3;}
    ref_fn ref=(ref_fn)dlsym(r,"XRH1280");
    asm_fn candidate=(asm_fn)dlsym(a,"pqf_xrh_screen");
    const uint64_t *rc=dlsym(r,"ROUND_CONSTANTS");
    if(!ref||!candidate||!rc) return 4;
    int first=atoi(argv[3]),last=atoi(argv[4]);
    puts("{\"records\":[");
    for(int batch=0;batch<30;batch++) for(int step=0;step<2;step++) {
        int side=(batch+step)%2;
        uint64_t state[20];
        for(int i=0;i<20;i++) state[i]=(uint64_t)i*0x123456789abcdefULL+batch;
        for(int i=0;i<256;i++) {
            if(side) candidate(first,last,state,rc);else ref(first,last,state);
        }
        uint64_t cpu=ns(CLOCK_PROCESS_CPUTIME_ID),wall=ns(CLOCK_MONOTONIC);
        for(int i=0;i<4096;i++) {
            if(side) candidate(first,last,state,rc);else ref(first,last,state);
        }
        uint64_t elapsed=ns(CLOCK_MONOTONIC)-wall,used=ns(CLOCK_PROCESS_CPUTIME_ID)-cpu;
        printf("%s{\"batch\":%d,\"side\":\"%s\",\"wall_ns\":%" PRIu64
               ",\"cpu_ns\":%" PRIu64 ",\"state0\":\"%016" PRIx64 "\"}",
               batch||step?",\n":"",batch,side?"candidate":"reference",elapsed,used,state[0]);
    }
    puts("\n]}");return 0;
}
