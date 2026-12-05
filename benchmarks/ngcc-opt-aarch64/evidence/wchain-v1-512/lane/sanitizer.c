#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include "CryptHash_AlgorithmInstance.h"
#include "wchain_c.h"
#include "drng.h"

int main(void) {
    unsigned char input[640], before[640], output[128], random[37], seed[48];
    const int outputs[] = {0,1,7,8,511,512,513,1024,2048};
    for (unsigned i = 0; i < sizeof(seed); ++i) seed[i] = (unsigned char)i;
    unsigned cases = 0;
    for (unsigned bits = 0; bits <= 4609; ++bits) {
        unsigned off = bits % 8;
        for (unsigned i = 0; i < sizeof(input); ++i) input[i] = (unsigned char)(i*37+bits);
        memcpy(before,input,sizeof(input));
        for (unsigned k = 0; k < sizeof(outputs)/sizeof(outputs[0]); ++k) {
            DRNG_ctx ctx;
            memset(output,0xA5,sizeof(output));
            memset(random,0xA5,sizeof(random));
            assert(init_random_number(&ctx,seed,sizeof(seed)) == 0);
            int rc = CryptHash(outputs[k],input+off,bits,output+32+off);
            assert(rc == (outputs[k] == 512 ? 0 : -1));
            unsigned start = 32+off, end = start+(outputs[k] == 512 ? 64 : 0);
            for (unsigned i = 0; i < sizeof(output); ++i)
                if (i < start || i >= end) assert(output[i] == 0xA5);
            assert(memcmp(input,before,sizeof(input)) == 0);
            assert(get_random_number(&ctx,random,sizeof(random)*8) == 0);
            if (outputs[k] == 512) {
                printf("%u %u ",bits,off);
                for (unsigned i = start; i < end; ++i) printf("%02x",output[i]);
                for (unsigned i = 0; i < sizeof(random); ++i) printf("%02x",random[i]);
                putchar('\n');
            }
            ++cases;
        }
    }
    printf("PASS %u guarded API cases\n",cases);
    return 0;
}
