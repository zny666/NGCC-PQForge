#ifndef PQFORGE_BENCHMARK_CLOCK_H
#define PQFORGE_BENCHMARK_CLOCK_H
#include <time.h>
/* Darwin CLOCK_MONOTONIC has microsecond granularity; raw clocks use hardware ticks. */
#ifdef CLOCK_MONOTONIC_RAW
#define PQF_BENCHMARK_CLOCK CLOCK_MONOTONIC_RAW
#define PQF_BENCHMARK_CLOCK_NAME "CLOCK_MONOTONIC_RAW"
#else
#define PQF_BENCHMARK_CLOCK CLOCK_MONOTONIC
#define PQF_BENCHMARK_CLOCK_NAME "CLOCK_MONOTONIC"
#endif
static inline unsigned long long pqf_clock_resolution_ns(void)
{
    struct timespec t;
    if (clock_getres(PQF_BENCHMARK_CLOCK, &t)) return 0;
    return (unsigned long long)t.tv_sec * 1000000000ULL + t.tv_nsec;
}
#endif
