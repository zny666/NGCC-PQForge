#include <assert.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include "hash.h"
#include "thash.h"
#include "fips202.h"

typedef void (*perm_fn)(uint64_t *, const uint64_t *);
extern int phoenix_abi_probe(perm_fn, uint64_t *, const uint64_t *);
extern int phoenix_abi_probe5(void *, const uintptr_t *);
static uint64_t rc[24];
static uint64_t rol(uint64_t x, unsigned n)
{
    return n ? (x << n) | (x >> (64 - n)) : x;
}
/* Independent coordinate-form oracle; no imported kernel or scalar source. */
static void perm(uint64_t a[25])
{
    static const unsigned rho[25] = {
        0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,
        41,45,15,21,8,18,2,61,56,14
    };
    for (unsigned r = 0; r < 24; ++r) {
        uint64_t c[5], d[5], b[25];
        for (unsigned x = 0; x < 5; ++x)
            c[x] = a[x]^a[x+5]^a[x+10]^a[x+15]^a[x+20];
        for (unsigned x = 0; x < 5; ++x)
            d[x] = c[(x+4)%5] ^ rol(c[(x+1)%5], 1);
        for (unsigned y = 0; y < 5; ++y)
            for (unsigned x = 0; x < 5; ++x)
                b[y + 5*((2*x+3*y)%5)] = rol(a[x+5*y]^d[x], rho[x+5*y]);
        for (unsigned y = 0; y < 5; ++y)
            for (unsigned x = 0; x < 5; ++x)
                a[x+5*y] = b[x+5*y] ^ (~b[(x+1)%5+5*y] & b[(x+2)%5+5*y]);
        a[0] ^= rc[r];
    }
}
static void shake(uint8_t *out, size_t olen, const uint8_t *in, size_t n)
{
    uint64_t a[25] = {0};
    size_t p = 0;
    for (size_t i = 0; i < n; ++i) {
        a[p/8] ^= (uint64_t)in[i] << (8*(p%8));
        if (++p == 136) { perm(a); p = 0; }
    }
    a[p/8] ^= UINT64_C(0x1f) << (8*(p%8));
    a[16] ^= UINT64_C(0x8000000000000000);
    perm(a);
    p = 0;
    for (size_t i = 0; i < olen; ++i) {
        if (p == 136) { perm(a); p = 0; }
        out[i] = (uint8_t)(a[p/8] >> (8*(p%8)));
        ++p;
    }
}
static void *symbol(void *h, const char *name)
{
    void *p = dlsym(h, name);
    if (!p) { fprintf(stderr, "missing symbol %s\n", name); exit(1); }
    return p;
}
static uint8_t *guard(size_t n, void **base, size_t *span)
{
    size_t page = (size_t)sysconf(_SC_PAGESIZE);
    size_t body = ((n + page - 1)/page)*page;
    if (!body) body = page;
    *span = body + 2*page;
    *base = mmap(NULL, *span, PROT_NONE, MAP_PRIVATE|MAP_ANON, -1, 0);
    assert(*base != MAP_FAILED);
    assert(mprotect((uint8_t *)*base+page, body, PROT_READ|PROT_WRITE) == 0);
    return (uint8_t *)*base + page + body - n;
}

static void ref_absorb(uint64_t s[26], unsigned rate,
                       const uint8_t *input, size_t len)
{
    for (size_t i = 0; i < len; ++i) {
        size_t pos = s[25];
        s[pos/8] ^= (uint64_t)input[i] << (8*(pos%8));
        if (++s[25] == rate) {
            perm(s);
            s[25] = 0;
        }
    }
}

