#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>

#include "polyvec.h"
#include "cbd.h"
#include "auxfunc.h"

/* Batched ICCS pseudoXOF: see glue/xof_batch.c. */
int pqf_pseudoXOF_multi(unsigned long long outbits, const unsigned char *msgs,
                        unsigned msg_stride, unsigned long long bits, unsigned n,
                        unsigned char *out, unsigned out_stride);

/* Hashes produced per pseudoXOF() call by ceil(outbits / 256). */
#define PQF_HASHES(bytes) (((bytes) * 8 + 255) / 256)

void gen_a(
    polyvec *a, 
    const uint8_t seed[SCABBARD_SYMBYTES])
{
    size_t i, j;

    uint8_t extseed[SCABBARD_SYMBYTES + 2];
    memcpy(extseed, seed, SCABBARD_SYMBYTES);

    uint8_t buf[SCABBARD_POLYBYTES];

    if (SCABBARD_L * SCABBARD_L > 1) {
        unsigned stride = SCABBARD_SYMBYTES + 2;
        unsigned hashes = PQF_HASHES(SCABBARD_POLYBYTES);
        size_t entries = (size_t)SCABBARD_L * SCABBARD_L;
        uint8_t *messages = malloc(entries * stride);
        uint8_t *output = malloc(entries * hashes * 32);
        if (messages && output) {
            for (i = 0; i < SCABBARD_L; i++) {
                for (j = 0; j < SCABBARD_L; j++) {
                    uint8_t *m = messages + (i * SCABBARD_L + j) * stride;
                    memcpy(m, extseed, SCABBARD_SYMBYTES);
                    m[SCABBARD_SYMBYTES + 0] = i;
                    m[SCABBARD_SYMBYTES + 1] = j;
                }
            }
            pqf_pseudoXOF_multi(SCABBARD_POLYBYTES * 8, messages, stride,
                                (SCABBARD_SYMBYTES + 2) * 8, (unsigned)entries,
                                output, hashes * 32);
            for (i = 0; i < SCABBARD_L; i++) {
                for (j = 0; j < SCABBARD_L; j++) {
                    poly_modq_frombytes(&a[i].vec[j],
                                        output + (i * SCABBARD_L + j) * hashes * 32);
                }
            }
            free(messages);
            free(output);
            return;
        }
        free(messages);
        free(output);
    }

    for (i = 0; i < SCABBARD_L; i++) {
        for (j = 0; j < SCABBARD_L; j++) {
            extseed[SCABBARD_SYMBYTES + 0] = i;
            extseed[SCABBARD_SYMBYTES + 1] = j;

            pseudoXOF(SCABBARD_POLYBYTES * 8, extseed, (SCABBARD_SYMBYTES + 2) * 8, buf);

            poly_modq_frombytes(&a[i].vec[j], buf);
        }
    }
}

void gen_s(
    polyvec *s, 
    const uint8_t seed[SCABBARD_SYMBYTES])
{
    size_t i; 

    uint8_t extseed[SCABBARD_SYMBYTES + 1];
    memcpy(extseed, seed, SCABBARD_SYMBYTES);

    unsigned stride = SCABBARD_SYMBYTES + 1;
    unsigned hashes = PQF_HASHES(SCABBARD_CBD_POLYBYTES);
    uint8_t messages[SCABBARD_L * (SCABBARD_SYMBYTES + 1)];
    uint8_t output[SCABBARD_L * 4 * 32];
    for (i = 0; i < SCABBARD_L; i++) {
        uint8_t *m = messages + i * stride;
        memcpy(m, extseed, SCABBARD_SYMBYTES);
        m[SCABBARD_SYMBYTES + 0] = (uint8_t)i;
    }
    pqf_pseudoXOF_multi(SCABBARD_CBD_POLYBYTES * 8, messages, stride,
                        (SCABBARD_SYMBYTES + 1) * 8, SCABBARD_L,
                        output, hashes * 32);
    for (i = 0; i < SCABBARD_L; i++) {
        cbd(&s->vec[i], output + i * hashes * 32);
    }
}

void matrix_vector_mul(
    polyvec *r,
    const polyvec *a,
    const polyvec *b,
    int16_t transpose)
{
    size_t i, j;

    uint16_t b_weighted[SCABBARD_L][3][3][N_SM_16];
    uint16_t a_weighted[3][3][N_SM_16];
    uint16_t ab_acc[3][3][N_SM_16_RES];

    polyvec_TC_evaluate(b_weighted, b);
    for (i = 0; i < SCABBARD_L; i++) {
        memset(ab_acc, 0, sizeof(ab_acc));

        for (j = 0; j < SCABBARD_L; j++) {
            if (transpose == 1) {
                poly_TC_evaluate(a_weighted, &a[j].vec[i]);
            } else {
                poly_TC_evaluate(a_weighted, &a[i].vec[j]);
            }
            poly_TC_pointwise_acc(ab_acc, a_weighted, b_weighted[j]);

            if (j == SCABBARD_L - 1) {
                poly_TC_interpolate(&r->vec[i], ab_acc);
            }
        }
    }
}

void inner_prod(
    poly *r,
    const polyvec *a,
    const polyvec *b)
{
    size_t i;

    uint16_t b_weighted[SCABBARD_L][3][3][N_SM_16];
    uint16_t a_weighted[3][3][N_SM_16];
    uint16_t ab_acc[3][3][N_SM_16_RES] = {0};

    polyvec_TC_evaluate(b_weighted, b);
    for (i = 0; i < SCABBARD_L; i++) {
        poly_TC_evaluate(a_weighted, &a->vec[i]);
        poly_TC_pointwise_acc(ab_acc, a_weighted, b_weighted[i]);

        if (i == SCABBARD_L - 1) {
            poly_TC_interpolate(r, ab_acc);
        }
    }
}

void polyvec_modp_tobytes(
    uint8_t r[SCABBARD_POLYVECCOMPRESSEDBYTES],
    const polyvec *a)
{
    size_t i;

    for (i = 0; i < SCABBARD_L; i++) {
        poly_modp_tobytes(r + i * SCABBARD_P_POLYBYTES, &a->vec[i]);
    }
}

void polyvec_modp_frombytes(
    polyvec *r,
    const uint8_t a[SCABBARD_POLYVECCOMPRESSEDBYTES])
{
    size_t i;

    for (i = 0; i < SCABBARD_L; i++) {
        poly_modp_frombytes(&r->vec[i], a + i * SCABBARD_P_POLYBYTES);
    }
}

void polyvec_s_tobytes(
    uint8_t r[SCABBARD_S_POLYVECBYTES],
    const polyvec *s)
{
    size_t i;

    for (i = 0; i < SCABBARD_L; i++) {
        poly_s_tobytes(r + i * SCABBARD_S_POLYBYTES, &s->vec[i]);
    }
}

void polyvec_s_frombytes(
    polyvec *s,
    const uint8_t r[SCABBARD_S_POLYVECBYTES])
{
    size_t i;

    for (i = 0; i < SCABBARD_L; i++) {
        poly_s_frombytes(&s->vec[i], r + i * SCABBARD_S_POLYBYTES);
    }
}

void polyvec_TC_evaluate(
    uint16_t b_weighted[SCABBARD_L][3][3][N_SM_16],
    const polyvec *b)
{
    size_t i;

    for (i = 0; i < SCABBARD_L; i++) {
        poly_TC_evaluate(b_weighted[i], &b->vec[i]);
    }
}
