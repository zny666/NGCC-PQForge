/* NIIKE batch inversion: nine paired samples, exact output checks.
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
typedef void (*batch_fn)(void *, int);
typedef void (*encode_fn)(void *, const void *);
static int equal_outputs(const void *a, const void *b, unsigned len,
                         unsigned words, encode_fn enc[2], unsigned encoded_size)
{
    if (!memcmp(a,b,(size_t)len*words*sizeof(uint64_t))) return 1;
    if (!enc[0]||!enc[1]) return 0;
    unsigned char buf[2][128];
    for (unsigned j=0;j<len;j++) {
        enc[0](buf[0],(const uint64_t *)a+(size_t)j*words);
        enc[1](buf[1],(const uint64_t *)b+(size_t)j*words);
        if (memcmp(buf[0],buf[1],encoded_size)) return 0;
    }
    return 1;
}
static uint64_t now(clockid_t c)
{
    struct timespec t;
    if (clock_gettime(c,&t)) abort();
    return (uint64_t)t.tv_sec*UINT64_C(1000000000)+t.tv_nsec;
}
int main(int argc,char **argv)
{
    if (argc!=7 && argc!=8 && argc!=9) return 2;
    if (argc==9 && strcmp(argv[8],"canonical")) return 2;
#ifdef __APPLE__
    if (pthread_set_qos_class_self_np(QOS_CLASS_USER_INITIATED,0)) return 2;
#endif
    unsigned level=strtoul(argv[3],0,10), len=strtoul(argv[4],0,10);
    unsigned cases=strtoul(argv[5],0,10), words=level==128?10:18;
    if ((level!=128 && level!=256)||!len||len>1024||!cases||cases>1024) return 2;
    size_t size=(size_t)len*words*sizeof(uint64_t);
    uint64_t *input=calloc(cases,size),*out[2]={malloc(size),malloc(size)};
    if (!input||!out[0]||!out[1]) return 2;
    uint64_t state=UINT64_C(0x6e69696b656261);
    unsigned radix=level==128?52:57,n=words/2;
    for (size_t k=0;k<(size_t)len*words*cases;k++) {
        state^=state<<13;state^=state>>7;state^=state<<17;
        input[k]=state&((UINT64_C(1)<<radix)-1);
        if (k%n==n-1) input[k]&=(UINT64_C(1)<<(level==128?46:53))-1;
    }
    void *lib[2]={dlopen(argv[1],RTLD_NOW|RTLD_LOCAL),dlopen(argv[2],RTLD_NOW|RTLD_LOCAL)};
    if (!lib[0]||!lib[1]) return 2;
    batch_fn fn[2];
    encode_fn enc[2]={0};
    for (unsigned s=0;s<2;s++) {
        fn[s]=(batch_fn)dlsym(lib[s],argc>=8?argv[7]:"fp2_batched_inv");
        if (!fn[s]) return 2;
        if (argc==9 && !(enc[s]=(encode_fn)dlsym(lib[s],"fp2_encode"))) return 2;
    }
    /* Include a zero factor and boundary batch length in correctness cases. */
    for (unsigned k=0;k<cases;k++) {
        if (k==0) memset(input,0,words*sizeof(uint64_t));
        for (unsigned s=0;s<2;s++) {
            memcpy(out[s],input+(size_t)k*len*words,size);
            fn[s](out[s],len);
        }
        if (!equal_outputs(out[0],out[1],len,words,enc,level==128?64:128)) {
            fprintf(stderr,"case %u differs\n",k);return 3;
        }
    }
    uint64_t wall[2][9],cpu[2][9];
    for (unsigned j=0;j<9;j++) {
        for (unsigned order=0;order<2;order++) {
            unsigned s=(j+order)&1;
            uint64_t c=now(CLOCK_PROCESS_CPUTIME_ID),w=now(CLOCK_MONOTONIC_RAW);
            for (unsigned k=0;k<cases;k++) {
                memcpy(out[s],input+(size_t)k*len*words,size);
                fn[s](out[s],len);
            }
            wall[s][j]=now(CLOCK_MONOTONIC_RAW)-w;cpu[s][j]=now(CLOCK_PROCESS_CPUTIME_ID)-c;
        }
        if (!equal_outputs(out[0],out[1],len,words,enc,level==128?64:128)) return 3;
    }
    FILE *f=fopen(argv[6],"w");
    if (!f) return 4;
    fprintf(f,"{\"level\":%u,\"len\":%u,\"cases\":%u,\"samples_per_side\":9,\"validation\":\"pass\",\"includes_input_copy\":true",level,len,cases);
    fprintf(f,",\"output_check\":\"%s\"",argc==9?"canonical_fp2_encoding":"exact_limbs");
    for (unsigned clock=0;clock<2;clock++) {
        fprintf(f,",\"%s_batch_ns\":[",clock?"cpu":"wall");
        for (unsigned s=0;s<2;s++) {
            fprintf(f,"%s[",s?",":"");
            for (unsigned j=0;j<9;j++) fprintf(f,"%s%llu",j?",":"",(unsigned long long)(clock?cpu[s][j]:wall[s][j]));
            fprintf(f,"]");
        }
        fprintf(f,"]");
    }
    fprintf(f,"}\n");
    int status=fclose(f)?4:0;
    for (unsigned s=0;s<2;s++) {dlclose(lib[s]);free(out[s]);}
    free(input);
    return status;
}
