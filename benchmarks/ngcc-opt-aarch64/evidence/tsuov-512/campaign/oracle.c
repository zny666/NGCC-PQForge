#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

extern void pqf_tsuov512_dot4(const uint8_t *, const uint8_t *,
                            const uint8_t *, const uint8_t *, size_t, uint32_t *);
static unsigned cases;
static void check(const uint8_t *a, const uint8_t *b, const uint8_t *c,
                  const uint8_t *d, size_t n) {
    uint64_t wide[4] = {0};
    struct { uint32_t before, out[4], after; } result;
    memset(&result, 0xA5, sizeof result);
    for (size_t i = 0; i < n; i++) {
        wide[0] += (uint64_t)a[i]*c[i]; wide[1] += (uint64_t)b[i]*d[i];
        wide[2] += (uint64_t)a[i]*d[i]; wide[3] += (uint64_t)b[i]*c[i];
    }
    pqf_tsuov512_dot4(a,b,c,d,n,result.out);
    for (int j=0;j<4;j++) assert(result.out[j] == (uint32_t)wide[j]);
    assert(result.before == 0xA5A5A5A5 && result.after == 0xA5A5A5A5);
    cases++;
}
int main(void) {
    uint8_t *p=malloc(4*71032), *snapshot=malloc(4*71032);
    assert(p && snapshot);
    for (int pattern=0;pattern<4;pattern++) {
        for (size_t i=0;i<4*71032;i++)
            p[i]=pattern==0 ? 255 : pattern==1 ? (i%31) :
                 pattern==2 ? (i*73+i/256)%256 : 0;
        memcpy(snapshot,p,4*71032);
        for (size_t n=0;n<=1024;n++) for (size_t offset=0;offset<16;offset++) {
            check(p+offset,p+71032+((offset+3)%16),
                  p+142064+((offset+7)%16),p+213096+((offset+11)%16),n);
            check(p+offset,p+offset,p+offset+1,p+offset+3,n);
        }
        check(p,p+71032,p+142064,p+213096,70000);
        assert(!memcmp(p,snapshot,4*71032));
    }
    size_t page=(size_t)sysconf(_SC_PAGESIZE);
    uint8_t *maps[4];
    for (int j=0;j<4;j++) {
        maps[j]=mmap(NULL,page*2,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
        assert(maps[j]!=MAP_FAILED);
        assert(!mprotect(maps[j]+page,page,PROT_NONE));
        memset(maps[j],255-j,page);
    }
    for (size_t n=0;n<256;n++)
        check(maps[0]+page-n,maps[1]+page-n,maps[2]+page-n,maps[3]+page-n,n);
    for (int j=0;j<4;j++) assert(!munmap(maps[j],page*2));
    free(p); free(snapshot);
    printf("PASS %u independent uint64 oracle cases; byte range 0..255, field range 0..30, offsets, tails, aliasing, uint32 wrap, protected input boundaries\n",cases);
}
