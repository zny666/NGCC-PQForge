#include <stdlib.h>
#include <stdio.h>
#include "rss_peak.h"
int main(void) {
    size_t before = pqf_peak_rss_bytes();
    const size_t n = 16u * 1024 * 1024;
    volatile unsigned char *p = malloc(n);
    if (!p) return 2;
    for (size_t j = 0; j < n; ++j) p[j] = (unsigned char)j;
    size_t after = pqf_peak_rss_bytes();
    printf("{\"allocated_touched_bytes\":%zu,\"rss_before_bytes\":%zu,"
           "\"rss_after_bytes\":%zu,\"rss_delta_bytes\":%zu}\n",
           n, before, after, after - before);
    free((void *)p);
    return after - before >= 15u*1024*1024 ? 0 : 1;
}
