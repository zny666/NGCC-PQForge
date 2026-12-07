/* SPDX-License-Identifier: MIT */
#include "SIG_AlgorithmInstance.h"
/* Larger output widths amortize the four-vector tile; smaller parameters
 * share each source load across eight rows. DOVE128 keeps its predecessor. */
#if DOVE_PARAM_SET == DOVE512
#include "matrix_panel_4x64.inc"
#else
#include "matrix_panel_8x32.inc"
#endif
