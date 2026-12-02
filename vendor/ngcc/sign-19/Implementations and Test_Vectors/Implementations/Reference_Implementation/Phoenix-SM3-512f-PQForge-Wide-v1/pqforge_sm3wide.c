#include <stdint.h>
#include <string.h>
#include "params.h"
#include "context.h"
#include "hash_sm3.h"

/* Fixed labels and BE16 output length bind this independent v1 instance. */
void pqforge_sm3wide_expand(unsigned char *out, const unsigned char digest[32],
                           const char *domain)
{
    static const char prefix[] = "PQForge/Phoenix/SM3Wide/v1/";
    unsigned char input[sizeof(prefix) - 1 + 16 + 2 + 32];
    size_t used = sizeof(prefix) - 1;
    size_t label_len = strlen(domain);
    memcpy(input, prefix, used);
    memcpy(input + used, domain, label_len);
    used += label_len;
    input[used++] = (unsigned char)(SPX_N >> 8);
    input[used++] = (unsigned char)SPX_N;
    memcpy(input + used, digest, 32);
    mgf1_sm3(out, SPX_N, input, used + 32);
}
