"""Serialize the QSH root with bounded native-word copies on little-endian."""
from next_pair import R


def source():
    text = (R/"vendor/ngcc-opt-aarch64/hash-24/hash_asm.c").read_text()
    start = text.index("    /* serialize root little-endian, truncate to n bits */")
    end = text.index("    return 0;", start)
    original = text[start:end]
    replacement = '''    /* Serialize exactly the requested bytes after all message reads. */
#if defined(__BYTE_ORDER__) && __BYTE_ORDER__ == __ORDER_LITTLE_ENDIAN__
    if (P.w == 64) {
        memcpy(digest, root, (size_t)P.n / 8);
    } else {
        uint32_t packed[V / 2];
        for (unsigned j = 0; j < V / 2; j++)
            packed[j] = (uint32_t)root[j];
        memcpy(digest, packed, (size_t)P.n / 8);
    }
#else
'''
    replacement += original+"\n#endif\n"
    return text[:start]+replacement+text[end:]
