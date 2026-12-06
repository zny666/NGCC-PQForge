
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>
#include <sys/mman.h>
#include <unistd.h>
void mq_poly_pointwise_mul(int16_t *,int16_t *,int16_t *);
void ref_mq_poly_pointwise_mul(int16_t *,int16_t *,int16_t *);
void con_poly_mul_ntt(int16_t *,const int16_t *,const int16_t *);
void ref_con_poly_mul_ntt(int16_t *,const int16_t *,const int16_t *);
static uint32_t state=163;
static int16_t word(void) { state^=state<<13;state^=state>>17;state^=state<<5;return (int16_t)state; }
int main(void) {
    size_t checks=0,page=(size_t)sysconf(_SC_PAGESIZE);
    for(int fn=0;fn<2;++fn) for(int c=0;c<512;++c) {
        int16_t input[4096],control[4096],other[4096];
        for(int j=0;j<4096;++j) input[j]=c==0?0:c==1?-32768:c==2?32767:word();
        for(int alias=0;alias<8;++alias) {
            memcpy(control,input,sizeof(input));memcpy(other,input,sizeof(input));
            int ao=1024,bo=2048;
            int ro=alias==0?0:alias==1?ao:alias==2?bo:alias==3?ao-1:alias==4?ao+1:alias==5?bo-1:alias==6?bo+1:ao+16;
            if(fn) {
                ref_con_poly_mul_ntt(control+ro,control+ao,control+bo);
                con_poly_mul_ntt(other+ro,other+ao,other+bo);
            } else {
                ref_mq_poly_pointwise_mul(control+ro,control+ao,control+bo);
                mq_poly_pointwise_mul(other+ro,other+ao,other+bo);
            }
            assert(!memcmp(control,other,sizeof(control)));++checks;
        }
        for(int edge=0;edge<2;++edge) {
            char *maps[3];int16_t *p[3];int16_t expected[1024];
            for(int j=0;j<3;++j) {
                maps[j]=mmap(NULL,page*3,PROT_NONE,MAP_PRIVATE|MAP_ANON,-1,0);assert(maps[j]!=MAP_FAILED);
                assert(!mprotect(maps[j]+page,page,PROT_READ|PROT_WRITE));
                p[j]=(void*)(maps[j]+page+(edge?page-2048:0));
                memcpy(p[j],input+j*1024,2048);
            }
            if(fn) {ref_con_poly_mul_ntt(expected,p[1],p[2]);con_poly_mul_ntt(p[0],p[1],p[2]);}
            else {ref_mq_poly_pointwise_mul(expected,p[1],p[2]);mq_poly_pointwise_mul(p[0],p[1],p[2]);}
            assert(!memcmp(expected,p[0],2048));
            assert(!memcmp(p[1],input+1024,2048)&&!memcmp(p[2],input+2048,2048));
            for(int j=0;j<3;++j)assert(!munmap(maps[j],page*3));
            ++checks;
        }
    }
    printf("PASS %zu full-int16 model, alias and exact-page cases\n",checks);
}
