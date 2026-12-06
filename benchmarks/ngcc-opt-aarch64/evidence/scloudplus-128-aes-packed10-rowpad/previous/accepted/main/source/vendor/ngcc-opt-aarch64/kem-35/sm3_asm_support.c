/* FEAT_SHA3 does not imply FEAT_SM3 on Apple Silicon. */
#undef __ARM_FEATURE_SM3
#include "neon/sm3_aarch64.c"
