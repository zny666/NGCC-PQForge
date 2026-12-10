#include <stdlib.h>
#include <sys/resource.h>
#include <stdio.h>
#include <unistd.h>
int main(void) {
    struct rusage before, after;
    getrusage(RUSAGE_SELF, &before);
    const size_t n = 16u * 1024 * 1024;
    volatile unsigned char *p = malloc(n);
    if (!p) return 2;
    for (size_t j = 0; j < n; ++j) p[j] = (unsigned char)j;
    getrusage(RUSAGE_SELF, &after);
    printf("{\"allocated_touched_bytes\":%zu,\"rss_before_bytes\":%ld,"
           "\"rss_after_bytes\":%ld,\"rss_delta_bytes\":%ld}\n",
           n,before.ru_maxrss,after.ru_maxrss,after.ru_maxrss-before.ru_maxrss);
    free((void *)p);
    return after.ru_maxrss - before.ru_maxrss >= 15u*1024*1024 ? 0 : 1;
}
