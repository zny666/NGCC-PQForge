_Static_assert(sizeof(unsigned int) == 4, "SM3 word ABI");
#define PQF_HEP_FIXED_TAIL 1
#include "../../xof_prefix.h"
#include "../../../_shared/sm3/xof.h"
#include "../../../_shared/sm3/aux_helpers.inc"

/* One complete counter-1 SM3 digest for the submitted 208-byte context.
 * Keep all context bytes, including a nonzero unchanged suffix. */
void pqf_hep_sm3_ctx208(const unsigned char *msg, unsigned char *out)
{
    unsigned int state[8] = {
        0x7380166fU,0x4914b2b9U,0x172442d7U,0xda8a0600U,
        0xa96f30bcU,0x163138aaU,0xe38dee4dU,0xb0fb0e4eU
    };
    unsigned char tail[64] = {0};
    memcpy(tail,msg+192,16);
    tail[19]=1;
    tail[20]=0x80;
    tail[62]=6;
    tail[63]=0xa0;
    pqf_hep_prefix_compress(state,msg,3);
    pqf_hep_prefix_compress(state,tail,1);
    for (unsigned i=0;i<8;i++) {
        out[4*i]=(unsigned char)(state[i]>>24);
        out[4*i+1]=(unsigned char)(state[i]>>16);
        out[4*i+2]=(unsigned char)(state[i]>>8);
        out[4*i+3]=(unsigned char)state[i];
    }
}
