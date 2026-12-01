#define _POSIX_C_SOURCE 200809L
#include <pqforge/crypto.h>
#include "drng.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int kat_random(void *user, uint8_t *out, size_t len)
{ return get_random_number(user, out, (unsigned long long)len * 8); }
static char *line; static size_t capacity;
static char *field(FILE *file, const char *label)
{
    ssize_t n;
    do { n = getline(&line, &capacity, file); } while (n > 0 && (line[0] == '\n' || line[0] == '\r'));
    if (n < 0) return NULL;
    while (n > 0 && (line[n-1] == '\r' || line[n-1] == '\n')) line[--n] = 0;
    size_t prefix = strlen(label);
    if ((size_t)n < prefix + 3) return NULL;
    return !strncmp(line, label, prefix) && !strncmp(line + prefix, " = ", 3) ? line + prefix + 3 : NULL;
}
static int number(FILE *file, const char *label, size_t expected)
{
    char *s = field(file, label), *end = NULL;
    if (!s) return 0;
    unsigned long long n = strtoull(s, &end, 10);
    return end != s && !*end && n == expected;
}
static int nibble(char c)
{
    if (c >= '0' && c <= '9') return c-'0';
    if (c >= 'a' && c <= 'f') return c-'a'+10;
    if (c >= 'A' && c <= 'F') return c-'A'+10;
    return -1;
}
static int bytes(FILE *file, const char *label, uint8_t *out, size_t len)
{
    char *s = field(file, label);
    if (!s || strlen(s) != len*2) return 0;
    for (size_t i = 0; i < len; ++i) {
        int a = nibble(s[2*i]), b = nibble(s[2*i+1]);
        if (a < 0 || b < 0) return 0;
        out[i] = (uint8_t)((a<<4)|b);
    }
    return 1;
}
#define CHECK(x) do { if (!(x)) { fprintf(stderr, "KAT failed record=%u backend=%s: %s\n", record, info.backend, #x); goto done; } } while (0)

int main(int argc, char **argv)
{
    if (argc != 3) return 2;
    int result = 1;
    for (size_t index = 0; index < pqf_impl_count(); ++index) {
        PQF_IMPL_INFO info; pqf_impl_info(index, &info);
        if (strcmp(info.name, argv[1]) || !info.available) continue;
        result = 1;
        FILE *file = fopen(argv[2], "r"); if (!file) return 2;
        DRNG_ctx rng;
        PQF_CONFIG config = {kat_random, &rng};
        PQF_LIBCTX *lib = pqf_libctx_new(&config);
        PQF_KEM *kem = NULL; PQF_KEY *key = NULL; PQF_OPCTX *op = NULL;
        size_t max = info.secret_key_bytes > info.ciphertext_bytes ? info.secret_key_bytes : info.ciphertext_bytes;
        uint8_t *expected = malloc(max), *actual = malloc(max), *ct = malloc(info.ciphertext_bytes);
        uint8_t seed[64], ss[64], recovered[64];
        unsigned record = 0; size_t written;
        CHECK(expected && actual && ct && lib);
        CHECK(pqf_kem_fetch(lib, info.name, info.backend, &kem) == PQF_OK);
        for (record = 0; record < 10; ++record) {
            CHECK(number(file, "Count", record));
            CHECK(number(file, "Seed_Len", sizeof(seed)));
            CHECK(bytes(file, "Seed", seed, sizeof(seed)));
            CHECK(!init_random_number(&rng, seed, sizeof(seed)));
            CHECK(pqf_key_generate(kem, &key) == PQF_OK);
            CHECK(number(file, "PK_Len", info.public_key_bytes));
            CHECK(bytes(file, "PK", expected, info.public_key_bytes));
            CHECK(pqf_key_export_public(key, actual, max, &written) == PQF_OK);
            CHECK(!memcmp(expected, actual, written));
            CHECK(number(file, "SK_Len", info.secret_key_bytes));
            CHECK(bytes(file, "SK", expected, info.secret_key_bytes));
            CHECK(pqf_key_export_private(key, actual, max, &written) == PQF_OK);
            CHECK(!memcmp(expected, actual, written));
            CHECK(pqf_opctx_new(kem, key, &op) == PQF_OK);
            CHECK(pqf_kem_encapsulate(op, ct, info.ciphertext_bytes, ss, sizeof(ss)) == PQF_OK);
            CHECK(number(file, "CT_Len", info.ciphertext_bytes));
            CHECK(bytes(file, "CT", expected, info.ciphertext_bytes));
            CHECK(!memcmp(expected, ct, info.ciphertext_bytes));
            CHECK(number(file, "SS_Len", info.shared_secret_bytes));
            CHECK(bytes(file, "SS", expected, info.shared_secret_bytes));
            CHECK(!memcmp(expected, ss, info.shared_secret_bytes));
            CHECK(pqf_kem_decapsulate(op, ct, info.ciphertext_bytes, recovered, sizeof(recovered)) == PQF_OK);
            CHECK(!memcmp(ss, recovered, info.shared_secret_bytes));
            pqf_opctx_free(op); op = NULL; pqf_key_free(key); key = NULL;
        }
        while (getline(&line, &capacity, file) >= 0) CHECK(strspn(line, " \t\r\n") == strlen(line));
        printf("PASS 10 upstream KAT records: %s %s\n", info.name, info.backend);
        result = 0;
done:
        pqf_opctx_free(op); pqf_key_free(key); pqf_kem_free(kem); pqf_libctx_free(lib);
        if (actual) { memset(actual, 0, max); free(actual); }
        if (expected) { memset(expected, 0, max); free(expected); }
        free(ct); fclose(file);
        if (result) break;
    }
    free(line);
    return result;
}
