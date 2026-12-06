.text
.p2align 4
.globl _pqf_qctm_row
_pqf_qctm_row:
cmp x2, #4
b.lo Ltail
Lrows:
ldp w8, w9, [x1]
ldp w10, w11, [x1, #8]
ldr w12, [x5, w8, uxtw #2]
ldr w13, [x5, w9, uxtw #2]
ldr w14, [x5, w10, uxtw #2]
ldr w15, [x5, w11, uxtw #2]
add w12, w12, w3
lsr w16, w12, w7
and w12, w12, w6
add w12, w12, w16
add w13, w13, w3
lsr w16, w13, w7
and w13, w13, w6
add w13, w13, w16
add w14, w14, w3
lsr w16, w14, w7
and w14, w14, w6
add w14, w14, w16
add w15, w15, w3
lsr w16, w15, w7
and w15, w15, w6
add w15, w15, w16
ldr w12, [x4, w12, uxtw #2]
ldr w13, [x4, w13, uxtw #2]
ldr w14, [x4, w14, uxtw #2]
ldr w15, [x4, w15, uxtw #2]
cmp w8, #0
csel w12, wzr, w12, eq
cmp w9, #0
csel w13, wzr, w13, eq
cmp w10, #0
csel w14, wzr, w14, eq
cmp w11, #0
csel w15, wzr, w15, eq
fmov s1, w12
mov v1.s[1], w13
mov v1.s[2], w14
mov v1.s[3], w15
ldr q0, [x0]
eor v0.16b, v0.16b, v1.16b
str q0, [x0], #16
add x1, x1, #16
sub x2, x2, #4
cmp x2, #4
b.hs Lrows
Ltail:
cbz x2, Lend
ldr w8, [x1], #4
ldr w12, [x5, w8, uxtw #2]
add w12, w12, w3
lsr w16, w12, w7
and w12, w12, w6
add w12, w12, w16
ldr w12, [x4, w12, uxtw #2]
cmp w8, #0
csel w12, wzr, w12, eq
ldr w16, [x0]
eor w16, w16, w12
str w16, [x0], #4
subs x2, x2, #1
b.ne Ltail
Lend:
ret
