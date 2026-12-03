#include <pqforge/ngcc.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dirent.h>
#include <limits.h>
#include <stdint.h>
#include <time.h>
#include <errno.h>
#include "benchmark_clock.h"

typedef struct {
    const char *operation[40];
    uint64_t ns[40];
    uint64_t cpu_ns[40];
    uint64_t case_checksum;
    unsigned count;
} measurements;
static int cpu_timing;
static unsigned long hash_repetitions = 1;
static uint64_t process_ns(void)
{
    struct timespec t;
    if (clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &t)) { perror("CPU clock"); exit(2); }
    return (uint64_t)t.tv_sec * UINT64_C(1000000000) + t.tv_nsec;
}
static uint64_t case_checksum(PQF_BUFFER *buffers[], unsigned count)
{
    uint64_t value = UINT64_C(14695981039346656037);
    for (unsigned i = 0; i < count; ++i) {
        for (unsigned j = 0; j < 8; ++j) {
            value ^= (buffers[i]->length >> (j * 8)) & 255;
            value *= UINT64_C(1099511628211);
        }
        for (size_t j = 0; j < buffers[i]->length; ++j) {
            value ^= buffers[i]->data[j]; value *= UINT64_C(1099511628211);
        }
    }
    return value;
}
static uint64_t monotonic_ns(void)
{
    struct timespec t;
    if (clock_gettime(PQF_BENCHMARK_CLOCK, &t)) { perror("clock_gettime"); exit(2); }
    return (uint64_t)t.tv_sec * UINT64_C(1000000000) + (uint64_t)t.tv_nsec;
}

