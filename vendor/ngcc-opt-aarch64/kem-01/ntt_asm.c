#include "params.h"
#include <stdint.h>
#if PARAM_Q != 3329 || NTT_DIM != 128 || PARAMS < 1 || PARAMS > 3
#error "Only registered Aigis-Enc+ parameter contracts are supported"
#endif
#define ntt pqf_aigis_oracle_ntt
#define invntt pqf_aigis_oracle_invntt
#if PARAMS == 1
#include "retained/1_ntt.c"
#elif PARAMS == 2
#include "retained/2_ntt.c"
#else
#include "retained/3_ntt.c"
#endif
#undef ntt
#undef invntt
void pqf_aigis_fwd128(int16_t *, const int16_t *);
void pqf_aigis_inv128(int16_t *, const int16_t *);
void ntt(int16_t *a) { pqf_aigis_fwd128(a, zetas); }
void invntt(int16_t *a) { pqf_aigis_inv128(a, zetas_inv); }
