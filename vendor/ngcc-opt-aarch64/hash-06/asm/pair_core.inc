/* AdvSIMD and FEAT_SHA3. v0-v7 hold duplicated chaining words; v16-v23
 * hold independent cipher lanes. v8/v30 hold alternating counter words,
 * v9 holds zero, and d8/d9 are preserved. Other scratch is caller-saved.
 * The message register permutation closes after eight rounds. */
.text
.p2align 4
.globl FN
FN:
sub sp, sp, #96
stp x19, x20, [sp, #0]
stp x21, x22, [sp, #16]
stp x23, x24, [sp, #32]
stp x25, x26, [sp, #48]
stp x27, x28, [sp, #64]
stp d8, d9, [sp, #80]
mov x25, x6
mov x27, x4
mov x28, x5
ld1r {v30.2d}, [x1], #8
ld1r {v8.2d}, [x1]
movi v9.2d, #0
ldp x6, x7, [x0, #0]
ldp x8, x9, [x0, #16]
ldp x10, x11, [x0, #32]
ldp x12, x13, [x0, #48]
ldp x14, x15, [x0, #64]
ldp x16, x17, [x0, #80]
ldp x19, x20, [x0, #96]
ldp x21, x22, [x0, #112]

.macro load_lane b, s, offset
add x1, x0, #128+\offset
ld1r {v\b\().2d}, [x1]
ldr x4, [x2, #\offset]
ldr x5, [x3, #\offset]
ins v\s\().d[0], x4
ins v\s\().d[1], x5
.endm
load_lane 0, 16, 0
load_lane 1, 17, 8
load_lane 2, 18, 16
load_lane 3, 19, 24
#if PQF_PAIR_WORDS == 8
load_lane 4, 20, 32
load_lane 5, 21, 40
load_lane 6, 22, 48
load_lane 7, 23, 56
#endif

.macro rotate dst, src, left
shl v\dst\().2d, v\src\().2d, #\left
sri v\dst\().2d, v\src\().2d, #64-\left
.endm

/* XAR implements ROL(left XOR right, left_bits) in one instruction. */
.macro rotate_xor dst, left, right, left_bits
xar v\dst\().2d, v\left\().2d, v\right\().2d, #64-\left_bits
.endm

/* Each argument names the physical register holding the indicated old
 * logical word. All round keys are consumed before any schedule update. */
.macro round_step m0,m1,m2,m3,m8,m9,m10,m11,b0,b1,b2,b3,b4,b5,b6,b7,s0,s1,s2,s3,s4,s5,s6,s7,c0,c1
dup v24.2d, x\m0
eor3 v24.16b, v24.16b, v\b0\().16b, v\c0\().16b
dup v25.2d, x\m1
eor3 v25.16b, v25.16b, v\b1\().16b, v\c1\().16b
dup v26.2d, x\m8
eor v26.16b, v26.16b, v\b2\().16b
dup v27.2d, x\m9
eor v27.16b, v27.16b, v\b3\().16b
ld1r {v28.2d}, [x25], #8
eor v24.16b, v24.16b, v28.16b
#if PQF_PAIR_WORDS == 4
eor v28.16b, v\s2\().16b, v\s3\().16b
rotate_xor 29, \s0, 24, 7
rotate_xor 31, 28, 27, 20
add v\s0\().2d, v29.2d, v31.2d
rotate_xor 29, \s1, 25, 31
rotate_xor 31, 28, 26, 56
add v\s1\().2d, v29.2d, v31.2d
#else
eor3 v28.16b, v\s4\().16b, v\s5\().16b, v\s6\().16b
eor v28.16b, v28.16b, v\s7\().16b
rotate_xor 29, \s0, 24, 18
rotate_xor 31, 28, \b7, 21
add v\s0\().2d, v29.2d, v31.2d
rotate_xor 29, \s1, 25, 33
rotate_xor 31, 28, \b6, 16
add v\s1\().2d, v29.2d, v31.2d
rotate_xor 29, \s2, 26, 47
rotate_xor 31, 28, \b5, 20
add v\s2\().2d, v29.2d, v31.2d
rotate_xor 29, \s3, 27, 60
rotate_xor 31, 28, \b4, 49
add v\s3\().2d, v29.2d, v31.2d
#endif
eor x0, x\m10, x\m11
ror x1, x\m8, #35
ror x2, x0, #58
add x1, x1, x2
ror x2, x\m9, #1
ror x0, x0, #52
add x2, x2, x0
eor x0, x\m2, x\m3
ror x3, x\m0, #50
ror x4, x0, #45
add x3, x3, x4
ror x4, x\m1, #21
ror x0, x0, #36
add x4, x4, x0
mov x\m8, x1
mov x\m9, x2
mov x\m0, x3
mov x\m1, x4
#if PQF_PAIR_WORDS == 4
rotate_xor 28, \b0, 9, 27
#else
rotate_xor 28, \b0, 9, 47
#endif
eor v\b0\().16b, v28.16b, v\b1\().16b
/* Next invocation swaps roles: [c0,c1] -> [c1,ROL(c0,2)]. */
rotate_xor \c0, \c0, 9, 2
.endm

mov x26, #8
Lcuishen_resident:
#if PQF_PAIR_WORDS == 4
round_step 6,7,8,9,14,15,16,17,0,1,2,3,0,0,0,0,16,17,18,19,0,0,0,0,30,8
round_step 12,13,14,15,21,22,6,7,1,2,3,0,0,0,0,0,18,19,16,17,0,0,0,0,8,30
round_step 19,20,21,22,10,11,12,13,2,3,0,1,0,0,0,0,16,17,18,19,0,0,0,0,30,8
round_step 8,9,10,11,16,17,19,20,3,0,1,2,0,0,0,0,18,19,16,17,0,0,0,0,8,30
round_step 14,15,16,17,6,7,8,9,0,1,2,3,0,0,0,0,16,17,18,19,0,0,0,0,30,8
round_step 21,22,6,7,12,13,14,15,1,2,3,0,0,0,0,0,18,19,16,17,0,0,0,0,8,30
round_step 10,11,12,13,19,20,21,22,2,3,0,1,0,0,0,0,16,17,18,19,0,0,0,0,30,8
round_step 16,17,19,20,8,9,10,11,3,0,1,2,0,0,0,0,18,19,16,17,0,0,0,0,8,30
#else
round_step 6,7,8,9,14,15,16,17,0,1,2,3,4,5,6,7,16,17,18,19,20,21,22,23,30,8
round_step 12,13,14,15,21,22,6,7,1,2,3,4,5,6,7,0,20,21,22,23,16,17,18,19,8,30
round_step 19,20,21,22,10,11,12,13,2,3,4,5,6,7,0,1,16,17,18,19,20,21,22,23,30,8
round_step 8,9,10,11,16,17,19,20,3,4,5,6,7,0,1,2,20,21,22,23,16,17,18,19,8,30
round_step 14,15,16,17,6,7,8,9,4,5,6,7,0,1,2,3,16,17,18,19,20,21,22,23,30,8
round_step 21,22,6,7,12,13,14,15,5,6,7,0,1,2,3,4,20,21,22,23,16,17,18,19,8,30
round_step 10,11,12,13,19,20,21,22,6,7,0,1,2,3,4,5,16,17,18,19,20,21,22,23,30,8
round_step 16,17,19,20,8,9,10,11,7,0,1,2,3,4,5,6,20,21,22,23,16,17,18,19,8,30
#endif
subs x26, x26, #1
b.ne Lcuishen_resident

.macro store_lane s, offset
st1 {v\s\().d}[0], [x27], #8
st1 {v\s\().d}[1], [x28], #8
.endm
store_lane 16, 0
store_lane 17, 8
store_lane 18, 16
store_lane 19, 24
#if PQF_PAIR_WORDS == 8
store_lane 20, 32
store_lane 21, 40
store_lane 22, 48
store_lane 23, 56
#endif
ldp x19, x20, [sp, #0]
ldp x21, x22, [sp, #16]
ldp x23, x24, [sp, #32]
ldp x25, x26, [sp, #48]
ldp x27, x28, [sp, #64]
ldp d8, d9, [sp, #80]
add sp, sp, #96
ret
