/*
The software is provided by the Institute of Commercial Cryptography Standards
(ICCS), and is used for algorithm submissions in the Next-generation Commercial
Cryptographic Algorithms Program (NGCC).

ICCS doesn't represent or warrant that the operation of the software will be
uninterrupted or error-free in all cases. ICCS will take no responsibility for
the use of the software or the results thereof, if the software is used for any
other purposes.
*/

#include "CryptHash_AlgorithmInstance.h"
#include <stdint.h>
#include <string.h>
#include <stdlib.h>

#define TAICHI_INSTANCE 1024

#if TAICHI_INSTANCE == 512
    #define RATE_BITS    1408
    #define DIGEST_BYTES 64
#elif TAICHI_INSTANCE == 768
    #define RATE_BITS    1152
    #define DIGEST_BYTES 96
#elif TAICHI_INSTANCE == 1024
    #define RATE_BITS    896
    #define DIGEST_BYTES 128
#else
    #error "Unsupported TaiChi instance"
#endif

#define RATE_BYTES     (RATE_BITS / 8)
#define RATE_WORDS     (RATE_BITS / 64)
#define CAPACITY_WORDS ((1920 - RATE_BITS) / 64) 

typedef enum{
    DOMAIN_AB  = 1,
    DOMAIN_FIN = 2,
    DOMAIN_SQ  = 3
}DOMAIN;

static inline uint64_t ROTL64(uint64_t x,unsigned int n){
    return (x << n) | (x >> ((64-n)&63));
}

// 1.6 P1920 permutation

void pqf_taichi_permute(uint64_t *, int);
static void P1920(uint64_t A[30], int b) { pqf_taichi_permute(A, b); }


// 1.6 P1
static void TaiChi_P1(uint64_t state[30]){
    P1920(state,1);
}

// 1.6 P2
static void TaiChi_P2(uint64_t state[30]){
    P1920(state,2);
}

// 1.3 Padding
static unsigned long long TaiChi_Padding(unsigned char *out,const unsigned char *msg,unsigned long long msg_len_bits){
    unsigned long long bytes;
    bytes = msg_len_bits / 8;
    // Copy message
    memcpy(out,msg,bytes);
    unsigned long long remain;
    remain = msg_len_bits % 8;
    if(remain){
        out[bytes] = msg[bytes] & (0xff<<(8-remain));
    }

    // M || 1
    unsigned long long total_bits;
    total_bits = msg_len_bits;
    out[total_bits/8] |= (1 << (7-total_bits%8));
    total_bits ++;

    // M || 1 || 0^j
    while((total_bits + 1) % RATE_BITS != 0){
        total_bits ++;
    }

    // M || 1 || 0^j || 1
    out[total_bits/8] |= (1 << (7-total_bits%8));
    total_bits ++;

    return (total_bits + 7) / 8;
}

// 1.4 TaiChi Step Function
static void TaiChi_Step(uint64_t S[RATE_WORDS],uint64_t L[CAPACITY_WORDS],uint64_t R[CAPACITY_WORDS],uint64_t M[RATE_WORDS],DOMAIN D){
    uint64_t state[30]={0};
    uint64_t A[RATE_WORDS]={0};
    uint64_t B[CAPACITY_WORDS]={0};
    int i;

    // Xi = S xor M
    for(i = 0;i < RATE_WORDS;i ++){
        state[i] = S[i] ^ M[i];
    }

    // L xor enc(D)
    for(i = 0;i < CAPACITY_WORDS;i ++){
        state[RATE_WORDS + i] = L[i];
    }
    if(D == DOMAIN_AB){
        state[29] ^= 0x01;
    }
    else if(D == DOMAIN_FIN){
        state[29] ^= 0x02;
    }
    else{
        state[29] ^= 0x03;
    }
    TaiChi_P1(state);
    memcpy(A,state,RATE_WORDS*sizeof(uint64_t));
    memcpy(B,state+RATE_WORDS,CAPACITY_WORDS*sizeof(uint64_t));

    // P2
    for(i = 0;i < RATE_WORDS;i ++){
        state[i] = A[i];
    }
    for(i = 0;i < CAPACITY_WORDS;i ++){
        state[RATE_WORDS + i] = R[i] ^ B[i];
    }
    TaiChi_P2(state);

    // update
    for (i = 0; i < RATE_WORDS; i++) {
        S[i] = state[i];
    }
    for(i = 0;i < CAPACITY_WORDS;i ++){
        L[i] = state[RATE_WORDS + i];
        R[i] = B[i] ^ state[RATE_WORDS + i];
    }
}

// 1.5 Hash Function

static void TaiChi_Hash(const unsigned char *msg, unsigned long long bits,
                        unsigned char *digest)
{
    uint64_t S[RATE_WORDS]={0}, L[CAPACITY_WORDS]={0}, R[CAPACITY_WORDS]={0};
    uint64_t M[RATE_WORDS];
    unsigned long long full=bits/RATE_BITS;
    unsigned rem=(unsigned)(bits%RATE_BITS);
    for (unsigned long long i=0;i<full;i++) {
        memcpy(M,msg+i*RATE_BYTES,RATE_BYTES);
        TaiChi_Step(S,L,R,M,DOMAIN_AB);
    }
    memset(M,0,sizeof(M));
    unsigned char *tail=(unsigned char *)M;
    if (rem/8) memcpy(tail,msg+full*RATE_BYTES,rem/8);
    if (rem%8) tail[rem/8]=msg[full*RATE_BYTES+rem/8] & (0xffu<<(8-rem%8));
    tail[rem/8] |= 0x80u>>(rem%8);
    if (rem==RATE_BITS-1) {
        TaiChi_Step(S,L,R,M,DOMAIN_AB);
        memset(M,0,sizeof(M));
    }
    tail[RATE_BYTES-1] |= 1;
    TaiChi_Step(S,L,R,M,DOMAIN_FIN);
#if TAICHI_INSTANCE == 1024
    memcpy(digest,S,112);
    memset(M,0,sizeof(M));
    TaiChi_Step(S,L,R,M,DOMAIN_SQ);
    memcpy(digest+112,S,16);
#else
    memcpy(digest,S,DIGEST_BYTES);
#endif
}


//Hash API
int CryptHash(int digest_len_bits,const unsigned char *msg,unsigned long long msg_len_bits,unsigned char *digest){

    if(digest_len_bits != TAICHI_INSTANCE){
        return -1;
    }
    TaiChi_Hash(msg,msg_len_bits,digest);
    return 0;
}