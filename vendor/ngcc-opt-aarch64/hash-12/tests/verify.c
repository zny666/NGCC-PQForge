/* Deferred native validation only. No timing or threading in this program. */
#include "oracle.h"
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

typedef void (*leaf_fn)(void *, const void *, unsigned);
typedef void (*permutation_fn)(void *, const void *);
typedef int (*hash_fn)(int, const unsigned char *, unsigned long long,
                       unsigned char *);
extern void pqf_iphe(void *, const void *);
extern void pqf_iphe_rounds(void *, const void *, unsigned);
extern void pqf_iphe_absorb(void *, const void *, unsigned);
extern unsigned iphe_abi_probe(leaf_fn, void *, const void *, unsigned);
static leaf_fn round_impl = pqf_iphe_rounds, absorb_impl = pqf_iphe_absorb;
static permutation_fn permutation_impl = pqf_iphe;
static uint64_t seed = UINT64_C(0x12f04d5127681024);
static unsigned long cases;

static void require(int ok, const char *where)
{
    if (!ok) {
        fprintf(stderr, "FAIL %s case=%lu seed=%016llx\n", where, cases,
                (unsigned long long)seed);
        exit(1);
    }
    ++cases;
}

static uint64_t random_word(void)
{
    seed ^= seed << 13;
    seed ^= seed >> 7;
    seed ^= seed << 17;
    return seed;
}

static void random_bytes(unsigned char *p, size_t n)
{
    for (size_t i = 0; i < n; ++i)
        p[i] = (unsigned char)random_word();
}

static void primitive_case(const uint64_t in[32], const uint64_t c[26],
                           unsigned rounds, unsigned offset, int boolean)
{
    unsigned char arena[320], expected[320], constants[272], saved[272];
    uint64_t ref[32], bits[32];
    memset(arena, 0xa6, sizeof arena);
    memset(constants, 0xc7, sizeof constants);
    memcpy(arena + offset, in, 256);
    memcpy(expected, arena, sizeof arena);
    memcpy(constants + (31 - offset), c, 208);
    memcpy(saved, constants, sizeof constants);
    memcpy(ref, in, sizeof ref);
    iphe_oracle(ref, c, rounds, 0);
    if (boolean) {
        memcpy(bits, in, sizeof bits);
        iphe_oracle(bits, c, rounds, 1);
        require(!memcmp(ref, bits, sizeof ref), "integer/boolean oracle");
    }
    memcpy(expected + offset, ref, sizeof ref);
    require(iphe_abi_probe(round_impl, arena + offset,
                          constants + (31 - offset), rounds) == 0,
            "round ABI");
    require(!memcmp(arena, expected, sizeof arena), "round state/redzones");
    require(!memcmp(constants, saved, sizeof constants), "constant immutability");
    if (rounds == 5) {
        memcpy(arena + offset, in, 256);
        permutation_impl(arena + offset, constants + (31 - offset));
        require(!memcmp(arena, expected, sizeof arena), "production five rounds");
    }
}

static void primitives(void)
{
    uint64_t in[32], c[26];
    for (unsigned sample = 0; sample < 256; ++sample) {
        for (unsigned i = 0; i < 32; ++i)
            in[i] = random_word();
        for (unsigned i = 0; i < 26; ++i)
            c[i] = random_word();
        for (unsigned r = 0; r <= 5; ++r)
            primitive_case(in, c, r, sample % 32, sample < 16);
        primitive_case(in, c, 6, sample % 32, 0);
        primitive_case(in, c, ~0U, sample % 32, 0);
    }
    for (unsigned bit = 0; bit < 32 * 64; ++bit) {
        memset(in, 0, sizeof in);
        in[bit / 64] = UINT64_C(1) << (bit % 64);
        primitive_case(in, iphe_constants, 5, bit % 32, bit < 64);
    }
    memset(in, 0xff, sizeof in);
    primitive_case(in, iphe_constants, 5, 1, 1);
    memset(c, 0, sizeof c);
    for (unsigned bit = 0; bit < 26 * 64; ++bit) {
        memset(in, 0, sizeof in);
        c[bit / 64] = UINT64_C(1) << (bit % 64);
        primitive_case(in, c, 5, bit % 32, bit % 64 == 0);
        c[bit / 64] = 0;
    }
    require(iphe_abi_probe(round_impl, NULL, NULL, 0) == 0,
            "zero rounds null/no load");
    require(iphe_abi_probe(round_impl, NULL, NULL, 6) == 0,
            "invalid rounds null/no load");
    for (unsigned offset = 0; offset < 32; ++offset) {
        unsigned char msg[256], saved[256], arena[320], expected[320];
        random_bytes(msg, sizeof msg);
        memcpy(saved, msg, sizeof msg);
        for (unsigned words = 0; words <= 24; ++words) {
            random_bytes(arena, sizeof arena);
            memcpy(expected, arena, sizeof arena);
            if (words <= 23) {
                for (unsigned w = 0; w < words; ++w) {
                    uint64_t x, value = 0;
                    memcpy(&x, expected + offset + 8 * w, 8);
                    for (unsigned b = 0; b < 64; ++b)
                        value |= (uint64_t)((msg[offset + 8 * w + b / 8] >>
                                           (7 - b % 8)) & 1) << b;
                    x ^= value;
                    memcpy(expected + offset + 8 * w, &x, 8);
                }
            }
            require(iphe_abi_probe(absorb_impl, arena + offset,
                                  msg + offset, words) == 0, "absorb ABI");
            require(!memcmp(arena, expected, sizeof arena), "absorb/redzones");
            require(!memcmp(msg, saved, sizeof msg), "absorb input immutable");
        }
    }
    require(iphe_abi_probe(absorb_impl, NULL, NULL, 0) == 0,
            "zero absorb null/no load");
    require(iphe_abi_probe(absorb_impl, NULL, NULL, 24) == 0,
            "invalid absorb null/no load");
}

