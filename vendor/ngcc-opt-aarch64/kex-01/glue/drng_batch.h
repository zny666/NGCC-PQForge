/* Preserve the ICCS generator's sequence V, V+1, ... (440-bit BE integers).
 * State update, truncation, and reseed counter handling remain in its helper. */
static void pqf_drng_hashgen(unsigned char data[55], unsigned long long m,
                             unsigned long long bytes, unsigned char *out)
{
    const uint32_t iv[8] = {0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,
                           0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e};
    for (unsigned long long base = 0; base < m;) {
        unsigned width = m-base > 4 ? 8 : 4;
        unsigned active = m-base < width ? (unsigned)(m-base) : width;
        unsigned char tails[8][128] = {{0}}, digests[8][32];
        for (unsigned lane = 0; lane < active; ++lane) {
            memcpy(tails[lane], data, 55);
            tails[lane][55] = 0x80;
            tails[lane][62] = 1;
            tails[lane][63] = 0xb8;
            for (unsigned k = 55; k; --k)
                if (++data[k-1]) break;
        }
        if (active == 1) {
            uint32_t single[8];
            memcpy(single, iv, sizeof(single));
            pqf_sm3_compress(single, tails[0], 1);
            for (unsigned k = 0; k < 8; ++k)
                for (unsigned byte = 0; byte < 4; ++byte)
                    digests[0][k*4+byte] = single[k] >> (24-8*byte);
        } else if (width == 8) {
            pqf_tail_hash8(tails, 1, iv, digests);
        } else {
            pqf_tail_hash4(tails, 1, iv, digests);
        }
        unsigned long long offset = base*32;
        unsigned len = bytes-offset < active*32 ? (unsigned)(bytes-offset) : active*32;
        memcpy(out+offset, digests, len);
        base += active;
    }
}
