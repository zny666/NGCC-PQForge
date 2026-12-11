#ifndef PQF_MEMORY_RSS_PEAK_H
#define PQF_MEMORY_RSS_PEAK_H

/* Peak resident set size of this process, in bytes.
   Linux getrusage(RUSAGE_SELF).ru_maxrss carries the parent's high-water mark
   across fork+exec, so a collector's own memory would be attributed to every
   child. /proc/self/status VmHWM is per-process and starts fresh at exec.
   Raw syscalls keep the heap probe from seeing stdio buffer allocations. */

#if defined(__linux__)
#include <fcntl.h>
#include <unistd.h>
#include <stdlib.h>
#include <string.h>
static size_t pqf_peak_rss_bytes(void) {
    int fd = open("/proc/self/status", O_RDONLY);
    if (fd < 0) return 0;
    char buf[4096];
    ssize_t n = read(fd, buf, sizeof(buf) - 1);
    close(fd);
    if (n <= 0) return 0;
    buf[n] = 0;
    const char *p = strstr(buf, "VmHWM:");
    return p ? (size_t)strtoul(p + 6, NULL, 10) * 1024u : 0;
}
#else
#include <sys/resource.h>
static size_t pqf_peak_rss_bytes(void) {
    struct rusage usage;
    getrusage(RUSAGE_SELF, &usage);
    return (size_t)usage.ru_maxrss;
}
#endif

#endif
