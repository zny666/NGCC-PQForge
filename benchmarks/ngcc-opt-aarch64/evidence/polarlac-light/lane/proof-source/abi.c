#include <assert.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>

extern int abi_probe(void *, void *);

int main(int argc, char **argv)
{
    assert(argc == 2);
    void *dll = dlopen(argv[1], RTLD_LOCAL | RTLD_NOW);
    assert(dll);
    int16_t a[256];
    unsigned calls = 0;
    const char *names[] = {"mq_poly_ntt", "mq_poly_intt"};
    for (unsigned i = 0; i < 2; ++i) {
        void *fn = dlsym(dll, names[i]);
        assert(fn);
        for (unsigned c = 0; c < 1000; ++c) {
            for (unsigned j = 0; j < 256; ++j) a[j] = (int16_t)(c * 256 + j);
            assert(abi_probe(a, fn) == 0);
            ++calls;
        }
    }
    printf("PASS calls=%u x19-x29 d8-d15.low64 SP\n", calls);
    return 0;
}
