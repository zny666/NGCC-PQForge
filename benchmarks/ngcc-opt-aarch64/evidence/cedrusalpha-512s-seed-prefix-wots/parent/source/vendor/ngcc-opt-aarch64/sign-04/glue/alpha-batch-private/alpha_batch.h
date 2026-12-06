#ifndef PQF_ALPHA_BATCH_H
#define PQF_ALPHA_BATCH_H
#include <stdint.h>

/* Private, fixed-shape interface. Zero/invalid shapes leave output untouched.
 * Input rows are staged before output writes, permitting input/output aliasing. */
int pqf_alpha_xof64(unsigned char out[4][64],
                    const unsigned char msg[4][160],
                    unsigned count, unsigned bytes);
#endif
