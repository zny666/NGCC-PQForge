#ifndef PQF_POLARLAC_STAR_CRT_BLOCKS_H
#define PQF_POLARLAC_STAR_CRT_BLOCKS_H
#include <stdint.h>
#include <string.h>

/* Reference helpers remain available for overlapping buffers. */
static int pqf_star_overlap(const void *a, size_t an, const void *b, size_t bn)
{
    uintptr_t x = (uintptr_t)a, y = (uintptr_t)b;
    return x <= y ? y - x < an : x - y < bn;
}

static uint64_t pqf_star_crt5(const int16_t *c)
{
    return (uint64_t)c[0] + (uint64_t)c[1]*769ULL +
           (uint64_t)c[2]*591361ULL + (uint64_t)c[3]*454756609ULL +
           (uint64_t)c[4]*349707832321ULL;
}

int poly_compress(uint8_t *code_c, const int16_t *c)
{
    if (pqf_star_overlap(code_c, PK_POLY_BYTES, c, RL_KEM_N*sizeof(*c)))
        return pqf_star_reference_compress(code_c, c);
    for (unsigned i = 0; i < 51; ++i) {
        const int16_t *s = c + 20*i;
        uint64_t a = pqf_star_crt5(s), b = pqf_star_crt5(s+5);
        uint64_t d = pqf_star_crt5(s+15);
        uint64_t e = pqf_star_crt5(s+10);
        a += (d & 65535ULL) << 48;
        b += ((d >> 16) & 65535ULL) << 48;
        e += ((d >> 32) & 65535ULL) << 48;
        memcpy(code_c+24*i, &a, 8);
        memcpy(code_c+24*i+8, &b, 8);
        memcpy(code_c+24*i+16, &e, 8);
    }
    const int16_t *s = c + 1020;
    uint64_t tail = (uint64_t)s[0] + (uint64_t)s[1]*769ULL +
                    (uint64_t)s[2]*591361ULL + (uint64_t)s[3]*454756609ULL;
    memcpy(code_c+1224, &tail, 5);
    return 0;
}

static void pqf_star_uncrt(int16_t *c, uint64_t v, unsigned count)
{
    for (unsigned j = 0; j < count; ++j) {
        int16_t coefficient = (int16_t)(v % 769ULL);
        memcpy((uint8_t *)c + 2*j, &coefficient, 2);
        v /= 769ULL;
    }
}

void poly_decompress(int16_t *c, const uint8_t *code_c)
{
    if (pqf_star_overlap(c, RL_KEM_N*sizeof(*c), code_c, PK_POLY_BYTES)) {
        pqf_star_reference_decompress(c, code_c);
        return;
    }
    for (unsigned i = 0; i < 51; ++i) {
        uint64_t a, b, e;
        memcpy(&a, code_c+24*i, 8);
        memcpy(&b, code_c+24*i+8, 8);
        memcpy(&e, code_c+24*i+16, 8);
        uint64_t d = (a >> 48) | ((b >> 48) << 16) | ((e >> 48) << 32);
        pqf_star_uncrt(c+20*i, a & 281474976710655ULL, 5);
        pqf_star_uncrt(c+20*i+5, b & 281474976710655ULL, 5);
        pqf_star_uncrt(c+20*i+10, e & 281474976710655ULL, 5);
        pqf_star_uncrt(c+20*i+15, d, 5);
    }
    uint64_t tail = 0;
    memcpy(&tail, code_c+1224, 5);
    pqf_star_uncrt(c+1020, tail & 549755813887ULL, 4);
}
#endif
