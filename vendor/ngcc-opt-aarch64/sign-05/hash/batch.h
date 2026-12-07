#ifndef CHINITH_HASH_BATCH_H
#define CHINITH_HASH_BATCH_H
#include <stddef.h>
#include <stdint.h>
int chinith_h1_batch(unsigned lambda_bytes, const uint8_t *const msg[4], size_t len,
                     uint8_t *const digest[4], size_t count);
int chinith_grind_batch(const uint8_t *prefix, size_t len, uint32_t counter,
                        unsigned outbytes, uint8_t *const digest[4], size_t count);
#endif
