#ifndef BIKE_ROUND2_GUARD_H
#define BIKE_ROUND2_GUARD_H
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

typedef struct {
    uint8_t *map, *p;
    size_t map_len, span, len;
} guard_t;

static void require(int ok)
{
    if (!ok)
        abort();
}

/* Each object has its own mapping; run both start-exact and end-exact modes. */
static guard_t guarded(size_t n, int end)
{
    const size_t page = (size_t)sysconf(_SC_PAGESIZE);
    const size_t span = (n + page - 1) / page * page;
    guard_t g = {0};
    g.map_len = span + 2 * page;
    g.map = mmap(NULL, g.map_len, PROT_NONE, MAP_PRIVATE | MAP_ANON, -1, 0);
    require(g.map != MAP_FAILED);
    require(mprotect(g.map + page, span, PROT_READ | PROT_WRITE) == 0);
    memset(g.map + page, 0xa7, span);
    g.span = span;
    g.len = n;
    g.p = end ? g.map + page + span - n : g.map + page;
    return g;
}

static void guard_check(const guard_t *g)
{
    const size_t page = (size_t)sysconf(_SC_PAGESIZE);
    for (uint8_t *p = g->map + page; p < g->p; ++p)
        require(*p == 0xa7);
    for (uint8_t *p = g->p + g->len; p < g->map + page + g->span; ++p)
        require(*p == 0xa7);
}

static void guard_free(guard_t g)
{
    guard_check(&g);
    require(munmap(g.map, g.map_len) == 0);
}
#endif
