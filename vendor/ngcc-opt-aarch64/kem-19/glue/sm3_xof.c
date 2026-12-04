#include "sm3_xof.h"
#include "sm3.h"
#include "sm3_batch.h"

#include <stdlib.h>
#include <string.h>

enum {
    LORE_MODE_SM3_XOF128 = 0x11,
    LORE_MODE_SM3_XOF256 = 0x12
};

static void state_reset(sm3_xof_state *state, uint8_t mode)
{
    memset(state, 0, sizeof(*state));
    state->mode = mode;
}

static void state_absorb(sm3_xof_state *state, const uint8_t *in, size_t inlen)
{
    if (state->overflow || inlen == 0) {
        return;
    }

    if (state->inlen + inlen > sizeof(state->input)) {
        state->overflow = 1;
        return;
    }

    memcpy(state->input + state->inlen, in, inlen);
    state->inlen += inlen;
}

static void state_squeeze(uint8_t *out, size_t outlen, sm3_xof_state *state)
{
    uint8_t msg[1 + SM3_XOF128_INPUT_MAX];

    if (outlen == 0) {
        return;
    }

    if (state->overflow) {
        memset(out, 0, outlen);
        return;
    }

    state->finalized = 1;
    msg[0] = state->mode;
    if (state->inlen) {
        memcpy(msg + 1, state->input, state->inlen);
    }
    /* Straight counter-mode read at the current offset; no rederivation of
     * earlier output and four blocks per compression round. */
    pqf_sm3_xof_read(out, (unsigned long long)outlen,
                     (unsigned long long)state->outpos, msg,
                     1u + (unsigned long long)state->inlen);
    state->outpos += outlen;
}

void sm3_xof128_absorb_once(sm3_xof_state *state, const uint8_t *in, size_t inlen)
{
    state_reset(state, LORE_MODE_SM3_XOF128);
    state_absorb(state, in, inlen);
    state->finalized = 1;
}

void sm3_xof128_squeezeblocks(uint8_t *out, size_t nblocks, sm3_xof_state *state)
{
    state_squeeze(out, nblocks * SM3_XOF128_RATE, state);
}

void sm3_xof256(uint8_t *out, size_t outlen, const uint8_t *in, size_t inlen)
{
    uint8_t *buf = (uint8_t *)malloc(inlen + 1);
    if (buf == NULL) {
        memset(out, 0, outlen);
        return;
    }
    buf[0] = LORE_MODE_SM3_XOF256;
    if (inlen > 0) {
        memcpy(buf + 1, in, inlen);
    }
    pqf_sm3_xof_read(out, (unsigned long long)outlen, 0, buf,
                     (unsigned long long)(inlen + 1));
    free(buf);
}
