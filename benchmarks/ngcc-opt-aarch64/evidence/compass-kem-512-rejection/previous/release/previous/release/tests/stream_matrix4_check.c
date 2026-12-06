/* Independent stream oracle: synthetic rejection and real batched SM3.
 * Compile with -I<tested overlay> -I<tests>, then pass its shared library.
 */
#include <assert.h>
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <unistd.h>
#include "model.h"
#define COMPASS_KEM_SYMBYTES 32
#define XOF_BLOCKBYTES 168
static uint8_t seed[32];
static uint32_t next_counter;
static size_t consumed, rejected_prefix;
static unsigned real_mode;
static void (*compress4)(uint32_t [8][4], const uint32_t [16][4]);
static const uint32_t iv[8] = {
    0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,
    0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e
};
static void digest(uint32_t counter, size_t index, uint8_t out[32])
{
    if (real_mode) {
        uint8_t input[38];
        memcpy(input,seed,32); input[32]=7; input[33]=11;
        putbe32(input+34,counter); model_sm3(input,38,out);
    } else {
        for (unsigned i=0;i<32;++i)
            out[i]=index+i<rejected_prefix ? 255 :
                rejected_prefix ? 0 : (uint8_t)(counter*73+i*19+(counter>>16));
    }
}
static int sm3hash(int bits, const uint8_t *input, unsigned long long len,
                   uint8_t *out)
{
    assert(bits==256 && len==304 && !memcmp(input,seed,32));
    assert(input[32]==7 && input[33]==11);
    assert(be32(input+34)==next_counter);
    digest(next_counter++,consumed,out); consumed+=32;
    return 0;
}
void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4])
{
    unsigned active=4;
    for (unsigned lane=1;lane<4;++lane)
        if ((words[8][lane]&65535)==(words[8][0]&65535) &&
            (words[9][lane]>>16)==(words[9][0]>>16)) {
            active=lane; break;
        }
    assert(active>=2 && active<=4);
    for (unsigned lane=0;lane<4;++lane) {
        uint8_t block[64], expected[64]={0};
        for (unsigned k=0;k<16;++k) putbe32(block+4*k,words[k][lane]);
        memcpy(expected,seed,32); expected[32]=7; expected[33]=11;
        putbe32(expected+34,next_counter+(lane<active?lane:0));
        expected[38]=128; expected[62]=1; expected[63]=0x30;
        assert(!memcmp(block,expected,64));
        for (unsigned k=0;k<8;++k) assert(state[k][lane]==iv[k]);
    }
    if (real_mode) {
        compress4(state,words);
    } else {
        for (unsigned lane=0;lane<4;++lane) {
            uint8_t out[32];
            digest(next_counter+(lane<active?lane:0),
                   consumed+(lane<active?lane:0)*32,out);
            for (unsigned k=0;k<8;++k) state[k][lane]=be32(out+4*k);
        }
    }
    next_counter+=active; consumed+=active*32;
}
#include "matrix_stream.h"
static void check(unsigned mode, uint32_t counter, size_t prefix)
{
    real_mode=mode; rejected_prefix=prefix; consumed=0; next_counter=counter;
    struct { uint64_t a; pqf_compass_matrix_stream s; uint64_t b; } guarded;
    memset(&guarded,0xa5,sizeof(guarded));
    uint64_t sentinel=guarded.a;
    pqf_compass_matrix_absorb(&guarded.s,seed,7,11);
    guarded.s.counter=counter;
    uint8_t eager[8192];
    for (unsigned i=0;i<256;++i) digest(counter+i,i*32,eager+i*32);
    size_t page=(size_t)sysconf(_SC_PAGESIZE);
    uint8_t *map=mmap(NULL,page*3,PROT_NONE,MAP_PRIVATE|MAP_ANON,-1,0);
    assert(map!=MAP_FAILED && !mprotect(map+page,page,PROT_READ|PROT_WRITE));
    const unsigned requests[]={0,3,1,0,6,1,2,4,1,0,7,1,3,2,6,1,8,2};
    size_t at=0;
    for (unsigned r=0;r<sizeof(requests)/sizeof(*requests);++r) {
        size_t bytes=requests[r]*168;
        assert(at+bytes<=sizeof(eager) && bytes+32<page);
        uint8_t *out=map+2*page-bytes;
        memset(out-32,0xa5,bytes+32);
        size_t before=consumed;
        pqf_compass_matrix_squeeze(out,requests[r],&guarded.s);
        assert(!memcmp(out,eager+at,bytes));
        for (unsigned i=0;i<32;++i) assert(out[-32+(int)i]==0xa5);
        at+=bytes;
        assert(consumed==(at+31)/32*32);
        assert(guarded.s.counter==(uint32_t)(counter+consumed/32));
        assert(guarded.s.pos<=guarded.s.available && guarded.s.available<=128);
        assert(guarded.a==sentinel && guarded.b==sentinel);
        if (!bytes) assert(consumed==before);
    }
    assert(!munmap(map,page*3));
}
static void rejection(unsigned level)
{
    unsigned initial=level?1008:504,n=level?512:256;
    int q=level?7681:3329;
    real_mode=0; rejected_prefix=initial; consumed=0; next_counter=1;
    pqf_compass_matrix_stream s;
    pqf_compass_matrix_absorb(&s,seed,7,11);
    uint8_t eager[8192],buf[1008];
    int16_t out[512],oracle[512];
    for(unsigned i=0;i<256;++i) digest(i+1,i*32,eager+i*32);
    pqf_compass_matrix_squeeze(buf,initial/168,&s);
    unsigned got=model_reject(out,n,buf,initial,q);
    assert(got==0);
    unsigned at=initial;
    while(got<n) {
        pqf_compass_matrix_squeeze(buf,1,&s);
        assert(!memcmp(buf,eager+at,168));
        unsigned a=model_reject(out+got,n-got,buf,168,q);
        unsigned b=model_reject(oracle+got,n-got,eager+at,168,q);
        assert(a==b && !memcmp(out+got,oracle+got,a*2));
        got+=a; at+=168;
    }
    assert(consumed==(at+31)/32*32);
}
int main(int argc, char **argv)
{
    assert(argc==2);
    void *lib=dlopen(argv[1],RTLD_NOW|RTLD_LOCAL); assert(lib);
    compress4=dlsym(lib,"pqf_sm3_compress4"); assert(compress4);
    for(unsigned i=0;i<32;++i) seed[i]=(uint8_t)(i*13);
    rejection(0); rejection(1);
    for(unsigned mode=0;mode<2;++mode)
        for(unsigned i=0;i<8;++i) {
            uint32_t start=i==0?1:i==1?0x1234ffffU:UINT32_MAX-(i-2);
            check(mode,start,0);
        }
    assert(!dlclose(lib));
    puts("PASS: synthetic rejection, real SM3 lanes, carry, counters, wrap and page guards");
    return 0;
}
