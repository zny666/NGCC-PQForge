#ifndef PQF_AIGIS_TARGET_H
#define PQF_AIGIS_TARGET_H

/* Resolve the delivered target headers before any private donor include. */
#if PARAMS == 1
#include "../../ngcc/sign-01/Implementations/Implementations/Reference_Implementation/Aigis-Sig+-I/params.h"
#include "../../ngcc/sign-01/Implementations/Implementations/Reference_Implementation/Aigis-Sig+-I/poly.h"
#elif PARAMS == 2
#include "../../ngcc/sign-01/Implementations/Implementations/Reference_Implementation/Aigis-Sig+-II/params.h"
#include "../../ngcc/sign-01/Implementations/Implementations/Reference_Implementation/Aigis-Sig+-II/poly.h"
#elif PARAMS == 3
#include "../../ngcc/sign-01/Implementations/Implementations/Reference_Implementation/Aigis-Sig+-III/params.h"
#include "../../ngcc/sign-01/Implementations/Implementations/Reference_Implementation/Aigis-Sig+-III/poly.h"
#else
#error "Aigis-Sig+ requires PARAMS=1, 2, or 3"
#endif

#if PARAM_N != 512 || PARAM_Q != 4171777 || QINV != 503339009U
#error "Aigis arithmetic contract changed"
#endif
#endif
