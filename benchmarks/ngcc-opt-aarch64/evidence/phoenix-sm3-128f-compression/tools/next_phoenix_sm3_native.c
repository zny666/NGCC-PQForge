#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
void sm3(uint8_t *, const uint8_t *, size_t);
void sm3_inc_init(uint8_t *);
void sm3_inc_blocks(uint8_t *, const uint8_t *, size_t);
void sm3_inc_finalize(uint8_t *, uint8_t *, const uint8_t *, size_t);
void mgf1_sm3(unsigned char *, unsigned long, const unsigned char *, unsigned long);
int main(void) {
    const uint8_t answer[32] = {
        0x66,0xc7,0xf0,0xf4,0x62,0xee,0xed,0xd9,0xd1,0xf2,0xd4,0x6b,0xdc,0x10,0xe4,0xe2,
        0x41,0x67,0xc4,0x87,0x5c,0xf2,0xf7,0xa2,0x29,0x7d,0xa0,0x2b,0x8f,0x4b,0xa8,0xe0};
    uint8_t a[32],b[32],state[40],input[4096],output[129],expected[160],tail[4100];
    sm3(a,(const uint8_t *)"abc",3);
    if(memcmp(a,answer,32)) abort();
    for(size_t i=0;i<sizeof(input);i++)input[i]=(uint8_t)(i*13+7);
    for(size_t n=0;n<=4096;n++){
        sm3(a,input,n);
        sm3_inc_init(state);
        sm3_inc_blocks(state,input,n/64);
        sm3_inc_finalize(b,state,input+64*(n/64),n%64);
        if(memcmp(a,b,32))abort();
        if(n%31==0){
            memcpy(tail,input,n);
            for(unsigned j=0;j<5;j++){
                memset(tail+n,0,4);tail[n+3]=(uint8_t)j;
                sm3(expected+32*j,tail,n+4);
            }
            mgf1_sm3(output,sizeof(output),input,n);
            if(memcmp(output,expected,sizeof(output)))abort();
        }
    }
    puts("Phoenix SM3 known answer, incremental and MGF1 ASan/UBSan PASS");
    return 0;
}
