#define _DARWIN_C_SOURCE
#define _POSIX_C_SOURCE 200809L
#include "internal.h"
#include "runner.h"
#include <openssl/crypto.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "benchmark_clock.h"
#include <sys/utsname.h>
#ifdef __APPLE__
#include <sys/sysctl.h>
#endif

static void json_string(const char *value)
{
    putchar('"');
    for (const unsigned char *p = (const unsigned char *)value; *p; ++p) {
        if (*p == '"' || *p == '\\') { putchar('\\'); putchar(*p); }
        else if (*p < 32) printf("\\u%04x", *p);
        else putchar(*p);
    }
    putchar('"');
}
static void cpu_name(char *out, size_t cap)
{
    snprintf(out, cap, "unknown");
#ifdef __APPLE__
    size_t n = cap;
    if (sysctlbyname("machdep.cpu.brand_string", out, &n, NULL, 0)) snprintf(out, cap, "unknown");
#else
    FILE *f = fopen("/proc/cpuinfo", "r"); char line[512];
    if (!f) return;
    while (fgets(line, sizeof(line), f)) {
        if (!strncmp(line, "model name", 10)) {
            char *p = strchr(line, ':');
            if (p) {
                ++p; while (*p == ' ' || *p == '\t') ++p;
                p[strcspn(p, "\r\n")] = 0; snprintf(out, cap, "%s", p); break;
            }
        }
    }
    fclose(f);
#endif
    out[cap-1] = 0;
}

