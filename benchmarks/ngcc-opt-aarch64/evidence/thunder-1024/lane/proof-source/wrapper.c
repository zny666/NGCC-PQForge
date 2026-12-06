#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <pqforge/ngcc.h>

int main(int argc, char **argv) {
    assert(argc == 2);
    PQF_NGCC *ctx = NULL;
    assert(pqf_ngcc_open(argv[1], NULL, &ctx) == PQF_OK);
    PQF_NGCC_INFO info;
    assert(pqf_ngcc_info(ctx, &info) == PQF_OK);
    assert(info.type == PQF_NGCC_HASH && info.digest_bytes == 128 && info.digest_bits == 1024);
    unsigned char src[160], dst[208], saved[160], seed[48];
    unsigned count = 0;
    for (unsigned offset = 0; offset < 8; ++offset) {
        memset(src, 0xa5, sizeof src);
        for (unsigned i = 0; i < 56; ++i) src[32 + offset + i] = (unsigned char)i;
        memcpy(saved, src, sizeof src);
        for (unsigned kind = 0; kind < 10; ++kind) {
            memset(dst, 0xa5, sizeof dst);
            PQF_BUFFER message = {src + 32 + offset, 56, 56};
            PQF_BUFFER digest = {dst + 32 + offset, 128, 17};
            PQF_BUFFER *m = &message, *d = &digest;
            PQF_NGCC *c = ctx;
            uint64_t bits = 448;
            int expected = PQF_ERR_BUFFER;
            if (kind == 0) digest.capacity = 127;
            if (kind == 1) message.length = 55;
            if (kind == 2) bits = 449;
            if (kind == 3) message.length = 57;
            if (kind == 4) m = NULL;
            if (kind == 5) d = NULL;
            if (kind == 6) digest.data = NULL;
            if (kind == 7) { c = NULL; expected = PQF_ERR_ALGORITHM; }
            if (kind == 8) { digest.data = src + 32 + offset; expected = PQF_ERR_ARGUMENT; }
            if (kind == 9) bits = UINT64_MAX;
            int result = pqf_ngcc_hash(c, m, bits, d);
            assert(result == expected);
            assert(digest.length == 17);
            assert(memcmp(saved, src, sizeof src) == 0);
            for (unsigned i = 0; i < sizeof dst; ++i) assert(dst[i] == 0xa5);
            printf("failure offset=%u kind=%u status=%d unchanged=1\n", offset, kind, result);
            ++count;
        }
        memset(dst, 0xa5, sizeof dst);
        PQF_BUFFER message = {src + 32 + offset, 56, 56};
        PQF_BUFFER digest = {dst + 32 + offset, 128, 0};
        assert(pqf_ngcc_hash(ctx, &message, 448, &digest) == PQF_OK);
        assert(digest.length == 128);
        assert(memcmp(saved, src, sizeof src) == 0);
        for (unsigned i = 0; i < 32 + offset; ++i) assert(dst[i] == 0xa5);
        for (unsigned i = 160 + offset; i < sizeof dst; ++i) assert(dst[i] == 0xa5);
        printf("success offset=%u digest=", offset);
        for (unsigned i = 0; i < 128; ++i) printf("%02x", digest.data[i]);
        puts("");
    }
    memset(seed, 0, sizeof seed);
    assert(pqf_ngcc_seed(ctx, seed, 48) == PQF_OK);
    assert(pqf_ngcc_seed(ctx, NULL, 48) == PQF_ERR_ARGUMENT);
    assert(pqf_ngcc_seed(ctx, seed, 0) == PQF_ERR_ARGUMENT);
    assert(pqf_ngcc_seed(NULL, seed, 48) == PQF_ERR_ARGUMENT);
    pqf_ngcc_close(ctx);
    printf("PASS %u failure cases, 8 complete outputs, 3 seed failures\n", count);
    return 0;
}
