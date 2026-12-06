#ifndef PQF_PHOENIX_KERNEL_H
#define PQF_PHOENIX_KERNEL_H
#include <stdint.h>
/* AAPCS64: x0 -> 200 writable bytes, x1 -> 192 readable bytes.
 * Little endian, FEAT_SHA3; no alignment stronger than uint64_t required. */
void pqf_phoenix_keccak(uint64_t state[25], const uint64_t rc[24]);
/* Exact input/output sizes in symbol names; seeded state is 200 read-only
 * bytes, address is 32 read-only bytes. All entries preserve d8-d15. */
#define PQF_SHORT_DECL(n, blocks) \
void pqf_phoenix_thash##n##_##blocks(unsigned char *out, \
    const unsigned char *in, const uint64_t *seeded, \
    const uint32_t *addr, const uint64_t *rc)
PQF_SHORT_DECL(16, 1);
PQF_SHORT_DECL(16, 2);
PQF_SHORT_DECL(24, 1);
PQF_SHORT_DECL(24, 2);
PQF_SHORT_DECL(32, 1);
PQF_SHORT_DECL(32, 2);
PQF_SHORT_DECL(48, 1);
#undef PQF_SHORT_DECL
#define PQF_PRF_DECL(n) \
void pqf_phoenix_prf##n(unsigned char *out, const unsigned char *sk_seed, \
    const unsigned char *pub_seed, const uint32_t *addr, const uint64_t *rc)
PQF_PRF_DECL(16);
PQF_PRF_DECL(24);
PQF_PRF_DECL(32);
PQF_PRF_DECL(48);
#undef PQF_PRF_DECL
#endif