typedef struct {
    unsigned char *mapping, *data;
    size_t page, bytes;
} guarded;

static guarded guard(size_t bytes)
{
    guarded g;
    long page = sysconf(_SC_PAGESIZE);
    require(page > 0 && bytes <= (size_t)page, "page size");
    g.page = (size_t)page;
    g.bytes = bytes;
    g.mapping = mmap(NULL, 3 * g.page, PROT_NONE,
                     MAP_PRIVATE | MAP_ANON, -1, 0);
    require(g.mapping != MAP_FAILED, "mmap");
    require(!mprotect(g.mapping + g.page, g.page, PROT_READ | PROT_WRITE),
            "mprotect");
    g.data = g.mapping + 2 * g.page - bytes;
    return g;
}

static void unguard(guarded g)
{
    require(!munmap(g.mapping, 3 * g.page), "munmap");
}

static void primitive_pages(void)
{
    guarded state = guard(256), constants = guard(208);
    uint64_t in[32], c[26], ref[32];
    random_bytes((unsigned char *)in, sizeof in);
    random_bytes((unsigned char *)c, sizeof c);
    for (unsigned r = 0; r <= 5; ++r) {
        memcpy(state.data, in, sizeof in);
        memcpy(constants.data, c, sizeof c);
        memcpy(ref, in, sizeof in);
        iphe_oracle(ref, c, r, 0);
        require(iphe_abi_probe(round_impl, state.data, constants.data, r) == 0,
                "page round ABI");
        require(!memcmp(state.data, ref, 256), "page round state");
        require(!memcmp(constants.data, c, 208), "page constants immutable");
    }
    for (unsigned words = 1; words <= 23; ++words) {
        guarded msg = guard(8 * words), target = guard(8 * words);
        uint64_t expected[23];
        random_bytes(msg.data, msg.bytes);
        memset(target.data, 0, target.bytes);
        for (unsigned w = 0; w < words; ++w) {
            expected[w] = 0;
            for (unsigned b = 0; b < 64; ++b)
                expected[w] |= (uint64_t)((msg.data[8 * w + b / 8] >>
                                         (7 - b % 8)) & 1) << b;
        }
        require(iphe_abi_probe(absorb_impl, target.data, msg.data, words) == 0,
                "page absorb ABI");
        require(!memcmp(target.data, expected, target.bytes), "page absorb");
        unguard(msg);
        unguard(target);
    }
    unguard(state);
    unguard(constants);
}

static void public_case(hash_fn fn, hash_fn baseline, int bits, size_t n,
                        unsigned offset, int aliases)
{
    unsigned char msg[8193], arena[8704], expected[8704], out[128], base[128];
    ptrdiff_t deltas[] = {-129, -17, 0, 1, 17, (ptrdiff_t)(n / 16),
                         (ptrdiff_t)((n + 7) / 8), 8194};
    size_t bytes = (n + 7) / 8, at = 160 + offset;
    require(bytes <= sizeof msg, "public length bound");
    random_bytes(msg, bytes);
    require(iphe_oracle_hash(bits, msg, n, out) == 0, "public oracle");
    require(baseline(bits, msg, n, base) == 0 && !memcmp(out, base, bits / 8),
            "published reference/oracle");
    for (unsigned a = 0; a < (aliases ? 8U : 1U); ++a) {
        ptrdiff_t delta = aliases ? deltas[a] : 8194;
        memset(arena, 0xb9, sizeof arena);
        memcpy(arena + at, msg, bytes);
        memcpy(expected, arena, sizeof arena);
        memcpy(expected + at + delta, out, bits / 8);
        require(fn(bits, n ? arena + at : NULL, n, arena + at + delta) == 0,
                "public result");
        require(!memcmp(arena, expected, sizeof arena), "public alias/redzones");
    }
}

