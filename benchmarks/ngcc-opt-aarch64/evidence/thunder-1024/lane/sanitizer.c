#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include "CryptHash_AlgorithmInstance.h"

int main(void) {
    unsigned char input[1100], output[208];
    unsigned long checks = 0;
    for (unsigned bits = 0; bits <= 8193; ++bits) {
        for (unsigned offset = 0; offset < 8; ++offset) {
            memset(input, 0xa5, sizeof input);
            unsigned bytes = (bits + 7) / 8;
            for (unsigned i = 0; i < bytes; ++i)
                input[32 + offset + i] = (unsigned char)(i*37 + bits);
            unsigned char saved[1100];
            memcpy(saved, input, sizeof input);
            memset(output, 0xa5, sizeof output);
            assert(CryptHash((int)(bits % 2049), input + 32 + offset, bits, output + 32 + offset) == 0);
            assert(memcmp(input, saved, sizeof input) == 0);
            for (unsigned i = 0; i < 32 + offset; ++i) assert(output[i] == 0xa5);
            for (unsigned i = 160 + offset; i < sizeof output; ++i) assert(output[i] == 0xa5);
            ++checks;
        }
    }
    printf("PASS %lu complete CryptHash cases; input immutability and fixed128 output guards\n", checks);
    return 0;
}
