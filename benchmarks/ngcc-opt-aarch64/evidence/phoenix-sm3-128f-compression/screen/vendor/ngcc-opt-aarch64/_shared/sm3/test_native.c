/* Native ASan/UBSan differential and actual assembly-entry trace. */
#include <assert.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include "auxfunc.h"
#include "drng.h"

uint64_t pqf_sm3_scalar_calls, pqf_sm3_vector_calls;
typedef int (*hash_fn)(int,const unsigned char *,unsigned long long,unsigned char *);
typedef int (*xof_fn)(unsigned long long,const unsigned char *,unsigned long long,unsigned char *);
typedef int (*init_fn)(DRNG_ctx *,const unsigned char *,unsigned long long);
typedef int (*drng_fn)(DRNG_ctx *,unsigned char *,unsigned long long);

int main(int argc, char **argv)
{
    assert(argc == 2);
    void *ref = dlopen(argv[1],RTLD_NOW|RTLD_LOCAL);
    assert(ref);
    hash_fn hash = (hash_fn)dlsym(ref,"sm3hash");
    hash_fn pseudo = (hash_fn)dlsym(ref,"pseudohash");
    xof_fn xof = (xof_fn)dlsym(ref,"pseudoXOF");
    init_fn init = (init_fn)dlsym(ref,"init_random_number");
    drng_fn drng = (drng_fn)dlsym(ref,"get_random_number");
    assert(hash && pseudo && xof && init && drng);
    unsigned char input[8193], a[8209], b[8209];
    uint32_t rng = 0x12345678;
    for (unsigned k=0;k<sizeof(input);++k) {
        rng ^= rng<<13; rng ^= rng>>17; rng ^= rng<<5;
        input[k] = rng;
    }
    const unsigned sizes[] = {0,1,7,8,9,255,256,257,511,512,513,767,768,769,1023,1024,1025,65537};
    for (unsigned bits=0;bits<1100;++bits) {
        for (unsigned k=0;k<sizeof(sizes)/sizeof(*sizes);++k) {
            unsigned n = sizes[k];
            memset(a,0xa5,sizeof(a)); memset(b,0xa5,sizeof(b));
            assert(xof(n,input,bits,a)==pseudoXOF(n,input,bits,b));
            assert(memcmp(a,b,sizeof(a))==0);
        }
        assert(hash(256,input,bits,a)==sm3hash(256,input,bits,b));
        assert(memcmp(a,b,32)==0);
        for (unsigned n=512;n<=1024;n+=256) {
            assert(pseudo(n,input,bits,a)==pseudohash(n,input,bits,b));
            assert(memcmp(a,b,n/8)==0);
        }
    }
    DRNG_ctx ra, rb;
    assert(init(&ra,input,56)==init_random_number(&rb,input,56));
    assert(memcmp(&ra,&rb,sizeof(ra))==0);
    for (unsigned k=0;k<sizeof(sizes)/sizeof(*sizes);++k) {
        unsigned n = sizes[k];
        memset(a,0xa5,sizeof(a)); memset(b,0xa5,sizeof(b));
        assert(drng(&ra,a,n)==get_random_number(&rb,b,n));
        assert(memcmp(a,b,sizeof(a))==0);
        assert(memcmp(&ra,&rb,sizeof(ra))==0);
    }
    assert(pqf_sm3_scalar_calls>0 && pqf_sm3_vector_calls>0);
    printf("PASS sanitizer + hotpath scalar_calls=%llu vector_calls=%llu\n",
           (unsigned long long)pqf_sm3_scalar_calls,
           (unsigned long long)pqf_sm3_vector_calls);
    dlclose(ref);
    return 0;
}
