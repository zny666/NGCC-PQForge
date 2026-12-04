#ifndef PQF_SCABBARD_ARITHMETIC_H
#define PQF_SCABBARD_ARITHMETIC_H
#include <stdint.h>
void pqf_scabbard_eval(uint16_t *, const uint16_t *, unsigned);
void pqf_scabbard_conv16(uint16_t *, const uint16_t *, const uint16_t *);
void pqf_scabbard_conv32(uint16_t *, const uint16_t *, const uint16_t *);
void pqf_scabbard_conv64(uint16_t *, const uint16_t *, const uint16_t *);
void pqf_scabbard_pointacc16(uint16_t *, const uint16_t *, const uint16_t *);
void pqf_scabbard_pointacc32(uint16_t *, const uint16_t *, const uint16_t *);
void pqf_scabbard_pointacc64(uint16_t *, const uint16_t *, const uint16_t *);
void pqf_scabbard_rollrow32(uint16_t *, const uint16_t *, const uint16_t *);
void pqf_scabbard_rollrow64(uint16_t *, const uint16_t *, const uint16_t *);
void pqf_scabbard_add(uint16_t *, const uint16_t *, unsigned);
void pqf_scabbard_merge(uint16_t *, const uint16_t *, const uint16_t *,
                        const uint16_t *, unsigned, unsigned);
void pqf_scabbard_fold(uint16_t *, const uint16_t *, unsigned);
#endif
