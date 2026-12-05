#include <assert.h>
#include <stdint.h>
#include <stdio.h>
extern uint8_t bf8_inv_sm4(uint8_t);
/* Carryless full product followed by polynomial long division. */
static unsigned product(unsigned a, unsigned b) {
    unsigned p = 0;
    for (unsigned i = 0; i < 8; ++i)
        if ((b >> i) & 1) p ^= a << i;
    for (int i = 14; i >= 8; --i)
        if ((p >> i) & 1) p ^= 0x1f5u << (i - 8);
    return p;
}
int main(void) {
    for (unsigned a = 0; a < 256; ++a) {
        unsigned expected = 0;
        if (a) {
            for (unsigned b = 1; b < 256; ++b)
                if (product(a, b) == 1) { expected = b; break; }
            assert(expected);
        }
        assert(bf8_inv_sm4((uint8_t)a) == expected);
    }
    puts("PASS 256 exhaustive inverses, independent polynomial product and inverse search, zero included");
}
