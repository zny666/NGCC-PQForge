/*
 * Static-only recovery candidate. These are historical, correctness-audited
 * experiments, selected per parameter from exploratory (not formal) evidence.
 * Keep their source bytes intact so the deferred gate can compare provenance.
 */
#include "CryptHash_AlgorithmInstance.h"

#if DIGEST_BIT_LENGTH == 512
#include "restored/unroll-blank-r2.inc"
#elif DIGEST_BIT_LENGTH == 768
#include "restored/force-inline-r2.inc"
#elif DIGEST_BIT_LENGTH == 1024
#include "restored/bounded-fold-r1.inc"
#else
#error "Neulaser supports only 512, 768 and 1024 bit instances"
#endif
