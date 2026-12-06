#ifndef CEDRUSC_FORS_PREFIX_H
#define CEDRUSC_FORS_PREFIX_H

#include <stdint.h>
#include "context.h"

#if defined(__GNUC__)
#define CEDRUSC_PRIVATE __attribute__((visibility("hidden")))
#else
#define CEDRUSC_PRIVATE
#endif

/* One live key, owned by a synchronous FORS invocation, never by a keypair. */
struct cedrusc_prefix_scope {
    unsigned char block[64];
    uint32_t state[8];
    unsigned valid;
};

CEDRUSC_PRIVATE int cedrusc_scoped_xof(
    struct cedrusc_prefix_scope *, unsigned long long, const unsigned char *,
    unsigned long long, unsigned char *);

#endif
