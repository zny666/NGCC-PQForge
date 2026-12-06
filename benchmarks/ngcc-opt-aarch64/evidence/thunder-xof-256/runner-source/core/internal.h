#ifndef PQFORGE_INTERNAL_H
#define PQFORGE_INTERNAL_H
#include <pqforge/crypto.h>

typedef struct {
    PQF_IMPL_INFO info;
    int (*keygen)(PQF_RANDOM_FN, void *, uint8_t *, uint8_t *);
    int (*encaps)(PQF_RANDOM_FN, void *, const uint8_t *, uint8_t *, uint8_t *);
    int (*decaps)(const uint8_t *, const uint8_t *, uint8_t *);
    int (*validate_private)(const uint8_t *);
    size_t public_key_offset;
} PQF_IMPL;

int pqf_backend_available(const char *backend);
void pqf_cleanse(void *data, size_t len);
int pqf_system_random(void *user, uint8_t *out, size_t len);
int pqf_selftest(const char *name, const char *backend, unsigned rounds);
#endif
