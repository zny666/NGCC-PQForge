/* Preserve the submitted helpers and their alias behavior. */
#define matrix_mul_binary_u8_u64 pqf_ref_matrix_mul_binary_u8_u64
#include "../../ngcc/kem-17/Implementations/Implementations/common/vector.c"
#undef matrix_mul_binary_u8_u64
#include "crypto_memset.h"

static int pqf_matrix_overlap(const void *a, size_t an, const void *b, size_t bn)
{
    uintptr_t x = (uintptr_t)a, y = (uintptr_t)b;
    return x >= y ? x - y < bn : y - x < an;
}

void matrix_mul_binary_u8_u64(uint64_t out[MSG_BIT][VEC_N_SIZE_64],
                              uint8_t t[MSG_BIT][MSG_BIT],
                              uint64_t in[MSG_BIT][VEC_N_SIZE_64])
{
    const size_t bytes = (size_t)MSG_BIT * VEC_N_SIZE_64 * sizeof(uint64_t);
    if (pqf_matrix_overlap(out, bytes, in, bytes) ||
        pqf_matrix_overlap(out, bytes, t, (size_t)MSG_BIT * MSG_BIT)) {
        pqf_ref_matrix_mul_binary_u8_u64(out, t, in);
        return;
    }
    /* Four Russians over GF(2). A 16-entry, 64-word panel fits in L1.
     * It amortizes each input-row XOR across all output rows. Output is
     * accumulated into its existing contents, exactly as in the reference.
     * As before, t's low bit selects a row; no canonical-byte assumption. */
    enum { TILE = 64 };
    uint64_t table[16][TILE];
    for (size_t base = 0; base < VEC_N_SIZE_64; base += TILE) {
        size_t count = VEC_N_SIZE_64 - base;
        if (count > TILE) count = TILE;
        memset(table[0], 0, count * sizeof(uint64_t));
        for (size_t k = 0; k < MSG_BIT; k += 4) {
            unsigned width = MSG_BIT - k < 4 ? (unsigned)(MSG_BIT-k) : 4;
            for (unsigned index = 1; index < (1U << width); ++index) {
                unsigned bit = (unsigned)__builtin_ctz(index);
                const uint64_t *a = table[index & (index - 1)];
                const uint64_t *b = in[k + bit] + base;
                for (size_t w = 0; w < count; ++w) table[index][w] = a[w] ^ b[w];
            }
            for (size_t row = 0; row < MSG_BIT; ++row) {
                unsigned index = 0;
                for (unsigned bit = 0; bit < width; ++bit)
                    index |= (unsigned)(t[row][k+bit] & 1U) << bit;
                if (index)
                    for (size_t w = 0; w < count; ++w)
                        out[row][base+w] ^= table[index][w];
            }
        }
    }
    memset_zero(table, sizeof(table));
}
