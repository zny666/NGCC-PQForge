#include <stdint.h>
#include <stddef.h>
#include <stdio.h>

#include "minal.h"
#include "poly.h"


void poly_modq_frombytes(
    poly *r, 
    const uint8_t buf[SCABBARD_POLYBYTES])
{
    size_t i;

    for (i = 0; i < SCABBARD_N / 4; i++) {
        r->coeffs[4 * i + 0] = ((buf[7 * i + 0] & 0xff) | ((buf[7 * i + 1] & 0x3f) << 8)) & 0x3fff;
		r->coeffs[4 * i + 1] = (((buf[7 * i + 1] >> 6) & 0x03) | (((buf[7 * i + 2] & 0xff) << 2) & 0xff) | (((buf[7 * i + 3] & 0xf) << 10) & 0x0f)) & 0x3fff;
        r->coeffs[4 * i + 2] = (((buf[7 * i + 3] >> 4) & 0x0F) | (((buf[7 * i + 4] & 0xff) << 4) & 0xff) | (((buf[7 * i + 5] & 0x3) << 12) & 0x03)) & 0x3fff;
        r->coeffs[4 * i + 3] = (((buf[7 * i + 5] >> 2) & 0x3F) | (((buf[7 * i + 6] & 0xff) << 6) & 0xff)) & 0x3fff;
    }
}

void poly_modp_tobytes(
    uint8_t r[SCABBARD_P_POLYBYTES], 
    const poly *a)
{
    size_t i;

    for (i = 0; i < SCABBARD_N / 4; i++) {
        r[5 * i + 0] = (a->coeffs[4 * i + 0] & (0xff));
		r[5 * i + 1] = ((a->coeffs[4 * i + 0] >> 8) & 0x03) | ((a->coeffs[4 * i + 1] & 0x3f) << 2);
		r[5 * i + 2] = ((a->coeffs[4 * i + 1] >> 6) & 0x0f) | ((a->coeffs[4 * i + 2] & 0x0f) << 4);
		r[5 * i + 3] = ((a->coeffs[4 * i + 2] >> 4) & 0x3f) | ((a->coeffs[4 * i + 3] & 0x03) << 6);
		r[5 * i + 4] = ((a->coeffs[4 * i + 3] >> 2) & 0xff);
    }
}


void poly_modp_frombytes(
    poly *r, 
    const uint8_t buf[SCABBARD_P_POLYBYTES])
{
    size_t i;

    for (i = 0; i < SCABBARD_N / 4; i++) {
        r->coeffs[4 * i + 0] = (buf[5 * i + 0] & (0xff)) | ((uint16_t)buf[5 * i + 1] & 0x03) << 8;
        r->coeffs[4 * i + 1] = ((buf[5 * i + 1] >> 2) & (0x3f)) | (((uint16_t)buf[5 * i + 2] & 0x0f) << 6);
        r->coeffs[4 * i + 2] = ((buf[5 * i + 2] >> 4) & (0x0f)) | (((uint16_t)buf[5 * i + 3] & 0x3f) << 4);
        r->coeffs[4 * i + 3] = ((buf[5 * i + 3] >> 6) & (0x03)) | (((uint16_t)buf[5 * i + 4] & 0xff) << 2);
    }
}

void poly_s_tobytes(
    uint8_t r[SCABBARD_S_POLYBYTES],
    const poly *s)
{
    size_t i;

    for (i = 0; i < SCABBARD_N / 2; i++) {
        r[i] = (s->coeffs[2 * i] & 0x0F) | ((s->coeffs[2 * i + 1] & 0x0F) << 4);
    }
}

void poly_s_frombytes(
    poly *r,
    const uint8_t s[SCABBARD_S_POLYBYTES])
{
    size_t i;

    for (i = 0; i < SCABBARD_N / 2; i++) {
        r->coeffs[2 * i + 0] = (((s[i] & 0x0F) ^ 0x08) - 0x08) & SCABBARD_P;
        r->coeffs[2 * i + 1] = (((s[i] >> 4) ^ 0x08) - 0x08) & SCABBARD_P;
    }
}

