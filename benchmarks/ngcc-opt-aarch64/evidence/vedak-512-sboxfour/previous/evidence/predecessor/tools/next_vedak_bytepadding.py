"""Copy complete bytes and explicitly mask the final partial message byte."""
from next_pair import R


def source(width):
    assert width in (512, 768, 1024)
    text = (R/f"vendor/ngcc-opt-aarch64/hash-27/glue/Vedak-{width}/CryptHash_AlgorithmInstance.c").read_text()
    old = """    for (i = 0; i < msg_len_bits; ++i) {
        set_bit_msb_first(padded, i, get_bit_msb_first(msg, i));
    }"""
    new = """    const size_t full_bytes = msg_len_bits / 8u;
    if (full_bytes) memcpy(padded, msg, full_bytes);
    if (msg_len_bits & 7u)
        padded[full_bytes] = msg[full_bytes] &
            (u8)(0xffu << (8u - (unsigned)(msg_len_bits & 7u)));"""
    assert text.count(old) == 1
    return text.replace(old, new)
