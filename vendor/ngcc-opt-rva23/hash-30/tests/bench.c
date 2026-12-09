/* Quantify the ZuD permutation budget: reference vs the adopted scalar leaf. */
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <time.h>

#define ROTL(x, n) ((n) == 0 ? (x) : (((x) << (n)) | ((x) >> (64 - (n)))))
static const uint64_t RC[12] = {0x58,0x38,0x3C0,0xD0,0x120,0x14,0x60,0x2C,0x380,0xF0,0x1A0,0x12};
static const int SRC[20] = {0,1,2,3,7,4,5,6,9,10,11,8,12,13,14,15,18,19,16,17};
static const int ROT[20] = {0,0,0,0,5,5,5,5,24,24,24,24,1,1,1,1,3,3,3,3};

static void ref_round(uint64_t *A, uint64_t rc)
{
    uint64_t T[20], p0, p1, p2, p3, e0, e1, e2, e3;
    int i;
    A[0] ^= rc;
    for (i = 0; i < 20; i++) T[i] = A[i];
    for (i = 0; i < 20; i++)
        A[i] = T[i] ^ ((~T[(i+4)%20]) & T[(i+8)%20]);
    for (i = 0; i < 20; i++) T[i] = A[i];
    for (i = 0; i < 20; i++) A[i] = ROTL(T[SRC[i]], ROT[i]);
    p0 = A[0]^A[4]^A[8]^A[12]^A[16];
    p1 = A[1]^A[5]^A[9]^A[13]^A[17];
    p2 = A[2]^A[6]^A[10]^A[14]^A[18];
    p3 = A[3]^A[7]^A[11]^A[15]^A[19];
    e0 = ROTL(p3,5)^ROTL(p3,14); e1 = ROTL(p0,5)^ROTL(p0,14);
    e2 = ROTL(p1,5)^ROTL(p1,14); e3 = ROTL(p2,5)^ROTL(p2,14);
    for (i = 0; i < 20; i++) T[i] = A[i];
    for (i = 0; i < 20; i++) {
        uint64_t e = (i%4==0)?e0:(i%4==1)?e1:(i%4==2)?e2:e3;
        A[i] = T[i] ^ e;
    }
    for (i = 0; i < 20; i++) T[i] = A[i];
    for (i = 0; i < 20; i++) A[i] = ROTL(T[SRC[i]], ROT[i]);
}

static void ref_perm(uint64_t *A, unsigned nr)
{
    unsigned i;
    if (nr > 12) nr = 12;
    for (i = 12-nr; i < 12; i++) ref_round(A, RC[i]);
}

extern void pqf_zud1280(void *, unsigned);

static uint64_t now_ns(void)
{
    struct timespec ts; clock_gettime(CLOCK_MONOTONIC_RAW, &ts);
    return (uint64_t)ts.tv_sec*1000000000ULL + ts.tv_nsec;
}

int main(int argc, char **argv)
{
    int iters = argc > 1 ? atoi(argv[1]) : 20000;
    unsigned nr = argc > 2 ? (unsigned)atoi(argv[2]) : 12;
    uint64_t a[20], b[20], seed[20];
    int i, t;
    for (i = 0; i < 20; i++) seed[i] = 0x9e3779b97f4a7c15ULL * (i+1);
    memcpy(a, seed, sizeof a); memcpy(b, seed, sizeof b);
    ref_perm(a, nr); pqf_zud1280(b, nr);
    printf("correctness: %s\n", memcmp(a,b,sizeof a) ? "FAIL" : "OK");

    uint64_t t0, t1;
    memcpy(a, seed, sizeof a);
    t0 = now_ns();
    for (t = 0; t < iters; t++) { ref_perm(a, nr); a[0] ^= (uint64_t)t; }
    t1 = now_ns();
    double r = (double)(t1-t0)/iters;
    memcpy(b, seed, sizeof b);
    t0 = now_ns();
    for (t = 0; t < iters; t++) { pqf_zud1280(b, nr); b[0] ^= (uint64_t)t; }
    t1 = now_ns();
    double v = (double)(t1-t0)/iters;
    printf("nr=%u  ref %8.1f ns   rvv %8.1f ns   ratio %.3fx\n", nr, r, v, r/v);
    return 0;
}
