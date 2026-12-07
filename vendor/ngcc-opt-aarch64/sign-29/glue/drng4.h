/* Four independent leaf streams; no state is shared between API calls. */
static void tins_hash4(const unsigned char *msg[4], size_t len,
                       unsigned char out[4][32])
{
    uint32_t state[8][4], words[16][4];
    unsigned char padded[4][256] = {{0}};
    uint32_t iv[8];
    sm3_bit_init(iv);
    size_t blocks = (len + 9 + 63) / 64;
    for (unsigned lane = 0; lane < 4; ++lane) {
        memcpy(padded[lane], msg[lane], len);
        padded[lane][len] = 0x80;
        for (unsigned j = 0; j < 8; ++j)
            padded[lane][blocks * 64 - 1 - j] = (uint64_t)(len * 8) >> (8*j);
        for (unsigned j = 0; j < 8; ++j) state[j][lane] = iv[j];
    }
    for (size_t b = 0; b < blocks; ++b) {
        for (unsigned j = 0; j < 16; ++j)
            for (unsigned lane = 0; lane < 4; ++lane) {
                const unsigned char *p = padded[lane] + b*64 + j*4;
                words[j][lane] = (uint32_t)p[0]<<24 | (uint32_t)p[1]<<16 |
                                (uint32_t)p[2]<<8 | p[3];
            }
        pqf_sm3_compress4(state, words);
    }
    for (unsigned lane = 0; lane < 4; ++lane)
        for (unsigned j = 0; j < 8; ++j)
            PUT32(out[lane] + j*4, state[j][lane]);
}

void tins_init4(DRNG_ctx *ctx, const unsigned char *salt, size_t saltlen,
                const unsigned char *seeds, size_t seedlen)
{
    unsigned char msg[4][256], hash[4][32], material[4][64];
    const unsigned char *ptr[4] = {msg[0],msg[1],msg[2],msg[3]};
    memset(ctx, 0, 4*sizeof(*ctx));
    for (unsigned stage = 0; stage < 2; ++stage) {
        size_t len = stage ? 56 : saltlen + seedlen;
        for (unsigned lane = 0; lane < 4; ++lane) {
            u32_to_u8_big_endian(8*SEEDLEN, msg[lane]+1);
            if (!stage) {
                memcpy(msg[lane]+5, salt, saltlen);
                memcpy(msg[lane]+5+saltlen, seeds+lane*seedlen, seedlen);
            } else {
                msg[lane][5] = 0;
                memcpy(msg[lane]+6, ctx[lane].V, SEEDLEN);
            }
        }
        for (unsigned counter = 1; counter <= 2; ++counter) {
            for (unsigned lane = 0; lane < 4; ++lane) msg[lane][0] = counter;
            tins_hash4(ptr, len+5, hash);
            for (unsigned lane = 0; lane < 4; ++lane)
                memcpy(material[lane]+(counter-1)*32, hash[lane], 32);
        }
        for (unsigned lane = 0; lane < 4; ++lane)
            memcpy(stage ? ctx[lane].C : ctx[lane].V, material[lane], SEEDLEN);
    }
    for (unsigned lane = 0; lane < 4; ++lane)
        ctx[lane].reseed_counter[SEEDLEN-1] = 1;
}

void tins_generate4(DRNG_ctx *ctx, unsigned char *out, size_t stride,
                    unsigned long long bits, int excluded)
{
    if (excluded >= 0) {
        for (unsigned lane = 0; lane < 4; ++lane)
            if ((int)lane != excluded)
                get_random_number(ctx+lane, out+lane*stride, bits);
        return;
    }
    unsigned char data[4][SEEDLEN], hash[4][32], padded[4][56];
    const unsigned char *ptr[4] = {data[0],data[1],data[2],data[3]};
    size_t bytes = (bits+7)/8;
    for (unsigned lane = 0; lane < 4; ++lane) memcpy(data[lane], ctx[lane].V, SEEDLEN);
    for (size_t pos = 0; pos < bytes; pos += 32) {
        tins_hash4(ptr, SEEDLEN, hash);
        size_t take = bytes-pos < 32 ? bytes-pos : 32;
        for (unsigned lane = 0; lane < 4; ++lane) {
            memcpy(out+lane*stride+pos, hash[lane], take);
            inc_Big_Number(data[lane], SEEDLEN);
        }
    }
    for (unsigned lane = 0; lane < 4; ++lane) {
        if (bits%8) out[lane*stride+bytes-1] &= 0xff << (8-bits%8);
        padded[lane][0] = 3;
        memcpy(padded[lane]+1, ctx[lane].V, SEEDLEN);
        ptr[lane] = padded[lane];
    }
    tins_hash4(ptr, 56, hash);
    for (unsigned lane = 0; lane < 4; ++lane) {
        unsigned char H[SEEDLEN] = {0};
        memcpy(H+SEEDLEN-32, hash[lane], 32);
        plus_Big_Number(ctx[lane].V, H, ctx[lane].C, ctx[lane].reseed_counter, SEEDLEN);
        inc_Big_Number(ctx[lane].reseed_counter, SEEDLEN);
    }
}
