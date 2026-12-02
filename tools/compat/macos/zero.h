#ifndef PQF_COMPAT_ZERO_H
#define PQF_COMPAT_ZERO_H
#include <stddef.h>
static inline void pqf_reference_bzero(void *p, size_t n)
{
    volatile unsigned char *v = p;
    while (n--) *v++ = 0;
}
#define explicit_bzero pqf_reference_bzero
#endif