static PQF_BUFFER alloc_buffer(size_t n)
{
    PQF_BUFFER b = {calloc(n ? n : 1, 1), n, 0};
    if (!b.data) { fprintf(stderr, "allocation failed for %zu bytes\n", n); exit(2); }
    return b;
}
static void release(PQF_BUFFER *b)
{
    pqf_cleanse(b->data, b->capacity); free(b->data);
}
static int repeated_hash(PQF_NGCC *c, const PQF_BUFFER *message,
                         PQF_BUFFER *digest, unsigned long repetitions)
{
    for (unsigned long j = 0; j < repetitions; ++j) {
        int status = pqf_ngcc_hash(c, message, 8 * message->length, digest);
        if (status) return status;
    }
    return PQF_OK;
}
#define CHECK(call) do { status = (call); if (status) { fprintf(stderr, "%s: %s\n", #call, pqf_error_string(status)); goto done; } } while (0)
#define MEASURE(name, call) do { \
    uint64_t cpu_started = timing && cpu_timing ? process_ns() : 0; \
    uint64_t started = timing ? monotonic_ns() : 0; \
    status = (call); \
    if (timing) { \
        if (timing->count >= 40) { status = PQF_ERR_INTERNAL; goto done; } \
        timing->operation[timing->count] = (name); \
        timing->ns[timing->count] = monotonic_ns() - started; \
        if (cpu_timing) timing->cpu_ns[timing->count] = process_ns() - cpu_started; \
        timing->count++; \
    } \
    if (status) { fprintf(stderr, "%s: %s\n", #call, pqf_error_string(status)); goto done; } \
} while (0)
static int selftest(PQF_NGCC *c, const PQF_NGCC_INFO *i, measurements *timing, size_t message_bytes)
{
    int status = 0;
    PQF_BUFFER pk = alloc_buffer(i->pk_bytes), sk = alloc_buffer(i->sk_bytes);
    PQF_BUFFER ct = alloc_buffer(i->ct_bytes), ss = alloc_buffer(i->ss_bytes);
    PQF_BUFFER received = alloc_buffer(i->ss_bytes), sig = alloc_buffer(i->signature_bytes);
    PQF_BUFFER digest = alloc_buffer(i->digest_bytes), digest2 = alloc_buffer(i->digest_bytes);
    PQF_BUFFER pkb = alloc_buffer(i->pk_bytes), skb = alloc_buffer(i->sk_bytes);
    PQF_BUFFER sta = alloc_buffer(i->state_a_bytes), stb = alloc_buffer(i->state_b_bytes);
    PQF_BUFFER messages[17] = {{0}};
    for (unsigned j = 0; j < 17; ++j) messages[j] = alloc_buffer(i->message_bytes);
    PQF_BUFFER message = alloc_buffer(message_bytes);
    message.length = message_bytes;
    for (size_t j = 0; j < message_bytes; ++j) message.data[j] = (unsigned char)j;
    if (i->type == PQF_NGCC_KEM || i->type == PQF_NGCC_SIGNATURE) {
        MEASURE("keygen", pqf_ngcc_keygen(c, &pk, &sk));
        if (i->type == PQF_NGCC_KEM) {
            MEASURE("encaps", pqf_ngcc_encaps(c, &pk, &ct, &ss));
            MEASURE("decaps", pqf_ngcc_decaps(c, &sk, &ct, &received));
            if (!ss.length || ss.length != received.length || memcmp(ss.data, received.data, ss.length)) {
                status = PQF_ERR_INTERNAL; goto done;
            }
        } else {
            MEASURE("sign", pqf_ngcc_sign(c, &sk, &message, &sig));
            MEASURE("verify", pqf_ngcc_verify(c, &pk, &message, &sig));
            message.data[0] ^= 0x80;
            if (pqf_ngcc_verify(c, &pk, &message, &sig) == PQF_OK) {
                fprintf(stderr, "modified message accepted\n"); status = PQF_ERR_KEY; goto done;
            }
        }
    } else if (i->type == PQF_NGCC_HASH) {
        MEASURE("hash", repeated_hash(c, &message, &digest, timing ? hash_repetitions : 1));
        CHECK(pqf_ngcc_hash(c, &message, 8 * message.length, &digest2));
        if (!digest.length || digest.length != digest2.length || memcmp(digest.data, digest2.data, digest.length)) {
            status = PQF_ERR_INTERNAL; goto done;
        }
        message.data[0] ^= 0x80;
        CHECK(pqf_ngcc_hash(c, &message, 8 * message.length, &digest2));
        if (!memcmp(digest.data, digest2.data, digest.length)) { status = PQF_ERR_INTERNAL; goto done; }
    } else if (i->type == PQF_NGCC_KEX) {
        uint64_t protocol_cpu = timing && cpu_timing ? process_ns() : 0;
        uint64_t protocol_started = timing ? monotonic_ns() : 0;
        MEASURE("init_a", pqf_ngcc_kex_init(c, 1, &pk, &sk, &sta));
        MEASURE("init_b", pqf_ngcc_kex_init(c, 0, &pkb, &skb, &stb));
        const PQF_BUFFER *last_a = NULL, *last_b = NULL;
        unsigned need = i->passes < 3 ? 3 : i->passes;
        for (unsigned pass = 1; pass <= need; ++pass) {
            int finished = 0, a = pass & 1;
            uint64_t pass_cpu = timing && cpu_timing ? process_ns() : 0;
            uint64_t pass_started = timing ? monotonic_ns() : 0;
            status = pqf_ngcc_kex_pass(c, pass, a ? &sk : &skb, a ? &pkb : &pk,
                &messages[pass - 1], a ? &sta : &stb, &messages[pass], &finished);
            if (status == PQF_ERR_UNAVAILABLE && pass > i->passes) { status = 0; break; }
            if (status) goto done;
            if (timing) {
                static const char *names[17] = {NULL, "pass_1", "pass_2", "pass_3", "pass_4",
                    "pass_5", "pass_6", "pass_7", "pass_8", "pass_9", "pass_10", "pass_11",
                    "pass_12", "pass_13", "pass_14", "pass_15", "pass_16"};
                timing->operation[timing->count] = names[pass];
                timing->ns[timing->count] = monotonic_ns() - pass_started;
                if (cpu_timing) timing->cpu_ns[timing->count] = process_ns() - pass_cpu;
                timing->count++;
            }
            if (a) last_a = &messages[pass]; else last_b = &messages[pass];
            if (finished) {
                if (pass != i->passes) { status = PQF_ERR_INTERNAL; goto done; }
                break;
            }
        }
        MEASURE("derive_a", pqf_ngcc_kex_derive(c, 1, &sk, &pkb, last_b, &sta, &ss));
        MEASURE("derive_b", pqf_ngcc_kex_derive(c, 0, &skb, &pk, last_a, &stb, &received));
        if (timing) {
            timing->operation[timing->count] = "complete_protocol";
            timing->ns[timing->count] = monotonic_ns() - protocol_started;
            if (cpu_timing) timing->cpu_ns[timing->count] = process_ns() - protocol_cpu;
            timing->count++;
        }
        if (!ss.length || ss.length != received.length || memcmp(ss.data, received.data, ss.length)) status = PQF_ERR_INTERNAL;
    } else status = PQF_ERR_ALGORITHM;
done:
    if (!status && timing && cpu_timing) {
        if (i->type == PQF_NGCC_HASH) {
            PQF_BUFFER *public_buffers[] = {&message, &digest};
            timing->case_checksum = case_checksum(public_buffers, 2);
        } else {
            PQF_BUFFER *public_buffers[] = {&pk, &message, &sig, &ct};
            timing->case_checksum = case_checksum(public_buffers, 4);
        }
    }
    release(&pk); release(&sk); release(&ct); release(&ss); release(&received); release(&sig);
    release(&digest); release(&digest2); release(&pkb); release(&skb); release(&sta); release(&stb);
    release(&message);
    for (unsigned j = 0; j < 17; ++j) release(&messages[j]);
    return status;
}
static void json_string(FILE *out, const char *s)
{
    fputc('"', out);
    for (const unsigned char *p = (const unsigned char *)s; *p; ++p) {
        if (*p == '"' || *p == '\\') { fputc('\\', out); fputc(*p, out); }
        else if (*p < 32) fprintf(out, "\\u%04x", *p);
        else fputc(*p, out);
    }
    fputc('"', out);
}
static int save_measurements(const char *output, const PQF_NGCC_INFO *info,
                            measurements *rows, unsigned long count, unsigned long bytes,
                            int complete, int adaptive)
{
    char temporary[PATH_MAX];
    if (snprintf(temporary, sizeof(temporary), "%s.tmp", output) >= (int)sizeof(temporary)) return 1;
    FILE *out = fopen(temporary, "w");
    if (!out) { perror(temporary); return 1; }
    fprintf(out, "{\"schema\":1,\"validation\":\"%s\",\"complete\":%s,"
            "\"sampling_policy\":\"%s\",\"scope\":\"pqforge-reference-api\","
            "\"unit\":\"ns\",\"cycles\":null,\"worker_threads\":1,\"id\":",
            complete ? "pass" : "partial", complete ? "true" : "false",
            adaptive ? "3-to-30-samples-15s-measured-budget" : "fixed");
    json_string(out, info->id);
    fputs(",\"instance\":", out); json_string(out, info->instance);
    fputs(",\"actual_backend\":", out); json_string(out, info->variant);
    fprintf(out, ",\"timer\":\"%s\",\"timer_resolution_ns\":%llu",
            PQF_BENCHMARK_CLOCK_NAME, pqf_clock_resolution_ns());
    fprintf(out, ",\"hash_repetitions\":%lu", hash_repetitions);
    fprintf(out, ",\"type\":%u,\"message_bytes\":%lu,\"message_bits\":%lu,\"samples\":%lu,"
            "\"measurements\":[", info->type, bytes, bytes * 8, count);
    for (unsigned long sample = 0; sample < count; ++sample) {
        fputs(sample ? ",{" : "{", out);
        for (unsigned j = 0; j < rows[sample].count; ++j) {
            if (j) fputc(',', out);
            json_string(out, rows[sample].operation[j]);
            unsigned long divisor = !strcmp(rows[sample].operation[j], "hash") ? hash_repetitions : 1;
            fprintf(out, ":%.9f", (double)rows[sample].ns[j] / divisor);
        }
        fputc('}', out);
    }
    fputc(']', out);
    if (hash_repetitions > 1) {
        fputs(",\"hash_batch_elapsed_ns\":[", out);
        for (unsigned long sample = 0; sample < count; ++sample)
            fprintf(out, "%s%llu", sample ? "," : "", (unsigned long long)rows[sample].ns[0]);
        fputc(']', out);
    }
    if (cpu_timing) {
        struct timespec resolution;
        if (clock_getres(CLOCK_PROCESS_CPUTIME_ID, &resolution)) { fclose(out); return 1; }
        fprintf(out, ",\"cpu_timer\":\"CLOCK_PROCESS_CPUTIME_ID\",\"cpu_timer_resolution_ns\":%llu,"
                "\"seed_schedule\":\"original-48-byte-sample-index-v1\",\"cpu_measurements\":[",
                (unsigned long long)resolution.tv_sec * 1000000000ULL + resolution.tv_nsec);
        for (unsigned long sample = 0; sample < count; ++sample) {
            fputs(sample ? ",{" : "{", out);
            for (unsigned j = 0; j < rows[sample].count; ++j) {
                if (j) fputc(',', out);
                json_string(out, rows[sample].operation[j]);
                unsigned long divisor = !strcmp(rows[sample].operation[j], "hash") ? hash_repetitions : 1;
                fprintf(out, ":%.9f", (double)rows[sample].cpu_ns[j] / divisor);
            }
            fputc('}', out);
        }
        fputc(']', out);
        if (hash_repetitions > 1) {
            fputs(",\"hash_batch_cpu_elapsed_ns\":[", out);
            for (unsigned long sample = 0; sample < count; ++sample)
                fprintf(out, "%s%llu", sample ? "," : "", (unsigned long long)rows[sample].cpu_ns[0]);
            fputc(']', out);
        }
        fputs(",\"public_case_fnv1a64\":[", out);
        for (unsigned long sample = 0; sample < count; ++sample)
            fprintf(out, "%s\"%016llx\"", sample ? "," : "", (unsigned long long)rows[sample].case_checksum);
        fputc(']', out);
    }
    fputs("}\n", out);
    int failed = ferror(out);
    if (fclose(out) || failed) return 1;
    if (rename(temporary, output)) { perror(output); return 1; }
    return 0;
}
static int speed(const char *module, const char *samples_text, const char *output, const char *bytes_text)
{
    char *end = NULL;
    int adaptive = !strcmp(samples_text, "auto");
    errno = 0;
    unsigned long samples = adaptive ? 30 : strtoul(samples_text, &end, 10);
    if (!adaptive && (errno || !*samples_text || *end || samples < 1 || samples > 10000)) return 2;
    errno = 0;
    unsigned long bytes = strtoul(bytes_text, &end, 10);
    if (errno || !*bytes_text || *end || bytes < 1 || bytes > 16777216) return 2;
    PQF_NGCC *ctx = NULL;
    int status = pqf_ngcc_open(module, NULL, &ctx);
    if (status) return 1;
    PQF_NGCC_INFO info;
    pqf_ngcc_info(ctx, &info);
    if (hash_repetitions > 1 && info.type != PQF_NGCC_HASH) {
        pqf_ngcc_close(ctx);
        return 2;
    }
    measurements *rows = calloc(samples, sizeof(*rows));
    if (!rows) { pqf_ngcc_close(ctx); return 2; }
    /* Warm-up and all comparisons run before emitting a successful result. */
    status = selftest(ctx, &info, NULL, bytes);
    uint64_t measured_started = monotonic_ns();
    unsigned long completed = 0;
    for (unsigned long sample = 0; !status && sample < samples; ++sample) {
        unsigned char seed[48];
        for (unsigned j = 0; j < sizeof(seed); ++j)
            seed[j] = (unsigned char)(j + ((uint64_t)sample >> ((j % 8) * 8)));
        status = pqf_ngcc_seed(ctx, seed, sizeof(seed));
        if (!status) status = selftest(ctx, &info, &rows[sample], bytes);
        pqf_cleanse(seed, sizeof(seed));
        if (!status) {
            completed++;
            if (save_measurements(output, &info, rows, completed, bytes, 0, adaptive))
                status = PQF_ERR_INTERNAL;
            if (adaptive && completed >= 3 &&
                monotonic_ns() - measured_started >= UINT64_C(15000000000)) break;
        }
    }
    if (!status) {
        if (save_measurements(output, &info, rows, completed, bytes, 1, adaptive))
            status = PQF_ERR_INTERNAL;
    }
    if (status) fprintf(stderr, "Benchmark validation failed: %s\n", pqf_error_string(status));
    free(rows);
    pqf_ngcc_close(ctx);
    return status ? 1 : 0;
}
static int print_info(const char *path)
{
    PQF_NGCC *ctx = NULL;
    int status = pqf_ngcc_open(path, NULL, &ctx);
    if (status) { fprintf(stderr, "LOAD_FAIL %s: %s\n", path, pqf_error_string(status)); return 1; }
    PQF_NGCC_INFO info;
    pqf_ngcc_info(ctx, &info);
    printf("INFO %s %s type=%u variant=%s pk=%zu sk=%zu ct=%zu ss=%zu sig=%zu digest=%zu passes=%u module=%s\n",
        info.id, info.instance, info.type, info.variant, info.pk_bytes, info.sk_bytes, info.ct_bytes,
        info.ss_bytes, info.signature_bytes, info.digest_bytes, info.passes, path);
    pqf_ngcc_close(ctx);
    return 0;
}
static int list(const char *root)
{
    DIR *directory = opendir(root);
    if (!directory) { perror(root); return 1; }
    struct dirent *candidate;
    int failures = 0;
    while ((candidate = readdir(directory))) {
        const char *id = candidate->d_name;
        if (strncmp(id, "kem-", 4) && strncmp(id, "sign-", 5) &&
            strncmp(id, "hash-", 5) && strncmp(id, "kex-", 4)) continue;
        if (strchr(id, '/')) continue;
        char folder[PATH_MAX];
        if (snprintf(folder, sizeof(folder), "%s/%s/lib", root, id) >= (int)sizeof(folder)) { failures++; continue; }
        DIR *libraries = opendir(folder);
        if (!libraries) continue;
        struct dirent *module;
        while ((module = readdir(libraries))) {
            const char *name = module->d_name;
            size_t n = strlen(name);
            if (n < 7 || strncmp(name, "lib", 3) || strcmp(name + n - 3, ".so")) continue;
            char path[PATH_MAX];
            if (snprintf(path, sizeof(path), "%s/%s", folder, name) >= (int)sizeof(path)) { failures++; continue; }
            failures += print_info(path);
        }
        closedir(libraries);
    }
    closedir(directory);
    return failures ? 1 : 0;
}
int pqf_ngcc_cli(int argc, char **argv)
{
    cpu_timing = argc > 1 && !strcmp(argv[1], "speed-cpu");
    hash_repetitions = 1;
    if (argc == 7 && (!strcmp(argv[1], "speed") || cpu_timing)) {
        char *end;
        errno = 0;
        hash_repetitions = strtoul(argv[6], &end, 10);
        if (errno || !*argv[6] || *end || hash_repetitions < 1 || hash_repetitions > 4096) return 2;
    }
    if ((argc == 6 || argc == 7) && (!strcmp(argv[1], "speed") || cpu_timing))
        return speed(argv[2], argv[3], argv[4], argv[5]);
    if (argc != 3 || (strcmp(argv[1], "info") && strcmp(argv[1], "test") && strcmp(argv[1], "list"))) {
        fprintf(stderr, "Usage: pqforge ngcc info|test /absolute/path/to/reference-module.so\n"
                        "       pqforge ngcc list /absolute/path/to/ngcc-module-root\n"
                        "       pqforge ngcc speed|speed-cpu module.so samples|auto output.json message_bytes [hash_repetitions]\n"); return 2;
    }
    if (!strcmp(argv[1], "list")) return list(argv[2]);
    if (!strcmp(argv[1], "info")) return print_info(argv[2]);
    PQF_NGCC *ctx = NULL;
    int status = pqf_ngcc_open(argv[2], NULL, &ctx);
    if (status) { fprintf(stderr, "LOAD_FAIL %s: %s\n", argv[2], pqf_error_string(status)); return 1; }
    PQF_NGCC_INFO info;
    pqf_ngcc_info(ctx, &info);
    status = selftest(ctx, &info, NULL, 56);
    printf("RESULT %s %s %s scope=pqforge-reference-api\n", info.id, info.instance, status ? "FAIL" : "PASS");
    pqf_ngcc_close(ctx);
    return status ? 1 : 0;
}