int pqf_collect_cpu_time;
int pqf_fixed_decaps_input;
double pqf_cpu_now_ns(void)
{
    struct timespec t;
    if (clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &t)) { perror("CPU clock"); exit(2); }
    return (double)t.tv_sec * 1e9 + t.tv_nsec;
}
double pqf_now_ns(void)
{
    struct timespec t;
    if (clock_gettime(PQF_BENCHMARK_CLOCK, &t)) { perror("clock_gettime"); exit(2); }
    return (double)t.tv_sec * 1e9 + t.tv_nsec;
}
void pqf_print_measurements(const PQF_IMPL_INFO *info, const char *backend, unsigned samples,
                             const char *environment, const char *scope, const char *rng,
                             const double *times, const double *cpu_times)
{
    struct utsname host = {0}; uname(&host);
    char cpu[256]; cpu_name(cpu, sizeof(cpu));
    printf("{\"timer\":\"%s\",\"timer_resolution_ns\":%llu,",
           PQF_BENCHMARK_CLOCK_NAME, pqf_clock_resolution_ns());
    printf("\"schema\":1,\"version\":\"%s\",\"algorithm\":\"%s\","
           "\"requested_backend\":\"%s\",\"actual_backend\":\"%s\","
           "\"source_commit\":\"%s\",\"architecture\":\"%s\","
           "\"scope\":\"%s\",\"rng\":\"%s\","
           "\"threads\":1,\"warmup\":1,\"samples\":%u,\"unit\":\"ns\","
           "\"public_key_bytes\":%zu,\"ciphertext_bytes\":%zu,\"validation\":\"pass\","
           "\"compiler\":\"%s\",\"secret_key_bytes\":%zu,\"shared_secret_bytes\":%zu,",
           pqf_version(), info->name, backend, info->backend, info->source_commit,
           host.machine, scope, rng, samples, info->public_key_bytes, info->ciphertext_bytes, __VERSION__,
           info->secret_key_bytes, info->shared_secret_bytes);
    printf("\"cpu\":"); json_string(cpu);
    printf(",\"os\":"); json_string(host.sysname);
    printf(",\"os_release\":"); json_string(host.release);
    printf(",\"build_type\":"); json_string(PQF_BUILD_TYPE);
    printf(",\"base_c_flags\":"); json_string(PQF_BUILD_FLAGS);
    printf(",\"openssl\":"); json_string(OpenSSL_version(OPENSSL_VERSION));
    printf(",\"environment\":"); json_string(environment);
    printf(",\"affinity\":\"unbound\",\"cache\":\"%s\",",
           pqf_fixed_decaps_input ? "fixed key and ciphertext within process" : "fresh key per sample");
    printf("\"scalar_vectorization\":\"disabled\",\"hardware_cycles\":null,\"measurements\":[");
    for (unsigned i = 0; i < samples; ++i) {
        if (pqf_fixed_decaps_input)
            printf("%s{\"decaps\":%.0f}", i ? "," : "", times[3*i+2]);
        else printf("%s{\"keygen\":%.0f,\"encaps\":%.0f,\"decaps\":%.0f}",
               i ? "," : "", times[3*i], times[3*i+1], times[3*i+2]);
    }
    putchar(']');
    if (cpu_times) {
        struct timespec resolution;
        if (clock_getres(CLOCK_PROCESS_CPUTIME_ID, &resolution)) { perror("CPU resolution"); exit(2); }
        printf(",\"cpu_timer\":\"CLOCK_PROCESS_CPUTIME_ID\",\"cpu_timer_resolution_ns\":%llu,"
               "\"cpu_measurements\":[", (unsigned long long)resolution.tv_sec * 1000000000ULL + resolution.tv_nsec);
        for (unsigned i = 0; i < samples; ++i) {
            if (pqf_fixed_decaps_input) printf("%s{\"decaps\":%.0f}", i ? "," : "", cpu_times[3*i+2]);
            else printf("%s{\"keygen\":%.0f,\"encaps\":%.0f,\"decaps\":%.0f}",
                        i ? "," : "", cpu_times[3*i], cpu_times[3*i+1], cpu_times[3*i+2]);
        }
        putchar(']');
    }
    puts("}");
}
static const char *option(int argc, char **argv, const char *key, const char *fallback)
{
    for (int i = 2; i < argc; ++i)
        if (!strcmp(argv[i], key)) return i+1 < argc ? argv[i+1] : NULL;
    return fallback;
}
static int speed(const char *name, const char *backend, unsigned samples, const char *environment)
{
    int result = 1;
    PQF_LIBCTX *lib = pqf_libctx_new(NULL);
    PQF_KEM *kem = NULL; PQF_KEY *key = NULL; PQF_OPCTX *op = NULL;
    int status = pqf_kem_fetch(lib, name, backend, &kem);
    if (status) { fprintf(stderr, "%s\n", pqf_error_string(status)); goto done; }
    PQF_IMPL_INFO info; pqf_kem_info(kem, &info);
    uint8_t *ct = malloc(info.ciphertext_bytes);
    uint8_t *ss = malloc(info.shared_secret_bytes), *received = malloc(info.shared_secret_bytes);
    double *times = calloc((size_t)samples*3, sizeof(double));
    double *cpu_times = pqf_collect_cpu_time ? calloc((size_t)samples*3, sizeof(double)) : NULL;
    if (!ct || !ss || !received || !times || (pqf_collect_cpu_time && !cpu_times)) goto buffers;
    /* Warmup and validation use the same complete API path as timed calls. */
    if (pqf_selftest(name, backend, 1)) goto buffers;
    for (unsigned i = 0; i < samples; ++i) {
        double cpu_start = pqf_collect_cpu_time ? pqf_cpu_now_ns() : 0;
        double start = pqf_now_ns();
        status = pqf_key_generate(kem, &key);
        times[3*i] = pqf_now_ns()-start;
        if (cpu_times) cpu_times[3*i] = pqf_cpu_now_ns()-cpu_start;
        if (status || pqf_opctx_new(kem, key, &op)) goto buffers;
        cpu_start = pqf_collect_cpu_time ? pqf_cpu_now_ns() : 0; start = pqf_now_ns();
        status = pqf_kem_encapsulate(op, ct, info.ciphertext_bytes, ss, info.shared_secret_bytes);
        times[3*i+1] = pqf_now_ns()-start;
        if (cpu_times) cpu_times[3*i+1] = pqf_cpu_now_ns()-cpu_start;
        if (status) goto buffers;
        cpu_start = pqf_collect_cpu_time ? pqf_cpu_now_ns() : 0; start = pqf_now_ns();
        status = pqf_kem_decapsulate(op, ct, info.ciphertext_bytes, received, info.shared_secret_bytes);
        times[3*i+2] = pqf_now_ns()-start;
        if (cpu_times) cpu_times[3*i+2] = pqf_cpu_now_ns()-cpu_start;
        if (status || CRYPTO_memcmp(ss, received, info.shared_secret_bytes)) goto buffers;
        pqf_opctx_free(op); op = NULL; pqf_key_free(key); key = NULL;
    }
    pqf_print_measurements(&info, backend, samples, environment, "native-api", "OpenSSL RAND_bytes", times, cpu_times);
    result = 0;
buffers:
    if (ss) { pqf_cleanse(ss, info.shared_secret_bytes); free(ss); }
    if (received) { pqf_cleanse(received, info.shared_secret_bytes); free(received); }
    free(ct); free(times); free(cpu_times);
done:
    pqf_opctx_free(op); pqf_key_free(key); pqf_kem_free(kem); pqf_libctx_free(lib);
    return result;
}
int main(int argc, char **argv)
{
#ifdef PQF_HAVE_NGCC
    extern int pqf_ngcc_cli(int argc, char **argv);
    if (argc > 1 && !strcmp(argv[1], "ngcc")) return pqf_ngcc_cli(argc - 1, argv + 1);
#endif
    if (argc < 2 || !strcmp(argv[1], "--help")) {
        fprintf(stderr, "Usage: pqforge list|info|test|speed [--algorithm NAME] [--backend auto|scalar|neon|avx2|rvv]\n"
#ifdef PQF_HAVE_NGCC
                "       pqforge ngcc list MODULE_ROOT\n"
                "       pqforge ngcc info|test MODULE_PATH\n"
#endif
                "       test|speed [--api native|evp] [--provider-path DIRECTORY]\n"
                "       speed [--samples N] [--environment LABEL] [--cpu-time 0|1] [--fixed-decaps-input 0|1]\n");
        return argc < 2 ? 2 : 0;
    }
    const char *allowed[] = {"--algorithm", "--backend", "--samples", "--environment", "--api", "--provider-path",
                             "--cpu-time", "--fixed-decaps-input"};
    for (int i = 2; i < argc; i += 2) {
        size_t j;
        for (j = 0; j < sizeof(allowed)/sizeof(allowed[0]); ++j) if (!strcmp(argv[i], allowed[j])) break;
        if (j == sizeof(allowed)/sizeof(allowed[0]) || i+1 >= argc || !strncmp(argv[i+1], "--", 2)) {
            fprintf(stderr, "Unknown option or missing value: %s\n", argv[i]); return 2;
        }
        for (int k = 2; k < i; k += 2)
            if (!strcmp(argv[i], argv[k])) { fprintf(stderr, "Duplicate option: %s\n", argv[i]); return 2; }
        if ((!strcmp(argv[i], "--samples") || !strcmp(argv[i], "--environment") ||
             !strcmp(argv[i], "--cpu-time") || !strcmp(argv[i], "--fixed-decaps-input")) && strcmp(argv[1], "speed")) {
            fprintf(stderr, "%s is only valid for speed\n", argv[i]); return 2;
        }
    }
    if (!strcmp(argv[1], "list")) {
        if (argc != 2) { fprintf(stderr, "list takes no options\n"); return 2; }
        for (size_t i = 0; i < pqf_impl_count(); ++i) {
            PQF_IMPL_INFO info; pqf_impl_info(i, &info);
            printf("%s backend=%s available=%s pk=%zu sk=%zu ct=%zu ss=%zu\n",
                   info.name, info.backend, info.available ? "yes" : "no",
                   info.public_key_bytes, info.secret_key_bytes, info.ciphertext_bytes, info.shared_secret_bytes);
        }
        return 0;
    }
    PQF_IMPL_INFO first;
    const char *default_name = pqf_impl_info(0, &first) == PQF_OK ? first.name : NULL;
    const char *name = option(argc, argv, "--algorithm", default_name);
    const char *backend = option(argc, argv, "--backend", "auto");
    const char *api = option(argc, argv, "--api", "native");
    const char *provider_path = option(argc, argv, "--provider-path", NULL);
    const char *cpu_option = option(argc, argv, "--cpu-time", "0");
    const char *fixed_option = option(argc, argv, "--fixed-decaps-input", "0");
    if ((strcmp(cpu_option, "0") && strcmp(cpu_option, "1")) ||
        (strcmp(fixed_option, "0") && strcmp(fixed_option, "1"))) return 2;
    pqf_collect_cpu_time = !strcmp(cpu_option, "1");
    pqf_fixed_decaps_input = !strcmp(fixed_option, "1");
    if (pqf_fixed_decaps_input && strcmp(api, "evp")) return 2;
    if (strcmp(api, "native") && strcmp(api, "evp")) { fprintf(stderr, "Unknown API: %s\n", api); return 2; }
    if (provider_path && strcmp(api, "evp")) { fprintf(stderr, "--provider-path requires --api evp\n"); return 2; }
    if (!name || !backend) return 2;
    if (!strcmp(argv[1], "info")) {
        if (strcmp(api, "native")) { fprintf(stderr, "info queries the native registry\n"); return 2; }
        PQF_LIBCTX *lib = pqf_libctx_new(NULL); PQF_KEM *kem = NULL;
        int rc = pqf_kem_fetch(lib, name, backend, &kem);
        if (!rc) { PQF_IMPL_INFO info; pqf_kem_info(kem, &info); printf("%s actual_backend=%s source=%s\n", info.name, info.backend, info.source_commit); }
        else fprintf(stderr, "%s\n", pqf_error_string(rc));
        pqf_kem_free(kem); pqf_libctx_free(lib); return rc ? 1 : 0;
    }
    if (!strcmp(argv[1], "test")) {
        if (!strcmp(api, "evp")) return pqf_evp_run(name, backend, 4, "unspecified", provider_path, 0);
        int rc = pqf_selftest(name, backend, 4);
        printf("%s %s backend=%s: %s\n", rc ? "FAIL" : "PASS", name, backend, pqf_error_string(rc));
        return rc ? 1 : 0;
    }
    if (!strcmp(argv[1], "speed")) {
        const char *text = option(argc, argv, "--samples", "10");
        if (!text) return 2;
        char *end; unsigned long n = strtoul(text, &end, 10);
        if (end == text || *end || !n || n > 100000) return 2;
        const char *environment = option(argc, argv, "--environment", "unspecified");
        if (!environment) return 2;
        if (!strcmp(api, "evp")) return pqf_evp_run(name, backend, (unsigned)n, environment, provider_path, 1);
        return speed(name, backend, (unsigned)n, environment);
    }
    fprintf(stderr, "Unknown command: %s\n", argv[1]); return 2;
}
