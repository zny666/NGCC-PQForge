#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

/* Reference instance, renamed at compile time. */
int ref_CryptHash(int digest_len_bits, const unsigned char *msg,
                  unsigned long long msg_len_bits, unsigned char *digest);
/* Optimized instance. */
int CryptHash(int digest_len_bits, const unsigned char *msg,
              unsigned long long msg_len_bits, unsigned char *digest);

#ifndef DIGEST_BITS
#define DIGEST_BITS 384
#endif
#ifndef RATE_BYTES
#define RATE_BYTES 160
#endif

static uint64_t rs = 0x6A09E667F3BCC909ULL;
static uint64_t rnd(void)
{
  rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs;
}

static unsigned char msg[8192];
static unsigned char da[4096], db[4096];

static int one(unsigned long long bits, int dbits, const char *tag)
{
  int ra, rb, i, bad = 0;
  memset(da, 0xA5, sizeof(da));
  memset(db, 0xA5, sizeof(db));
  ra = ref_CryptHash(dbits, msg, bits, da);
  rb = CryptHash(dbits, msg, bits, db);
  if (ra != rb) { printf("FAIL %s bits=%llu dbits=%d rc %d/%d\n", tag, bits, dbits, ra, rb); return 1; }
  for (i = 0; i < 4096; i++)
    if (da[i] != db[i]) {
      if (bad < 3) printf("  MISMATCH %s bits=%llu dbits=%d byte=%d ref=%02x opt=%02x\n",
                          tag, bits, dbits, i, da[i], db[i]);
      bad++;
    }
  if (bad) printf("FAIL %s bits=%llu dbits=%d (%d bytes)\n", tag, bits, dbits, bad);
  return bad ? 1 : 0;
}

int main(void)
{
  unsigned long long b;
  int i, fails = 0, cases = 0;
  for (i = 0; i < 8192; i++) msg[i] = (unsigned char)rnd();

  /* bit-level tails, including every partial-byte offset */
  for (b = 0; b <= 80; b++) { fails += one(b, DIGEST_BITS, "bit"); cases++; }
  /* around every rate boundary up to 6 blocks */
  for (i = 0; i <= 6; i++) {
    unsigned long long base = (unsigned long long)i * RATE_BYTES * 8;
    for (b = base; b <= base + 16; b++) { fails += one(b, DIGEST_BITS, "bound"); cases++; }
    if (base) { fails += one(base - 1, DIGEST_BITS, "bound"); cases++; }
    fails += one(base + RATE_BYTES * 8 - 1, DIGEST_BITS, "bound"); cases++;
  }
  /* random lengths, byte and bit aligned */
  for (i = 0; i < 300; i++) {
    b = rnd() % (8192ULL * 8);
    fails += one(b, DIGEST_BITS, "rand"); cases++;
    if (i < 60) { fails += one(b & ~7ULL, DIGEST_BITS, "randbyte"); cases++; }
  }
  /* XOF: several output lengths, including non-byte multiples */
  {
    int dl[] = {256, 512, 1024, 2048, 4096, 255, 1023, 2047};
    for (i = 0; i < 8; i++) {
      fails += one(448, dl[i], "xof"); cases++;
      fails += one(0, dl[i], "xof0"); cases++;
      fails += one((unsigned long long)RATE_BYTES * 8, dl[i], "xofrate"); cases++;
    }
  }
  printf("%s: %d cases, fails=%d (DIGEST_BITS=%d RATE=%d)\n",
         fails ? "FAILED" : "ALL OK", cases, fails, DIGEST_BITS, RATE_BYTES);
  return fails ? 1 : 0;
}