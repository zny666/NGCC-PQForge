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
static const uint64_t RC[120] = {
    0x1,0x4,0x8,0x40,0x2000,0x10000000,
    0x800000000000000,0x5,0xc,0x48,0x2040,0x10002000,
    0x800000010000000,0x800000000000005,0x9,0x44,0x2008,0x10000040,
    0x800000000002000,0x10000005,0x80000000000000c,0x4d,0x204c,0x10002048,
    0x800000010002040,0x800000010002005,0x800000010000009,0x800000000000041,0x2001,0x10000004,
    0x800000000000008,0x45,0x200c,0x10000048,0x800000000002040,0x10002005,
    0x80000001000000c,0x80000000000004d,0x2049,0x10002044,0x800000010002008,0x800000010000045,
    0x800000000002009,0x10000041,0x800000000002004,0x1000000d,0x80000000000004c,0x204d,
    0x1000204c,0x800000010002048,0x800000010002045,0x800000010002009,0x800000010000041,0x800000000002001,
    0x10000001,0x800000000000004,0xd,0x4c,0x2048,0x10002040,
    0x800000010002000,0x800000010000005,0x800000000000009,0x41,0x2004,0x10000008,
    0x800000000000040,0x2005,0x1000000c,0x800000000000048,0x2045,0x1000200c,
    0x800000010000048,0x800000000002045,0x10002009,0x800000010000044,0x80000000000200d,0x10000049,
    0x800000000002044,0x1000200d,0x80000001000004c,0x80000000000204d,0x10002049,0x800000010002044,
    0x80000001000200d,0x800000010000049,0x800000000002041,0x10002001,0x800000010000004,0x80000000000000d,
    0x49,0x2044,0x10002008,0x800000010000040,0x800000000002005,0x10000009,
    0x800000000000044,0x200d,0x1000004c,0x800000000002048,0x10002045,0x80000001000200c,
    0x80000001000004d,0x800000000002049,0x10002041,0x800000010002004,0x80000001000000d,0x800000000000049,
    0x2041,0x10002004,0x800000010000008,0x800000000000045,0x2009,0x10000044,
    0x800000000002008,0x10000045,0x80000000000200c,0x1000004d,0x80000000000204c,0x1000204d,
};

