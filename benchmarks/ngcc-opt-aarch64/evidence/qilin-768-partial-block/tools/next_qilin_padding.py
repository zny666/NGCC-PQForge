"""Absorb a partial QILIN block without reading or XORing its zero-filled words."""
from next_pair import R


def source():
    text = (R/"vendor/ngcc-opt-aarch64/hash-23/hash_asm.c").read_text()
    helper = r'''
static void pqf_qilin_final_fragment(uint64_t x[7][7], const unsigned char *msg,
                                    unsigned long long processed_bits,
                                    int remaining_bits, int rate_words)
{
    int complete_words = remaining_bits / 64;
    for (int j = 0; j < complete_words; j++) {
        uint64_t val;
        memcpy(&val, msg + processed_bits / 8 + j * 8, 8);
        x[j % 7][j / 7] ^= val;
    }
    unsigned char tail[8] = {0};
    int tail_bits = remaining_bits % 64;
    int tail_bytes = (tail_bits + 7) / 8;
    if (tail_bytes)
        memcpy(tail, msg + processed_bits / 8 + complete_words * 8, tail_bytes);
    if (tail_bits % 8)
        tail[tail_bits / 8] &= (unsigned char)(0xffu << (8 - tail_bits % 8));
    tail[tail_bits / 8] |= (unsigned char)(1u << (7 - tail_bits % 8));
    uint64_t val;
    memcpy(&val, tail, 8);
    x[complete_words % 7][complete_words / 7] ^= val;
    int last = rate_words - 1;
    x[last % 7][last / 7] ^= UINT64_C(1) << 56;
}

'''
    marker = "int CryptHash("
    assert text.count(marker) == 1
    text = text.replace(marker, helper+marker)
    original = "    uint8_t last_block[265] = {0}; \n    int remaining_bits = msg_len_bits - processed_bits;"
    replacement = '''    int remaining_bits = msg_len_bits - processed_bits;
    if (remaining_bits + 1 < rate_bits) {
        pqf_qilin_final_fragment(x, msg, processed_bits, remaining_bits, rate_words);
        Qilinf(x, R);
        goto pqf_qilin_output;
    }
    uint8_t last_block[265] = {0};'''
    assert text.count(original) == 1
    text = text.replace(original, replacement)
    marker = "    // 3. 输出阶段"
    assert text.count(marker) == 1
    text = text.replace(marker, "pqf_qilin_output:\n"+marker)
    return text
