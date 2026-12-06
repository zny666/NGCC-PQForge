#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <dlfcn.h>
#include <time.h>
typedef void (*row_t)(uint32_t*,const uint32_t*,size_t,uint32_t,const uint32_t*,const uint32_t*,uint32_t,unsigned);
static uint64_t ns(clockid_t c){struct timespec t;if(clock_gettime(c,&t))abort();return (uint64_t)t.tv_sec*1000000000+t.tv_nsec;}
static void measure(row_t fn,const uint32_t *exp,const uint32_t *log,int batch,const char *side,int comma){
    uint32_t a[285],b[285];uint32_t state=1+(uint32_t)batch;
    for(unsigned i=0;i<285;i++){state=state*1664525+1013904223;a[i]=state&262143;state=state*1664525+1013904223;b[i]=state&262143;}
    const unsigned rows=16385;uint64_t cpu=ns(CLOCK_THREAD_CPUTIME_ID),wall=ns(CLOCK_MONOTONIC_RAW);
    for(unsigned i=0;i<rows;i++)fn(a,b,285,log[234567],exp,log,262143,18);
    wall=ns(CLOCK_MONOTONIC_RAW)-wall;cpu=ns(CLOCK_THREAD_CPUTIME_ID)-cpu;
    uint64_t checksum=0;for(unsigned i=0;i<285;i++)checksum=checksum*131+a[i];
    printf("%s{\"batch\":%d,\"side\":\"%s\",\"rows\":%u,\"wall_ns\":%llu,\"cpu_ns\":%llu,\"checksum\":\"%016llx\"}",comma?",":"",batch,side,rows,(unsigned long long)wall,(unsigned long long)cpu,(unsigned long long)checksum);
}
int main(int argc,char **argv){
    if(argc!=4)return 2;void *base=dlopen(argv[1],RTLD_NOW|RTLD_LOCAL),*r=dlopen(argv[2],RTLD_NOW|RTLD_LOCAL),*c=dlopen(argv[3],RTLD_NOW|RTLD_LOCAL);
    if(!base||!r||!c)return 3;int (*init)(int)=dlsym(base,"gf_init");if(!init||init(18)!=18)return 4;
    const uint32_t **ep=dlsym(base,"gf_exp"),**lp=dlsym(base,"gf_log");row_t f=dlsym(r,"pqf_qctm_row"),g=dlsym(c,"pqf_qctm_row");
    if(!ep||!lp||!f||!g)return 5;printf("{\"records\":[");
    for(int i=0;i<30;i++){if(i%2){measure(g,*ep,*lp,i,"candidate",i!=0);measure(f,*ep,*lp,i,"reference",1);}else{measure(f,*ep,*lp,i,"reference",i!=0);measure(g,*ep,*lp,i,"candidate",1);}}
    puts("]}");return 0;
}
