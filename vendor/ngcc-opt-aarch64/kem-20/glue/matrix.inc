/* Keep the submitted codec and utility arithmetic unchanged. */
#define frost_mul_add_as_plus_e pqf_frost_reference_as
#define frost_mul_add_sa_plus_e pqf_frost_reference_sa
#define frost_mul_bs pqf_frost_reference_bs
#define frost_mul_add_sb_plus_e pqf_frost_reference_sb
#include "frost_macrify_reference.c"
#undef frost_mul_add_as_plus_e
#undef frost_mul_add_sa_plus_e
#undef frost_mul_bs
#undef frost_mul_add_sb_plus_e

uint16_t pqf_frost_dot(const uint16_t *, const uint16_t *, size_t);
void pqf_frost_axpy(uint16_t *, const uint16_t *, uint16_t, size_t);
#ifdef PQF_FROST_SHAKE8
#include <pthread.h>
#define PQF_FROST_BATCH 8
void pqf_frost_shake_rows8(uint16_t *, size_t, const uint8_t *, size_t, unsigned);
void pqf_frost_gemm4x8(uint16_t *, const uint16_t *, const uint16_t *,
                       size_t, size_t, size_t, size_t);
typedef struct {
    uint8_t seed[BYTES_SEED_A];
    uint16_t matrix[PARAMS_N * PARAMS_N];
} pqf_frost_public_cache;
static pthread_key_t pqf_frost_cache_key;
static pthread_once_t pqf_frost_cache_once = PTHREAD_ONCE_INIT;
static int pqf_frost_cache_ready;

static void pqf_frost_cache_init(void)
{
    pqf_frost_cache_ready = pthread_key_create(&pqf_frost_cache_key, free) == 0;
}

/* Only public A is retained. Each thread owns one seed/matrix and a destructor. */
static const uint16_t *pqf_frost_cached_a(const uint8_t *seed)
{
    if (pthread_once(&pqf_frost_cache_once, pqf_frost_cache_init) ||
        !pqf_frost_cache_ready)
        return NULL;
    pqf_frost_public_cache *cache = pthread_getspecific(pqf_frost_cache_key);
    int fresh = cache == NULL;
    if (fresh) {
        cache = malloc(sizeof(*cache));
        if (!cache)
            return NULL;
        if (pthread_setspecific(pqf_frost_cache_key, cache)) {
            free(cache);
            return NULL;
        }
    }
    if (fresh || memcmp(cache->seed, seed, BYTES_SEED_A)) {
        for (unsigned i = 0; i < PARAMS_N; i += 8)
            pqf_frost_shake_rows8(cache->matrix + i*PARAMS_N, PARAMS_N,
                                  seed, BYTES_SEED_A, i);
        memcpy(cache->seed, seed, BYTES_SEED_A);
    }
    return cache->matrix;
}
#else
#define PQF_FROST_BATCH 1
#endif

static void pqf_frost_row(uint16_t *row, unsigned index,
                          const uint8_t *seed, const uint8_t *schedule)
{
#if defined(PQF_FROST_SHAKE8)
    (void)schedule;
    pqf_frost_shake_rows8(row, PARAMS_N, seed, BYTES_SEED_A, index);
#elif defined(FROST_A_USES_AES)
    (void)seed;
    memset(row, 0, 2 * PARAMS_N);
    for (unsigned j = 0; j < PARAMS_N; j += PARAMS_STRIPE_STEP) {
        row[j] = (uint16_t)index;
        row[j + 1] = (uint16_t)j;
    }
    AES128_ECB_enc_sch((uint8_t *)row, 2 * PARAMS_N, schedule, (uint8_t *)row);
#else
    (void)schedule;
    uint8_t separated[2 + BYTES_SEED_A];
    separated[0] = (uint8_t)index;
    separated[1] = (uint8_t)(index >> 8);
    memcpy(separated + 2, seed, BYTES_SEED_A);
    shake128((uint8_t *)row, 2 * PARAMS_N, separated, sizeof separated);
#endif
}

