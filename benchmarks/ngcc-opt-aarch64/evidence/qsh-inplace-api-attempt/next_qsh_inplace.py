"""Write QSH compression results directly into the chaining state."""
from next_pair import R


def source():
    text = (R/"vendor/ngcc-opt-aarch64/hash-24/hash_asm.c").read_text()
    original = "            uint64_t blk[V], Hn[U], flag = 0;"
    assert text.count(original) == 1
    text = text.replace(original, "            uint64_t blk[V], flag = 0;")
    original = "            F3(H, blk, flag, Hn, &P);\n            memcpy(H, Hn, sizeof(H));"
    assert text.count(original) == 1
    replacement = '''            /* F3 consumes all of H into S before storing any Hout word. */
            F3(H, blk, flag, H, &P);'''
    return text.replace(original, replacement)
