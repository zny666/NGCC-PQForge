#include "params.h"
#include "ntt.h"
#include "reduce.h"
#include <stdint.h>

const uint16_t omegas_inv_bitrev_montgomery[KEM_N / 2] = OMEGAS_INV_BITREV_MONTGOMERY;
const uint16_t psis_inv_montgomery[KEM_N] = PSIS_INV_MONTGOMERY;
const uint16_t zetas[KEM_N] = ZETAS;

extern void pqf_rudra_ntt(uint16_t *, const uint16_t *, const uint16_t *,
                          unsigned, unsigned, unsigned, unsigned, unsigned);

void ntt(uint16_t *r)
{
    pqf_rudra_ntt(r, zetas, psis_inv_montgomery, KEM_N, KEM_Q, QINV,
                 KEM_Q == 3329 ? 19 : 8, 0);
}

void invntt(uint16_t *r)
{
    pqf_rudra_ntt(r, omegas_inv_bitrev_montgomery, psis_inv_montgomery,
                 KEM_N, KEM_Q, QINV, KEM_Q == 3329 ? 19 : 8, 1);
}
