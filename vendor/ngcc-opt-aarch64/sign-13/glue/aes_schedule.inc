#if SECURITY_PARAM <= 256
    enum { nk = SECURITY_PARAM / 32, words = 4 * (AES_ROUNDS + 1) };
    uint32_t *w = (uint32_t *)(void *)round_keys->keys;
    memcpy(w, &key, 4 * nk);
    uint32_t rcon = 1;
    for (size_t base = nk; base < words; base += nk) {
        uint32_t last = w[base - 1];
        uint32_t rotated = (last >> 8) | (last << 24);
        /* Identical columns make AESE's ShiftRows leave SubWord unchanged. */
        uint32_t temp = vgetq_lane_u32(vreinterpretq_u32_u8(
            vaeseq_u8(vreinterpretq_u8_u32(vdupq_n_u32(rotated)), vdupq_n_u8(0))), 0) ^ rcon;
        rcon = xtime((uint8_t)rcon);
        for (size_t j = 0; j < nk && base + j < words; ++j) {
            if (nk == 8 && j == 4)
                temp = vgetq_lane_u32(vreinterpretq_u32_u8(
                    vaeseq_u8(vreinterpretq_u8_u32(vdupq_n_u32(temp)), vdupq_n_u8(0))), 0);
            temp ^= w[base + j - nk];
            w[base + j] = temp;
        }
    }
#else
    uint8_t expanded[16 * (AES_ROUNDS + 1)];
    rijndael_key_expand(expanded, (const uint8_t *)&key, 4, SECURITY_PARAM / 32, AES_ROUNDS);
    memcpy(round_keys->keys, expanded, sizeof(expanded));
#endif
