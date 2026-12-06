/* SPDX-License-Identifier: MIT */
#ifndef PQF_GF384_H
#define PQF_GF384_H
#include "fields.h"
void pqf_gf384_mul(uint8_t out[48], const uint8_t lhs[48], const uint8_t rhs[48]);
void pqf_gf384_mul64(uint8_t out[48], const uint8_t lhs[48], const uint8_t rhs[8]);
ATTR_CONST bf384_t bf384_mul_64(bf384_t lhs, bf64_t rhs);
#endif
