"""Use two twelve-bit matrix windows per three complete message bytes."""
from next_pair import R


def source(width):
    assert width in (512, 1024)
    text = (R/f"vendor/ngcc-opt-aarch64/hash-04/glue/CHAMP-{width}.c").read_text()
    typ = "u128" if width == 512 else "u256"
    marker = "/* -------------------------------------------------------------------------\n * public API\n * ------------------------------------------------------------------------- */"
    assert text.count(marker) == 1
    helpers = """
/* A twelve-bit window table reduces three byte products to two products. */
static Mat2x2 window12_table[4096];
static int window12_ready = 0;

static void build_window12_table(void)
{
    if (window12_ready) return;
    build_byte_table();
    Mat2x2 nibble[16];
    for (unsigned i = 0; i < 16; ++i) {
        Mat2x2 acc;
        memcpy(acc.m, MAT_IDENTITY, sizeof(acc.m));
        for (int bit = 3; bit >= 0; --bit) {
            Mat2x2 tmp;
            mat2x2_mul(tmp.m, acc.m, (i & (1u << bit)) ? GEN_B : GEN_A);
            acc = tmp;
        }
        nibble[i] = acc;
    }
    for (unsigned i = 0; i < 4096; ++i)
        mat2x2_mul(window12_table[i].m, byte_table[i >> 4].m, nibble[i & 15].m);
    window12_ready = 1;
}

"""
    text = text.replace(marker, helpers+marker)
    old = """    build_byte_table();

    full_bytes = msg_len_bits >> 3;
    i = 0;
    if (full_bytes) {
        /* Identity times the first byte's matrix is the matrix itself. */
        memcpy(state, byte_table[(unsigned char)msg[0]].m, sizeof(state));
        i = 1;
    } else {
        memcpy(state, MAT_IDENTITY, sizeof(state));
    }
    for (; i < full_bytes; i++) {
        Mat2x2 tmp;
        mat2x2_mul(tmp.m, state, byte_table[(unsigned char)msg[i]].m);
        memcpy(state, tmp.m, sizeof(state));
    }"""
    new = """    build_window12_table();

    full_bytes = msg_len_bits >> 3;
    i = 0;
    if (full_bytes >= 3) {
        const unsigned left = ((unsigned)msg[0] << 4) | (msg[1] >> 4);
        const unsigned right = ((unsigned)(msg[1] & 15) << 8) | msg[2];
        memcpy(state, window12_table[left].m, sizeof(state));
        Mat2x2 tmp;
        mat2x2_mul(tmp.m, state, window12_table[right].m);
        memcpy(state, tmp.m, sizeof(state));
        i = 3;
    } else if (full_bytes) {
        memcpy(state, byte_table[(unsigned char)msg[0]].m, sizeof(state));
        i = 1;
    } else {
        memcpy(state, MAT_IDENTITY, sizeof(state));
    }
    for (; full_bytes - i >= 3; i += 3) {
        const unsigned left = ((unsigned)msg[i] << 4) | (msg[i+1] >> 4);
        const unsigned right = ((unsigned)(msg[i+1] & 15) << 8) | msg[i+2];
        Mat2x2 tmp;
        mat2x2_mul(tmp.m, state, window12_table[left].m);
        mat2x2_mul(state, tmp.m, window12_table[right].m);
    }
    for (; i < full_bytes; ++i) {
        Mat2x2 tmp;
        mat2x2_mul(tmp.m, state, byte_table[(unsigned char)msg[i]].m);
        memcpy(state, tmp.m, sizeof(state));
    }"""
    assert text.count(old) == 1
    return text.replace(old, new)
