#include <dlfcn.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
typedef void (*compress_fn)(uint64_t *,const uint64_t *,const uint8_t *);
static uint64_t ns(clockid_t id) {
    struct timespec t;if(clock_gettime(id,&t))abort();
    return (uint64_t)t.tv_sec*1000000000ULL+t.tv_nsec;
}
int main(int argc,char **argv) {
    if(argc!=3)return 2;
    void *r=dlopen(argv[1],RTLD_NOW|RTLD_LOCAL),*a=dlopen(argv[2],RTLD_NOW|RTLD_LOCAL);
    if(!r||!a){fprintf(stderr,"%s\n",dlerror());return 3;}
    compress_fn ref=(compress_fn)dlsym(r,"wchain_v2_compress_c");
    compress_fn candidate=(compress_fn)dlsym(a,"pqf_wchain_v2_neon");
    if(!ref||!candidate)return 4;
    puts("{\"records\":[");
    for(int batch=0;batch<90;batch++)for(int step=0;step<2;step++){
        int side=(batch+step)%2;
        compress_fn f=side?candidate:ref;
        uint64_t state[18];uint8_t block[288];
        for(int i=0;i<18;i++)state[i]=(uint64_t)i*0x123456789abcdefULL+batch;
        for(int i=0;i<288;i++)block[i]=(uint8_t)(i*37+batch);
        for(int i=0;i<256;i++)f(state,state,block);
        uint64_t cpu=ns(CLOCK_PROCESS_CPUTIME_ID),wall=ns(CLOCK_MONOTONIC);
        for(int i=0;i<4096;i++)f(state,state,block);
        uint64_t elapsed=ns(CLOCK_MONOTONIC)-wall,used=ns(CLOCK_PROCESS_CPUTIME_ID)-cpu;
        uint64_t checksum=0;for(int i=0;i<18;i++)checksum^=state[i];
        printf("%s{\"batch\":%d,\"side\":\"%s\",\"wall_ns\":%"PRIu64
               ",\"cpu_ns\":%"PRIu64",\"checksum\":\"%016"PRIx64"\"}",
               batch||step?",\n":"",batch,side?"candidate":"reference",elapsed,used,checksum);
    }
    puts("\n]}");return 0;
}
