#include <assert.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>

extern int abi_probe(uint64_t *, void (*)(uint64_t *));

int main(int argc, char **argv) {
    assert(argc == 2);
    void *lib = dlopen(argv[1], RTLD_LOCAL | RTLD_NOW);
    assert(lib);
    void (*permute)(uint64_t *) = (void (*)(uint64_t *))dlsym(lib, "ZuD1280_plain_Permute_12rounds");
    assert(permute);
    uint64_t state[20] = {0};
    for (unsigned i = 0; i < 1000; ++i) assert(abi_probe(state, permute) == 0);
    puts("PASS 1000 ABI calls: x19-x29, d8-d15 low64, SP preserved");
    assert(dlclose(lib) == 0);
    return 0;
}
