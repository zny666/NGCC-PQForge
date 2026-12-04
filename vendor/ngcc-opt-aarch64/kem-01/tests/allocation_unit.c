/* Failure injection belongs to diagnostics, never production glue. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned calls, fail_at;
static void *injected_malloc(size_t size)
{
    if (++calls == fail_at) return NULL;
    return malloc(size);
}
#define malloc injected_malloc
#ifdef PQF_DRNG
#ifdef PQF_OPTIMIZED
#include "../drng_asm.c"
#else
#include PQF_REFERENCE_DRNG
#endif
#else
#ifdef PQF_OPTIMIZED
#include "../auxfunc_asm.c"
#else
#include PQF_REFERENCE_AUX
#endif
#endif
#undef malloc

int main(int argc, char **argv)
{
    if (argc != 4) return 2;
    unsigned operation = (unsigned)strtoul(argv[1], NULL, 10);
    unsigned bits = (unsigned)strtoul(argv[2], NULL, 10);
    fail_at = (unsigned)strtoul(argv[3], NULL, 10);
    unsigned char input[96], output[192];
    for (unsigned i = 0; i < sizeof(input); ++i) input[i] = (unsigned char)(i*13);
    memset(output, 0xa5, sizeof(output));
#ifdef PQF_DRNG
    DRNG_ctx state;
    memset(&state, 0xa5, sizeof(state));
    int rc = init_random_number(&state, input, bits);
    if (!rc) get_random_number(&state, output, 1031);
#else
    int rc = operation == 0 ? pseudoXOF(bits, input, 511, output)
                           : pseudohash(bits, input, 511, output);
#endif
    printf("%d %u ", rc, calls);
    for (unsigned i = 0; i < sizeof(output); ++i) printf("%02x", output[i]);
#ifdef PQF_DRNG
    const unsigned char *bytes = (const unsigned char *)&state;
    for (unsigned i = 0; i < sizeof(state); ++i) printf("%02x", bytes[i]);
#endif
    puts("");
    return 0;
}
