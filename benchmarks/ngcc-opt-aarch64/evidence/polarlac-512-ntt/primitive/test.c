
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <assert.h>
#include <sys/mman.h>
#include <unistd.h>
void mq_poly_ntt(int16_t *);void mq_poly_intt(int16_t *);
void con_poly_ntt(int16_t *);void con_poly_intt(int16_t *);
void ref_mq_poly_ntt(int16_t *);void ref_mq_poly_intt(int16_t *);
void ref_con_poly_ntt(int16_t *);void ref_con_poly_intt(int16_t *);
static uint32_t state=176;
static int16_t word(void){state^=state<<13;state^=state>>17;state^=state<<5;return (int16_t)state;}
int main(void) {
    void (*actual[4])(int16_t *)={mq_poly_ntt,mq_poly_intt,con_poly_ntt,con_poly_intt};
    void (*model[4])(int16_t *)={ref_mq_poly_ntt,ref_mq_poly_intt,ref_con_poly_ntt,ref_con_poly_intt};
    size_t page=(size_t)sysconf(_SC_PAGESIZE),checks=0;
    for(int fn=0;fn<4;++fn) for(int c=0;c<1024;++c) {
        int16_t input[1024],expected[1024],out[1026];
        for(int j=0;j<1024;++j) input[j]=c==0?0:c==1?-32768:c==2?32767:c==3?(j&1?32767:-32768):word();
        memcpy(expected,input,sizeof(input));model[fn](expected);
        memset(out,0xa5,sizeof(out));memcpy(out+1,input,sizeof(input));actual[fn](out+1);
        assert(!memcmp(out+1,expected,sizeof(input))&&out[0]==(int16_t)0xa5a5&&out[1025]==(int16_t)0xa5a5);++checks;
        for(int edge=0;edge<2;++edge){
            char *map=mmap(NULL,page*3,PROT_NONE,MAP_PRIVATE|MAP_ANON,-1,0);assert(map!=MAP_FAILED);
            assert(!mprotect(map+page,page,PROT_READ|PROT_WRITE));
            int16_t *p=(void *)(map+page+(edge?page-sizeof(input):0));
            memcpy(p,input,sizeof(input));actual[fn](p);
            assert(!memcmp(p,expected,sizeof(input)));assert(!munmap(map,page*3));++checks;
        }
    }
    printf("PASS %zu full-int16 transform and page-bound cases\n",checks);
}
