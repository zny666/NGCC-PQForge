/* COMPASS-KEM auxiliary hashing: auxfunc_rvv.inc is the reference ICCS
 * auxfunc.c with only sm3_bit_compress delegated to the shared K3 hardware
 * kernel. It is retained verbatim (renamed) except for pseudoXOF, which is the
 * dominant SM3 consumer.
 *
 * xof_absorb asks for XOF_BUFFER_SIZE = 8192 bytes, i.e. 256 counter blocks per
 * matrix entry, and gen_matrix runs K*K entries in both keygen and encaps. The
 * reference rebuilds the whole padded block for every counter: memset 64,
 * memcpy of the message, the padding bit, a second memset, two big-endian length
 * stores and 32 big-endian digest byte stores, then one compression. Only four
 * counter bytes actually change between iterations.
 *
 * When the message is byte-aligned and message+counter+padding fits in one
 * block, the block is built once and each iteration patches the counter, resets
 * the IV, compresses and emits the digest with word stores. Everything else -
 * domain separation, counter order, truncation, the final normalize, and every
 * multi-block or bit-aligned case - falls through to the reference.
 */
#define pseudoXOF pqf_ref_pseudoXOF
#include "auxfunc_rvv.inc"
#undef pseudoXOF

#include <stdint.h>
#include <string.h>

void pqf_sm3_hw_compress(unsigned int *, const unsigned char *, unsigned long long);

static const unsigned int pqf_sm3_iv[8] = {
    0x7380166F, 0x4914B2B9, 0x172442D7, 0xDA8A0600,
    0xA96F30BC, 0x163138AA, 0xE38DEE4D, 0xB0FB0E4E
};

#define PQF_PUT32(a, b) ((a)[0] = (unsigned char)((b) >> 24), \
                         (a)[1] = (unsigned char)((b) >> 16), \
                         (a)[2] = (unsigned char)((b) >> 8),  \
                         (a)[3] = (unsigned char)(b))

int pseudoXOF(unsigned long long output_len_bits, const unsigned char *msg,
              unsigned long long msg_len_bits, unsigned char *output)
{
    const unsigned long long msg_bytes = (msg_len_bits + 7) / 8;
    const unsigned long long out_bytes = (output_len_bits + 7) / 8;
    const unsigned long long nblocks = (output_len_bits + 255) / 256;

    /* remain = msg_len_bits + 32 must stay <= 512 - 65 so the reference pads
     * into a single block, and the counter must land on a byte boundary. */
    if ((msg_len_bits & 7) != 0 || msg_bytes + 4 > 55 || nblocks == 0)
        return pqf_ref_pseudoXOF(output_len_bits, msg, msg_len_bits, output);

    unsigned char block[64];
    memset(block, 0, sizeof(block));
    memcpy(block, msg, (size_t)msg_bytes);
    block[msg_bytes + 4] = 0x80;
    const unsigned long long total_bits = msg_len_bits + 32;
    for (unsigned i = 0; i < 8; i++)
        block[56 + i] = (unsigned char)(total_bits >> (56 - 8 * i));

    unsigned int dgst[8];
    unsigned long long done = 0;
    for (unsigned long long ct = 1; ct <= nblocks; ct++) {
        block[msg_bytes + 0] = (unsigned char)(ct >> 24);
        block[msg_bytes + 1] = (unsigned char)(ct >> 16);
        block[msg_bytes + 2] = (unsigned char)(ct >> 8);
        block[msg_bytes + 3] = (unsigned char)ct;
        memcpy(dgst, pqf_sm3_iv, sizeof(dgst));
        pqf_sm3_hw_compress(dgst, block, 1);
        unsigned long long take = out_bytes - done;
        unsigned char *dst = output + done;
        if (take >= 32) {
            /* Whole blocks go straight out; only the final partial block needs
             * a staging buffer so the write stays inside the caller's buffer. */
            for (unsigned i = 0; i < 8; i++) {
                uint32_t be = __builtin_bswap32(dgst[i]);
                memcpy(dst + 4 * i, &be, 4);
            }
            take = 32;
        } else {
            unsigned char tmp[32];
            for (unsigned i = 0; i < 8; i++) {
                uint32_t be = __builtin_bswap32(dgst[i]);
                memcpy(tmp + 4 * i, &be, 4);
            }
            memcpy(dst, tmp, (size_t)take);
        }
        done += take;
    }
    if (output_len_bits % 256 != 0) {
        unsigned long long full = output_len_bits / 8;
        unsigned long long rem = output_len_bits % 8;
        if (rem > 0)
            output[full] = (unsigned char)(output[full] & ~((1 << (8 - rem)) - 1));
    }
    return 0;
}
