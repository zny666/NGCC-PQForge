#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "matrixmod.h"

typedef void (*binary_fn)(Fq *, const Fq *, const Fq *, int);
#ifdef PQF_BIND_MODULE
#include <dlfcn.h>
static binary_fn binary[3];
static void (*combination)(Fq *, const Fq *, const Fq *, int, int);
int component_bind(const char *path)
{
    void *h = dlopen(path, RTLD_NOW | RTLD_LOCAL);
    if (!h) return -1;
    binary[0] = (binary_fn)dlsym(h, "pmod_mat_mul");
    binary[1] = (binary_fn)dlsym(h, "pmod_mat_vec_mul");
    binary[2] = (binary_fn)dlsym(h, "pmod_mat_transpose_vec_mul");
    combination = (void (*)(Fq *, const Fq *, const Fq *, int, int))
        dlsym(h, "pmod_mat_linear_combination");
    return binary[0] && binary[1] && binary[2] && combination ? 0 : -1;
}
#else
static binary_fn const binary[] = {
    pmod_mat_mul, pmod_mat_vec_mul, pmod_mat_transpose_vec_mul
};
#define combination pmod_mat_linear_combination
#endif

/* Component-only dispatch: no protocol or full-gate assertion. */
int component_call(unsigned op, Fq *out, const Fq *a, const Fq *b,
                   int count, int n)
{
    if (op > 3 || n < 1 || n > 81 || count < 0 || count > 81)
        return -1;
    if (op < 3) binary[op](out, a, b, n);
    else combination(out, a, b, count, n);
    return 0;
}

double component_batch(unsigned op, Fq *out, const Fq *a, const Fq *b,
                       unsigned repeats)
{
    struct timespec start, end;
    clock_gettime(CLOCK_MONOTONIC, &start);
    for (unsigned i = 0; i < repeats; ++i) {
        if (op < 3) binary[op](out, a, b, 40);
        else combination(out, a, b, 40, 40);
    }
    clock_gettime(CLOCK_MONOTONIC, &end);
    return (end.tv_sec - start.tv_sec) * 1e9 + end.tv_nsec - start.tv_nsec;
}
