#include <pqforge/ngcc.h>
#include <sys/resource.h>
#include <sys/mman.h>
#include <pthread.h>
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <unistd.h>

typedef struct {
    const char *name;
    size_t heap, heap_total, stack;
    int result, overflow;
} Record;
typedef struct {
    PQF_NGCC *ctx;
    PQF_NGCC_INFO info;
    PQF_BUFFER pk, sk, ct, ss, got, sig, message, digest, digest2;
    PQF_BUFFER pkb, skb, sta, stb, messages[17];
    Record records[40];
    unsigned count;
    int mode, error;
    unsigned char *stack_low;
    size_t io_bytes;
    void (*heap_begin)(void);
    void (*heap_end)(size_t *, size_t *, int *);
} Test;
extern uintptr_t paint_stack(void *);
typedef int (*Operation)(Test *, unsigned);

static PQF_BUFFER buffer(size_t n) {
    PQF_BUFFER b = {calloc(n ? n : 1, 1), n, 0};
    if (!b.data) exit(2);
    return b;
}
static __attribute__((noinline)) size_t scan_stack(unsigned char *low, uintptr_t origin) {
    unsigned char *limit = (unsigned char *)(origin - 128);
    while (low < limit && *low == 0xa5) ++low;
    return low == limit ? 128 : origin - (uintptr_t)low;
}
static __attribute__((noinline)) int measure(Test *t, const char *name, Operation f, unsigned arg) {
    Record *r = &t->records[t->count++];
    r->name = name;
    uintptr_t origin = 0;
    if (t->mode == 1) t->heap_begin();
    if (t->mode == 2) origin = paint_stack(t->stack_low);
    r->result = f(t, arg);
    if (t->mode == 2) r->stack = scan_stack(t->stack_low, origin);
    if (t->mode == 1) t->heap_end(&r->heap, &r->heap_total, &r->overflow);
    return r->result;
}
static int keygen(Test *t, unsigned arg) { return pqf_ngcc_keygen(t->ctx, &t->pk, &t->sk); }
static int encaps(Test *t, unsigned arg) { return pqf_ngcc_encaps(t->ctx, &t->pk, &t->ct, &t->ss); }
static int decaps(Test *t, unsigned arg) { return pqf_ngcc_decaps(t->ctx, &t->sk, &t->ct, &t->got); }
static int sign_msg(Test *t, unsigned arg) { return pqf_ngcc_sign(t->ctx, &t->sk, &t->message, &t->sig); }
static int verify(Test *t, unsigned arg) { return pqf_ngcc_verify(t->ctx, &t->pk, &t->message, &t->sig); }
static int hash_msg(Test *t, unsigned arg) {
    return pqf_ngcc_hash(t->ctx, &t->message, t->message.length * 8, &t->digest);
}
static int init_a(Test *t, unsigned arg) { return pqf_ngcc_kex_init(t->ctx, 1, &t->pk, &t->sk, &t->sta); }
static int init_b(Test *t, unsigned arg) { return pqf_ngcc_kex_init(t->ctx, 0, &t->pkb, &t->skb, &t->stb); }
static int pass_msg(Test *t, unsigned pass) {
    int finished = 0, a = pass & 1;
    int result = pqf_ngcc_kex_pass(t->ctx, pass, a ? &t->sk : &t->skb, a ? &t->pkb : &t->pk,
        &t->messages[pass - 1], a ? &t->sta : &t->stb, &t->messages[pass], &finished);
    if (!result && finished && pass != t->info.passes) return PQF_ERR_INTERNAL;
    return result;
}
static int derive(Test *t, unsigned a) {
    const PQF_BUFFER *incoming = NULL;
    for (unsigned p = t->info.passes; p; --p)
        if ((p & 1) != a) { incoming = &t->messages[p]; break; }
    return pqf_ngcc_kex_derive(t->ctx, a, a ? &t->sk : &t->skb, a ? &t->pkb : &t->pk,
        incoming, a ? &t->sta : &t->stb, a ? &t->ss : &t->got);
}
static int same_secret(Test *t) {
    return t->ss.length && t->ss.length == t->got.length &&
           !memcmp(t->ss.data, t->got.data, t->ss.length);
}
static int noop(Test *t, unsigned arg) { __asm__ volatile("" ::: "memory"); return 0; }
static int calibrate_heap(Test *t, unsigned arg) {
    void *a = malloc(1048576), *b = calloc(1, 4096);
    if (!a || !b) return 2;
    __asm__ volatile("" :: "r"(a), "r"(b) : "memory");
    free(a); free(b); return 0;
}
static int calibrate_realloc(Test *t, unsigned arg) {
    void *a = malloc(128);
    __asm__ volatile("" :: "r"(a) : "memory");
    a = realloc(a, 8192);
    if (!a) return 2;
    __asm__ volatile("" :: "r"(a) : "memory");
    free(a); return 0;
}
static __attribute__((noinline)) int calibrate_stack(Test *t, unsigned arg) {
    volatile unsigned char a[65536];
    for (size_t i = 0; i < sizeof(a); ++i) a[i] = (unsigned char)i;
    __asm__ volatile("" :: "r"(a) : "memory");
    return a[23] == 23 ? 0 : 2;
}
static void *run(void *arg) {
    Test *t = arg;
    if (t->mode == 2) {
        unsigned char *top = pthread_get_stackaddr_np(pthread_self());
        size_t size = pthread_get_stacksize_np(pthread_self());
        t->stack_low = top - size + 16384;
    }
#define RUN(n,f,a) do { t->error = measure(t,n,f,a); if(t->error) return NULL; } while(0)
    if (!t->ctx) {
        RUN("noop", noop, 0);
        RUN("heap_calibration", calibrate_heap, 0);
        RUN("realloc_calibration", calibrate_realloc, 0);
        RUN("stack_calibration", calibrate_stack, 0);
        return NULL;
    }
    if (t->info.type == PQF_NGCC_KEM || t->info.type == PQF_NGCC_SIGNATURE) {
        RUN("keygen", keygen, 0);
        if (t->info.type == PQF_NGCC_KEM) {
            RUN("encaps", encaps, 0);
            RUN("decaps", decaps, 0);
            if (!same_secret(t)) t->error = PQF_ERR_INTERNAL;
        } else {
            RUN("sign", sign_msg, 0);
            RUN("verify", verify, 0);
            t->message.data[0] ^= 0x80;
            if (!pqf_ngcc_verify(t->ctx, &t->pk, &t->message, &t->sig)) t->error = PQF_ERR_KEY;
            t->message.data[0] ^= 0x80;
        }
    } else if (t->info.type == PQF_NGCC_HASH) {
        RUN("hash", hash_msg, 0);
        t->error = pqf_ngcc_hash(t->ctx, &t->message, t->message.length * 8, &t->digest2);
        if (!t->error && (!t->digest.length || t->digest.length != t->digest2.length ||
            memcmp(t->digest.data, t->digest2.data, t->digest.length))) t->error = PQF_ERR_INTERNAL;
    } else if (t->info.type == PQF_NGCC_KEX) {
        RUN("init_a", init_a, 0);
        RUN("init_b", init_b, 0);
        static const char *names[] = {NULL,"pass_1","pass_2","pass_3","pass_4","pass_5",
            "pass_6","pass_7","pass_8","pass_9","pass_10","pass_11","pass_12","pass_13",
            "pass_14","pass_15","pass_16"};
        for (unsigned p = 1; p <= t->info.passes; ++p) RUN(names[p], pass_msg, p);
        RUN("derive_a", derive, 1);
        RUN("derive_b", derive, 0);
        if (!same_secret(t)) t->error = PQF_ERR_INTERNAL;
    } else t->error = PQF_ERR_ALGORITHM;
    return NULL;
}
static void json_string(const char *s) {
    putchar('"');
    for (; s && *s; ++s) {
        if (*s == '"' || *s == '\\') putchar('\\');
        if ((unsigned char)*s < 32) printf("\\u%04x", (unsigned char)*s);
        else putchar(*s);
    }
    putchar('"');
}
static uint64_t checksum(const Test *t) {
    const PQF_BUFFER *b[] = {&t->pk, &t->ct, &t->sig, &t->digest};
    uint64_t h = UINT64_C(14695981039346656037);
    for (unsigned i = 0; i < 4; ++i) {
        for (size_t j = 0; j < b[i]->length; ++j)
            h = (h ^ b[i]->data[j]) * UINT64_C(1099511628211);
    }
    return h;
}
int main(int argc, char **argv) {
    if (argc != 4) return 2;
    Test *t = calloc(1, sizeof(*t));
    t->mode = !strcmp(argv[2],"heap") ? 1 : !strcmp(argv[2],"stack") ? 2 : 0;
    if (t->mode == 1) {
        t->heap_begin = dlsym(RTLD_DEFAULT, "pqmem_begin");
        t->heap_end = dlsym(RTLD_DEFAULT, "pqmem_end");
        if (!t->heap_begin || !t->heap_end) return 3;
    }
    unsigned sample = (unsigned)strtoul(argv[3], NULL, 10);
    if (strcmp(argv[1],"calibrate")) {
        int status = pqf_ngcc_open(argv[1], NULL, &t->ctx);
        if (status) { fprintf(stderr,"load failed: %d\n",status); return 4; }
        pqf_ngcc_info(t->ctx, &t->info);
        unsigned char seed[48];
        for (unsigned i = 0; i < 48; ++i) seed[i] = (unsigned char)(i + sample * 17);
        if (pqf_ngcc_seed(t->ctx, seed, sizeof(seed))) return 5;
        PQF_NGCC_INFO *i = &t->info;
        t->pk = buffer(i->pk_bytes); t->sk = buffer(i->sk_bytes);
        t->ct = buffer(i->ct_bytes); t->ss = buffer(i->ss_bytes); t->got = buffer(i->ss_bytes);
        t->sig = buffer(i->signature_bytes); t->message = buffer(56); t->message.length = 56;
        for (size_t j = 0; j < 56; ++j) t->message.data[j] = (unsigned char)(j + sample);
        t->digest = buffer(i->digest_bytes); t->digest2 = buffer(i->digest_bytes);
        t->io_bytes = i->pk_bytes + i->sk_bytes + i->ct_bytes + 2*i->ss_bytes +
            i->signature_bytes + 56 + 2*i->digest_bytes;
        if (i->type == PQF_NGCC_KEX) {
            t->pkb = buffer(i->pk_bytes); t->skb = buffer(i->sk_bytes);
            t->sta = buffer(i->state_a_bytes); t->stb = buffer(i->state_b_bytes);
            for (unsigned j = 0; j <= i->passes; ++j) t->messages[j] = buffer(i->message_bytes);
            t->io_bytes += i->pk_bytes+i->sk_bytes+i->state_a_bytes+i->state_b_bytes+
                (i->passes+1)*i->message_bytes;
        }
    }
    /* Stack mode uses a private stack; native RSS never paints any stack. */
    if (t->mode == 2) {
        const size_t stack_size = 128u * 1024 * 1024;
        void *stack = mmap(NULL, stack_size, PROT_READ|PROT_WRITE, MAP_PRIVATE|MAP_ANON, -1, 0);
        if (stack == MAP_FAILED) return 6;
        pthread_attr_t attr; pthread_attr_init(&attr);
        pthread_attr_setstack(&attr, stack, stack_size);
        pthread_t thread;
        if (pthread_create(&thread, &attr, run, t)) return 7;
        pthread_join(thread, NULL);
        pthread_attr_destroy(&attr);
        munmap(stack, stack_size);
    } else {
        struct rlimit limit;
        if (!getrlimit(RLIMIT_STACK,&limit)) {
            limit.rlim_cur = limit.rlim_max == RLIM_INFINITY ? 128u*1024*1024 :
                (limit.rlim_max < 128u*1024*1024 ? limit.rlim_max : 128u*1024*1024);
            setrlimit(RLIMIT_STACK,&limit);
        }
        run(t);
    }
    struct rusage usage; getrusage(RUSAGE_SELF, &usage);
    printf("{\"schema\":1,\"validation\":\"%s\",\"result\":%d,\"mode\":",
           t->error ? "fail" : "pass", t->error);
    json_string(argv[2]);
    printf(",\"sample\":%u,\"id\":", sample); json_string(t->info.id);
    printf(",\"algorithm\":"); json_string(t->info.algorithm);
    printf(",\"parameter\":"); json_string(t->info.instance);
    printf(",\"backend\":"); json_string(t->info.variant);
    printf(",\"type\":%u,\"rss_peak_bytes\":%ld,\"io_capacity_bytes\":%zu,"
           "\"pk_bytes\":%zu,\"sk_bytes\":%zu,\"ct_bytes\":%zu,\"signature_capacity_bytes\":%zu,"
           "\"signature_bytes\":%zu,\"ss_bytes\":%zu,\"digest_bytes\":%zu,"
           "\"pk_b_bytes\":%zu,\"sk_b_bytes\":%zu,\"public_checksum\":\"%016llx\",\"operations\":[",
           t->info.type, usage.ru_maxrss, t->io_bytes, t->pk.length, t->sk.length, t->ct.length,
           t->info.signature_bytes, t->sig.length, t->ss.length, t->digest.length,
           t->pkb.length, t->skb.length, (unsigned long long)checksum(t));
    for (unsigned j = 0; j < t->count; ++j) {
        Record *r = &t->records[j];
        printf("%s{\"operation\":", j ? "," : ""); json_string(r->name);
        printf(",\"heap_peak_bytes\":%zu,\"heap_process_live_peak_bytes\":%zu,"
               "\"stack_peak_touched_bytes\":%zu,\"result\":%d,\"tracker_overflow\":%d}",
               r->heap,r->heap_total,r->stack,r->result,r->overflow);
    }
    printf("],\"kex_messages_bytes\":[");
    for (unsigned j = 1; j <= t->info.passes; ++j)
        printf("%s%zu", j > 1 ? "," : "", t->messages[j].length);
    puts("]}");
    return t->error ? 8 : 0;
}
