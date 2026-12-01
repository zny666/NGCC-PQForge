/* PQForge adapter. Upstream sources remain an external, pinned dependency. */
#include "internal.h"
#include "kem.h"
#include "hash.h"
#include <string.h>

static _Thread_local PQF_RANDOM_FN active_rng;
static _Thread_local void *active_user;

/* The upstream random.c is excluded; only calls inside this private DSO bind here. */
int randombytes(unsigned char *out, unsigned int len)
{
    return active_rng ? active_rng(active_user, out, len) : -1;
}

static int keygen(PQF_RANDOM_FN rng, void *user, uint8_t *pk, uint8_t *sk)
{
    PQF_RANDOM_FN old = active_rng; void *old_user = active_user;
    active_rng = rng; active_user = user;
    int result = scloud_kemkeygen(pk, sk);
    active_rng = old; active_user = old_user;
    return result ? PQF_ERR_RANDOM : PQF_OK;
}

static int encaps(PQF_RANDOM_FN rng, void *user, const uint8_t *pk,
                  uint8_t *ct, uint8_t *ss)
{
    PQF_RANDOM_FN old = active_rng; void *old_user = active_user;
    active_rng = rng; active_user = user;
    int result = scloud_kemencaps(pk, ct, ss);
    active_rng = old; active_user = old_user;
    return result ? PQF_ERR_RANDOM : PQF_OK;
}

static int validate_private(const uint8_t *sk)
{
    unsigned invalid = 0;
    uint8_t hash[scloudplus_hash_bytes];
    for (size_t i = 0; i < scloudplus_pke_sk; ++i)
        for (unsigned shift = 0; shift < 8; shift += 2)
            /* ShortPack uses 0b00=0, 0b01=+1, 0b11=-1; 0b10 is invalid. */
            invalid |= (((sk[i] >> shift) & 3u) == 2u);
    scloudplus_H(hash, sk + scloudplus_pke_sk, scloudplus_pk);
    for (size_t i = 0; i < sizeof(hash); ++i)
        invalid |= hash[i] ^ sk[scloudplus_pke_sk + scloudplus_pk + i];
    /* Local wipe avoids a dependency from the implementation back to core. */
    volatile uint8_t *p = hash;
    for (size_t i = 0; i < sizeof(hash); ++i) p[i] = 0;
    return invalid ? -1 : 0;
}

PQF_API const PQF_IMPL *PQF_IMPL_ID(void)
{
    static const PQF_IMPL impl = {
        { PQF_ALGORITHM_NAME, PQF_BACKEND_NAME, PQF_UPSTREAM_COMMIT,
          scloudplus_l, scloudplus_pk, scloudplus_kem_sk,
          scloudplus_ctx, scloudplus_ss, 1, 0 },
        keygen, encaps, scloud_kemdecaps, validate_private, scloudplus_pke_sk
    };
    return &impl;
}
