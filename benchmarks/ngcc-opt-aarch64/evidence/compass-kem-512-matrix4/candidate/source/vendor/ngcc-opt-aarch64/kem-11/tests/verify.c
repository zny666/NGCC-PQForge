/* Static deliverable only. Parent compiles once and supplies all three libraries.
 * No compiler invocation, subprocess launcher, Python, timer or benchmark here.
 * Usage: verify LEVEL BASE.so PREDECESSOR.so CANDIDATE.so transcript.bin
 */
#include <dlfcn.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <unistd.h>
#include "model.h"

typedef unsigned long long ull;
extern uint64_t compass_abi_call(void *, const uint64_t[8]);
extern uint64_t compass_abi_invoke(void *, const uint64_t[8], uint64_t *);
static FILE *transcript;
static unsigned n, k;
static int q, qi;
static char prefix[80];
#define CHECK(c) do { if (!(c)) { \
    fprintf(stderr,"FAIL %s:%d: %s\n",__FILE__,__LINE__,#c); exit(1); \
} } while (0)
static void record(const char *tag, const void *p, size_t size)
{
    /* Full bytes, portable BE lengths. No checksum-only protocol oracle. */
    uint8_t lengths[8];
    CHECK(strlen(tag)<=UINT32_MAX && size<=UINT32_MAX);
    putbe32(lengths,(uint32_t)strlen(tag));
    putbe32(lengths+4,(uint32_t)size);
    CHECK(fwrite(lengths,1,8,transcript)==8);
    CHECK(fwrite(tag,1,strlen(tag),transcript)==strlen(tag));
    CHECK(fwrite(p,1,size,transcript)==size);
}
static void *symbol(void *lib, const char *name)
{
    void *p=dlsym(lib,name);
    CHECK(p!=NULL);
    return p;
}
static void *primitive(void *lib, const char *name)
{
    char full[128];
    CHECK(snprintf(full,sizeof(full),"%s%s",prefix,name)>0);
    return symbol(lib,full);
}
typedef struct {
    uint8_t *mapping, *rw, *p;
    size_t total, capacity, size;
} guarded;
static guarded guard_new(size_t size, unsigned offset, int high)
{
    size_t page=(size_t)sysconf(_SC_PAGESIZE);
    CHECK(page!=0 && offset<16);
    guarded g={0};
    g.capacity=((size+offset+page-1)/page)*page;
    if (!g.capacity) g.capacity=page;
    g.total=g.capacity+2*page;
    g.size=size;
    g.mapping=mmap(NULL,g.total,PROT_NONE,MAP_PRIVATE|MAP_ANON,-1,0);
    CHECK(g.mapping!=MAP_FAILED);
    g.rw=g.mapping+page;
    CHECK(mprotect(g.rw,g.capacity,PROT_READ|PROT_WRITE)==0);
    memset(g.rw,0xa5,g.capacity);
    g.p=high?g.rw+g.capacity-size-offset:g.rw+offset;
    return g;
}
static void guard_check(guarded *g)
{
    for (uint8_t *p=g->rw; p<g->p; ++p) CHECK(*p==0xa5);
    for (uint8_t *p=g->p+g->size; p<g->rw+g->capacity; ++p) CHECK(*p==0xa5);
}
static void guard_free(guarded *g)
{
    guard_check(g);
    CHECK(munmap(g->mapping,g->total)==0);
}
static void read_only(guarded *g)
{
    CHECK(mprotect(g->rw,g->capacity,PROT_READ)==0);
}
static void abi(void *fn, const uint64_t args[8])
{
    CHECK(compass_abi_call(fn,args)==0);
}
static int api_int(void *fn, const uint64_t args[8])
{
    uint64_t rc;
    CHECK(compass_abi_invoke(fn,args,&rc)==0);
    return (int32_t)(uint32_t)rc;
}
#define SEED(A,P,N) api_int((void*)(A).seed,(uint64_t[8]){(uintptr_t)(P),(N)})
#define RANDOM(A,P,N) api_int((void*)(A).random,(uint64_t[8]){(uintptr_t)(P),(N)})
#define KEYGEN(A,P,PL,S,SL) api_int((void*)(A).keygen,(uint64_t[8]){ \
    (uintptr_t)(P),(uintptr_t)(PL),(uintptr_t)(S),(uintptr_t)(SL)})
