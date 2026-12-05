#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include "CryptHash_AlgorithmInstance.h"

int main(void)
{
    static const int outputs[] = {1,7,8,504,511,512,513,768,1024,1032};
    unsigned char input[1024], original[1024], output[320];
    unsigned long cases = 0;
    for (unsigned bits = 0; bits <= 2200; ++bits) {
        for (unsigned i = 0; i < sizeof(input); ++i)
            input[i] = (unsigned char)(i * 37 + bits);
        memcpy(original, input, sizeof(input));
        for (unsigned j = 0; j < sizeof(outputs)/sizeof(outputs[0]); ++j) {
            memset(output, 0xa5, sizeof(output));
            int requested = outputs[j];
            int rc = CryptHash(requested, input + 1, bits, output + 33);
            unsigned written = (requested == 512 || requested == 768 || requested == 1024) ? requested/8 : 0;
            assert(rc == (written ? 0 : 1));
            assert(memcmp(input, original, sizeof(input)) == 0);
            for (unsigned k = 0; k < 33; ++k) assert(output[k] == 0xa5);
            for (unsigned k = 33 + written; k < sizeof(output); ++k) assert(output[k] == 0xa5);
            ++cases;
        }
    }
    printf("PASS %lu complete API guarded cases\n", cases);
    return 0;
}
