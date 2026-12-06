"""Absorb bounded local blocks instead of allocating the whole padded message."""
from next_pair import R


def source(width):
    assert width in (512, 768, 1024)
    text = (R/f"vendor/ngcc-opt-aarch64/hash-27/glue/Vedak-{width}/CryptHash_AlgorithmInstance.c").read_text()
    text = text.replace("    u8* padded = NULL;", "    u8 block_bytes[192];")
    start = text.index("    padded = (u8*)calloc(padded_bytes, 1u);")
    end = text.index("    padded = NULL;", start)+len("    padded = NULL;")
    replacement = """    const size_t full_bytes = msg_len_bits / 8u;
    blocks = padded_bytes / r_bytelen;
    for (block = 0; block < blocks; ++block) {
        const size_t offset = block * r_bytelen;
        memset(block_bytes, 0, r_bytelen);
        if (offset < full_bytes) {
            size_t take = full_bytes - offset;
            if (take > r_bytelen) take = r_bytelen;
            memcpy(block_bytes, msg + offset, take);
        }
        if ((msg_len_bits & 7u) && full_bytes >= offset &&
            full_bytes - offset < r_bytelen)
            block_bytes[full_bytes - offset] = msg[full_bytes] &
                (u8)(0xffu << (8u - (unsigned)(msg_len_bits & 7u)));
        if (block == msg_len_bits / r_bitlen)
            set_bit_msb_first(block_bytes, msg_len_bits % r_bitlen, 1);
        if (block + 1u == blocks) block_bytes[r_bytelen - 1u] |= 1u;
        for (i = 0; i < r_celllen; ++i)
            state[i] ^= load64_be(block_bytes + i * 8u);
        vedak_p40(state);
    }"""
    return text[:start]+replacement+text[end:]
