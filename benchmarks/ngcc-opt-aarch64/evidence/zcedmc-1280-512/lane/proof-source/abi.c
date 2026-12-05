#include <assert.h>
#include <stdint.h>
#include <stdio.h>
extern int pqf_abi_probe(uint64_t *, const uint64_t *, unsigned);
int main(void)
{
    uint64_t state[20]={0};
    const uint64_t constants[12]={0x58,0x38,0x3c0,0xd0,0x120,0x14,0x60,0x2c,0x380,0xf0,0x1a0,0x12};
    for (unsigned nr=0;nr<=12;nr++)
        for (unsigned i=0;i<100;i++) assert(!pqf_abi_probe(state,constants+12-nr,nr));
    puts("PASS 1300 ABI x19-x29 preservation and balanced aligned stack");
    return 0;
}
