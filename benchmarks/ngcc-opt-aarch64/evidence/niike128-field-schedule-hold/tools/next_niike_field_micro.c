#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <dlfcn.h>
#include <time.h>
typedef void (*mul_t)(uint64_t*,const uint64_t*,const uint64_t*);
static uint64_t ns(clockid_t c) {
    struct timespec t;
    if(clock_gettime(c,&t))abort();
    return (uint64_t)t.tv_sec*1000000000+(uint64_t)t.tv_nsec;
}
static void measure(mul_t fn,int batch,const char *side,int comma) {
    uint64_t a[5]={12345,67890,123456,789012,0x100000000000};
    const uint64_t b[5]={0xc4d86fc6efff7,0x42a9f26f65995,0x8d21a078008f6,0xc1ba3edd76014,0x33d1c0debdc0};
    const unsigned iterations=65536;
    uint64_t cpu=ns(CLOCK_THREAD_CPUTIME_ID),wall=ns(CLOCK_MONOTONIC_RAW);
    for(unsigned i=0;i<iterations;i++)fn(a,a,b);
    wall=ns(CLOCK_MONOTONIC_RAW)-wall;cpu=ns(CLOCK_THREAD_CPUTIME_ID)-cpu;
    uint64_t checksum=0;
    for(unsigned i=0;i<5;i++)checksum=(checksum*131)^a[i];
    printf("%s{\"batch\":%d,\"side\":\"%s\",\"iterations\":%u,\"wall_ns\":%llu,\"cpu_ns\":%llu,\"checksum\":\"%016llx\"}",
        comma?",":"",batch,side,iterations,(unsigned long long)wall,(unsigned long long)cpu,(unsigned long long)checksum);
}
int main(int argc,char **argv) {
    if(argc!=3)return 2;
    void *a=dlopen(argv[1],RTLD_NOW|RTLD_LOCAL),*b=dlopen(argv[2],RTLD_NOW|RTLD_LOCAL);
    if(!a||!b)return 3;
    mul_t f=dlsym(a,"pqf_niike128_mul"),g=dlsym(b,"pqf_niike128_mul");
    if(!f||!g)return 4;
    printf("{\"records\":[");
    for(int batch=0;batch<30;batch++){
        if(batch%2){measure(g,batch,"candidate",batch!=0);measure(f,batch,"reference",1);}
        else {measure(f,batch,"reference",batch!=0);measure(g,batch,"candidate",1);}
    }
    puts("]}");return 0;
}
