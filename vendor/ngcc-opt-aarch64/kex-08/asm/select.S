#if PQF_NIIKE_LIMBS == 5
/* Full Fp2 mask selection; scalar fallback preserves shifted aliases. */
#ifdef __APPLE__
#define SYM(n) _##n
#else
#define SYM(n) n
#endif
.text
.p2align 4
.globl SYM(fp2_select)
SYM(fp2_select):
  sub x6,x0,x1
  cbz x6,1f
  cmp x6,#80
  b.lo 3f
1:
  sub x6,x0,x2
  cbz x6,2f
  cmp x6,#80
  b.lo 3f
2:
  sxtw x3,w3
  dup v0.2d,x3
  ldr q1,[x1,#0]
  ldr q2,[x2,#0]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#0]
  ldr q1,[x1,#16]
  ldr q2,[x2,#16]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#16]
  ldr q1,[x1,#32]
  ldr q2,[x2,#32]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#32]
  ldr q1,[x1,#48]
  ldr q2,[x2,#48]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#48]
  ldr q1,[x1,#64]
  ldr q2,[x2,#64]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#64]
  ret
3:
  sxtw x3,w3
  ldr x4,[x1,#0]
  ldr x5,[x2,#0]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#0]
  ldr x4,[x1,#8]
  ldr x5,[x2,#8]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#8]
  ldr x4,[x1,#16]
  ldr x5,[x2,#16]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#16]
  ldr x4,[x1,#24]
  ldr x5,[x2,#24]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#24]
  ldr x4,[x1,#32]
  ldr x5,[x2,#32]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#32]
  ldr x4,[x1,#40]
  ldr x5,[x2,#40]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#40]
  ldr x4,[x1,#48]
  ldr x5,[x2,#48]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#48]
  ldr x4,[x1,#56]
  ldr x5,[x2,#56]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#56]
  ldr x4,[x1,#64]
  ldr x5,[x2,#64]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#64]
  ldr x4,[x1,#72]
  ldr x5,[x2,#72]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#72]
  ret
#elif PQF_NIIKE_LIMBS == 9
/* Full Fp2 mask selection; scalar fallback preserves shifted aliases. */
#ifdef __APPLE__
#define SYM(n) _##n
#else
#define SYM(n) n
#endif
.text
.p2align 4
.globl SYM(fp2_select)
SYM(fp2_select):
  sub x6,x0,x1
  cbz x6,1f
  cmp x6,#144
  b.lo 3f
1:
  sub x6,x0,x2
  cbz x6,2f
  cmp x6,#144
  b.lo 3f
2:
  sxtw x3,w3
  dup v0.2d,x3
  ldr q1,[x1,#0]
  ldr q2,[x2,#0]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#0]
  ldr q1,[x1,#16]
  ldr q2,[x2,#16]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#16]
  ldr q1,[x1,#32]
  ldr q2,[x2,#32]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#32]
  ldr q1,[x1,#48]
  ldr q2,[x2,#48]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#48]
  ldr q1,[x1,#64]
  ldr q2,[x2,#64]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#64]
  ldr q1,[x1,#80]
  ldr q2,[x2,#80]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#80]
  ldr q1,[x1,#96]
  ldr q2,[x2,#96]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#96]
  ldr q1,[x1,#112]
  ldr q2,[x2,#112]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#112]
  ldr q1,[x1,#128]
  ldr q2,[x2,#128]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#128]
  ret
3:
  sxtw x3,w3
  ldr x4,[x1,#0]
  ldr x5,[x2,#0]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#0]
  ldr x4,[x1,#8]
  ldr x5,[x2,#8]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#8]
  ldr x4,[x1,#16]
  ldr x5,[x2,#16]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#16]
  ldr x4,[x1,#24]
  ldr x5,[x2,#24]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#24]
  ldr x4,[x1,#32]
  ldr x5,[x2,#32]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#32]
  ldr x4,[x1,#40]
  ldr x5,[x2,#40]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#40]
  ldr x4,[x1,#48]
  ldr x5,[x2,#48]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#48]
  ldr x4,[x1,#56]
  ldr x5,[x2,#56]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#56]
  ldr x4,[x1,#64]
  ldr x5,[x2,#64]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#64]
  ldr x4,[x1,#72]
  ldr x5,[x2,#72]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#72]
  ldr x4,[x1,#80]
  ldr x5,[x2,#80]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#80]
  ldr x4,[x1,#88]
  ldr x5,[x2,#88]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#88]
  ldr x4,[x1,#96]
  ldr x5,[x2,#96]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#96]
  ldr x4,[x1,#104]
  ldr x5,[x2,#104]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#104]
  ldr x4,[x1,#112]
  ldr x5,[x2,#112]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#112]
  ldr x4,[x1,#120]
  ldr x5,[x2,#120]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#120]
  ldr x4,[x1,#128]
  ldr x5,[x2,#128]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#128]
  ldr x4,[x1,#136]
  ldr x5,[x2,#136]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#136]
  ret
#undef SYM
/* Scalar fixed-size mask operations; sequential limb order preserves aliasing. */
#ifdef __APPLE__
#define SYM(n) _##n
#else
#define SYM(n) n
#endif
.text
.p2align 4
.globl SYM(fp_select)
SYM(fp_select):
  sub x6,x0,x1
  cbz x6,1f
  cmp x6,#72
  b.lo 3f
1:
  sub x6,x0,x2
  cbz x6,2f
  cmp x6,#72
  b.lo 3f
2:
  sxtw x3,w3
  dup v0.2d,x3
  ldr q1,[x1,#0]
  ldr q2,[x2,#0]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#0]
  ldr q1,[x1,#16]
  ldr q2,[x2,#16]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#16]
  ldr q1,[x1,#32]
  ldr q2,[x2,#32]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#32]
  ldr q1,[x1,#48]
  ldr q2,[x2,#48]
  eor v2.16b,v2.16b,v1.16b
  and v2.16b,v2.16b,v0.16b
  eor v1.16b,v1.16b,v2.16b
  str q1,[x0,#48]
  ldr x4,[x1,#64]
  ldr x5,[x2,#64]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#64]
  ret
3:
  sxtw x3,w3
  ldr x4,[x1,#0]
  ldr x5,[x2,#0]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#0]
  ldr x4,[x1,#8]
  ldr x5,[x2,#8]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#8]
  ldr x4,[x1,#16]
  ldr x5,[x2,#16]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#16]
  ldr x4,[x1,#24]
  ldr x5,[x2,#24]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#24]
  ldr x4,[x1,#32]
  ldr x5,[x2,#32]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#32]
  ldr x4,[x1,#40]
  ldr x5,[x2,#40]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#40]
  ldr x4,[x1,#48]
  ldr x5,[x2,#48]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#48]
  ldr x4,[x1,#56]
  ldr x5,[x2,#56]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#56]
  ldr x4,[x1,#64]
  ldr x5,[x2,#64]
  eor x5,x5,x4
  and x5,x5,x3
  eor x4,x4,x5
  str x4,[x0,#64]
  ret

#else
#error unsupported NIIKE limb count
#endif
