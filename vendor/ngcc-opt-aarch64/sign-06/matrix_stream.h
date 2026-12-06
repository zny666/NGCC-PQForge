#ifndef PQF_COMPASS_SIG_MATRIX_STREAM_H
#define PQF_COMPASS_SIG_MATRIX_STREAM_H
#include <stdint.h>
#include <arm_neon.h>
#include <stddef.h>
#include <string.h>
void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);
void pqf_sm3_compress(uint32_t *, const unsigned char *, unsigned long long);

/* Private uniform-matrix sampler; preserve the submitted stream's exceptional
 * post-2048 construction: SM3(seed || nonce || outer_counter || 1).
 * Before that boundary the construction is SM3(seed || nonce || counter). */
typedef struct {
    uint32_t seed_words[8], nonce_word;
    uint64_t next_digest;
    uint8_t pending[128];
    size_t pos, available;
} pqf_sig_matrix_stream;

static void pqf_sig_matrix_init(pqf_sig_matrix_stream *s,
                               const uint8_t *seed, uint16_t nonce)
{
    for (unsigned k=0;k<8;++k) {
        const uint8_t *p=seed+4*k;
        s->seed_words[k]=(uint32_t)p[0]<<24|(uint32_t)p[1]<<16|
                         (uint32_t)p[2]<<8|p[3];
    }
    s->nonce_word=(uint32_t)(nonce&255)<<24|(uint32_t)(nonce>>8)<<16;
    s->next_digest=0;s->pos=s->available=0;
}

static void pqf_sig_matrix_refill(pqf_sig_matrix_stream *s,size_t remaining)
{
    static const uint32_t iv[8]={0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,
                                0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e};
    unsigned active=remaining>96?4:(unsigned)((remaining+31)/32);
    if (s->next_digest<64 && active>64-s->next_digest)
        active=(unsigned)(64-s->next_digest);
    uint32_t state[8][4],words[16][4]={{0}};
    for (unsigned lane=0;lane<4;++lane) {
        uint64_t index=s->next_digest+(lane<active?lane:0);
        uint32_t c=(uint32_t)index+1;
        for (unsigned k=0;k<8;++k) {
            state[k][lane]=iv[k];words[k][lane]=s->seed_words[k];
        }
        words[8][lane]=s->nonce_word|(c>>16);
        words[9][lane]=c<<16|(index<64?0x8000:0);
        words[10][lane]=index<64?0:0x00018000;
        words[15][lane]=index<64?304:336;
    }
    if (active==1) {
        uint32_t single[8];uint8_t block[64];
        memcpy(single,iv,sizeof(single));
        for (unsigned k=0;k<16;++k)
            for (unsigned b=0;b<4;++b)
                block[k*4+b]=(uint8_t)(words[k][0]>>(24-8*b));
        pqf_sm3_compress(single,block,1);
        for (unsigned k=0;k<8;++k)state[k][0]=single[k];
    } else pqf_sm3_compress4(state,words);
    if (active == 4) {
        for (unsigned k=0;k<8;k+=4) {
            uint32x4_t a=vreinterpretq_u32_u8(vrev32q_u8(vreinterpretq_u8_u32(vld1q_u32(state[k]))));
            uint32x4_t b=vreinterpretq_u32_u8(vrev32q_u8(vreinterpretq_u8_u32(vld1q_u32(state[k+1]))));
            uint32x4_t c=vreinterpretq_u32_u8(vrev32q_u8(vreinterpretq_u8_u32(vld1q_u32(state[k+2]))));
            uint32x4_t d=vreinterpretq_u32_u8(vrev32q_u8(vreinterpretq_u8_u32(vld1q_u32(state[k+3]))));
            uint64x2_t ab0=vreinterpretq_u64_u32(vzip1q_u32(a,b));
            uint64x2_t cd0=vreinterpretq_u64_u32(vzip1q_u32(c,d));
            uint64x2_t ab1=vreinterpretq_u64_u32(vzip2q_u32(a,b));
            uint64x2_t cd1=vreinterpretq_u64_u32(vzip2q_u32(c,d));
            vst1q_u8(s->pending+k*4, vreinterpretq_u8_u64(vzip1q_u64(ab0,cd0)));
            vst1q_u8(s->pending+32+k*4, vreinterpretq_u8_u64(vzip2q_u64(ab0,cd0)));
            vst1q_u8(s->pending+64+k*4, vreinterpretq_u8_u64(vzip1q_u64(ab1,cd1)));
            vst1q_u8(s->pending+96+k*4, vreinterpretq_u8_u64(vzip2q_u64(ab1,cd1)));
        }
    } else {
    for (unsigned lane=0;lane<active;++lane)
        for (unsigned k=0;k<8;++k)
            for (unsigned b=0;b<4;++b)
                s->pending[lane*32+k*4+b]=(uint8_t)(state[k][lane]>>(24-8*b));
    }
    s->next_digest+=active;s->pos=0;s->available=active*32;
}

static void pqf_sig_matrix_squeeze(uint8_t *out,size_t bytes,pqf_sig_matrix_stream *s)
{
    while(bytes) {
        if(s->pos==s->available)pqf_sig_matrix_refill(s,bytes);
        size_t take=s->available-s->pos;
        if(take>bytes)take=bytes;
        memcpy(out,s->pending+s->pos,take);
        s->pos+=take;out+=take;bytes-=take;
    }
}
#endif