static void public_pages(hash_fn fn, int bits)
{
    size_t rate = 2048 - (unsigned)bits - 64;
    size_t lengths[] = {0, 1, 7, 8, 9, 63, 64, 65, rate - 2, rate - 1,
                        rate, rate + 1, 2 * rate - 1, 2 * rate, 4096};
    for (unsigned i = 0; i < sizeof lengths / sizeof lengths[0]; ++i) {
        size_t n = lengths[i], bytes = (n + 7) / 8;
        guarded msg = guard(bytes), out = guard(bits / 8);
        unsigned char expected[128], original[512];
        random_bytes(msg.data, bytes);
        memcpy(original, msg.data, bytes);
        require(iphe_oracle_hash(bits, n ? msg.data : NULL, n, expected) == 0,
                "page public oracle");
        require(fn(bits, n ? msg.data : NULL, n, out.data) == 0,
                "page public return");
        require(!memcmp(expected, out.data, bits / 8), "page public digest");
        require(!memcmp(original, msg.data, bytes), "page message immutable");
        unguard(msg);
        unguard(out);
    }
    unsigned char out[160], saved[160], msg = 0xa5;
    memset(out, 0xd3, sizeof out);
    memcpy(saved, out, sizeof out);
    require(fn(bits - 1, &msg, 8, out) == -1 &&
            !memcmp(out, saved, sizeof out), "invalid digest/no write");
    require(fn(bits, NULL, 1, out) == -1 &&
            !memcmp(out, saved, sizeof out), "invalid message/no write");
    require(fn(bits, &msg, 8, NULL) == -1, "null digest");
}

static hash_fn load_hash(const char *path, void **handle)
{
    *handle = dlopen(path, RTLD_NOW | RTLD_LOCAL);
    if (!*handle) {
        fprintf(stderr, "%s: %s\n", path, dlerror());
        exit(1);
    }
    void *sym = dlsym(*handle, "CryptHash");
    hash_fn fn = NULL;
    require(sym != NULL && sizeof fn == sizeof sym, "CryptHash symbol");
    memcpy(&fn, &sym, sizeof fn);
    return fn;
}

int main(int argc, char **argv)
{
    int published_api = argc == 8 && !strcmp(argv[7], "--published-api");
    require(argc == 7 || published_api,
            "usage: verify base512 base768 base1024 new512 new768 new1024 "
            "[--published-api]");
    primitives();
    primitive_pages();
    for (unsigned p = 0; p < 3; ++p) {
        int bits = 512 + (int)p * 256;
        void *base_handle, *new_handle;
        hash_fn base = load_hash(argv[1 + p], &base_handle);
        hash_fn fn = load_hash(argv[4 + p], &new_handle);
        void *round_sym = dlsym(new_handle, "pqf_iphe_rounds");
        void *absorb_sym = dlsym(new_handle, "pqf_iphe_absorb");
        void *perm_sym = dlsym(new_handle, "pqf_iphe");
        /* Parent-built modules must expose these on the native macOS gate.
         * Recheck their assembly, not just the directly linked test object.
         */
        if (!published_api) {
            require(round_sym && absorb_sym && perm_sym, "module primitive symbols");
            memcpy(&round_impl, &round_sym, sizeof round_impl);
            memcpy(&absorb_impl, &absorb_sym, sizeof absorb_impl);
            memcpy(&permutation_impl, &perm_sym, sizeof permutation_impl);
            primitives();
            primitive_pages();
        }
        for (size_t n = 0; n <= 4096; ++n)
            public_case(fn, base, bits, n, (unsigned)n % 32, n % 64 == 0);
        size_t rate = 2048 - (unsigned)bits - 64;
        for (size_t n = rate - 2; n <= rate + 1; ++n)
            for (unsigned offset = 0; offset < 32; ++offset)
                public_case(fn, base, bits, n, offset, 1);
        for (unsigned i = 0; i < 128; ++i)
            public_case(fn, base, bits, random_word() % 65537, i % 32, 1);
        public_pages(fn, bits);
        round_impl = pqf_iphe_rounds;
        absorb_impl = pqf_iphe_absorb;
        permutation_impl = pqf_iphe;
        require(!dlclose(new_handle) && !dlclose(base_handle), "dlclose");
    }
    printf("PASS Iphe integer/boolean, primitive, ABI, offset, alias, pages "
           "cases=%lu final_seed=%016llx\n", cases, (unsigned long long)seed);
    return 0;
}
