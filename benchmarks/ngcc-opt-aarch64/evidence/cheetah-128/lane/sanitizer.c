#include <assert.h>
#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>

void sample_noise_vector(const uint8_t *, int16_t *, size_t);

int main(void)
{
    const size_t lengths[] = {0,1,2,3,7,8,9,127,639,640,641};
    for (size_t t = 0; t < sizeof(lengths)/sizeof(lengths[0]); ++t) {
        size_t n = lengths[t], bytes = (10*n+7)/8;
        uint8_t *in = malloc(bytes ? bytes : 1);
        int16_t *out = malloc((n+2)*sizeof(*out));
        for (size_t i = 0; i < bytes; ++i)
            in[i] = (uint8_t)(i*131+t*17);
        out[0] = out[n+1] = 12345;
        sample_noise_vector(in, out+1, n);
        for (size_t i = 0; i < n; ++i) {
            int expected = 0;
            for (size_t b = 0; b < 10; ++b) {
                int bit = (in[(10*i+b)/8] >> ((10*i+b)%8)) & 1;
                expected += b < 5 ? bit : -bit;
            }
            assert(out[i+1] == expected);
        }
        assert(out[0] == 12345 && out[n+1] == 12345);
        free(out);
        free(in);
    }
    puts("PASS ASan+UBSan: changed sampler only, exact-size buffers and tails");
    return 0;
}