#define ENC(A,P,PL,S,SL,C,CL) api_int((void*)(A).enc,(uint64_t[8]){ \
    (uintptr_t)(P),(PL),(uintptr_t)(S),(uintptr_t)(SL),(uintptr_t)(C),(uintptr_t)(CL)})
#define DEC(A,S,SL,C,CL,O,OL) api_int((void*)(A).dec,(uint64_t[8]){ \
    (uintptr_t)(S),(SL),(uintptr_t)(C),(CL),(uintptr_t)(O),(uintptr_t)(OL)})
static uint32_t state=0x11c04a55U;
static int16_t next16(void)
{
    state^=state<<13; state^=state>>17; state^=state<<5;
    return narrow16(state);
}
static void arithmetic(void *base, void *old, void *candidate)
{
    const int16_t *z=primitive(base,"zetas");
    CHECK(memcmp(z,primitive(old,"zetas"),n)==0);
    CHECK(memcmp(z,primitive(candidate,"zetas"),n)==0);
    record("actual-zetas",z,n);
    int16_t input[512], other[512], expected[512], expected_base[512];
    const char *names[]={"ntt","invntt","poly_reduce","poly_tomont",
                         "poly_ntt","poly_invntt_tomont"};
    void *libs[]={base,old,candidate};
    for (unsigned pattern=0; pattern<40; ++pattern) {
        for (unsigned i=0; i<n; ++i) {
            input[i]=pattern==0?0:pattern==1?-32768:pattern==2?32767:
                     pattern==3?(i&1?32767:-32768):
                     pattern==4?(i&1?q-1:-q):next16();
            other[i]=pattern==1?-32768:next16();
        }
        model_base(expected_base,input,other,z+n/4,n,q,qi);
        for (unsigned offset=0; offset<16; ++offset) for (int high=0; high<2; ++high) {
            for (unsigned op=0; op<6; ++op) {
                memcpy(expected,input,n*2);
                if (op==0 || op==4) model_ntt(expected,z,n,q,qi,0);
                if (op==1 || op==5) model_ntt(expected,z,n,q,qi,1);
                if (op==2 || op==4)
                    for (unsigned i=0; i<n; ++i) expected[i]=model_barrett(expected[i],q);
                if (op==3)
                    for (unsigned i=0; i<n; ++i)
                        expected[i]=model_mont(expected[i],(int16_t)((UINT64_C(1)<<32)%q),q,qi);
                for (unsigned l=0; l<3; ++l) {
                    guarded g=guard_new(n*2,offset,high);
                    memcpy(g.p,input,n*2);
                    uint64_t args[8]={(uintptr_t)g.p};
                    abi(primitive(libs[l],names[op]),args);
                    CHECK(memcmp(g.p,expected,n*2)==0);
                    guard_free(&g);
                }
            }
            for (unsigned l=0; l<3; ++l) {
                guarded a=guard_new(n*2,offset,high);
                guarded b=guard_new(n*2,(offset+3)%16,high);
                guarded r=guard_new(n*2,(offset+7)%16,high);
                memcpy(a.p,input,n*2); memcpy(b.p,other,n*2);
                read_only(&a); read_only(&b);
                uint64_t args[8]={(uintptr_t)r.p,(uintptr_t)a.p,(uintptr_t)b.p};
                abi(primitive(libs[l],"poly_basemul_montgomery"),args);
                CHECK(memcmp(r.p,expected_base,n*2)==0);
                guard_free(&a); guard_free(&b); guard_free(&r);
            }
        }
    }
    /* Primitive exhaustive domain for every actual bounded multiplier.
     * Uses the raw poly kernel's conversion branch to isolate mont16.
     */
    for (unsigned zi=0; zi<n/2+3; ++zi) {
        int16_t b=zi<n/2?z[zi]:zi==n/2?1441:zi==n/2+1?1912:
                  (int16_t)((UINT64_C(1)<<32)%q);
        for (int a=-32768; a<=32767; a+=8) {
            int16_t lanes[8], expected8[8];
            for (int j=0; j<8; ++j) {
                lanes[j]=(int16_t)(a+j);
                expected8[j]=model_mont(lanes[j],b,q,qi);
            }
            uint64_t args[8]={(uintptr_t)lanes,8,(uint64_t)q,(uint64_t)(int64_t)qi,
                              0,(uint64_t)(int64_t)b,1,0};
            void *raw=dlsym(candidate,"pqf_compass_poly16");
            if (!raw) raw=symbol(candidate,"pqf_compass_poly");
            abi(raw,args);
            CHECK(memcmp(lanes,expected8,sizeof(lanes))==0);
        }
    }
    /* Exact r=a / r=b / r=a=b aliases are predecessor contracts.
     * Reference basemul stores r[0] before reading a[0] again, so reference
     * alias results are not the correct oracle for these internal aliases.
     */
    for (unsigned which=0; which<3; ++which) {
        int16_t a[2][512], b[2][512];
        for (unsigned l=0; l<2; ++l) {
            memcpy(a[l],input,n*2); memcpy(b[l],other,n*2);
            void *lib=l?candidate:old;
            int16_t *r=which==1?b[l]:a[l];
            if (which==2) memcpy(b[l],a[l],n*2);
            uint64_t args[8]={(uintptr_t)r,(uintptr_t)a[l],
                              (uintptr_t)(which==2?a[l]:b[l])};
            abi(primitive(lib,"poly_basemul_montgomery"),args);
        }
        CHECK(memcmp(a[0],a[1],n*2)==0 && memcmp(b[0],b[1],n*2)==0);
    }
    /* Every coefficient displacement through one predecessor vector block.
     * New kernel must fall back for partial overlap, preserving scheduling.
     */
    for (int delta=-7; delta<=7; ++delta) if (delta!=0) {
        int16_t backing[2][544], b[512];
        memcpy(b,other,n*2);
        for (unsigned l=0; l<2; ++l) {
            memset(backing[l],0xa5,sizeof(backing[l]));
            int16_t *a=backing[l]+16, *r=a+delta;
            memcpy(a,input,n*2);
            uint64_t args[8]={(uintptr_t)r,(uintptr_t)a,(uintptr_t)b};
            abi(primitive(l?candidate:old,"poly_basemul_montgomery"),args);
        }
        CHECK(memcmp(backing[0],backing[1],sizeof(backing[0]))==0);
    }
}
static void hashes_and_rng(void *lib)
{
    int (*hash)(int,const uint8_t*,ull,uint8_t*)=symbol(lib,"sm3hash");
    void *xof=symbol(lib,"pseudoXOF"), *hashg=symbol(lib,"pseudohash");
    int (*seed)(void*,const uint8_t*,ull)=symbol(lib,"init_random_number");
    int (*random)(void*,uint8_t*,ull)=symbol(lib,"get_random_number");
    uint8_t message[1024], digest[32], expected[32];
    for (unsigned i=0; i<sizeof(message); ++i) message[i]=(uint8_t)i;
    /* Anchor the independent SM3 with the published SM3("abc") vector. */
    const uint8_t anchor[32]={0x66,0xc7,0xf0,0xf4,0x62,0xee,0xed,0xd9,
        0xd1,0xf2,0xd4,0x6b,0xdc,0x10,0xe4,0xe2,0x41,0x67,0xc4,0x87,
        0x5c,0xf2,0xf7,0xa2,0x29,0x7d,0xa0,0x2b,0x8f,0x4b,0xa8,0xe0};
    model_sm3((const uint8_t*)"abc",3,expected);
    CHECK(memcmp(expected,anchor,32)==0);
    for (unsigned bits=0; bits<=1025; ++bits) {
        model_sm3_bits(message,bits,expected);
        guarded g=guard_new((bits+7)/8,0,1);
        memcpy(g.p,message,(bits+7)/8); read_only(&g);
        CHECK(hash(256,g.p,bits,digest)==0 && memcmp(digest,expected,32)==0);
        guard_free(&g);
    }
    memset(digest,0xa5,32);
    CHECK(hash(255,message,8,digest)==-4);
    for (unsigned i=0;i<32;++i) CHECK(digest[i]==0xa5);
    const unsigned output_bits[]={0,1,7,8,9,255,256,257,511,512,513};
    for (unsigned bits=0;bits<=73;++bits) {
        guarded in=guard_new((bits+7)/8,bits%16,bits%2);
        memcpy(in.p,message,in.size); read_only(&in);
        for (unsigned j=0;j<sizeof(output_bits)/sizeof(output_bits[0]);++j) {
            unsigned ob=output_bits[j];
            uint8_t oracle[65];
            model_xof(oracle,ob,message,bits);
            guarded out=guard_new((ob+7)/8,j%16,j%2);
            uint64_t args[8]={ob,(uintptr_t)in.p,bits,(uintptr_t)out.p};
            CHECK(api_int(xof,args)==0 && memcmp(out.p,oracle,out.size)==0);
            guard_free(&out);
        }
        guard_free(&in);
    }
    for (unsigned bytes=0;bytes<=1024;bytes+=bytes<64?1:32) {
        uint8_t oracle[64], out[64];
        model_hashg(oracle,message,bytes);
        uint64_t args[8]={512,(uintptr_t)message,bytes*8,(uintptr_t)out};
        CHECK(api_int(hashg,args)==0 && memcmp(out,oracle,64)==0);
    }
    /* Public XOF output may overlap its input: staging is preserved. */
    uint8_t alias[128], oracle_alias[65];
    memcpy(alias,message,sizeof(alias));
    model_xof(oracle_alias,513,message,73);
    uint64_t alias_args[8]={513,(uintptr_t)alias,73,(uintptr_t)alias};
    CHECK(api_int(xof,alias_args)==0 && memcmp(alias,oracle_alias,65)==0);
    const size_t seed_lengths[]={0,1,31,32,48,55,56,64,1024};
    const size_t requests[]={0,1,7,8,9,255,256,257,439,440,441,8193};
    for (unsigned si=0; si<sizeof(seed_lengths)/sizeof(seed_lengths[0]); ++si) {
        model_rng m, actual;
        model_seed(&m,message,seed_lengths[si]);
        CHECK(seed(&actual,message,seed_lengths[si])==0);
        CHECK(memcmp(&actual,&m,sizeof(m))==0);
        for (unsigned j=0;j<sizeof(requests)/sizeof(requests[0]);++j) {
            size_t bits=requests[j], bytes=(bits+7)/8;
            uint8_t oracle[1025];
            model_random(&m,oracle,bits);
            guarded out=guard_new(bytes,j%16,j%2);
            CHECK(random(&actual,out.p,bits)==0);
            CHECK(memcmp(out.p,oracle,bytes)==0 && memcmp(&actual,&m,sizeof(m))==0);
            record("rng-bytes",out.p,bytes);
            record("rng-state",&actual,sizeof(actual));
            guard_free(&out);
        }
    }
    /* Deliberate BE carry cascades, with no seed derivation assumptions. */
    for (unsigned fill=0; fill<2; ++fill) {
        model_rng m, actual;
        memset(&m,fill?0xff:0,sizeof(m)); actual=m;
        uint8_t oracle[64], out[64];
        model_random(&m,oracle,512);
        CHECK(random(&actual,out,512)==0);
        CHECK(memcmp(out,oracle,64)==0 && memcmp(&m,&actual,sizeof(m))==0);
    }
}
static void matrices(void *base, void *old, void *candidate)
{
    int16_t expected[4*4*512];
    void *libs[]={base,old,candidate};
    for (unsigned test=0; test<64; ++test) {
        uint8_t seed[32];
        for (unsigned i=0;i<32;++i) seed[i]=(uint8_t)(i*17+test*29);
        for (unsigned t=0;t<2;++t) {
            CHECK(model_matrix(expected,seed,n,k,q,t)==0);
            record("matrix-seed",seed,32);
            record("matrix-oracle",expected,n*k*k*2);
            for (unsigned l=0;l<3;++l) {
                guarded out=guard_new(n*k*k*2,test%16,test%2);
                guarded in=guard_new(32,test%16,test%2);
                memcpy(in.p,seed,32); read_only(&in);
                uint64_t args[8]={(uintptr_t)out.p,(uintptr_t)in.p,t};
                abi(primitive(libs[l],"gen_matrix"),args);
                CHECK(memcmp(out.p,expected,n*k*k*2)==0);
                guard_free(&out); guard_free(&in);
            }
        }
    }
}
typedef struct {
    int (*seed)(const uint8_t*,ull);
    int (*random)(uint8_t*,ull);
    int (*keygen)(uint8_t*,ull*,uint8_t*,ull*);
    int (*enc)(uint8_t*,ull,uint8_t*,ull*,uint8_t*,ull*);
    int (*dec)(uint8_t*,ull,uint8_t*,ull,uint8_t*,ull*);
    int (*keyderand)(uint8_t*,uint8_t*,const uint8_t*);
    int (*encderand)(uint8_t*,uint8_t*,const uint8_t*,const uint8_t*);
    ull lengths[4];
} api;
static api load_api(void *lib)
{
    api a;
    a.seed=symbol(lib,"ngcc_seed"); a.random=symbol(lib,"ngcc_random");
    a.keygen=symbol(lib,"kem_keygen"); a.enc=symbol(lib,"kem_enc"); a.dec=symbol(lib,"kem_dec");
    a.keyderand=primitive(lib,"keypair_derand");
    a.encderand=primitive(lib,"enc_derand");
    const char *names[]={"pk","sk","ss","ct"};
    for (unsigned i=0;i<4;++i) {
        char name[64];
        snprintf(name,sizeof(name),"kem_get_%s_len_bytes",names[i]);
        ull (*fn)(void)=symbol(lib,name);
        uint64_t result;
        uint64_t args[8]={0};
        CHECK(compass_abi_invoke((void*)fn,args,&result)==0);
        a.lengths[i]=result;
        CHECK(a.lengths[i]>0 && a.lengths[i]<100000);
    }
    return a;
}
static void protocol(void *base, void *old, void *candidate)
{
    api libs[]={load_api(base),load_api(old),load_api(candidate)};
    CHECK(memcmp(libs[0].lengths,libs[1].lengths,sizeof(libs[0].lengths))==0);
    CHECK(memcmp(libs[0].lengths,libs[2].lengths,sizeof(libs[0].lengths))==0);
    size_t pkb=libs[0].lengths[0], skb=libs[0].lengths[1],
           ssb=libs[0].lengths[2], ctb=libs[0].lengths[3];
    CHECK(ssb==32);
    for (unsigned test=0;test<64;++test) {
        uint8_t seed[48], coins[64], enc_coins[32], rejection[32];
        for (unsigned i=0;i<48;++i) seed[i]=(uint8_t)(i+test);
        model_rng rng;
        model_seed(&rng,seed,48);
        model_random(&rng,coins,512); model_random(&rng,enc_coins,256);
        record("protocol-seed",seed,48);
        record("keygen-coins",coins,64); record("encaps-coins",enc_coins,32);
        uint8_t *oracle_pk=malloc(pkb), *oracle_sk=malloc(skb),
                *oracle_ct=malloc(ctb), *oracle_ss=malloc(ssb), *oracle_dec=malloc(ssb);
        CHECK(oracle_pk&&oracle_sk&&oracle_ct&&oracle_ss&&oracle_dec);
        CHECK(libs[0].keyderand(oracle_pk,oracle_sk,coins)==0);
        CHECK(libs[0].encderand(oracle_ct,oracle_ss,oracle_pk,enc_coins)==0);
        ull dec_len=0;
        CHECK(DEC(libs[0],oracle_sk,skb,oracle_ct,ctb,oracle_dec,&dec_len)==0);
        CHECK(dec_len==ssb);
        record("pk",oracle_pk,pkb); record("sk",oracle_sk,skb);
        record("ct",oracle_ct,ctb); record("encaps-ss",oracle_ss,ssb);
        record("decaps-ss",oracle_dec,ssb);
        for (unsigned l=0;l<3;++l) {
            guarded pk=guard_new(pkb,test%16,test%2), sk=guard_new(skb,test%16,test%2),
                    ct=guard_new(ctb,test%16,test%2), ss=guard_new(ssb,test%16,test%2),
                    dec=guard_new(ssb,test%16,test%2);
            CHECK(SEED(libs[l],seed,48)==0);
            ull pl=0,sl=0,cl=0,ssl=0,dl=0;
            CHECK(KEYGEN(libs[l],pk.p,&pl,sk.p,&sl)==0 && pl==pkb && sl==skb);
            CHECK(memcmp(pk.p,oracle_pk,pkb)==0 && memcmp(sk.p,oracle_sk,skb)==0);
            CHECK(ENC(libs[l],pk.p,pkb,ss.p,&ssl,ct.p,&cl)==0 && ssl==ssb && cl==ctb);
            CHECK(memcmp(ct.p,oracle_ct,ctb)==0 && memcmp(ss.p,oracle_ss,ssb)==0);
            /* Adapters ignore stated input lengths. Exercise only full backing
             * storage, including logical short/large lengths, never OOB/NULL.
             */
            CHECK(DEC(libs[l],sk.p,0,ct.p,0,dec.p,&dl)==0 && dl==ssb);
            CHECK(memcmp(dec.p,oracle_dec,ssb)==0);
            CHECK(DEC(libs[l],sk.p,ULLONG_MAX,ct.p,ULLONG_MAX,dec.p,&dl)==0);
            CHECK(dl==ssb && memcmp(dec.p,oracle_dec,ssb)==0);
            for (unsigned logical=0;logical<2;++logical) {
                uint8_t consumed[64];
                CHECK(SEED(libs[l],seed,48)==0);
                CHECK(RANDOM(libs[l],consumed,512)==0 && memcmp(consumed,coins,64)==0);
                CHECK(ENC(libs[l],pk.p,logical?ULLONG_MAX:0,ss.p,&ssl,ct.p,&cl)==0);
                CHECK(ssl==ssb && cl==ctb);
                CHECK(memcmp(ct.p,oracle_ct,ctb)==0 && memcmp(ss.p,oracle_ss,ssb)==0);
            }
            uint8_t length_record[24];
            putbe32(length_record,0);
            putbe32(length_record+4,(uint32_t)pl);
            putbe32(length_record+8,(uint32_t)sl);
            putbe32(length_record+12,(uint32_t)ssl);
            putbe32(length_record+16,(uint32_t)cl);
            putbe32(length_record+20,(uint32_t)dl);
            record("rc-and-lengths",length_record,sizeof(length_record));
            for (unsigned mutation=0;mutation<3;++mutation) {
                size_t pos=mutation==0?0:mutation==1?ctb/2:ctb-1;
                ct.p[pos]^=0x80;
                uint8_t *input=malloc(32+ctb+4);
                CHECK(input);
                memcpy(input,oracle_sk+skb-32,32);
                memcpy(input+32,ct.p,ctb);
                putbe32(input+32+ctb,1);
                model_sm3(input,32+ctb+4,rejection);
                free(input);
                ull before=0;
                int rc=DEC(libs[l],sk.p,skb,ct.p,ctb,dec.p,&before);
                CHECK(rc==0 && before==ssb && memcmp(dec.p,rejection,32)==0);
                CHECK(DEC(libs[l],sk.p,skb,ct.p,ctb,dec.p,&dl)==rc);
                CHECK(dl==ssb && memcmp(dec.p,rejection,32)==0);
                record("mutated-ct",ct.p,ctb); record("rejection-ss",dec.p,32);
                ct.p[pos]^=0x80;
            }
            CHECK(memcmp(pk.p,oracle_pk,pkb)==0 && memcmp(sk.p,oracle_sk,skb)==0);
            CHECK(memcmp(ct.p,oracle_ct,ctb)==0);
            /* Public output-over-input alias: dec writes SS only after reading
             * ct/sk. Compare predecessor and BASE behavior before accepting.
             */
            CHECK(DEC(libs[l],sk.p,skb,ct.p,ctb,ct.p,&dl)==0 && dl==ssb);
            CHECK(memcmp(ct.p,oracle_dec,ssb)==0);
            CHECK(memcmp(ct.p+ssb,oracle_ct+ssb,ctb-ssb)==0);
            guard_free(&pk); guard_free(&sk); guard_free(&ct); guard_free(&ss); guard_free(&dec);
        }
        free(oracle_pk); free(oracle_sk); free(oracle_ct); free(oracle_ss); free(oracle_dec);
    }
}
int main(int argc, char **argv)
{
    CHECK(argc==6);
    int level=atoi(argv[1]);
    CHECK(level==128 || level==256 || level==384 || level==512);
    n=level<384?256:512; q=level<384?3329:7681;
    qi=level<384?-3327:-7679;
    k=level==128?2:level==384?3:4;
    int space=level==128?256:level==256?512:level==384?768:1024;
    snprintf(prefix,sizeof(prefix),"pqcrystals_COMPASS_KEM%d_ref_",space);
    transcript=fopen(argv[5],"wb");
    CHECK(transcript!=NULL);
    void *base=dlopen(argv[2],RTLD_NOW|RTLD_LOCAL);
    void *old=dlopen(argv[3],RTLD_NOW|RTLD_LOCAL);
    void *candidate=dlopen(argv[4],RTLD_NOW|RTLD_LOCAL);
    CHECK(base && old && candidate);
    arithmetic(base,old,candidate);
    hashes_and_rng(base); hashes_and_rng(old); hashes_and_rng(candidate);
    matrices(base,old,candidate);
    protocol(base,old,candidate);
    CHECK(fclose(transcript)==0);
    puts("PASS: exact math, protected pages, ABI, SM3/DRNG, matrix and full protocol bytes");
    return 0;
}
