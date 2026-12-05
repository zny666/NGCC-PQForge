#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

extern int CryptHash(int, const unsigned char *, unsigned long long, unsigned char *);
extern void ZuD1280_plain_Initialize(void *);
extern void ZuD1280_plain_AddBytes(void *, const unsigned char *, unsigned, unsigned);
extern void ZuD1280_plain_ExtractBytes(const void *, unsigned char *, unsigned, unsigned);
extern void ZuD1280_plain_OverwriteBytes(void *, const unsigned char *, unsigned, unsigned);
extern void ZuD1280_plain_OverwriteWithZeroes(void *, unsigned);
extern void ZuD1280_plain_ExtractAndAddBytes(const void *, const unsigned char *, unsigned char *, unsigned, unsigned);

int main(void) {
    unsigned char input[600], saved[600], output[224];
    unsigned long checks = 0, utilities = 0;
    const int outputs[] = {512, 768, 1024, 0, 1, 7, 8, 511, 513, 704, 769, 1025, 2048};
    for (unsigned bits = 0; bits <= 2200; ++bits) {
        for (unsigned offset = 0; offset < 8; ++offset) {
            memset(input, 0xa5, sizeof input);
            unsigned bytes = (bits + 7) / 8;
            for (unsigned i = 0; i < bytes; ++i) input[32+offset+i] = (unsigned char)(37*i+bits);
            memcpy(saved, input, sizeof input);
            for (unsigned j = 0; j < sizeof outputs / sizeof outputs[0]; ++j) {
                memset(output, 0xa5, sizeof output);
                int supported = j < 3;
                assert(CryptHash(outputs[j], input+32+offset, bits, output+32+offset) == (supported ? 0 : 1));
                assert(memcmp(input, saved, sizeof input) == 0);
                unsigned end = 32+offset+(supported ? outputs[j]/8 : 0);
                for (unsigned i = 0; i < 32+offset; ++i) assert(output[i] == 0xa5);
                for (unsigned i = end; i < sizeof output; ++i) assert(output[i] == 0xa5);
                ++checks;
            }
        }
    }
    for (unsigned offset = 0; offset <= 160; ++offset) {
        for (unsigned n = 0; n <= 160-offset; ++n) {
            struct { uint64_t left[4], state[20], right[4]; } guarded;
            memset(&guarded, 0xa5, sizeof guarded);
            unsigned char *state = (unsigned char *)guarded.state;
            ZuD1280_plain_Initialize(state);
            memset(input, 0x3c, sizeof input);
            ZuD1280_plain_AddBytes(state, input+1, offset, n);
            for (unsigned i = 0; i < 160; ++i) assert(state[i] == ((i >= offset && i < offset+n) ? 0x3c : 0));
            memset(output, 0xa5, sizeof output);
            ZuD1280_plain_ExtractBytes(state, output+1, offset, n);
            for (unsigned i = 0; i < n; ++i) assert(output[1+i] == 0x3c);
            assert(output[0] == 0xa5 && output[n+1] == 0xa5);
            ZuD1280_plain_ExtractAndAddBytes(state, input+1, output+1, offset, n);
            for (unsigned i = 0; i < n; ++i) assert(output[1+i] == 0);
            ZuD1280_plain_OverwriteBytes(state, input+1, offset, n);
            ZuD1280_plain_OverwriteWithZeroes(state, 160);
            for (unsigned i = 0; i < 160; ++i) assert(state[i] == 0);
            for (unsigned i = 0; i < 4; ++i) assert(guarded.left[i] == UINT64_C(0xa5a5a5a5a5a5a5a5) && guarded.right[i] == guarded.left[i]);
            ++utilities;
        }
    }
    printf("PASS %lu complete guarded API cases; %lu byte-utility cases\n", checks, utilities);
    return 0;
}
