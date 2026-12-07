/* Bundled NIIKE curve operations: nine paired batches, exact limb parity.
 * SPDX-License-Identifier: Apache-2.0 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <dlfcn.h>
#ifdef __APPLE__
#include <pthread/qos.h>
#endif
typedef void (*dbl_fn)(void *,const void *,const void *,int);
typedef void (*add_fn)(void *,const void *,const void *,const void *,int);
typedef void (*both_fn)(void *,void *,const void *,const void *,const void *,const void *,int);
static uint64_t state=UINT64_C(0x6e69696b656563);
static uint64_t rng(void)
{
    state^=state<<13;state^=state>>7;state^=state<<17;return state;
}
static uint64_t tick(clockid_t c)
{
    struct timespec t;
    if (clock_gettime(c,&t)) abort();
    return (uint64_t)t.tv_sec*UINT64_C(1000000000)+t.tv_nsec;
}
static void invoke(void *fn,unsigned kind,unsigned char *arena,size_t bytes,
                   const unsigned *idx,int len)
{
    void *p[6];
    for (unsigned j=0;j<6;j++) p[j]=arena+idx[j]*bytes;
    if (kind==0) ((dbl_fn)fn)(p[0],p[2],p[5],len);
    else if (kind==1) ((add_fn)fn)(p[0],p[2],p[3],p[4],len);
    else ((both_fn)fn)(p[0],p[1],p[2],p[3],p[4],p[5],len);
}
int main(int argc,char **argv)
{
    if (argc!=7) return 2;
#ifdef __APPLE__
    if (pthread_set_qos_class_self_np(QOS_CLASS_USER_INITIATED,0)) return 2;
#endif
    unsigned level=strtoul(argv[3],0,10),len=strtoul(argv[4],0,10);
    unsigned n=level==128?5:9, cycle=level==128?13:14,radix=level==128?52:57;
    if ((level!=128&&level!=256)||!len||len>cycle) return 2;
    const char *names[]={"bundlexDBLv2","bundlexADD","bundlexDBLADD"};
    unsigned kind=0;
    while (kind<3&&strcmp(names[kind],argv[5])) kind++;
    if (kind==3) return 2;
    void *lib[2]={dlopen(argv[1],RTLD_NOW|RTLD_LOCAL),dlopen(argv[2],RTLD_NOW|RTLD_LOCAL)},*fn[2];
    for (unsigned s=0;s<2;s++) if (!lib[s]||!(fn[s]=dlsym(lib[s],argv[5]))) return 2;
    size_t point=(size_t)4*n*cycle*8,bytes=point*6;
    uint64_t *input=malloc(bytes);
    unsigned char *arena[2]={malloc(bytes),malloc(bytes)};
    if (!input||!arena[0]||!arena[1]) return 2;
    for (size_t j=0;j<bytes/8;j++) {
        input[j]=rng()&((UINT64_C(1)<<radix)-1);
        if (j%n==n-1) input[j]&=(UINT64_C(1)<<(level==128?46:53))-1;
    }
    unsigned checks=0;
    for (unsigned k=0;k<256;k++) {
        unsigned idx[6]={0,1,2,3,4,5};
        if (k==1) idx[0]=2;
        if (k==2) {idx[0]=2;idx[1]=3;}
        if (k==3) idx[0]=4;
        if (k>3) for (unsigned j=0;j<6;j++) idx[j]=rng()%6;
        for (unsigned s=0;s<2;s++) {
            memcpy(arena[s],input,bytes);
            invoke(fn[s],kind,arena[s],point,idx,len);
        }
        if (memcmp(arena[0],arena[1],bytes)) {fprintf(stderr,"alias case %u differs\n",k);return 3;}
        checks++;
    }
    unsigned idx[6]={0,1,2,3,4,5};
    uint64_t wall[2][9],cpu[2][9];
    for (unsigned j=0;j<9;j++) {
        for (unsigned order=0;order<2;order++) {
            unsigned s=(j+order)&1;
            memcpy(arena[s],input,bytes);
            uint64_t c=tick(CLOCK_PROCESS_CPUTIME_ID),w=tick(CLOCK_MONOTONIC_RAW);
            for (unsigned k=0;k<4096;k++) invoke(fn[s],kind,arena[s],point,idx,len);
            wall[s][j]=tick(CLOCK_MONOTONIC_RAW)-w;cpu[s][j]=tick(CLOCK_PROCESS_CPUTIME_ID)-c;
        }
        if (memcmp(arena[0],arena[1],bytes)) return 3;
    }
    FILE *f=fopen(argv[6],"w");if (!f) return 4;
    fprintf(f,"{\"level\":%u,\"len\":%u,\"component\":\"%s\",\"validation\":\"pass\","
              "\"alias_checks\":%u,\"samples_per_side\":9,\"calls_per_sample\":4096",level,len,argv[5],checks);
    for (unsigned clock=0;clock<2;clock++) {
        fprintf(f,",\"%s_batch_ns\":[",clock?"cpu":"wall");
        for (unsigned s=0;s<2;s++) {
            fprintf(f,"%s[",s?",":"");
            for (unsigned j=0;j<9;j++) fprintf(f,"%s%llu",j?",":"",(unsigned long long)(clock?cpu[s][j]:wall[s][j]));
            fprintf(f,"]");
        }
        fprintf(f,"]");
    }
    fprintf(f,"}\n");int status=fclose(f)?4:0;
    free(input);for (unsigned s=0;s<2;s++) {free(arena[s]);dlclose(lib[s]);}
    return status;
}
