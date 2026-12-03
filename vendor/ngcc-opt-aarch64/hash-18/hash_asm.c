/* Megascon sponge, F-sponge and XOF with the submitted bit padding. */
#include "CryptHash_AlgorithmInstance.h"
#include <stdint.h>
#include <stdio.h>
#include <string.h>

void pqf_megascon_permute(unsigned char *, unsigned);
void permutation(unsigned char *s, unsigned rounds) { pqf_megascon_permute(s, rounds); }
void permute2048_scalar(void *s, unsigned rounds) { pqf_megascon_permute(s, rounds); }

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
    for (unsigned long long i=0;i<=full;i++) {
        memset(block,0,sizeof(block));
        if(i<full) memcpy(block,input+i*PQF_RATE,PQF_RATE);
        else {
            if(rem/8) memcpy(block,input+i*PQF_RATE,rem/8);
            if(rem%8) block[rem/8]=(input[i*PQF_RATE+rem/8] &
                                   (0xff << (8-rem%8))) | (0x80 >> (rem%8));
            else block[rem/8]=0x80;
        }
        for(unsigned j=0;j<PQF_RATE;j++) state[j]^=block[j];
#if PQF_FSPONGE
        unsigned char forward[256-PQF_RATE];
        if(i==full) state[PQF_RATE]^=0x80;
        memcpy(forward,state+PQF_RATE,sizeof(forward));
#endif
        pqf_megascon_permute(state,PQF_ROUNDS);
#if PQF_FSPONGE
        for(unsigned j=0;j<sizeof(forward);j++) state[PQF_RATE+j]^=forward[j];
#endif
    }
#if PQF_XOF
    if(digest_bits<=0) return 0;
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
