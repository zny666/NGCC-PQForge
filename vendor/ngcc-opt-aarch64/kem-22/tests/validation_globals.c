#include "drng.h"

/* Standalone differential libraries have independent deterministic RNG state. */
DRNG_ctx drng_algorithm;
