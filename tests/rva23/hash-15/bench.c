/* Microbenchmark + correctness: reference F1600 vs the RVV kernel. */
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <time.h>

#define NROUNDS 16
#define ROL(a, offset) ((a << offset) ^ (a >> (64 - offset)))
#define ROR(a, offset) ((a >> offset) ^ (a << (64 - offset)))

static const uint64_t RC[NROUNDS] = {
    0xb7e151628aed2a6aULL, 0xaf82a3cd15dad4d7ULL, 0x9f4546922bb529adULL, 0xfeca8c2c576ad359ULL,
    0x3dd51950aed526b1ULL, 0x7baa32a15daa4d62ULL, 0xf7546542bb549ac4ULL, 0x2ee8cb8d76a9b58bULL,
    0x5dd1971aed536b16ULL, 0xbba32e35daa6d62cULL, 0xb7065d63b54d2c5bULL, 0xae4cbbcf6a9ad8b5ULL,
    0x9cd97696d5353169ULL, 0xf9f2ec25aa6ae2d1ULL, 0x33a5d94354d545a1ULL, 0x674bb286a9aa8b42ULL
};
static const int theta[5][5] = {
    {31, 1, 4, 21, 22}, {19, 12, 15, 34, 13}, {28, 35, 58, 9, 23},
    {55, 18, 5, 27, 44}, {14, 43, 53, 20, 25}
};

static void ref_f1600(uint64_t A[25])
{
    int i, j, round;
    uint64_t B[25], P, Q;
    for (round = 0; round < NROUNDS; round++) {
        for (i = 0; i < 25; i++) B[i] = A[i];
        B[0] ^= RC[round];
        for (i = 0; i < 5; i++) {
            A[i] = (B[i] & B[10+i] & B[15+i]) ^ (B[10+i] & B[15+i] & B[20+i]) ^ (B[i] & B[20+i]) ^ (B[15+i] & B[20+i]) ^ B[5+i];
            A[5+i] = (B[5+i] & B[15+i] & B[20+i]) ^ (B[i] & B[5+i]) ^ B[10+i];
            A[10+i] = (B[5+i] & B[10+i]) ^ B[15+i];
            A[15+i] = (B[10+i] & B[15+i]) ^ B[20+i];
            A[20+i] = (B[15+i] & B[20+i]) ^ B[i];
        }
        for (i = 0; i < 5; i++) {
            P = 0; Q = 0;
            for (j = 0; j < 5; j++) {
                P ^= A[5*i+j];
                Q ^= ROL(A[5*i+j], theta[i][j]);
            }
            for (j = 0; j < 5; j++)
                B[5*i+j] = A[5*i+j] ^ ROR(P, theta[i][j]) ^ Q;
        }
        for (i = 0; i < 5; i++)
            for (j = 0; j < 5; j++)
                A[5*i+j] = B[((i+2*j)%5)*5 + ((3*i+3*j)%5)];
    }
}

extern void pqf_f1600(uint64_t *);

static uint64_t now_ns(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC_RAW, &ts);
    return (uint64_t)ts.tv_sec * 1000000000ULL + ts.tv_nsec;
}

static uint64_t rs = 0x243f6a8885a308d3ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

int main(int argc, char **argv)
{
    int iters = argc > 1 ? atoi(argv[1]) : 20000;
    uint64_t a[25], b[25], seed[25];
    int i, t, fail = 0;

    for (t = 0; t < 200; t++) {
        for (i = 0; i < 25; i++) seed[i] = a[i] = b[i] = rnd();
        ref_f1600(a);
        pqf_f1600(b);
        if (memcmp(a, b, sizeof a)) { printf("FAIL trial %d\n", t); if (++fail > 3) break; }
    }
    if (fail) { printf("CORRECTNESS FAIL\n"); return 1; }
    printf("correctness OK (200 random states)\n");

    for (i = 0; i < 25; i++) seed[i] = rnd();
    uint64_t t0, t1;
    memcpy(a, seed, sizeof a);
    t0 = now_ns();
    for (t = 0; t < iters; t++) { ref_f1600(a); a[0] ^= (uint64_t)t; }
    t1 = now_ns();
    double ref_ns = (double)(t1 - t0) / iters;

    memcpy(b, seed, sizeof b);
    t0 = now_ns();
    for (t = 0; t < iters; t++) { pqf_f1600(b); b[0] ^= (uint64_t)t; }
    t1 = now_ns();
    double rvv_ns = (double)(t1 - t0) / iters;

    printf("ref  %8.1f ns/perm\nrvv  %8.1f ns/perm\nspeedup %.3fx\n", ref_ns, rvv_ns, ref_ns / rvv_ns);
    return 0;
}
