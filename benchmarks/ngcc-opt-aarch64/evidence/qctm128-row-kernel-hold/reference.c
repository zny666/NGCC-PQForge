
#include <stdint.h>
#include <stddef.h>
void pqf_qctm_row(uint32_t *out,const uint32_t *src,size_t n,uint32_t loga,const uint32_t *exp,const uint32_t *log,uint32_t order,unsigned m){
    for(size_t i=0;i<n;i++){uint32_t y=src[i],sum=loga+log[y];out[i]^=y?exp[(sum&order)+(sum>>m)]:0;}
}