static void taichi_mrm_scalar(uint64_t cur[30]){
  for(int j=0;j<5;j++){
    uint64_t y[22];
    y[0] = cur[0+j];
    y[1] = cur[5+j];
    y[2] = cur[10+j];
    y[3] = cur[15+j];
    y[4] = cur[20+j];
    y[5] = cur[25+j];
    y[6] = y[0] ^ ROTL64(y[1],8);
    y[7] = y[1] ^ y[2];
    y[8] = y[2] ^ y[4];
    y[9] = y[4] ^ y[3];
    y[10] = y[3] ^ y[5];
    y[11] = y[5] ^ y[6];
    y[12] = y[6] ^ ROTL64(y[0],23);
    y[13] = y[7] ^ ROTL64(y[11],62);
    y[14] = y[13] ^ ROTL64(y[8],35);
    y[15] = y[14] ^ ROTL64(y[9],14);
    y[16] = y[15] ^ ROTL64(y[10],48);
    y[17] = y[16] ^ ROTL64(y[12],1);
    y[18] = y[15] ^ ROTL64(y[17],57);
    y[19] = y[18] ^ ROTL64(y[14],63);
    y[20] = y[11] ^ ROTL64(y[19],58);
    y[21] = y[20] ^ ROTL64(y[13],22);
    cur[0+j] = y[16];
    cur[5+j] = ROTL64(y[17],15);
    cur[10+j] = ROTL64(y[18],48);
    cur[15+j] = ROTL64(y[19],63);
    cur[20+j] = ROTL64(y[20],6);
    cur[25+j] = ROTL64(y[21],33);
  }
}
void pqf_taichi_sbox(uint64_t*);
static void P1920(uint64_t A[30],int b){
    static const uint8_t n1[16] = {0,1,2,4,3,5,6,7,13,14,15,16,15,18,11,20};
    static const uint8_t n2[16] = {1,2,4,3,5,6,0,11,8,9,10,12,17,14,19,13};
    static const uint8_t m[16] = {8,0,0,0,0,0,23,62,35,14,48,1,57,63,58,22};

    uint64_t tmp[30];
    uint64_t *cur = A;
    uint64_t *next = tmp;
    int t;
    for(t = 0;t < 12;t ++){
        // 1. MRM layer
        taichi_mrm_scalar(cur);
        // 2. S-box layer
        pqf_taichi_sbox(cur);
        // 3. K2 lane permutation
        next[9] = cur[0];
        next[19] = cur[1];
        next[29] = cur[2];
        next[8] = cur[3];
        next[18] = cur[4];
        next[28] = cur[5];
        next[7] = cur[6];
        next[17] = cur[7];
        next[27] = cur[8];
        next[6] = cur[9];
        next[16] = cur[10];
        next[26] = cur[11];
        next[5] = cur[12];
        next[15] = cur[13];
        next[25] = cur[14];
        next[4] = cur[15];
        next[14] = cur[16];
        next[24] = cur[17];
        next[3] = cur[18];
        next[13] = cur[19];
        next[23] = cur[20];
        next[2] = cur[21];
        next[12] = cur[22];
        next[22] = cur[23];
        next[1] = cur[24];
        next[11] = cur[25];
        next[21] = cur[26];
        next[0] = cur[27];
        next[10] = cur[28];
        next[20] = cur[29];
        // 4. Add round constants
        for (int j = 0; j < 5; j++){
            int q = (b - 1) * 60 + 5 * t + j;
            next[j] ^= RC[q]; 
        }

        uint64_t *swap;
        swap = cur;
        cur = next;
        next = swap;
    }
    if(cur != A){
        memcpy(A,tmp,30*sizeof(uint64_t));
    }
}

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
static void TaiChi_Hash(const unsigned char *msg,unsigned long long msg_len_bits,unsigned char *digest){
    uint64_t S[RATE_WORDS]={0};
    uint64_t L[CAPACITY_WORDS]={0};
    uint64_t R[CAPACITY_WORDS]={0};

    unsigned long long padded_len;
    padded_len = (msg_len_bits + 2 + RATE_BITS - 1) / RATE_BITS * RATE_BYTES;
    unsigned char *buf;
    buf = (unsigned char*)malloc(padded_len);
    if(buf == NULL){
        return;
    }
    memset(buf,0,padded_len);

    unsigned long long plen;
    plen = TaiChi_Padding(buf,msg,msg_len_bits);

    uint64_t M[RATE_WORDS]={0};
    unsigned long long blocks = plen/RATE_BYTES;
    unsigned long long i;
    for(i = 0;i < blocks;i ++){
        memcpy(M,buf+i*RATE_BYTES,RATE_BYTES);
        if(i == blocks-1){
            // Finalization
            TaiChi_Step(S,L,R,M,DOMAIN_FIN);
        }
        else{
            // Absorb
            TaiChi_Step(S,L,R,M,DOMAIN_AB);
        }
    }
    // 1024 > 896
    // Z <-- S0
    memcpy(digest,S,112);
    uint64_t tmp[14]={0};
    // Squeeze one time
    // S1 
    TaiChi_Step(S,L,R,tmp,DOMAIN_SQ);
    // Z || S1
    // Select 1024 bits
    memcpy(digest+112,S,16);
}

//Hash API
int CryptHash(int digest_len_bits,const unsigned char *msg,unsigned long long msg_len_bits,unsigned char *digest){

    if(digest_len_bits != TAICHI_INSTANCE){
        return -1;
    }
    TaiChi_Hash(msg,msg_len_bits,digest);
    return 0;
}