static void incremental(void *h, unsigned rate, const char *family)
{
    char name[64];
    snprintf(name, sizeof(name), "%s_inc_init", family);
    void (*init)(uint64_t *) = symbol(h, name);
    snprintf(name, sizeof(name), "%s_inc_absorb", family);
    void (*absorb)(uint64_t *, const uint8_t *, size_t) = symbol(h, name);
    snprintf(name, sizeof(name), "%s_inc_finalize", family);
    void (*finalize)(uint64_t *) = symbol(h, name);
    snprintf(name, sizeof(name), "%s_inc_squeeze", family);
    void (*squeeze)(uint8_t *, size_t, uint64_t *) = symbol(h, name);
    static const size_t chunks[] = {0,1,7,8,9,15,16,17,31,32,63,64,
                                    103,104,135,136,137,160,167,168,169,192,273};
    for (unsigned t = 0; t < 32; ++t) {
        uint64_t a[26] = {0}, b[26];
        init(b);
        assert(memcmp(a, b, sizeof(a)) == 0);
        for (unsigned j = 0; j < sizeof(chunks)/sizeof(*chunks); ++j) {
            size_t len = chunks[(j+t) % (sizeof(chunks)/sizeof(*chunks))], span;
            void *base;
            uint8_t *p = guard(len, &base, &span);
            for (size_t i = 0; i < len; ++i) p[i] = (uint8_t)(i*13+j+t);
            ref_absorb(a, rate, p, len);
            absorb(b, p, len);
            assert(memcmp(a, b, sizeof(a)) == 0);
            munmap(base, span);
        }
        a[a[25]/8] ^= UINT64_C(0x1f) << (8*(a[25]%8));
        a[rate/8-1] ^= UINT64_C(0x8000000000000000);
        a[25] = 0;
        finalize(b);
        assert(memcmp(a, b, sizeof(a)) == 0);
        for (unsigned j = 0; j < sizeof(chunks)/sizeof(*chunks); ++j) {
            size_t len = chunks[j], span;
            void *base;
            uint8_t *p = guard(len, &base, &span);
            uint8_t expected[273];
            for (size_t i = 0; i < len; ++i) {
                if (!a[25]) { perm(a); a[25] = rate; }
                size_t pos = rate - a[25];
                expected[i] = (uint8_t)(a[pos/8] >> (8*(pos%8)));
                --a[25];
            }
            squeeze(p, len, b);
            assert(memcmp(p, expected, len) == 0);
            assert(memcmp(a, b, sizeof(a)) == 0);
            munmap(base, span);
        }
    }
}

/* Probe every new entry with exact protected input/output ranges. */
static void short_entries(void *h)
{
    const unsigned sizes[] = {16,24,32,48};
    for (unsigned j = 0; j < 4; ++j) {
        unsigned n = sizes[j];
        for (unsigned blocks = 1; blocks <= (n == 48 ? 1U : 2U); ++blocks) {
            void *bases[5];
            size_t spans[5];
            uint8_t *out = guard(n, &bases[0], &spans[0]);
            uint8_t *in = guard(n*blocks, &bases[1], &spans[1]);
            uint64_t *seeded = (uint64_t *)guard(200, &bases[2], &spans[2]);
            uint32_t *addr = (uint32_t *)guard(32, &bases[3], &spans[3]);
            uint64_t *constants = (uint64_t *)guard(192, &bases[4], &spans[4]);
            char name[64];
            uint64_t expected[25], saved[25];
            uint32_t saved_addr[8];
            for (unsigned i = 0; i < 25; ++i)
                expected[i] = seeded[i] = saved[i] =
                    UINT64_C(0x9e3779b97f4a7c15)*(i+1+n);
            for (unsigned i = 0; i < 8; ++i) addr[i] = saved_addr[i] = 17*i+n;
            for (unsigned i = 0; i < n*blocks; ++i) in[i] = (uint8_t)(19*i);
            memcpy(constants, rc, 192);
            uint8_t *e = (uint8_t *)expected;
            for (unsigned i = 0; i < 32; ++i) e[n+i] ^= ((uint8_t *)addr)[i];
            for (unsigned i = 0; i < n*blocks; ++i) e[n+32+i] ^= in[i];
            e[n+32+n*blocks] ^= 0x1f;
            e[135] ^= 0x80;
            perm(expected);
            snprintf(name, sizeof(name), "pqf_phoenix_thash%u_%u", n, blocks);
            uintptr_t args[] = {(uintptr_t)out, (uintptr_t)in, (uintptr_t)seeded,
                                (uintptr_t)addr, (uintptr_t)constants};
            assert(phoenix_abi_probe5(symbol(h, name), args) == 0);
            assert(memcmp(out, expected, n) == 0);
            assert(memcmp(seeded, saved, 200) == 0);
            assert(memcmp(addr, saved_addr, 32) == 0);
            assert(memcmp(constants, rc, 192) == 0);
            if (blocks == 1) {
                uint8_t transcript[128], want[48];
                memcpy(transcript, seeded, n);
                memcpy(transcript+n, addr, 32);
                memcpy(transcript+n+32, in, n);
                shake(want, n, transcript, 2*n+32);
                snprintf(name, sizeof(name), "pqf_phoenix_prf%u", n);
                /* Raw PRF seed reads only n bytes, not 200. */
                void *sb;
                size_t ss;
                uint8_t *seed = guard(n, &sb, &ss);
                memcpy(seed, seeded, n);
                args[2] = (uintptr_t)seed;
                assert(phoenix_abi_probe5(symbol(h, name), args) == 0);
                assert(memcmp(out, want, n) == 0);
                assert(memcmp(seed, transcript, n) == 0);
                munmap(sb, ss);
            }
            for (unsigned i = 0; i < 5; ++i) munmap(bases[i], spans[i]);
        }
    }
}

