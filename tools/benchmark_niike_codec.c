/* NIIKE field codecs: bytewise parity and nine paired timing samples.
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
enum { CASES=1024, SAMPLES=9, REPEATS=64 };
typedef void (*encode_fn)(void *, const void *);
typedef uint32_t (*decode_fn)(void *, const void *);
static uint64_t tick(clockid_t c)
{
    struct timespec t;
    if (clock_gettime(c,&t)) abort();
    return (uint64_t)t.tv_sec*UINT64_C(1000000000)+t.tv_nsec;
}
static uint64_t state=UINT64_C(0x6e69696b65636f);
static uint64_t rng(void)
{
    state^=state<<13; state^=state>>7; state^=state<<17; return state;
}
int main(int argc,char **argv)
{
    if (argc!=5) return 2;
#ifdef __APPLE__
    if (pthread_set_qos_class_self_np(QOS_CLASS_USER_INITIATED,0)) return 2;
#endif
    unsigned level=strtoul(argv[3],0,10);
    if (level!=128 && level!=256) return 2;
    unsigned n=level==128?5:9, radix=level==128?52:57;
    unsigned size=level==128?32:64;
    uint64_t fields[CASES][9]={0}, decoded[2][CASES][9]={0};
    unsigned char input[CASES][64]={0}, encoded[2][CASES][64]={0};
    uint32_t valid[2][CASES];
    void *lib[2]={dlopen(argv[1],RTLD_NOW|RTLD_LOCAL),dlopen(argv[2],RTLD_NOW|RTLD_LOCAL)};
    encode_fn enc[2]; decode_fn dec[2];
    for (unsigned s=0;s<2;s++) {
        if (!lib[s]) return 2;
        enc[s]=(encode_fn)dlsym(lib[s],"fp_encode");
        dec[s]=(decode_fn)dlsym(lib[s],"fp_decode");
        if (!enc[s]||!dec[s]) return 2;
    }
    for (unsigned k=0;k<CASES;k++) {
        for (unsigned j=0;j<n;j++) {
            fields[k][j]=rng()&((UINT64_C(1)<<radix)-1);
            if (j==n-1) fields[k][j]&=(UINT64_C(1)<<(level==128?47:54))-1;
        }
        for (unsigned j=0;j<size;j++) input[k][j]=(unsigned char)rng();
    }
    /* Zero, all-one encodings and every single-bit input. */
    memset(fields[0],0,sizeof fields[0]); memset(input[0],0,sizeof input[0]);
    memset(input[1],255,size);
    for (unsigned bit=0;bit<size*8;bit++) {
        memset(input[2+bit],0,size); input[2+bit][bit/8]=1u<<(bit%8);
    }
    for (unsigned k=0;k<CASES;k++) {
        for (unsigned s=0;s<2;s++) {
            enc[s](encoded[s][k],fields[k]);
            valid[s][k]=dec[s](decoded[s][k],input[k]);
        }
        if (memcmp(encoded[0][k],encoded[1][k],size) ||
            memcmp(decoded[0][k],decoded[1][k],n*8) || valid[0][k]!=valid[1][k]) return 3;
    }
    /* Preserve the submitted codec behavior even under shifted overlap. */
    unsigned alias_checks=0;
    for (unsigned kind=0;kind<2;kind++) for (unsigned d=0;d<=16;d++)
        for (unsigned a=0;a<=16;a++) {
            unsigned char arena[2][160];
            uint32_t masks[2]={0};
            for (unsigned s=0;s<2;s++) {
                memset(arena[s],0x5a,sizeof arena[s]);
                memcpy(arena[s]+a*4,kind?(const void *)input[17]:(const void *)fields[17],kind?size:n*8);
                if (kind) masks[s]=dec[s](arena[s]+d*4,arena[s]+a*4);
                else enc[s](arena[s]+d*4,arena[s]+a*4);
            }
            if (memcmp(arena[0],arena[1],sizeof arena[0])||masks[0]!=masks[1]) return 3;
            alias_checks++;
        }
    uint64_t wall[2][2][SAMPLES],cpu[2][2][SAMPLES];
    for (unsigned kind=0;kind<2;kind++) for (unsigned sample=0;sample<SAMPLES;sample++) {
        for (unsigned order=0;order<2;order++) {
            unsigned s=(sample+order)&1;
            uint64_t c=tick(CLOCK_PROCESS_CPUTIME_ID),w=tick(CLOCK_MONOTONIC_RAW);
            for (unsigned rep=0;rep<REPEATS;rep++) for (unsigned k=0;k<CASES;k++) {
                if (kind) valid[s][k]=dec[s](decoded[s][k],input[k]);
                else enc[s](encoded[s][k],fields[k]);
            }
            wall[kind][s][sample]=tick(CLOCK_MONOTONIC_RAW)-w;
            cpu[kind][s][sample]=tick(CLOCK_PROCESS_CPUTIME_ID)-c;
        }
        if (memcmp(encoded[0],encoded[1],sizeof encoded[0]) ||
            memcmp(decoded[0],decoded[1],sizeof decoded[0]) ||
            memcmp(valid[0],valid[1],sizeof valid[0])) return 3;
    }
    FILE *f=fopen(argv[4],"w");
    if (!f) return 4;
    fprintf(f,"{\"level\":%u,\"validation\":\"pass\",\"cases\":1024,\"alias_checks\":%u,"
              "\"samples_per_side\":9,\"calls_per_sample\":65536,\"operations\":{",level,alias_checks);
    for (unsigned kind=0;kind<2;kind++) {
        fprintf(f,"%s\"fp_%s\":{",kind?",":"",kind?"decode":"encode");
        for (unsigned clock=0;clock<2;clock++) {
            fprintf(f,"%s\"%s_batch_ns\":[",clock?",":"",clock?"cpu":"wall");
            for (unsigned s=0;s<2;s++) {
                fprintf(f,"%s[",s?",":"");
                for (unsigned j=0;j<SAMPLES;j++) fprintf(f,"%s%llu",j?",":"",(unsigned long long)(clock?cpu[kind][s][j]:wall[kind][s][j]));
                fprintf(f,"]");
            }
            fprintf(f,"]");
        }
        fprintf(f,"}");
    }
    fprintf(f,"}}\n");
    int status=fclose(f)?4:0;
    for (unsigned s=0;s<2;s++) dlclose(lib[s]);
    return status;
}
