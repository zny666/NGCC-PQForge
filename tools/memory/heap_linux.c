/* glibc LD_PRELOAD interposer. Same accounting as heap_darwin.c: requested live
   bytes, epoch-scoped workspace peak plus process live peak. Linker --wrap cannot
   see allocations made inside a dlopen'ed module, so interposition is required.
   glibc-internal allocations (stdio buffers, locale) bypass the PLT and are not
   counted; the Darwin zone interposer does see them. */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <sys/mman.h>
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <errno.h>

typedef struct { void *p; size_t n; unsigned long epoch; } Entry;
#define CAP (1u << 19)
static Entry *table;
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static size_t live, scoped, peak, total_peak;
static unsigned long epoch;
static int active, overflow;
static void *const tombstone = (void *)(uintptr_t)1;

static void *(*real_malloc)(size_t);
static void *(*real_calloc)(size_t, size_t);
static void (*real_free)(void *);
static void *(*real_realloc)(void *, size_t);
static int (*real_posix_memalign)(void **, size_t, size_t);
static void *(*real_aligned_alloc)(size_t, size_t);
static void *(*real_valloc)(size_t);
static void *(*real_memalign)(size_t, size_t);

/* dlsym itself allocates. Serve those requests from a static arena so resolution
   cannot recurse, and never hand arena pointers to the real free. */
static char arena[1u << 16];
static size_t arena_used;
static int resolving;
static void *arena_alloc(size_t n) {
    n = (n + 15) & ~(size_t)15;
    if (n > sizeof(arena) - arena_used) return NULL;
    void *p = arena + arena_used;
    arena_used += n;
    return p;
}
static int in_arena(const void *p) {
    return (const char *)p >= arena && (const char *)p < arena + sizeof(arena);
}
static void resolve(void) {
    if (real_malloc || resolving) return;
    resolving = 1;
    real_malloc = dlsym(RTLD_NEXT, "malloc");
    real_calloc = dlsym(RTLD_NEXT, "calloc");
    real_free = dlsym(RTLD_NEXT, "free");
    real_realloc = dlsym(RTLD_NEXT, "realloc");
    real_posix_memalign = dlsym(RTLD_NEXT, "posix_memalign");
    real_aligned_alloc = dlsym(RTLD_NEXT, "aligned_alloc");
    real_valloc = dlsym(RTLD_NEXT, "valloc");
    real_memalign = dlsym(RTLD_NEXT, "memalign");
    resolving = 0;
}
__attribute__((constructor)) static void init(void) { resolve(); }

static size_t index_of(void *p) {
    return (((uintptr_t)p >> 4) * UINT64_C(11400714819323198485)) & (CAP - 1);
}
static void setup(void) {
    if (!table) {
        table = mmap(NULL, sizeof(Entry) * CAP, PROT_READ | PROT_WRITE,
                     MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
        if (table == MAP_FAILED) { table = NULL; overflow = 1; }
    }
}
static void add(void *p, size_t n) {
    if (!p || in_arena(p)) return;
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
    if (!p || in_arena(p)) return;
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

void *malloc(size_t n) {
    resolve();
    if (!real_malloc) return arena_alloc(n);
    void *p = real_malloc(n);
    add(p, n);
    return p;
}
void *calloc(size_t n, size_t s) {
    resolve();
    if (!real_calloc) {
        if (s && n > SIZE_MAX / s) return NULL;
        void *p = arena_alloc(n * s);
        if (p) memset(p, 0, n * s);
        return p;
    }
    if (s && n > SIZE_MAX / s) return NULL;
    void *p = real_calloc(n, s);
    add(p, n * s);
    return p;
}
void free(void *p) {
    if (!p || in_arena(p)) return;
    remove_ptr(p);
    resolve();
    if (real_free) real_free(p);
}
void *realloc(void *p, size_t n) {
    resolve();
    if (!p) return malloc(n);
    if (in_arena(p)) {
        void *q = malloc(n);
        if (q) memcpy(q, p, n < arena_used ? n : arena_used);
        return q;
    }
    if (!real_realloc) return NULL;
    void *q = real_realloc(p, n);
    if (q) { remove_ptr(p); add(q, n); }
    return q;
}
int posix_memalign(void **out, size_t alignment, size_t n) {
    resolve();
    if (alignment < sizeof(void *) || alignment & (alignment - 1)) return EINVAL;
    if (!real_posix_memalign) return ENOMEM;
    int r = real_posix_memalign(out, alignment, n);
    if (!r) add(*out, n);
    return r;
}
void *aligned_alloc(size_t alignment, size_t n) {
    resolve();
    if (!alignment || n % alignment) return NULL;
    if (!real_aligned_alloc) return NULL;
    void *p = real_aligned_alloc(alignment, n);
    add(p, n);
    return p;
}
void *valloc(size_t n) {
    resolve();
    if (!real_valloc) return NULL;
    void *p = real_valloc(n);
    add(p, n);
    return p;
}
void *memalign(size_t alignment, size_t n) {
    resolve();
    if (!real_memalign) return NULL;
    void *p = real_memalign(alignment, n);
    add(p, n);
    return p;
}
