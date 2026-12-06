#include "internal.h"
#include <pqforge/ngcc.h>
#include "link_kem.h"
#include "link_sig.h"
#include "link_kex.h"
#include "link_hash.h"
#include "drng.h"
#include <dlfcn.h>
#include <limits.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct pqf_ngcc {
    void *module;
    PQF_NGCC_INFO info;
    DRNG_ctx saved, *global;
    int (*seed)(const unsigned char *, unsigned long long);
    ngcc_kem_api_t kem;
    ngcc_sig_api_t sig;
    ngcc_kex_api_t kex;
    ngcc_hash_api_t hash;
    ngcc_kex_passn_fn passes[17];
};
static pthread_mutex_t reference_lock = PTHREAD_MUTEX_INITIALIZER;
static int resolve(void *module, const char *name, void *out, size_t n)
{
    void *symbol = dlsym(module, name);
    if (!symbol || n != sizeof(symbol)) return 0;
    memcpy(out, &symbol, n);
    return 1;
}
#define LOAD(field, name) do { if (!resolve(c->module, name, &c->field, sizeof(c->field))) goto unavailable; } while (0)
#define X(f, s) LOAD(kem.f, s);
static int load_kem(PQF_NGCC *c) { NGCC_KEM_SYMBOLS return 1; unavailable: return 0; }
#undef X
#define X(f, s) LOAD(sig.f, s);
static int load_sig(PQF_NGCC *c) { NGCC_SIG_SYMBOLS return 1; unavailable: return 0; }
#undef X
#define X(f, s) LOAD(kex.f, s);
static int load_kex(PQF_NGCC *c)
{
    NGCC_KEX_SYMBOLS
    for (unsigned i = 2; i <= 16; ++i) {
        char name[64];
        snprintf(name, sizeof(name), "kex_generate_pass%u_msg_%c", i, i & 1 ? 'a' : 'b');
        (void)resolve(c->module, name, &c->passes[i], sizeof(c->passes[i]));
        if (i <= c->info.passes && !c->passes[i]) goto unavailable;
    }
    return 1;
unavailable: return 0;
}
#undef X
static void begin(PQF_NGCC *c)
{
    pthread_mutex_lock(&reference_lock);
    if (c->global) memcpy(c->global, &c->saved, sizeof(c->saved));
}
static void end(PQF_NGCC *c)
{
    if (c->global) memcpy(&c->saved, c->global, sizeof(c->saved));
    pthread_mutex_unlock(&reference_lock);
}
int pqf_ngcc_seed(PQF_NGCC *c, const uint8_t *seed, size_t n)
{
    if (!c || !seed || !n) return PQF_ERR_ARGUMENT;
    begin(c);
    int result = c->seed(seed, n);
    end(c);
    return result ? PQF_ERR_RANDOM : PQF_OK;
}
int pqf_ngcc_open(const char *path, const PQF_CONFIG *config, PQF_NGCC **out)
{
    if (!out) return PQF_ERR_ARGUMENT;
    *out = NULL;
    if (!path || (config && !config->random && config->random_user)) return PQF_ERR_ARGUMENT;
    PQF_NGCC *c = calloc(1, sizeof(*c));
    if (!c) return PQF_ERR_MEMORY;
    c->module = dlopen(path, RTLD_NOW | RTLD_LOCAL);
    if (!c->module) goto unavailable;
    const ngcc_meta_t *(*metadata)(void) = NULL;
    LOAD(seed, "ngcc_seed");
    if (!resolve(c->module, "ngcc_meta", &metadata, sizeof(metadata))) goto unavailable;
    pthread_mutex_lock(&reference_lock);
    const ngcc_meta_t *m = metadata();
    pthread_mutex_unlock(&reference_lock);
    if (!m || m->magic != NGCC_META_MAGIC || m->abi != NGCC_LINK_ABI ||
        !memchr(m->id, 0, sizeof(m->id)) || !memchr(m->algorithm, 0, sizeof(m->algorithm)) ||
        !memchr(m->instance, 0, sizeof(m->instance)) || !memchr(m->variant, 0, sizeof(m->variant)))
        goto unavailable;
    c->info.type = m->type;
    c->info.id = m->id; c->info.algorithm = m->algorithm;
    c->info.instance = m->instance; c->info.variant = m->variant;
    if (m->type == NGCC_TYPE_KEM && m->struct_size == sizeof(ngcc_meta_kem_t)) {
        const ngcc_meta_kem_t *v = (const ngcc_meta_kem_t *)m;
        c->info.pk_bytes = v->pk_len; c->info.sk_bytes = v->sk_len;
        c->info.ct_bytes = v->ct_len; c->info.ss_bytes = v->ss_len;
        if (!load_kem(c)) goto unavailable;
    } else if (m->type == NGCC_TYPE_SIG && m->struct_size == sizeof(ngcc_meta_sig_t)) {
        const ngcc_meta_sig_t *v = (const ngcc_meta_sig_t *)m;
        c->info.pk_bytes = v->pk_len; c->info.sk_bytes = v->sk_len;
        c->info.signature_bytes = v->sn_len;
        if (!load_sig(c)) goto unavailable;
    } else if (m->type == NGCC_TYPE_KEX && m->struct_size == sizeof(ngcc_meta_kex_t)) {
        const ngcc_meta_kex_t *v = (const ngcc_meta_kex_t *)m;
        if (v->passes > 16) goto unavailable;
        c->info.passes = (unsigned)v->passes;
        c->info.pk_bytes = v->pk_len; c->info.sk_bytes = v->sk_len; c->info.ss_bytes = v->ss_len;
        c->info.state_a_bytes = v->sta_len; c->info.state_b_bytes = v->stb_len;
        c->info.message_bytes = v->total_msg_len;
        if (!load_kex(c)) goto unavailable;
    } else if (m->type == NGCC_TYPE_HASH && m->struct_size == sizeof(ngcc_meta_hash_t)) {
        const ngcc_meta_hash_t *v = (const ngcc_meta_hash_t *)m;
        if (v->digest_bits > INT_MAX) goto unavailable;
        c->info.digest_bits = (unsigned)v->digest_bits; c->info.digest_bytes = v->digest_len;
        LOAD(hash.hash, "CryptHash");
    } else goto unavailable;
    c->global = dlsym(c->module, "drng_algorithm");
    if (!c->global && m->type != NGCC_TYPE_HASH) goto unavailable;
    uint8_t seed[48];
    PQF_RANDOM_FN random = config && config->random ? config->random : pqf_system_random;
    if (random(config ? config->random_user : NULL, seed, sizeof(seed))) {
        pqf_cleanse(seed, sizeof(seed)); pqf_ngcc_close(c); return PQF_ERR_RANDOM;
    }
    int status = pqf_ngcc_seed(c, seed, sizeof(seed));
    pqf_cleanse(seed, sizeof(seed));
    if (status) { pqf_ngcc_close(c); return status; }
    *out = c;
    return PQF_OK;
unavailable:
    pqf_ngcc_close(c); return PQF_ERR_UNAVAILABLE;
}
void pqf_ngcc_close(PQF_NGCC *c)
{
    if (!c) return;
    pthread_mutex_lock(&reference_lock);
    if (c->module) dlclose(c->module);
    pthread_mutex_unlock(&reference_lock);
    pqf_cleanse(c, sizeof(*c)); free(c);
}
int pqf_ngcc_info(const PQF_NGCC *c, PQF_NGCC_INFO *info)
{
    if (!c || !info) return PQF_ERR_ARGUMENT;
    *info = c->info; return PQF_OK;
}
static int output(PQF_BUFFER *b, size_t n) { return b && b->data && b->capacity >= n; }
static int input(const PQF_BUFFER *b, size_t n) { return b && b->data && b->length <= b->capacity && b->length == n; }
static int valid(const PQF_BUFFER *b) { return b && b->data && b->length <= b->capacity; }
static int bounded(const PQF_BUFFER *b, size_t max) { return valid(b) && b->length <= max; }
static int overlap(const PQF_BUFFER *a, const PQF_BUFFER *b)
{
    if (!a || !b || !a->capacity || !b->capacity) return 0;
    uintptr_t x = (uintptr_t)a->data, y = (uintptr_t)b->data;
    return x <= y ? y - x < a->capacity : x - y < b->capacity;
}
static int finish(PQF_BUFFER *b, unsigned long long n, int status)
{
    if (status || n > b->capacity) {
        pqf_cleanse(b->data, b->capacity); b->length = 0; return PQF_ERR_INTERNAL;
    }
    b->length = (size_t)n; return PQF_OK;
}
int pqf_ngcc_keygen(PQF_NGCC *c, PQF_BUFFER *pk, PQF_BUFFER *sk)
{
    if (!c || (c->info.type != PQF_NGCC_KEM && c->info.type != PQF_NGCC_SIGNATURE)) return PQF_ERR_ALGORITHM;
    if (!output(pk, c->info.pk_bytes) || !output(sk, c->info.sk_bytes)) return PQF_ERR_BUFFER;
    if (overlap(pk, sk)) return PQF_ERR_ARGUMENT;
    unsigned long long pn = c->info.pk_bytes, sn = c->info.sk_bytes;
    begin(c);
    int r = c->info.type == PQF_NGCC_KEM ? c->kem.keygen(pk->data, &pn, sk->data, &sn) : c->sig.keygen(pk->data, &pn, sk->data, &sn);
    end(c);
    if (pn > pk->capacity || sn > sk->capacity) r = 1;
    int a = finish(pk, pn, r), b = finish(sk, sn, r);
    return a ? a : b;
}
int pqf_ngcc_encaps(PQF_NGCC *c, const PQF_BUFFER *pk, PQF_BUFFER *ct, PQF_BUFFER *ss)
{
    if (!c || c->info.type != PQF_NGCC_KEM) return PQF_ERR_ALGORITHM;
    if (!input(pk, c->info.pk_bytes) || !output(ct, c->info.ct_bytes) || !output(ss, c->info.ss_bytes)) return PQF_ERR_BUFFER;
    if (overlap(pk, ct) || overlap(pk, ss) || overlap(ct, ss)) return PQF_ERR_ARGUMENT;
    unsigned long long cn = c->info.ct_bytes, sn = c->info.ss_bytes;
    begin(c); int r = c->kem.enc(pk->data, pk->length, ss->data, &sn, ct->data, &cn); end(c);
    if (cn > ct->capacity || sn > ss->capacity) r = 1;
    int a = finish(ct, cn, r), b = finish(ss, sn, r); return a ? a : b;
}
int pqf_ngcc_decaps(PQF_NGCC *c, const PQF_BUFFER *sk, const PQF_BUFFER *ct, PQF_BUFFER *ss)
{
    if (!c || c->info.type != PQF_NGCC_KEM) return PQF_ERR_ALGORITHM;
    if (!input(sk, c->info.sk_bytes) || !input(ct, c->info.ct_bytes) || !output(ss, c->info.ss_bytes)) return PQF_ERR_BUFFER;
    if (overlap(sk, ss) || overlap(ct, ss)) return PQF_ERR_ARGUMENT;
    unsigned long long sn = c->info.ss_bytes;
    begin(c); int r = c->kem.dec(sk->data, sk->length, ct->data, ct->length, ss->data, &sn); end(c);
    return finish(ss, sn, r);
}
int pqf_ngcc_sign(PQF_NGCC *c, const PQF_BUFFER *sk, const PQF_BUFFER *m, PQF_BUFFER *sig)
{
    if (!c || c->info.type != PQF_NGCC_SIGNATURE) return PQF_ERR_ALGORITHM;
    if (!input(sk, c->info.sk_bytes) || !valid(m) || !output(sig, c->info.signature_bytes)) return PQF_ERR_BUFFER;
    if (overlap(sk, sig) || overlap(m, sig)) return PQF_ERR_ARGUMENT;
    unsigned long long sn = c->info.signature_bytes;
    begin(c); int r = c->sig.sign(sk->data, sk->length, m->data, m->length, sig->data, &sn); end(c);
    return finish(sig, sn, r);
}
int pqf_ngcc_verify(PQF_NGCC *c, const PQF_BUFFER *pk, const PQF_BUFFER *m, const PQF_BUFFER *sig)
{
    if (!c || c->info.type != PQF_NGCC_SIGNATURE) return PQF_ERR_ALGORITHM;
    if (!input(pk, c->info.pk_bytes) || !valid(m) || !valid(sig) || sig->length > c->info.signature_bytes) return PQF_ERR_BUFFER;
    begin(c); int r = c->sig.verify(pk->data, pk->length, sig->data, sig->length, m->data, m->length); end(c);
    return r ? PQF_ERR_KEY : PQF_OK;
}
int pqf_ngcc_hash(PQF_NGCC *c, const PQF_BUFFER *m, uint64_t bits, PQF_BUFFER *digest)
{
    if (!c || c->info.type != PQF_NGCC_HASH) return PQF_ERR_ALGORITHM;
    if (!valid(m) || bits / 8 + (bits % 8 != 0) > m->length || !output(digest, c->info.digest_bytes)) return PQF_ERR_BUFFER;
    if (overlap(m, digest)) return PQF_ERR_ARGUMENT;
    begin(c); int r = c->hash.hash((int)c->info.digest_bits, m->data, bits, digest->data); end(c);
    return finish(digest, c->info.digest_bytes, r);
}
int pqf_ngcc_kex_init(PQF_NGCC *c, int a, PQF_BUFFER *pk, PQF_BUFFER *sk, PQF_BUFFER *state)
{
    if (!c || c->info.type != PQF_NGCC_KEX) return PQF_ERR_ALGORITHM;
    size_t n = a ? c->info.state_a_bytes : c->info.state_b_bytes;
    if (!output(pk, c->info.pk_bytes) || !output(sk, c->info.sk_bytes) || !output(state, n)) return PQF_ERR_BUFFER;
    if (overlap(pk, sk) || overlap(pk, state) || overlap(sk, state)) return PQF_ERR_ARGUMENT;
    unsigned long long pn = c->info.pk_bytes, sn = c->info.sk_bytes, st = n;
    begin(c); int r = (a ? c->kex.init_a : c->kex.init_b)(pk->data, &pn, sk->data, &sn, state->data, &st); end(c);
    if (pn > pk->capacity || sn > sk->capacity || st > state->capacity) r = -1;
    int x = finish(pk, pn, r < 0), y = finish(sk, sn, r < 0), z = finish(state, st, r < 0);
    return x ? x : y ? y : z;
}
int pqf_ngcc_kex_pass(PQF_NGCC *c, unsigned pass, const PQF_BUFFER *sk, const PQF_BUFFER *pk,
                      const PQF_BUFFER *in, PQF_BUFFER *st, PQF_BUFFER *out, int *finished)
{
    if (!c || c->info.type != PQF_NGCC_KEX || !pass || pass > 16 || !finished) return PQF_ERR_ARGUMENT;
    if (pass > 1 && !c->passes[pass]) return PQF_ERR_UNAVAILABLE;
    size_t n = pass & 1 ? c->info.state_a_bytes : c->info.state_b_bytes;
    if (!bounded(sk, c->info.sk_bytes) || !bounded(pk, c->info.pk_bytes) || !valid(st) ||
        !output(st, n) || !output(out, c->info.message_bytes) || (pass > 1 && !valid(in))) return PQF_ERR_BUFFER;
    if (overlap(sk, st) || overlap(pk, st) || overlap(in, st) || overlap(st, out) ||
        overlap(sk, out) || overlap(pk, out) || overlap(in, out)) return PQF_ERR_ARGUMENT;
    unsigned long long sn = st->length, on = 0;
    *finished = 0;
    begin(c);
    int r = pass == 1 ? c->kex.pass1_a(sk->data, sk->length, pk->data, pk->length, st->data, &sn, out->data, &on)
        : c->passes[pass](sk->data, sk->length, pk->data, pk->length, in->data, in->length, st->data, &sn, out->data, &on);
    end(c);
    if (sn > st->capacity || on > out->capacity) r = -1;
    int x = finish(st, sn, r < 0), y = finish(out, on, r < 0);
    if (!x && !y) *finished = r == 1;
    return x ? x : y;
}
int pqf_ngcc_kex_derive(PQF_NGCC *c, int a, const PQF_BUFFER *sk, const PQF_BUFFER *pk,
                        const PQF_BUFFER *in, const PQF_BUFFER *st, PQF_BUFFER *ss)
{
    if (!c || c->info.type != PQF_NGCC_KEX) return PQF_ERR_ALGORITHM;
    if (!bounded(sk, c->info.sk_bytes) || !bounded(pk, c->info.pk_bytes) || !valid(st) ||
        (in && !valid(in)) || !output(ss, c->info.ss_bytes)) return PQF_ERR_BUFFER;
    if (overlap(sk, ss) || overlap(pk, ss) || overlap(in, ss) || overlap(st, ss)) return PQF_ERR_ARGUMENT;
    unsigned long long n = c->info.ss_bytes;
    begin(c);
    int r = (a ? c->kex.derive_a : c->kex.derive_b)(sk->data, sk->length, pk->data, pk->length,
        in ? in->data : NULL, in ? in->length : 0, st->data, st->length, ss->data, &n);
    end(c);
    return finish(ss, n, r < 0);
}
