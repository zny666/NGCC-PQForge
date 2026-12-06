#ifndef PQF_COMPASS_MATRIX_STREAM_H
#define PQF_COMPASS_MATRIX_STREAM_H
#include <stddef.h>
#include <stdint.h>
#include <string.h>

void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);

/* Private matrix stream: compute only consumed digests, with byte carry.
 * Rejection sampling still restarts at each original request boundary. */
typedef struct {
    uint8_t input[COMPASS_KEM_SYMBYTES + 2 + 4];
    uint8_t pending[128];
    uint32_t counter;
    size_t pos, available;
} pqf_compass_matrix_stream;

static void pqf_compass_matrix_absorb(pqf_compass_matrix_stream *s,
                                     const uint8_t *seed, uint8_t x, uint8_t y)
{
    memcpy(s->input, seed, COMPASS_KEM_SYMBYTES);
    s->input[COMPASS_KEM_SYMBYTES] = x;
    s->input[COMPASS_KEM_SYMBYTES + 1] = y;
    s->counter = 1;
    s->pos = s->available = 0;
}

static void pqf_compass_matrix_refill(pqf_compass_matrix_stream *s, size_t bytes)
{
    _Static_assert(COMPASS_KEM_SYMBYTES == 32, "Submitted COMPASS seed size");
    static const uint32_t iv[8] = {
        0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
        0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e
    };
    unsigned active = bytes > 96 ? 4 : (unsigned)((bytes + 31) / 32);
    if (active == 1) {
        uint8_t *p = s->input + COMPASS_KEM_SYMBYTES + 2;
        uint32_t c = s->counter++;
        p[0] = (uint8_t)(c >> 24); p[1] = (uint8_t)(c >> 16);
        p[2] = (uint8_t)(c >> 8); p[3] = (uint8_t)c;
        sm3hash(256, s->input, sizeof(s->input) * 8, s->pending);
    } else {
        uint32_t words[16][4] = {{0}}, state[8][4];
        uint8_t block[64] = {0};
        memcpy(block, s->input, COMPASS_KEM_SYMBYTES + 2);
        block[38] = 0x80; block[62] = 1; block[63] = 0x30;
        for (unsigned k = 0; k < 16; ++k) {
            const uint8_t *p = block + 4*k;
            uint32_t w = (uint32_t)p[0]<<24 | (uint32_t)p[1]<<16 |
                         (uint32_t)p[2]<<8 | p[3];
            for (unsigned lane = 0; lane < 4; ++lane) words[k][lane] = w;
        }
        for (unsigned lane = 0; lane < 4; ++lane) {
            uint32_t c = s->counter + (lane < active ? lane : 0);
            words[8][lane] |= c >> 16;
            words[9][lane] |= c << 16;
            for (unsigned k = 0; k < 8; ++k) state[k][lane] = iv[k];
        }
        pqf_sm3_compress4(state, words);
        for (unsigned lane = 0; lane < active; ++lane)
            for (unsigned k = 0; k < 8; ++k)
                for (unsigned byte = 0; byte < 4; ++byte)
                    s->pending[lane*32+k*4+byte] =
                        (uint8_t)(state[k][lane] >> (24-8*byte));
        s->counter += active;
    }
    s->pos = 0;
    s->available = active*32;
}

static void pqf_compass_matrix_squeeze(uint8_t *out, size_t nblocks,
                                      pqf_compass_matrix_stream *s)
{
    size_t bytes = nblocks * XOF_BLOCKBYTES;
    while (bytes != 0) {
        if (s->pos == s->available) pqf_compass_matrix_refill(s, bytes);
        size_t take = s->available - s->pos;
        if (take > bytes) take = bytes;
        memcpy(out, s->pending + s->pos, take);
        s->pos += take; out += take; bytes -= take;
    }
}
#endif
