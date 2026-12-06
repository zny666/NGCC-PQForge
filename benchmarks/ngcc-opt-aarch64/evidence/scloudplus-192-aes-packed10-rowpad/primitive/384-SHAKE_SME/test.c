#include <stdint.h>
#include <stddef.h>
#include <string.h>
#include <arm_neon.h>
#define scloudplus_n 1664
#define scloudplus_seedA_bytes 16
#define scloudplus_a_bytes_per_row 2080
#define scloudplus_a_blocks_per_row 130
#define scloudplus_a_padded_bytes_per_row 2080
#define SHAKE128_RATE 168
#define SCLOUDPLUS_FAMILY_SHAKE 1
#define PACKSTRIDE (((scloudplus_a_bytes_per_row+167)/168)*168)
#define SCLOUDPLUS_SHAKE_ASM_SME 1
typedef struct {uint8_t seed[scloudplus_seedA_bytes],schedule[176];} a_state;
static int force_fallback,poison;
static inline uint16x8_t unpack10_x8_u16(const uint8_t *in)
{
    static const uint8_t gather_data[16] = {
        0, 1, 1, 2, 2, 3, 3, 4, 5, 6, 6, 7, 7, 8, 8, 9};
    static const int16_t shift_data[8] = {
        0, -2, -4, -6, 0, -2, -4, -6};
    const uint8x16_t bytes = vld1q_u8(in);
    const uint8x16_t gather = vld1q_u8(gather_data);
    const uint16x8_t windows = vreinterpretq_u16_u8(vqtbl1q_u8(bytes, gather));
    const uint16x8_t mask10 = vdupq_n_u16(0x03FF);

    return vandq_u16(vshlq_u16(windows, vld1q_s16(shift_data)), mask10);
}
static inline void unpack10_x16(const uint8_t *in, uint16_t *out)
{
    vst1q_u16(out, unpack10_x8_u16(in));
    vst1q_u16(out + 8U, unpack10_x8_u16(in + 10U));
}
#include <assert.h>
#include <stdio.h>
static uint8_t *base;
static unsigned char initialized[8*PACKSTRIDE+16];
static uint8_t byte_at(size_t r,size_t j){return (uint8_t)(r*73+j*29+17);}
static void rows_write(uint8_t *p,size_t n,size_t row){
    for(size_t j=0;j<n;j++){p[j]=byte_at(row,j);initialized[p-base+j]=1;}
}
static void aes_mock(uint32_t counter,size_t blocks,const uint8_t *seed,uint8_t *p){
    (void)seed;assert(blocks==8*scloudplus_a_blocks_per_row);
    size_t row=counter/scloudplus_a_blocks_per_row;
    for(size_t r=0;r<8;r++)rows_write(p+r*PACKSTRIDE,PACKSTRIDE,row+r);
}
static void shake2_mock(uint8_t *a,uint8_t *b,size_t n,
                        const uint8_t *sa,const uint8_t *sb,size_t m){
    uint32_t ra=0,rb=0;assert(m==scloudplus_seedA_bytes+4);
    for(size_t j=0;j<4;j++){ra|=(uint32_t)sa[scloudplus_seedA_bytes+j]<<(8*j);rb|=(uint32_t)sb[scloudplus_seedA_bytes+j]<<(8*j);}
    rows_write(a,n,ra);rows_write(b,n,rb);
}
static void shake8_mock(uint8_t *p,size_t stride,size_t n,const uint8_t *seed,uint32_t row){
    (void)seed;assert(stride==PACKSTRIDE);
    for(size_t r=0;r<8;r++)rows_write(p+r*stride,force_fallback?n:stride,row+r);
}
static int sm3_mock(uint8_t *out[8],size_t n,const uint8_t *seed,uint32_t row){
    (void)seed;for(size_t r=0;r<8;r++)rows_write(out[r],n,row+r);return 0;
}
static void check_unpack(const uint8_t *in,uint16_t *out){
    for(size_t j=0;j<26;j++)assert(initialized[in-base+j]);
    unpack10_x16(in,out);
}
#define AES128_CTR_zero_sch aes_mock
#define pqf_scloud_shake128x2 shake2_mock
#define pqf_scloud_shake128x8 shake8_mock
#define sm3_bounded_xof8_a_rows sm3_mock
static void a_rows8(a_state *st, size_t start, uint16_t *rows)
{
    uint8_t packed[8 * PACKSTRIDE + 16];
    memset(packed,poison,sizeof(packed));base=packed;memset(initialized,0,sizeof(initialized));
    /* Each x16 decoder reads 20 useful bytes plus six lookup-window bytes.
     * Generators fill every useful byte, including their fallback paths.
     * Initialize only the six-byte row tails before generating the rows;
     * a tail may cross a stride boundary and is then overwritten by that row.
     */
    _Static_assert(PACKSTRIDE >= scloudplus_a_bytes_per_row,
                   "A-row byte stride");
    for(size_t r=0;r<8;r++) {memset(packed+r*PACKSTRIDE+scloudplus_a_bytes_per_row,0,6);memset(initialized+r*PACKSTRIDE+scloudplus_a_bytes_per_row,1,6);}
#if defined(SCLOUDPLUS_FAMILY_AES)
    AES128_CTR_zero_sch((uint32_t)(start * scloudplus_a_blocks_per_row),
                       8 * scloudplus_a_blocks_per_row, st->schedule, packed);
#elif defined(SCLOUDPLUS_FAMILY_SHAKE)
#if defined(SCLOUDPLUS_SHAKE_ASM_SME)
    pqf_scloud_shake128x8(packed, PACKSTRIDE,
                         scloudplus_a_bytes_per_row, st->seed, (uint32_t)start);
#else
    uint8_t in[2][scloudplus_seedA_bytes + 4];
    memcpy(in[0], st->seed, scloudplus_seedA_bytes);
    memcpy(in[1], st->seed, scloudplus_seedA_bytes);
    for (size_t r = 0; r < 8; r += 2) {
        for (size_t k = 0; k < 2; ++k)
            for (size_t j = 0; j < 4; ++j)
                in[k][scloudplus_seedA_bytes + j] =
                    (uint8_t)((start + r + k) >> (8 * j));
        pqf_scloud_shake128x2(
            packed + r * scloudplus_a_padded_bytes_per_row,
            packed + (r + 1) * scloudplus_a_padded_bytes_per_row,
            scloudplus_a_bytes_per_row, in[0], in[1], sizeof(in[0]));
    }
#endif
#elif defined(SCLOUDPLUS_FAMILY_SM3)
    uint8_t *out[8];
    for (size_t r = 0; r < 8; ++r)
        out[r] = packed + r * scloudplus_a_padded_bytes_per_row;
    sm3_bounded_xof8_a_rows(out, scloudplus_a_bytes_per_row, st->seed,
                           (uint32_t)start);
#endif
    for (size_t r = 0; r < 8; ++r)
        for (size_t j = 0; j < scloudplus_n; j += 16)
            check_unpack(packed + r * PACKSTRIDE +
                         j * 10 / 8, rows + r * scloudplus_n + j);
}
int main(void){
    a_state st={{0},{0}};uint16_t out[8*scloudplus_n];size_t checks=0;
    for(size_t row=0;row<64;row++)for(force_fallback=0;force_fallback<2;force_fallback++)
        for(poison=0;poison<256;poison+=51){
            a_rows8(&st,row*8,out);
            for(size_t r=0;r<8;r++)for(size_t j=0;j<scloudplus_n;j++){
                size_t bit=10*j,pos=bit/8,shift=bit%8;
                uint32_t w=(uint32_t)byte_at(row*8+r,pos)|((uint32_t)byte_at(row*8+r,pos+1)<<8);
                assert(out[r*scloudplus_n+j]==((w>>shift)&1023));
            }
            checks++;
        }
    printf("PASS %zu initialized-read and independent decode cases\n",checks);
}
