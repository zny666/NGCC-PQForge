#include <pqforge/ngcc.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dirent.h>
#include <limits.h>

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
#define CHECK(call) do { status = (call); if (status) { fprintf(stderr, "%s: %s\n", #call, pqf_error_string(status)); goto done; } } while (0)
static int selftest(PQF_NGCC *c, const PQF_NGCC_INFO *i)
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
    unsigned char bytes[56];
    for (size_t j = 0; j < sizeof(bytes); ++j) bytes[j] = (unsigned char)j;
    PQF_BUFFER message = {bytes, sizeof(bytes), sizeof(bytes)};
    if (i->type == PQF_NGCC_KEM || i->type == PQF_NGCC_SIGNATURE) {
        CHECK(pqf_ngcc_keygen(c, &pk, &sk));
        if (i->type == PQF_NGCC_KEM) {
            CHECK(pqf_ngcc_encaps(c, &pk, &ct, &ss));
            CHECK(pqf_ngcc_decaps(c, &sk, &ct, &received));
            if (!ss.length || ss.length != received.length || memcmp(ss.data, received.data, ss.length)) {
                status = PQF_ERR_INTERNAL; goto done;
            }
        } else {
            CHECK(pqf_ngcc_sign(c, &sk, &message, &sig));
            CHECK(pqf_ngcc_verify(c, &pk, &message, &sig));
            message.data[0] ^= 0x80;
            if (pqf_ngcc_verify(c, &pk, &message, &sig) == PQF_OK) {
                fprintf(stderr, "modified message accepted\n"); status = PQF_ERR_KEY; goto done;
            }
        }
    } else if (i->type == PQF_NGCC_HASH) {
        CHECK(pqf_ngcc_hash(c, &message, 8 * message.length, &digest));
        CHECK(pqf_ngcc_hash(c, &message, 8 * message.length, &digest2));
        if (!digest.length || digest.length != digest2.length || memcmp(digest.data, digest2.data, digest.length)) {
            status = PQF_ERR_INTERNAL; goto done;
        }
        message.data[0] ^= 0x80;
        CHECK(pqf_ngcc_hash(c, &message, 8 * message.length, &digest2));
        if (!memcmp(digest.data, digest2.data, digest.length)) { status = PQF_ERR_INTERNAL; goto done; }
    } else if (i->type == PQF_NGCC_KEX) {
        CHECK(pqf_ngcc_kex_init(c, 1, &pk, &sk, &sta));
        CHECK(pqf_ngcc_kex_init(c, 0, &pkb, &skb, &stb));
        const PQF_BUFFER *last_a = NULL, *last_b = NULL;
        unsigned need = i->passes < 3 ? 3 : i->passes;
        for (unsigned pass = 1; pass <= need; ++pass) {
            int finished = 0, a = pass & 1;
            status = pqf_ngcc_kex_pass(c, pass, a ? &sk : &skb, a ? &pkb : &pk,
                &messages[pass - 1], a ? &sta : &stb, &messages[pass], &finished);
            if (status == PQF_ERR_UNAVAILABLE && pass > i->passes) { status = 0; break; }
            if (status) goto done;
            if (a) last_a = &messages[pass]; else last_b = &messages[pass];
            if (finished) {
                if (pass != i->passes) { status = PQF_ERR_INTERNAL; goto done; }
                break;
            }
        }
        CHECK(pqf_ngcc_kex_derive(c, 1, &sk, &pkb, last_b, &sta, &ss));
        CHECK(pqf_ngcc_kex_derive(c, 0, &skb, &pk, last_a, &stb, &received));
        if (!ss.length || ss.length != received.length || memcmp(ss.data, received.data, ss.length)) status = PQF_ERR_INTERNAL;
    } else status = PQF_ERR_ALGORITHM;
done:
    release(&pk); release(&sk); release(&ct); release(&ss); release(&received); release(&sig);
    release(&digest); release(&digest2); release(&pkb); release(&skb); release(&sta); release(&stb);
    for (unsigned j = 0; j < 17; ++j) release(&messages[j]);
    return status;
}
static int print_info(const char *path)
{
    PQF_NGCC *ctx = NULL;
    int status = pqf_ngcc_open(path, NULL, &ctx);
    if (status) { fprintf(stderr, "LOAD_FAIL %s: %s\n", path, pqf_error_string(status)); return 1; }
    PQF_NGCC_INFO info;
    pqf_ngcc_info(ctx, &info);
    printf("INFO %s %s type=%u variant=%s pk=%zu sk=%zu ct=%zu ss=%zu sig=%zu digest=%zu passes=%u\n",
        info.id, info.instance, info.type, info.variant, info.pk_bytes, info.sk_bytes, info.ct_bytes,
        info.ss_bytes, info.signature_bytes, info.digest_bytes, info.passes);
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
        if (strchr(id, '/') || !strcmp(id, "sign-29")) continue;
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
    if (argc != 3 || (strcmp(argv[1], "info") && strcmp(argv[1], "test") && strcmp(argv[1], "list"))) {
        fprintf(stderr, "Usage: pqforge ngcc info|test /absolute/path/to/reference-module.so\n"
                        "       pqforge ngcc list /absolute/path/to/ngcc-module-root\n"); return 2;
    }
    if (!strcmp(argv[1], "list")) return list(argv[2]);
    if (!strcmp(argv[1], "info")) return print_info(argv[2]);
    PQF_NGCC *ctx = NULL;
    int status = pqf_ngcc_open(argv[2], NULL, &ctx);
    if (status) { fprintf(stderr, "LOAD_FAIL %s: %s\n", argv[2], pqf_error_string(status)); return 1; }
    PQF_NGCC_INFO info;
    pqf_ngcc_info(ctx, &info);
    status = selftest(ctx, &info);
    printf("RESULT %s %s %s scope=pqforge-reference-api\n", info.id, info.instance, status ? "FAIL" : "PASS");
    pqf_ngcc_close(ctx);
    return status ? 1 : 0;
}
