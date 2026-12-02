#include <pqforge/ngcc.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { const char *path; const uint8_t *pk; size_t pn; int failed; } JOB;
static PQF_BUFFER buffer(size_t n)
{
    PQF_BUFFER b = {calloc(n ? n : 1, 1), n, 0};
    if (!b.data) abort();
    return b;
}
static void clear(PQF_BUFFER *b) { pqf_cleanse(b->data, b->capacity); free(b->data); }
static int fail_rng(void *user, uint8_t *out, size_t n)
{
    (void)user; (void)out; (void)n; return -1;
}
static void *worker(void *arg)
{
    JOB *job = arg;
    PQF_NGCC *c = NULL;
    uint8_t seed[64] = {7};
    if (pqf_ngcc_open(job->path, NULL, &c)) { job->failed = 1; return NULL; }
    PQF_NGCC_INFO info;
    pqf_ngcc_info(c, &info);
    PQF_BUFFER pk = buffer(info.pk_bytes), sk = buffer(info.sk_bytes);
    PQF_BUFFER ct = buffer(info.ct_bytes), ss = buffer(info.ss_bytes), recovered = buffer(info.ss_bytes);
    for (int round = 0; round < 3; ++round) {
        if (pqf_ngcc_seed(c, seed, sizeof(seed)) || pqf_ngcc_keygen(c, &pk, &sk) ||
            pk.length != job->pn || memcmp(pk.data, job->pk, pk.length) ||
            pqf_ngcc_encaps(c, &pk, &ct, &ss) || pqf_ngcc_decaps(c, &sk, &ct, &recovered) ||
            ss.length != recovered.length || memcmp(ss.data, recovered.data, ss.length)) job->failed = 1;
    }
    clear(&pk); clear(&sk); clear(&ct); clear(&ss); clear(&recovered);
    pqf_ngcc_close(c);
    return NULL;
}
int main(int argc, char **argv)
{
    if (argc != 2) return 2;
    PQF_NGCC *a = NULL, *b = NULL;
    PQF_CONFIG bad = {fail_rng, NULL};
    if (pqf_ngcc_open(argv[1], &bad, &a) != PQF_ERR_RANDOM || a) return 1;
    if (pqf_ngcc_open("/does/not/exist", NULL, &a) != PQF_ERR_UNAVAILABLE || a) return 1;
    if (pqf_ngcc_open(argv[1], NULL, &a) || pqf_ngcc_open(argv[1], NULL, &b)) return 1;
    PQF_NGCC_INFO i;
    pqf_ngcc_info(a, &i);
    if (i.type != PQF_NGCC_KEM) return 1;
    PQF_BUFFER pk = buffer(i.pk_bytes), sk = buffer(i.sk_bytes);
    PQF_BUFFER other_pk = buffer(i.pk_bytes), other_sk = buffer(i.sk_bytes);
    uint8_t seed[64] = {7}, other_seed[64] = {19};
    if (pqf_ngcc_seed(a, seed, sizeof(seed)) || pqf_ngcc_seed(b, other_seed, sizeof(other_seed))) return 1;
    pk.capacity--;
    if (pqf_ngcc_keygen(a, &pk, &sk) != PQF_ERR_BUFFER) return 1;
    pk.capacity++;
    if (pqf_ngcc_keygen(a, &sk, &sk) != PQF_ERR_ARGUMENT) return 1;
    if (pqf_ngcc_keygen(b, &other_pk, &other_sk) || pqf_ngcc_keygen(a, &pk, &sk)) return 1;
    if (pqf_ngcc_seed(b, seed, sizeof(seed)) || pqf_ngcc_keygen(b, &other_pk, &other_sk) ||
        pk.length != other_pk.length || memcmp(pk.data, other_pk.data, pk.length) ||
        sk.length != other_sk.length || memcmp(sk.data, other_sk.data, sk.length)) return 1;
    /* Closing one dlopen handle must leave another handle operational. */
    pqf_ngcc_close(b);
    pthread_t threads[4];
    JOB jobs[4];
    for (int j = 0; j < 4; ++j) {
        jobs[j] = (JOB){argv[1], pk.data, pk.length, 0};
        if (pthread_create(&threads[j], NULL, worker, &jobs[j])) return 1;
    }
    int failed = 0;
    for (int j = 0; j < 4; ++j) { pthread_join(threads[j], NULL); failed |= jobs[j].failed; }
    clear(&pk); clear(&sk); clear(&other_pk); clear(&other_sk);
    pqf_ngcc_close(a);
    puts(failed ? "FAIL NGCC context isolation" : "PASS NGCC context isolation, lifetime, buffers and RNG failure");
    return failed;
}
