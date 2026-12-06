"""Skip matrix multiplication by identity for the first complete message byte."""
from next_pair import R


def source(width):
    assert width in (512, 1024)
    text = (R/f"vendor/ngcc-opt-aarch64/hash-04/glue/CHAMP-{width}.c").read_text()
    old = """    memcpy(state, MAT_IDENTITY, sizeof(state));

    full_bytes = msg_len_bits >> 3;
    for (i = 0; i < full_bytes; i++) {"""
    new = """    full_bytes = msg_len_bits >> 3;
    i = 0;
    if (full_bytes) {
        /* Identity times the first byte's matrix is the matrix itself. */
        memcpy(state, byte_table[(unsigned char)msg[0]].m, sizeof(state));
        i = 1;
    } else {
        memcpy(state, MAT_IDENTITY, sizeof(state));
    }
    for (; i < full_bytes; i++) {"""
    assert text.count(old) == 1
    return text.replace(old, new)
