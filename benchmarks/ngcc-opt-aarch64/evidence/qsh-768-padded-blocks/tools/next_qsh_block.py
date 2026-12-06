"""Materialize a bounded padded block, then decode native little-endian words."""
from next_pair import R
import re


def source():
    text = (R/"vendor/ngcc-opt-aarch64/hash-24/hash_asm.c").read_text()
    pattern = re.compile(r"static void build_block\(.*?\n\}", re.S)
    match = pattern.search(text)
    assert match and len(pattern.findall(text)) == 1
    original = match.group(0)
    signature = original[:original.index("{")]
    body = r'''{
#if defined(__BYTE_ORDER__) && __BYTE_ORDER__ == __ORDER_LITTLE_ENDIAN__
    unsigned char bytes[256] = {0};
    unsigned block_bytes = (unsigned)(P->m / 8);
    unsigned long long base = t * block_bytes;
    unsigned long long full = L >> 3;
    if (base < full) {
        unsigned long long available = full - base;
        unsigned count = available < block_bytes ? (unsigned)available : block_bytes;
        memcpy(bytes, msg + base, count);
    }
    if (full >= base && full - base < block_bytes) {
        unsigned rem = (unsigned)(L & 7u);
        unsigned char tail = rem ? (unsigned char)(msg[full] & high_n_mask(rem)) : 0;
        bytes[full - base] = (unsigned char)(tail | (0x80u >> rem));
    }
    unsigned long long length_base = tot_bytes - 16;
    if (length_base >= base && length_base - base <= block_bytes - 16)
        memcpy(bytes + (length_base - base), &L, sizeof(L));
    if (P->w == 64) {
        memcpy(blk, bytes, V * sizeof(uint64_t));
    } else {
        for (unsigned j = 0; j < V; j++) {
            uint32_t word;
            memcpy(&word, bytes + j * sizeof(word), sizeof(word));
            blk[j] = word;
        }
    }
#else
'''
    body += original[original.index("{")+1:original.rindex("}")]+ "\n#endif\n}"
    return text[:match.start()] + signature + body + text[match.end():]
