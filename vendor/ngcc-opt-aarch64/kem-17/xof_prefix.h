/* The submitted HEP context refresh changes only its first 26 bytes.
 * Detect complete zero blocks in the unchanged tail, without assuming that
 * callers initialized it to zero. General messages use the normal kernel. */
#include <arm_neon.h>
#include <string.h>
void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
void pqf_hep_sm3_zero(unsigned int *, unsigned long long);
#if defined(PQF_HEP_FIXED_TAIL)
void pqf_hep_sm3_tail208(unsigned int *);
#endif
static void pqf_hep_prefix_compress(unsigned int *state, const unsigned char *msg,
                                     unsigned long long blocks)
{
#if defined(PQF_HEP_FIXED_TAIL)
    if (blocks == 1) {
        static const unsigned char tail[64] = {
            [19] = 1, [20] = 0x80, [62] = 6, [63] = 0xa0
        };
        if (memcmp(msg, tail, sizeof(tail)) == 0) {
            pqf_hep_sm3_tail208(state);
            return;
        }
    }
#endif
    if (blocks == 3) {
        uint8x16_t any = vdupq_n_u8(0);
        for (unsigned k = 64; k < 192; k += 16)
            any = vorrq_u8(any, vld1q_u8(msg + k));
        if (vmaxvq_u8(any) == 0) {
            pqf_sm3_compress(state, msg, 1);
            pqf_hep_sm3_zero(state, 2);
            return;
        }
    }
    pqf_sm3_compress(state, msg, blocks);
}
#define pqf_sm3_compress pqf_hep_prefix_compress
