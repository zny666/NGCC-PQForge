#include <malloc/malloc.h>
#include <sys/mman.h>
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <limits.h>

/* Requested live bytes, not allocator-reserved memory. The table is mmap'ed
   and this profiler is never injected into the separate native RSS run. */
typedef struct { void *p; size_t n; unsigned long epoch; } Entry;
#define CAP (1u << 19)
static Entry *table;
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static size_t live, scoped, peak, total_peak;
static unsigned long epoch;
static int active, overflow;
static void *const tombstone = (void *)(uintptr_t)1;

static size_t index_of(void *p) {
    return (((uintptr_t)p >> 4) * UINT64_C(11400714819323198485)) & (CAP - 1);
}
static void setup(void) {
    if (!table) {
        table = mmap(NULL, sizeof(Entry) * CAP, PROT_READ | PROT_WRITE,
                     MAP_ANON | MAP_PRIVATE, -1, 0);
        if (table == MAP_FAILED) { table = NULL; overflow = 1; }
    }
}
static void add(void *p, size_t n) {
    if (!p) return;
    pthread_mutex_lock(&lock);
    setup();
    if (table) {
        size_t i = index_of(p), first = CAP;
        for (size_t j = 0; j < CAP; ++j, i = (i + 1) & (CAP - 1)) {
            if (table[i].p == tombstone && first == CAP) first = i;
            if (!table[i].p) {
                if (first != CAP) i = first;
                table[i] = (Entry){p, n, active ? epoch : 0};
                live += n;
                if (active) {
                    scoped += n;
                    if (scoped > peak) peak = scoped;
                    if (live > total_peak) total_peak = live;
                }
                pthread_mutex_unlock(&lock);
                return;
            }
        }
        overflow = 1;
    }
    pthread_mutex_unlock(&lock);
}
static void remove_ptr(void *p) {
    if (!p) return;
    pthread_mutex_lock(&lock);
    if (table) {
        size_t i = index_of(p);
        for (size_t j = 0; j < CAP; ++j, i = (i + 1) & (CAP - 1)) {
            if (!table[i].p) break;
            if (table[i].p == p) {
                live -= table[i].n;
                if (active && table[i].epoch == epoch) scoped -= table[i].n;
                table[i].p = tombstone;
                break;
            }
        }
    }
    pthread_mutex_unlock(&lock);
}
void pqmem_begin(void) {
    pthread_mutex_lock(&lock);
    ++epoch; scoped = peak = 0; total_peak = live; active = 1;
    pthread_mutex_unlock(&lock);
}
void pqmem_end(size_t *out_peak, size_t *out_total, int *out_overflow) {
    pthread_mutex_lock(&lock);
    active = 0; *out_peak = peak; *out_total = total_peak; *out_overflow = overflow;
    pthread_mutex_unlock(&lock);
}
static void *hook_malloc(size_t n) {
    void *p = malloc_zone_malloc(malloc_default_zone(), n); add(p, n); return p;
}
static void *hook_calloc(size_t n, size_t s) {
    if (s && n > SIZE_MAX / s) return NULL;
    void *p = malloc_zone_calloc(malloc_default_zone(), n, s); add(p, n * s); return p;
}
static void hook_free(void *p) {
    if (!p) return;
    remove_ptr(p);
    malloc_zone_t *zone = malloc_zone_from_ptr(p);
    if (zone) malloc_zone_free(zone, p);
}
static void *hook_realloc(void *p, size_t n) {
    if (!p) return hook_malloc(n);
    /* Account for old and new storage simultaneously only if the allocator
       actually exposes both. The final requested live size is tracked. */
    malloc_zone_t *zone = malloc_zone_from_ptr(p);
    void *q = malloc_zone_realloc(zone ? zone : malloc_default_zone(), p, n);
    if (q) { remove_ptr(p); add(q, n); }
    return q;
}
static int hook_posix_memalign(void **out, size_t alignment, size_t n) {
    if (alignment < sizeof(void *) || alignment & (alignment - 1)) return 22;
    void *p = malloc_zone_memalign(malloc_default_zone(), alignment, n);
    if (!p) return 12;
    *out = p; add(p, n); return 0;
}
static void *hook_aligned_alloc(size_t alignment, size_t n) {
    if (!alignment || n % alignment) return NULL;
    void *p = malloc_zone_memalign(malloc_default_zone(), alignment, n);
    add(p, n); return p;
}
static void *hook_valloc(size_t n) {
    void *p = malloc_zone_valloc(malloc_default_zone(), n); add(p, n); return p;
}
#define INTERPOSE(new, old) \
    __attribute__((used)) static struct { const void *replacement, *replacee; } \
    interpose_##old __attribute__((section("__DATA,__interpose"))) = \
    { (const void *)(uintptr_t)&new, (const void *)(uintptr_t)&old };
INTERPOSE(hook_malloc, malloc)
INTERPOSE(hook_calloc, calloc)
INTERPOSE(hook_free, free)
INTERPOSE(hook_realloc, realloc)
INTERPOSE(hook_posix_memalign, posix_memalign)
INTERPOSE(hook_aligned_alloc, aligned_alloc)
INTERPOSE(hook_valloc, valloc)
