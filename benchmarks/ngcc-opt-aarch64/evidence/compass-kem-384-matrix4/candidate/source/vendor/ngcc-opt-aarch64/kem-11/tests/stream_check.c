/* Parent-only synthetic refill checks for the actual candidate helper.
 * Compile with -I<candidate-overlay>. This runs no KEM or timing.
 */
#include <assert.h>
#include <stdio.h>
#include "model.h"
#define COMPASS_KEM_SYMBYTES 32
#define XOF_BLOCKBYTES 168
static uint8_t eager[8192], expected_seed[32];
static unsigned calls;
static int sm3hash(int bits, const uint8_t *input, unsigned long long len,
                   uint8_t *out)
{
    assert(bits==256 && len==38*8);
    assert(memcmp(input,expected_seed,32)==0);
    assert(input[32]==7 && input[33]==11);
    uint32_t counter=be32(input+34);
    assert(counter==++calls && counter<=256);
    memcpy(out,eager+(counter-1)*32,32);
    return 0;
}
#include "matrix_stream.h"
int main(void)
{
    for (unsigned i=0;i<32;++i) expected_seed[i]=(uint8_t)(i*13);
    for (unsigned level=0;level<2;++level) {
        int q=level?7681:3329;
        unsigned n=level?512:256, initial=level?1008:504;
        /* Force initial rejection, then accepted zeros over many refills.
         * The 504 boundary lies inside a digest; 168 is not divisible by32.
         */
        memset(eager,0,sizeof(eager));
        memset(eager,0xff,initial);
        pqf_compass_matrix_stream s;
        calls=0;
        pqf_compass_matrix_absorb(&s,expected_seed,7,11);
        uint8_t buf[1008];
        int16_t out[512], oracle[512];
        pqf_compass_matrix_squeeze(buf,initial/168,&s);
        assert(memcmp(buf,eager,initial)==0);
        unsigned got=model_reject(out,n,buf,initial,q);
        unsigned expect=model_reject(oracle,n,eager,initial,q);
        assert(got==0 && expect==0);
        unsigned at=initial;
        while (got<n) {
            pqf_compass_matrix_squeeze(buf,1,&s);
            assert(memcmp(buf,eager+at,168)==0);
            got+=model_reject(out+got,n-got,buf,168,q);
            expect+=model_reject(oracle+expect,n-expect,eager+at,168,q);
            assert(got==expect && memcmp(out,oracle,got*2)==0);
            at+=168;
        }
        assert(calls==(at+31)/32 && calls<256);
        unsigned before=calls;
        pqf_compass_matrix_squeeze(buf,0,&s);
        assert(calls==before);
    }
    /* Verify every consumed sequential byte through252 counters. */
    for (unsigned i=0;i<sizeof(eager);++i) eager[i]=(uint8_t)(i*73+i/32);
    pqf_compass_matrix_stream s;
    calls=0;
    pqf_compass_matrix_absorb(&s,expected_seed,7,11);
    uint8_t buf[168];
    for (unsigned at=0;at+168<=sizeof(eager);at+=168) {
        pqf_compass_matrix_squeeze(buf,1,&s);
        assert(memcmp(buf,eager+at,168)==0);
    }
    /* 48 blocks consume8064 bytes =252 digests, leaving128 bytes unused. */
    assert(calls==252);
    puts("PASS: forced refills, partial digest carry, chunk restart and counters");
    return 0;
}