void poly_m_tobytes(
    uint8_t r[SCABBARD_POLYCOMPRESSEDBYTES],
    const poly *m)
{
    size_t i;

    for (i = 0; i < SCABBARD_N / 8; i++) {
        r[5 * i + 0]= (m->coeffs[8 * i + 0] & 0x1f) | ( (m->coeffs[8 * i + 1] & 0x07)<<5 );
		r[5 * i + 1]= ((m->coeffs[8 * i + 1] >> 3 ) & 0x03)  | ( (m->coeffs[8 * i + 2] & 0x1f)<<2 ) | ( (m->coeffs[8 * i + 3] & 0x01)<<7 );
		r[5 * i + 2]= ((m->coeffs[8 * i + 3] >> 1 ) & 0x0f)  | ( (m->coeffs[8 * i + 4] & 0x0f)<<4 );
		r[5 * i + 3]= ((m->coeffs[8 * i + 4] >> 4 ) & 0x01)  | ( (m->coeffs[8 * i + 5] & 0x1f)<<1 ) | ( (m->coeffs[8 * i + 6] & 0x03)<<6 );
		r[5 * i + 4]= ((m->coeffs[8 * i + 6] >> 2 ) & 0x07)  | ( (m->coeffs[8 * i + 7] & 0x1f)<<3 );
    }
}

void poly_m_frombytes(
    poly *r,
    const uint8_t m[SCABBARD_POLYCOMPRESSEDBYTES])
{
    size_t i;

    for (i = 0; i < SCABBARD_N / 8; i++) {
        r->coeffs[8 * i + 0] = (m[5 * i + 0])&0x1f;
		r->coeffs[8 * i + 1] = ( ( (m[5 * i + 0])>>5 )&0x07) | ( ( (m[5 * i + 1])&0x03)<<3 );
		r->coeffs[8 * i + 2] = ( ( (m[5 * i + 1])>>2 )&0x1f);
		r->coeffs[8 * i + 3] = ( ( (m[5 * i + 1])>>7 )&0x01) | ( ( (m[5 * i + 2])&0x0f)<<1 );
		r->coeffs[8 * i + 4] = ( ( (m[5 * i + 2])>>4 )&0x0f) | ( ( (m[5 * i + 3])&0x01)<<4 );
		r->coeffs[8 * i + 5] = ( ( (m[5 * i + 3])>>1 )&0x1f);
		r->coeffs[8 * i + 6] = ( ( (m[5 * i + 3])>>6 )&0x03) | ( ( (m[5 * i + 4])&0x07)<<2 );
		r->coeffs[8 * i + 7] = ( (m[5 * i + 4]>>3)&0x1f );

    }
}

void poly_tomsg(
    uint8_t msg[SCABBARD_INDCPA_MSGBYTES],
    const poly *v)
{
    unsigned int i,j;
    int16_t codeword[2];
    uint32_t base = 0;

    for(i=0;i<SCABBARD_N/4;i++) {
        msg[i] = 0;
        for(j=0;j<8;j+=4) {
        codeword[0] = (int16_t) v->coeffs[base];
        codeword[1] = (int16_t) v->coeffs[base + SCABBARD_N/2];

        msg[i] |= (minal_b2_code_decode(codeword) << j);

        base++;
        }
    }
}

void poly_frommsg(
    poly *r,
    const uint8_t msg[SCABBARD_INDCPA_MSGBYTES])
{
  unsigned int i,j;
  int16_t codeword[2];
  uint8_t msg_bits[4]; // 4--> 2 bits for internal code, 2 bits for external code

  size_t base = 0;
  for(i=0;i<SCABBARD_N/4;i++) {
    for(j=0;j<8;j+=4) {
      msg_bits[0] = (msg[i] >> (j + 3)) & 1;
      msg_bits[1] = (msg[i] >> (j + 2)) & 1;
      msg_bits[2] = (msg[i] >> (j + 1)) & 1;
      msg_bits[3] = (msg[i] >> (j + 0)) & 1;

      minal_b2_code_encode(codeword, msg_bits);

      r->coeffs[base] = codeword[0];
      r->coeffs[base + SCABBARD_N/2] = codeword[1];

      base++;
    }
  }
}

