/* Component-only memory and AAPCS64 checks for the actual void APIs. */
#include "matrixmod.h"
#include <assert.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

extern int pqf_abi_probe(void *, uintptr_t, uintptr_t, uintptr_t,
                         uintptr_t, uintptr_t, uintptr_t);
extern void pqf_abi_bad_x19(void);
extern void pqf_abi_bad_d8(void);
typedef void (*binary)(Fq *, const Fq *, const Fq *, int);
typedef void (*combination)(Fq *, const Fq *, const Fq *, int, int);
typedef struct { unsigned char *base; Fq *data; size_t bytes; } guarded;

static guarded guard(size_t elements, int tail)
{
    size_t page = (size_t)sysconf(_SC_PAGESIZE), n = elements * sizeof(Fq);
    size_t body = ((n ? n : 1) + page - 1) / page * page;
    guarded g = {mmap(NULL, body + 2 * page, PROT_READ | PROT_WRITE,
                     MAP_PRIVATE | MAP_ANON, -1, 0), NULL, body + 2 * page};
    assert(g.base != MAP_FAILED);
    assert(!mprotect(g.base, page, PROT_NONE));
    assert(!mprotect(g.base + page + body, page, PROT_NONE));
    g.data = (Fq *)(g.base + page + (tail ? body - n : 0));
    return g;
}
static void release(guarded g) { assert(!munmap(g.base, g.bytes)); }
static void *symbol(void *h, const char *name)
{
    void *p = dlsym(h, name);
    if (!p) { fprintf(stderr, "%s: %s\n", name, dlerror()); exit(2); }
    return p;
}
static void call(void *fn, int op, Fq *out, Fq *a, Fq *b, int n, int count)
{
    if (op == 3) ((combination)fn)(out, a, b, count, n);
    else ((binary)fn)(out, a, b, n);
}
int main(int argc, char **argv)
{
    assert(argc == 3);
    assert(pqf_abi_probe((void *)pqf_abi_bad_x19, 0, 0, 0, 0, 0, 0));
    assert(pqf_abi_probe((void *)pqf_abi_bad_d8, 0, 0, 0, 0, 0, 0));
    void *old = dlopen(argv[1], RTLD_NOW | RTLD_LOCAL);
    void *new = dlopen(argv[2], RTLD_NOW | RTLD_LOCAL);
    assert(old && new);
    const char *names[] = {"pmod_mat_mul", "pmod_mat_vec_mul",
        "pmod_mat_transpose_vec_mul", "pmod_mat_linear_combination"};
    int dimensions[] = {1, 39, 40, 41, 81};
    unsigned cases = 0;
    for (int op = 0; op < 4; ++op) {
        void *scalar = symbol(old, names[op]), *candidate = symbol(new, names[op]);
        for (unsigned d = 0; d < sizeof(dimensions)/sizeof(dimensions[0]); ++d)
        for (int tail = 0; tail < 2; ++tail)
        for (int noncanonical = 0; noncanonical < 2; ++noncanonical) {
            int n = dimensions[d], count = n == 40 ? 40 : 7;
            size_t al = (size_t)n*n*(op == 3 ? count : 1);
            size_t bl = op == 0 ? (size_t)n*n : op == 3 ? (size_t)count : (size_t)n;
            size_t ol = op == 0 || op == 3 ? (size_t)n*n : (size_t)n;
            guarded a = guard(al, tail), b = guard(bl, tail);
            guarded out = guard(ol, tail), expected = guard(ol, tail);
            for (size_t i = 0; i < al; ++i) a.data[i] = (i*71+4092)%4093;
            for (size_t i = 0; i < bl; ++i) b.data[i] = (i*37+1)%4093;
            if (noncanonical) { a.data[al-1] = 65535; b.data[bl-1] = 65535; }
            call(scalar, op, expected.data, a.data, b.data, n, count);
            call(candidate, op, out.data, a.data, b.data, n, count);
            assert(!memcmp(out.data, expected.data, ol*sizeof(Fq)));
            assert(!pqf_abi_probe(candidate, (uintptr_t)out.data,
                (uintptr_t)a.data, (uintptr_t)b.data,
                op == 3 ? count : n, op == 3 ? n : 0, 0));
            assert(!memcmp(out.data, expected.data, ol*sizeof(Fq)));
            /* Differential aliases preserve scalar sequential combination semantics. */
            Fq *copy = malloc(al*sizeof(Fq));
            assert(copy);
            memcpy(copy, a.data, al*sizeof(Fq));
            call(scalar, op, copy, copy, b.data, n, count);
            call(candidate, op, a.data, a.data, b.data, n, count);
            assert(!memcmp(a.data, copy, al*sizeof(Fq)));
            free(copy);
            release(a); release(b); release(out); release(expected);
            ++cases;
        }
    }
    printf("PASS %u guard-page, differential alias and AAPCS64 cases\n", cases);
    assert(!dlclose(old) && !dlclose(new));
}