int frost_mul_add_as_plus_e(uint16_t *out, const uint16_t *s,
                            const uint16_t *e, const uint8_t *seed)
{
#ifdef PQF_FROST_SHAKE8
    const uint16_t *matrix = pqf_frost_cached_a(seed);
    if (matrix) {
        for (unsigned i = 0; i < PARAMS_N; ++i)
            for (unsigned k = 0; k < PARAMS_NBAR_R; ++k)
                out[i*PARAMS_NBAR_R + k] = e[i*PARAMS_NBAR_R + k] +
                    pqf_frost_dot(matrix + i*PARAMS_N, s + k*PARAMS_N, PARAMS_N);
        return 1;
    }
#endif
    uint16_t row[PQF_FROST_BATCH * PARAMS_N];
    uint8_t schedule[176] = {0};
#if defined(FROST_A_USES_AES)
    AES128_load_schedule(seed, schedule);
#endif
    for (unsigned i = 0; i < PARAMS_N; i += PQF_FROST_BATCH) {
        pqf_frost_row(row, i, seed, schedule);
        for (unsigned r = 0; r < PQF_FROST_BATCH; ++r)
            for (unsigned k = 0; k < PARAMS_NBAR_R; ++k)
                out[(i+r) * PARAMS_NBAR_R + k] = e[(i+r) * PARAMS_NBAR_R + k] +
                    pqf_frost_dot(row + r*PARAMS_N, s + k * PARAMS_N, PARAMS_N);
    }
    clear_bytes((uint8_t *)row, sizeof row);
    clear_bytes(schedule, sizeof schedule);
    return 1;
}

int frost_mul_add_sa_plus_e(uint16_t *out, const uint16_t *s,
                            uint16_t *e, const uint8_t *seed)
{
#ifdef PQF_FROST_SHAKE8
    const uint16_t *matrix = pqf_frost_cached_a(seed);
    if (matrix) {
        memcpy(out, e, 2 * PARAMS_N * PARAMS_NBAR_S);
        for (unsigned j = 0; j < PARAMS_N; j += 8)
            for (unsigned k = 0; k < PARAMS_NBAR_S; k += 4)
                pqf_frost_gemm4x8(out + k*PARAMS_N + j, s + k*PARAMS_N,
                                  matrix + j, PARAMS_N, 2*PARAMS_N,
                                  2*PARAMS_N, 2*PARAMS_N);
        return 1;
    }
#endif
    uint16_t row[PQF_FROST_BATCH * PARAMS_N];
    uint8_t schedule[176] = {0};
#if defined(FROST_A_USES_AES)
    AES128_load_schedule(seed, schedule);
#endif
    memcpy(out, e, 2 * PARAMS_N * PARAMS_NBAR_S);
    for (unsigned j = 0; j < PARAMS_N; j += PQF_FROST_BATCH) {
        pqf_frost_row(row, j, seed, schedule);
        for (unsigned r = 0; r < PQF_FROST_BATCH; ++r)
            for (unsigned k = 0; k < PARAMS_NBAR_S; ++k)
                pqf_frost_axpy(out + k * PARAMS_N, row + r*PARAMS_N,
                               s[k * PARAMS_N + j+r], PARAMS_N);
    }
    clear_bytes((uint8_t *)row, sizeof row);
    clear_bytes(schedule, sizeof schedule);
    return 1;
}

void frost_mul_bs(uint16_t *out, const uint16_t *b, const uint16_t *s)
{
    for (unsigned j = 0; j < PARAMS_NBAR_S; ++j)
        for (unsigned i = 0; i < PARAMS_NBAR_R; ++i)
            out[j * PARAMS_NBAR_R + i] =
                pqf_frost_dot(b + j * PARAMS_N, s + i * PARAMS_N, PARAMS_N) &
                (PARAMS_Q - 1);
}

void frost_mul_add_sb_plus_e(uint16_t *out, const uint16_t *b,
                            const uint16_t *s, const uint16_t *e)
{
    memcpy(out, e, 2 * PARAMS_NBAR_R * PARAMS_NBAR_S);
    for (unsigned k = 0; k < PARAMS_NBAR_S; ++k) {
        for (unsigned j = 0; j < PARAMS_N; ++j)
            pqf_frost_axpy(out + k * PARAMS_NBAR_R, b + j * PARAMS_NBAR_R,
                           s[k * PARAMS_N + j], PARAMS_NBAR_R);
        for (unsigned i = 0; i < PARAMS_NBAR_R; ++i)
            out[k * PARAMS_NBAR_R + i] &= PARAMS_Q - 1;
    }
}
