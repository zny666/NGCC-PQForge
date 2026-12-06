#ifndef PQF_COMPASS_MATRIX_STREAM_H
#define PQF_COMPASS_MATRIX_STREAM_H
#include <stddef.h>
#include <stdint.h>
#include <string.h>

/* Private matrix-only stream. Public xof_state and its API remain unchanged.
 * Keep unused digest bytes across the reference's 504/1008/168-byte chunks.
 * In particular, do not carry the q=7681 rejection sampler's bit reservoir.
 */
typedef struct {
    uint8_t input[COMPASS_KEM_SYMBYTES + 2 + 4];
    uint8_t pending[32];
    uint32_t counter;
    size_t pos;
} pqf_compass_matrix_stream;

static void pqf_compass_matrix_absorb(pqf_compass_matrix_stream *s,
                                     const uint8_t *seed, uint8_t x, uint8_t y)
{
    memcpy(s->input, seed, COMPASS_KEM_SYMBYTES);
    s->input[COMPASS_KEM_SYMBYTES] = x;
    s->input[COMPASS_KEM_SYMBYTES + 1] = y;
    s->counter = 1;
    s->pos = sizeof(s->pending);
}

static void pqf_compass_matrix_squeeze(uint8_t *out, size_t nblocks,
                                      pqf_compass_matrix_stream *s)
{
    size_t bytes = nblocks * XOF_BLOCKBYTES;
    while (bytes != 0) {
        if (s->pos == sizeof(s->pending)) {
            uint8_t *p = s->input + COMPASS_KEM_SYMBYTES + 2;
            uint32_t c = s->counter++;
            p[0] = (uint8_t)(c >> 24);
            p[1] = (uint8_t)(c >> 16);
            p[2] = (uint8_t)(c >> 8);
            p[3] = (uint8_t)c;
            sm3hash(256, s->input, sizeof(s->input) * 8, s->pending);
            s->pos = 0;
        }
        size_t take = sizeof(s->pending) - s->pos;
        if (take > bytes)
            take = bytes;
        memcpy(out, s->pending + s->pos, take);
        s->pos += take;
        out += take;
        bytes -= take;
    }
}
#endif
