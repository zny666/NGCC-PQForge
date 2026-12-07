static void tins_sm3_four(const unsigned char *msg[4], size_t len,
                          const unsigned int *prefix, unsigned char out[4][32])
{
    unsigned char block[4][256] = {{0}};
    uint32_t iv[8], state[8][4], words[16][4];
    if (prefix) memcpy(iv, prefix, sizeof(iv));
    else sm3_bit_init(iv);
    size_t blocks = (len+9+63)/64;
    for (unsigned lane = 0; lane < 4; ++lane) {
        memcpy(block[lane], msg[lane], len);
        block[lane][len] = 0x80;
        uint64_t bits = (len + (prefix ? 64 : 0))*8;
        for (unsigned j = 0; j < 8; ++j) block[lane][blocks*64-1-j] = bits >> (8*j);
        for (unsigned j = 0; j < 8; ++j) state[j][lane] = iv[j];
    }
    for (size_t b = 0; b < blocks; ++b) {
        for (unsigned j = 0; j < 16; ++j)
            for (unsigned lane = 0; lane < 4; ++lane) {
                uint32_t word;
                memcpy(&word, block[lane]+b*64+j*4, 4);
                words[j][lane] = __builtin_bswap32(word);
            }
        pqf_sm3_compress4(state, words);
    }
    for (unsigned lane = 0; lane < 4; ++lane)
        for (unsigned j = 0; j < 8; ++j) PUT32(out[lane]+j*4, state[j][lane]);
}

static void tins_hmac_four(const unsigned char *msg[4], size_t len,
                           unsigned char out[4][32])
{
    unsigned char inner[4][32];
    const unsigned char *ptr[4] = {inner[0],inner[1],inner[2],inner[3]};
    tins_sm3_four(msg, len, tins_ipad, inner);
    tins_sm3_four(ptr, 32, tins_opad, out);
}

/* Only fixed byte-aligned leaf commitments enter this private path. */
void tins_commit4(const unsigned char *msg[4], size_t len,
                  unsigned char *out[4], unsigned digestbits)
{
    unsigned char expanded[4][256], h1[4][32], h2[4][32], h3[4][32], h4[4][32];
    unsigned char k1[4][32], k2[4][32], k3[4][32], k4[4][32];
    const unsigned char *ptr[4] = {expanded[0],expanded[1],expanded[2],expanded[3]};
    if (digestbits == 256) {
        tins_sm3_four(msg, len, NULL, h1);
        for (unsigned lane = 0; lane < 4; ++lane) memcpy(out[lane], h1[lane], 32);
        return;
    }
    unsigned domain = digestbits/256;
    for (unsigned lane = 0; lane < 4; ++lane) {
        expanded[lane][0] = domain;
        expanded[lane][1] = 0;
        memcpy(expanded[lane]+2, msg[lane], len);
    }
    tins_hmac_four(ptr, len+2, k1);
    for (unsigned lane = 0; lane < 4; ++lane) {
        memcpy(expanded[lane], msg[lane], len);
        expanded[lane][len] = domain;
        expanded[lane][len+1] = 0;
    }
    tins_sm3_four(ptr, len+2, NULL, h1);
    if (digestbits == 1024) {
        const unsigned char *p[4] = {h1[0],h1[1],h1[2],h1[3]};
        tins_hmac_four(p, 32, k2);
    }
    for (unsigned lane = 0; lane < 4; ++lane) {
        memcpy(expanded[lane], k1[lane], 32);
        memcpy(expanded[lane]+32, h1[lane], 32);
    }
    tins_sm3_four(ptr, 64, NULL, h2);
    if (digestbits == 1024) {
        const unsigned char *p[4] = {h2[0],h2[1],h2[2],h2[3]};
        tins_hmac_four(p, 32, k3);
        for (unsigned lane = 0; lane < 4; ++lane) {
            memcpy(expanded[lane], h2[lane], 32);
            memcpy(expanded[lane]+32, k2[lane], 32);
        }
        tins_sm3_four(ptr, 64, NULL, h3);
        for (unsigned lane = 0; lane < 4; ++lane) p[lane] = h3[lane];
        tins_hmac_four(p, 32, k4);
        for (unsigned lane = 0; lane < 4; ++lane) {
            memcpy(expanded[lane], k3[lane], 32);
            memcpy(expanded[lane]+32, h3[lane], 32);
            memcpy(expanded[lane]+64, k4[lane], 32);
        }
        tins_sm3_four(ptr, 96, NULL, h4);
    }
    for (unsigned lane = 0; lane < 4; ++lane) {
        memcpy(out[lane], h1[lane], 32);
        memcpy(out[lane]+32, h2[lane], 32);
        if (digestbits == 1024) {
            memcpy(out[lane]+64, h3[lane], 32);
            memcpy(out[lane]+96, h4[lane], 32);
        }
    }
}
