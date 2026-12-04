/* Megascon sponge, F-sponge and XOF with the submitted bit padding. */
#include "CryptHash_AlgorithmInstance.h"
#include <arm_neon.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

void pqf_megascon_permute(unsigned char *, unsigned);
/* Full-state bulk absorption; valid rates are 128 and 160, rounds are 15. */
void pqf_megascon_absorb15(unsigned char *, const unsigned char *,
                          unsigned long long, unsigned);
void permutation(unsigned char *s, unsigned rounds) { pqf_megascon_permute(s, rounds); }
void permute2048_scalar(void *s, unsigned rounds) { pqf_megascon_permute(s, rounds); }

static void absorb(unsigned char *state, const unsigned char *input)
{
    unsigned j = 0;
    for (; j + 16 <= PQF_RATE; j += 16)
        vst1q_u8(state + j, veorq_u8(vld1q_u8(state + j),
                                   vld1q_u8(input + j)));
    if (j < PQF_RATE) {
        uint64_t s, m;
        memcpy(&s, state + j, sizeof(s));
        memcpy(&m, input + j, sizeof(m));
        s ^= m;
        memcpy(state + j, &s, sizeof(s));
    }
}

int CryptHash(int digest_bits, const unsigned char *input,
              unsigned long long bits, unsigned char *output)
{
#if !PQF_XOF
    if (digest_bits/8 != PQF_DIGEST_BYTES) {
        printf("Invalid rate or hash length\n");
        return 1;
    }
#endif
    unsigned char state[256] = {0}, block[PQF_RATE];
    unsigned long long full = bits/(8*PQF_RATE);
    unsigned rem = (unsigned)(bits%(8*PQF_RATE));
#if PQF_FSPONGE
    unsigned char forward[256-PQF_RATE];
    for (unsigned long long i=0;i<full;i++) {
        absorb(state,input+i*PQF_RATE);
        memcpy(forward,state+PQF_RATE,sizeof(forward));
        pqf_megascon_permute(state,PQF_ROUNDS);
        for(unsigned j=0;j<sizeof(forward);j++) state[PQF_RATE+j]^=forward[j];
    }
#else
    if (full) pqf_megascon_absorb15(state,input,full,PQF_RATE);
#endif
    memset(block,0,sizeof(block));
    if(rem/8) memcpy(block,input+full*PQF_RATE,rem/8);
    if(rem%8) block[rem/8]=(input[full*PQF_RATE+rem/8] &
                           (0xff << (8-rem%8))) | (0x80 >> (rem%8));
    else block[rem/8]=0x80;
    absorb(state,block);
#if PQF_XOF
    /* The private final state is discarded when there is no output. */
    if(digest_bits<=0) return 0;
#endif
#if PQF_FSPONGE
    state[PQF_RATE]^=0x80;
    memcpy(forward,state+PQF_RATE,sizeof(forward));
#endif
    pqf_megascon_permute(state,PQF_ROUNDS);
#if PQF_FSPONGE
    for(unsigned j=0;j<sizeof(forward);j++) state[PQF_RATE+j]^=forward[j];
#endif
#if PQF_XOF
    size_t n=((size_t)digest_bits+7)/8, pos=0;
    while(pos<n) {
        size_t take=n-pos<PQF_RATE?n-pos:PQF_RATE;
        memcpy(output+pos,state,take); pos+=take;
        if(pos<n) pqf_megascon_permute(state,PQF_ROUNDS);
    }
    if(digest_bits%8) output[n-1]&=0xff << (8-digest_bits%8);
#elif PQF_FSPONGE
    memcpy(output,state+256-PQF_DIGEST_BYTES,PQF_DIGEST_BYTES);
#else
    memcpy(output,state,PQF_DIGEST_BYTES);
#endif
    return 0;
}
