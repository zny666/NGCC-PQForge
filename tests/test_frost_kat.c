/* Reconstruct the ten-record submission KAT stream, verify its pinned SHA-256.
 * Upstream distributes the digest manifest rather than the full KAT files. */
#include <pqforge/crypto.h>
#include "drng.h"
#include <openssl/evp.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int random_kat(void *user, uint8_t *out, size_t len)
{ return get_random_number(user, out, (unsigned long long)len * 8); }
static int hash_field(EVP_MD_CTX *hash, const char *name, const uint8_t *bytes, size_t n)
{
    static const char hex[] = "0123456789ABCDEF";
    size_t cap = n * 2 + 128;
    char *text = malloc(cap);
    if (!text) return 0;
    int prefix = snprintf(text, cap, "%s_Len = %zu\n%s = ", name, n, name);
    if (prefix < 0 || (size_t)prefix >= cap) { free(text); return 0; }
    size_t p = (size_t)prefix;
    for (size_t i = 0; i < n; ++i) {
        text[p++] = hex[bytes[i] >> 4]; text[p++] = hex[bytes[i] & 15u];
    }
    text[p++] = '\n';
    int rc = EVP_DigestUpdate(hash, text, p);
    pqf_cleanse(text, cap); free(text); return rc;
}
#define CHECK(x) do { if (!(x)) { fprintf(stderr, "Frost KAT failed: %s\n", #x); goto done; } } while (0)
int main(int argc, char **argv)
{
    if (argc != 4) return 2;
    int result = 1;
    char expected[65] = "", digest_text[65], target[192], path[192], mode[16], candidate[65];
    snprintf(target, sizeof(target), "%s/KAT_KEM_%s.txt", argv[3], argv[3]);
    FILE *manifest = fopen(argv[2], "r");
    if (!manifest) return 2;
    while (fscanf(manifest, "%64s %15s %191s", candidate, mode, path) == 3)
        if (!strcmp(path, target) && !strcmp(mode, "strict")) memcpy(expected, candidate, 65);
    fclose(manifest);
    PQF_LIBCTX *lib = NULL; PQF_KEM *kem = NULL; PQF_KEY *key = NULL; PQF_OPCTX *op = NULL;
    EVP_MD_CTX *hash = EVP_MD_CTX_new();
    uint8_t *pk = NULL, *sk = NULL, *ct = NULL;
    uint8_t seed[64], nonce[64], ss[64], recovered[64], digest[32];
    PQF_IMPL_INFO info = {0}; size_t written = 0;
    DRNG_ctx seed_rng, algorithm_rng;
    PQF_CONFIG config = {random_kat, &algorithm_rng};
    CHECK(strlen(expected) == 64 && hash);
    CHECK(EVP_DigestInit_ex(hash, EVP_sha256(), NULL));
    for (size_t i = 0; i < sizeof(nonce); i += 4) memcpy(nonce+i, "seed", 4);
    CHECK(!init_random_number(&seed_rng, nonce, sizeof(nonce)));
    lib = pqf_libctx_new(&config);
    CHECK(lib && pqf_kem_fetch(lib, argv[1], "scalar", &kem) == PQF_OK);
    CHECK(pqf_kem_info(kem, &info) == PQF_OK);
    pk = malloc(info.public_key_bytes); sk = malloc(info.secret_key_bytes); ct = malloc(info.ciphertext_bytes);
    CHECK(pk && sk && ct);
    for (unsigned record = 0; record < 10; ++record) {
        char count[32]; int count_len = snprintf(count, sizeof(count), "Count = %u\n", record);
        CHECK(count_len > 0 && EVP_DigestUpdate(hash, count, (size_t)count_len));
        CHECK(!get_random_number(&seed_rng, seed, sizeof(seed)*8));
        CHECK(hash_field(hash, "Seed", seed, sizeof(seed)));
        CHECK(!init_random_number(&algorithm_rng, seed, sizeof(seed)));
        CHECK(pqf_key_generate(kem, &key) == PQF_OK);
        CHECK(pqf_key_export_public(key, pk, info.public_key_bytes, &written) == PQF_OK);
        CHECK(pqf_key_export_private(key, sk, info.secret_key_bytes, &written) == PQF_OK);
        CHECK(hash_field(hash, "PK", pk, info.public_key_bytes));
        CHECK(hash_field(hash, "SK", sk, info.secret_key_bytes));
        CHECK(pqf_opctx_new(kem, key, &op) == PQF_OK);
        CHECK(pqf_kem_encapsulate(op, ct, info.ciphertext_bytes, ss, sizeof(ss)) == PQF_OK);
        CHECK(hash_field(hash, "CT", ct, info.ciphertext_bytes));
        CHECK(hash_field(hash, "SS", ss, info.shared_secret_bytes));
        CHECK(pqf_kem_decapsulate(op, ct, info.ciphertext_bytes, recovered, sizeof(recovered)) == PQF_OK);
        CHECK(!memcmp(ss, recovered, info.shared_secret_bytes));
        /* The manifest canonicalization drops blank record separators. */
        pqf_opctx_free(op); op = NULL; pqf_key_free(key); key = NULL;
    }
    unsigned length = 0;
    CHECK(EVP_DigestFinal_ex(hash, digest, &length) && length == 32);
    for (unsigned i = 0; i < length; ++i) snprintf(digest_text+2*i, 3, "%02x", digest[i]);
    if (strcmp(expected, digest_text)) fprintf(stderr, "expected=%s actual=%s\n", expected, digest_text);
    CHECK(!strcmp(expected, digest_text));
    printf("PASS ten-record KAT SHA-256: %s %s\n", argv[1], digest_text); result = 0;
done:
    if (sk) { pqf_cleanse(sk, info.secret_key_bytes); free(sk); }
    free(pk); free(ct); pqf_cleanse(ss, sizeof(ss)); pqf_cleanse(recovered, sizeof(recovered));
    pqf_opctx_free(op); pqf_key_free(key); pqf_kem_free(kem); pqf_libctx_free(lib);
    EVP_MD_CTX_free(hash); return result;
}
