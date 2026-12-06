/* Inject failures without modifying production allocations or diagnostics. */
#include <assert.h>
#include <stdlib.h>
#include <string.h>
static unsigned calls, fail_at;
static void *test_malloc(size_t n)
{
    if (++calls == fail_at) return NULL;
    return malloc(n);
}
#define malloc test_malloc
#include "xof.h"
#include "aux_helpers.inc"
#undef malloc
int main(void)
{
    unsigned char input[64]={0}, output[128];
    for (unsigned fail=1;fail<=2;++fail) {
        calls=0; fail_at=fail;
        memset(output,0xa5,sizeof(output));
        assert(pseudoXOF(1024,input,511,output)==-2);
        assert(calls==fail);
        for (unsigned k=0;k<sizeof(output);++k) assert(output[k]==0xa5);
    }
    calls=0; fail_at=0;
    assert(pseudoXOF(1024,input,511,output)==0);
    assert(calls==2);
    memset(output,0xa5,sizeof(output));
    assert(sm3hash(255,input,1,output)==-4);
    assert(pseudohash(256,input,1,output)==-4);
    for (unsigned k=0;k<sizeof(output);++k) assert(output[k]==0xa5);
    return 0;
}