static void context_resets(void *h)
{
    void (*randomize)(unsigned char *, const unsigned char *,
                      const unsigned char *, const unsigned char *,
                      unsigned long long, const spx_ctx *) =
        symbol(h, xstr(gen_message_random));
    void (*message)(unsigned char *, uint64_t *, uint32_t *,
                    const unsigned char *, const unsigned char *,
                    const unsigned char *, unsigned long long,
                    const spx_ctx *) = symbol(h, xstr(hash_message));
    spx_ctx ctx = {0}, expected;
    unsigned char m[192], key[SPX_N], optrand[SPX_N], r[SPX_N], want[SPX_N];
    unsigned char transcript[2*SPX_N+192], pk[SPX_PK_BYTES];
    unsigned char digest[SPX_TFORS_MSG_BYTES];
    uint64_t tree;
    uint32_t leaf;
    for (unsigned i = 0; i < SPX_N; ++i) {
        ctx.pub_seed[i] = key[i] = (unsigned char)(3*i+7);
        optrand[i] = (unsigned char)(11*i+5);
    }
    for (unsigned i = 0; i < sizeof(m); ++i) m[i] = (unsigned char)(7*i);
    memset(pk, 0x59, sizeof(pk));
    for (unsigned i = 0; i < 26; ++i) ctx.state_seeded_shake[i] = 13*i+1;
    expected = ctx;
    /* 128f alone leaves context untouched in both message functions. */
    if (strcmp(xstr(PARAMS), "phoenix-shake-128f") != 0) {
        memset(expected.state_seeded_shake, 0, 208);
        memcpy(expected.state_seeded_shake, ctx.pub_seed, SPX_N);
        expected.state_seeded_shake[25] = SPX_N;
    }
    memcpy(transcript, key, SPX_N);
    memcpy(transcript+SPX_N, optrand, SPX_N);
    memcpy(transcript+2*SPX_N, m, sizeof(m));
    shake(want, SPX_N, transcript, sizeof(transcript));
    randomize(r, key, optrand, m, sizeof(m), &ctx);
    assert(memcmp(r, want, SPX_N) == 0);
    assert(memcmp(&ctx, &expected, sizeof(ctx)) == 0);
    for (unsigned i = 0; i < 26; ++i) ctx.state_seeded_shake[i] = 13*i+1;
    message(digest, &tree, &leaf, r, pk, m, sizeof(m), &ctx);
    assert(memcmp(&ctx, &expected, sizeof(ctx)) == 0);
}
int main(int argc, char **argv)
{
    assert(argc == 2);
    unsigned char lfsr = 1;
    for (unsigned r = 0; r < 24; ++r)
        for (unsigned j = 0; j < 7; ++j) {
            if (lfsr & 1) rc[r] ^= UINT64_C(1) << ((1U<<j)-1);
            lfsr = (unsigned char)((lfsr<<1) ^ ((lfsr & 128) ? 0x71 : 0));
        }
    void *h = dlopen(argv[1], RTLD_NOW|RTLD_LOCAL);
    assert(h);
    perm_fn kernel = (perm_fn)dlsym(h, "pqf_phoenix_keccak");
#ifdef PQF_REQUIRE_CANDIDATE
    assert(kernel);
#else
    assert(!kernel);
#endif
    void (*hash)(uint8_t *,size_t,const uint8_t *,size_t) = symbol(h, "shake256");
    void (*init)(spx_ctx *) = symbol(h, xstr(initialize_hash_function));
    void (*node)(unsigned char *,const unsigned char *,unsigned int,
                 const spx_ctx *,uint32_t *) = symbol(h, xstr(thash));
    void (*prf)(unsigned char *, const spx_ctx *, const uint32_t *) =
        symbol(h, xstr(prf_addr));
    incremental(h, 136, "shake256");
    /* Phoenix exports only SHAKE256; no SHAKE128 incremental ABI exists. */
    if (kernel) short_entries(h);
    context_resets(h);
    for (unsigned t = 0; kernel && t < 128; ++t) {
        uint64_t a[25], b[25];
        for (unsigned j = 0; j < 25; ++j)
            a[j] = b[j] = UINT64_C(0x9e3779b97f4a7c15)*(1+j+31*t);
        perm(a);
        assert(phoenix_abi_probe(kernel, b, rc) == 0);
        assert(memcmp(a,b,sizeof(a)) == 0);
    }
    static const size_t lengths[] = {0,1,7,8,15,16,31,32,63,64,95,96,103,
                                    104,135,136,137,160,192,271,272,273,4096};
    uint8_t expected[513], actual[513];
    for (unsigned t = 0; t < sizeof(lengths)/sizeof(*lengths); ++t) {
        size_t n = lengths[t], span;
        void *base;
        uint8_t *p = guard(n,&base,&span);
        for (size_t j = 0; j < n; ++j) p[j] = (uint8_t)(j*17+t);
        shake(expected,sizeof(expected),p,n);
        hash(actual,sizeof(actual),p,n);
        assert(memcmp(expected,actual,sizeof(actual)) == 0);
        uintptr_t args[] = {(uintptr_t)actual, sizeof(actual), (uintptr_t)p, n, 0};
        assert(phoenix_abi_probe5((void *)hash, args) == 0);
        assert(memcmp(expected,actual,sizeof(actual)) == 0);
        munmap(base,span);
    }
    spx_ctx ctx = {0}, saved;
    uint32_t addr[8];
    for (unsigned i = 0; i < SPX_N; ++i) {
        ctx.pub_seed[i] = (uint8_t)(i*19);
        ctx.sk_seed[i] = (uint8_t)(i*31);
    }
    for (unsigned i = 0; i < 8; ++i) addr[i] = UINT32_C(0x12345678)+i;
    init(&ctx);
    saved = ctx;
    {
        uint8_t transcript[2*SPX_N+32];
        void *base;
        size_t span;
        uint8_t *out = guard(SPX_N, &base, &span);
        memcpy(transcript, ctx.pub_seed, SPX_N);
        memcpy(transcript+SPX_N, addr, 32);
        memcpy(transcript+SPX_N+32, ctx.sk_seed, SPX_N);
        shake(expected, SPX_N, transcript, sizeof(transcript));
        prf(out, &ctx, addr);
        assert(memcmp(out, expected, SPX_N) == 0);
        uintptr_t args[] = {(uintptr_t)out, (uintptr_t)&ctx, (uintptr_t)addr, 0, 0};
        assert(phoenix_abi_probe5((void *)prf, args) == 0);
        assert(memcmp(out, expected, SPX_N) == 0);
        assert(memcmp(&ctx, &saved, sizeof(ctx)) == 0);
        munmap(base, span);
    }
    for (unsigned blocks = 0; blocks <= 16; ++blocks) {
        size_t n = blocks*SPX_N, span, os;
        void *base, *ob;
        uint8_t *p = guard(n,&base,&span), *o = guard(SPX_N,&ob,&os);
        uint8_t transcript[SPX_N+32+16*SPX_N];
        for (size_t i = 0; i < n; ++i) p[i] = (uint8_t)(i*29+blocks);
        memcpy(transcript,ctx.pub_seed,SPX_N);
        memcpy(transcript+SPX_N,addr,32);
        memcpy(transcript+SPX_N+32,p,n);
        shake(expected,SPX_N,transcript,SPX_N+32+n);
        node(o,p,blocks,&ctx,addr);
        assert(memcmp(expected,o,SPX_N) == 0);
        uintptr_t args[] = {(uintptr_t)o, (uintptr_t)p, blocks,
                            (uintptr_t)&ctx, (uintptr_t)addr};
        assert(phoenix_abi_probe5((void *)node, args) == 0);
        assert(memcmp(expected,o,SPX_N) == 0);
        assert(memcmp(&ctx,&saved,sizeof(ctx)) == 0);
        if (n >= SPX_N) {
            node(p,p,blocks,&ctx,addr);
            assert(memcmp(expected,p,SPX_N) == 0);
        }
        munmap(base,span); munmap(ob,os);
    }
    dlclose(h);
    puts("oracle/ABI/guard PASS");
    return 0;
}
