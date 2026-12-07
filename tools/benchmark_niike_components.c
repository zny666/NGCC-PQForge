/* Paired NIIKE arithmetic components. Fixed nine batches per side.
 * SPDX-License-Identifier: Apache-2.0
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <dlfcn.h>
#ifdef __APPLE__
#include <pthread/qos.h>
#endif

enum { CASES = 1024, SAMPLES = 9, MAX_WORDS = 18 };
typedef void (*binary_fn)(void *, const void *, const void *);
typedef void (*unary_fn)(void *, const void *);
typedef void (*inplace_fn)(void *);
typedef void (*select_fn)(void *, const void *, const void *, uint32_t);
typedef void (*swap_fn)(void *, void *, uint64_t);
static void *fn[2];
static unsigned words, mode;
static uint64_t a[CASES][MAX_WORDS], b[CASES][MAX_WORDS], out[2][CASES][MAX_WORDS];
static uint64_t swapped[2][MAX_WORDS];
static volatile uint64_t checksum;
static uint64_t state = UINT64_C(0x6e69696b653132);
static uint64_t rng(void)
{
    state ^= state << 13; state ^= state >> 7; state ^= state << 17;
    return state;
}
static uint64_t now(clockid_t clock)
{
    struct timespec t;
    if (clock_gettime(clock, &t)) abort();
    return (uint64_t)t.tv_sec * UINT64_C(1000000000) + t.tv_nsec;
}
static void invoke(unsigned s, uint64_t *d, const uint64_t *x,
                   const uint64_t *y, unsigned k)
{
    if (mode == 0) ((binary_fn)fn[s])(d,x,y);
    else if (mode == 1) ((unary_fn)fn[s])(d,x);
    else if (mode == 2) {
        memmove(d,x,words*sizeof(uint64_t));
        ((inplace_fn)fn[s])(d);
    } else if (mode == 3) ((select_fn)fn[s])(d,x,y,0u-(k&1));
    else {
        uint64_t t[MAX_WORDS];
        memmove(d,x,words*sizeof(uint64_t));
        memcpy(t,y,words*sizeof(uint64_t));
        ((swap_fn)fn[s])(d,t,UINT64_C(0)-(k&1));
        memcpy(swapped[s],t,words*sizeof(uint64_t));
    }
}
int main(int argc, char **argv)
{
    if (argc != 6) {
        fprintf(stderr,"usage: %s reference.so component.dylib 128|256 operation output.json\n",argv[0]);
        return 2;
    }
#ifdef __APPLE__
    if (pthread_set_qos_class_self_np(QOS_CLASS_USER_INITIATED,0)) return 2;
#endif
    unsigned level = strtoul(argv[3],NULL,10);
    if (level != 128 && level != 256) return 2;
    unsigned n=level==128?5:9, radix=level==128?52:57;
    const uint64_t p128[5]={UINT64_C(0xc4d86fc6efff7),UINT64_C(0x42a9f26f65995),
        UINT64_C(0x8d21a078008f6),UINT64_C(0xc1ba3edd76014),UINT64_C(0x53d1c0debdc0)};
    const uint64_t p256[9]={UINT64_C(0x1c166dc811b8e3f),UINT64_C(0xe28e95044cb023),
        UINT64_C(0x6cc6e6baff9160),UINT64_C(0x9f2100e432739c),UINT64_C(0x1d6d03b744ca418),
        UINT64_C(0x165ec7cdf0d9309),UINT64_C(0x1ba15fbeed8e99e),UINT64_C(0xc7438889b8692b),
        UINT64_C(0x62af377936addf)};
    const uint64_t *p=level==128?p128:p256;
    const char *op=argv[4];
    words=strncmp(op,"fp2_",4)==0?2*n:n;
    if (strstr(op,"_inv") || strstr(op,"_sqrt")) mode=2;
    else if (strstr(op,"_select")) mode=3;
    else if (strstr(op,"_swap")) mode=4;
    else if (strstr(op,"_sqr") || strstr(op,"_neg") || strstr(op,"_copy")
             || strstr(op,"_exp3div4")) mode=1;
    else mode=0;
    void *handles[2]={dlopen(argv[1],RTLD_NOW|RTLD_LOCAL),dlopen(argv[2],RTLD_NOW|RTLD_LOCAL)};
    if (!handles[0] || !handles[1]) { fprintf(stderr,"%s\n",dlerror()); return 2; }
    for (unsigned s=0;s<2;s++) if (!(fn[s]=dlsym(handles[s],op))) return 2;
    uint64_t mask=(UINT64_C(1)<<radix)-1;
    for (unsigned k=0;k<CASES;k++) for (unsigned j=0;j<words;j++) {
        a[k][j]=rng() & mask; b[k][j]=rng() & mask;
        if (j%n==n-1) { a[k][j]%=p[n-1]; b[k][j]%=p[n-1]; }
    }
    memset(a[0],0,sizeof a[0]); memset(b[0],0,sizeof b[0]);
    memset(a[1],0,sizeof a[1]); a[1][0]=1;
    for (unsigned group=0;group<words/n;group++) {
        for (unsigned j=0;j<n;j++) {
            a[2][group*n+j]=p[j]; a[3][group*n+j]=2*p[j];
        }
        a[2][group*n]--; a[3][group*n]--;
        for (unsigned j=0;j<n-1;j++) {
            a[3][group*n+j+1]+=a[3][group*n+j]>>radix;
            a[3][group*n+j]&=mask;
        }
    }
    /* Every component is checked independently before any whole protocol run. */
    for (unsigned k=0;k<CASES;k++) {
        for (unsigned s=0;s<2;s++) invoke(s,out[s][k],a[k],b[k],k);
        if (memcmp(out[0][k],out[1][k],words*sizeof(uint64_t))) {
            fprintf(stderr,"%s differs, case %u\n",op,k); return 3;
        }
        if (mode == 4 && memcmp(swapped[0],swapped[1],words*sizeof(uint64_t)))
            return 3;
        for (unsigned alias=0;alias<3;alias++) {
            uint64_t x[2][MAX_WORDS],y[2][MAX_WORDS];
            for (unsigned s=0;s<2;s++) {
                memcpy(x[s],a[k],sizeof x[s]); memcpy(y[s],b[k],sizeof y[s]);
                if (alias==0) invoke(s,x[s],x[s],y[s],k);
                else if (alias==1) invoke(s,y[s],x[s],y[s],k);
                else invoke(s,x[s],x[s],x[s],k);
            }
            if (memcmp(x[0],x[1],sizeof x[0]) || memcmp(y[0],y[1],sizeof y[0])) {
                fprintf(stderr,"%s alias differs, case %u mode %u\n",op,k,alias); return 3;
            }
            if (mode == 4 && memcmp(swapped[0],swapped[1],words*sizeof(uint64_t)))
                return 3;
        }
    }
    unsigned repeats=mode==2 || strstr(op,"_exp3div4")?1:64;
    uint64_t wall[2][SAMPLES],cpu[2][SAMPLES];
    for (unsigned sample=0;sample<SAMPLES;sample++) {
        for (unsigned order=0;order<2;order++) {
            unsigned s=(sample+order)&1;
            uint64_t c=now(CLOCK_PROCESS_CPUTIME_ID),w=now(CLOCK_MONOTONIC_RAW);
            for (unsigned rep=0;rep<repeats;rep++) for (unsigned k=0;k<CASES;k++)
                invoke(s,out[s][k],a[k],b[k],k);
            wall[s][sample]=now(CLOCK_MONOTONIC_RAW)-w;
            cpu[s][sample]=now(CLOCK_PROCESS_CPUTIME_ID)-c;
            checksum^=out[s][sample][0];
        }
        if (memcmp(out[0],out[1],sizeof out[0])) return 3;
    }
    FILE *f=fopen(argv[5],"w");
    if (!f) return 4;
    fprintf(f,"{\"parameter\":\"NIIKE-lv%u\",\"component\":\"%s\",\"validation\":\"pass\","
              "\"cases\":1024,\"samples_per_side\":9,\"exact_alias_checks\":3072,"
              "\"calls_per_sample\":%u,\"qos\":\"QOS_CLASS_USER_INITIATED\","
              "\"seed\":\"0x6e69696b653132\",\"wall_batch_ns\":[",level,op,CASES*repeats);
    for (unsigned s=0;s<2;s++) {
        fprintf(f,"%s[",s?",":"");
        for (unsigned j=0;j<SAMPLES;j++) fprintf(f,"%s%llu",j?",":"",(unsigned long long)wall[s][j]);
        fprintf(f,"]");
    }
    fprintf(f,"],\"cpu_batch_ns\":[");
    for (unsigned s=0;s<2;s++) {
        fprintf(f,"%s[",s?",":"");
        for (unsigned j=0;j<SAMPLES;j++) fprintf(f,"%s%llu",j?",":"",(unsigned long long)cpu[s][j]);
        fprintf(f,"]");
    }
    fprintf(f,"]}\n");
    if (fclose(f)) return 4;
    dlclose(handles[0]); dlclose(handles[1]);
    return 0;
}
