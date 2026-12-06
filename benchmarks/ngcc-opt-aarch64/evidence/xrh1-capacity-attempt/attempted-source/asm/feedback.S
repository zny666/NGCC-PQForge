/* Save only feedback capacity; unchanged XRH1280 round body. */
#ifdef __APPLE__
#define F(n) _pqf_xrh1_feedback_##n
#define PERM _XRH1280
#else
#define F(n) pqf_xrh1_feedback_##n
#define PERM XRH1280
#endif
.text
.p2align 4
.globl F(512)
F(512):
sub sp, sp, #96
stp x19, x30, [sp, #80]
mov x19, x0
ldp x9, x10, [x19, #88]
stp x9, x10, [sp, #0]
ldp x9, x10, [x19, #104]
stp x9, x10, [sp, #16]
ldp x9, x10, [x19, #120]
stp x9, x10, [sp, #32]
ldp x9, x10, [x19, #136]
stp x9, x10, [sp, #48]
ldr x9, [x19, #152]
str x9, [sp, #64]
mov w0, #0
mov w1, #9
mov x2, x19
bl PERM
ldp x9, x10, [x19, #88]
ldp x11, x12, [sp, #0]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #88]
ldp x9, x10, [x19, #104]
ldp x11, x12, [sp, #16]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #104]
ldp x9, x10, [x19, #120]
ldp x11, x12, [sp, #32]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #120]
ldp x9, x10, [x19, #136]
ldp x11, x12, [sp, #48]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #136]
ldr x9, [x19, #152]
ldr x10, [sp, #64]
eor x9, x9, x10
str x9, [x19, #152]
mov w0, #9
mov w1, #18
mov x2, x19
bl PERM
ldp x19, x30, [sp, #80]
add sp, sp, #96
ret
.globl F(768)
F(768):
sub sp, sp, #128
stp x19, x30, [sp, #112]
mov x19, x0
ldp x9, x10, [x19, #56]
stp x9, x10, [sp, #0]
ldp x9, x10, [x19, #72]
stp x9, x10, [sp, #16]
ldp x9, x10, [x19, #88]
stp x9, x10, [sp, #32]
ldp x9, x10, [x19, #104]
stp x9, x10, [sp, #48]
ldp x9, x10, [x19, #120]
stp x9, x10, [sp, #64]
ldp x9, x10, [x19, #136]
stp x9, x10, [sp, #80]
ldr x9, [x19, #152]
str x9, [sp, #96]
mov w0, #0
mov w1, #9
mov x2, x19
bl PERM
ldp x9, x10, [x19, #56]
ldp x11, x12, [sp, #0]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #56]
ldp x9, x10, [x19, #72]
ldp x11, x12, [sp, #16]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #72]
ldp x9, x10, [x19, #88]
ldp x11, x12, [sp, #32]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #88]
ldp x9, x10, [x19, #104]
ldp x11, x12, [sp, #48]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #104]
ldp x9, x10, [x19, #120]
ldp x11, x12, [sp, #64]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #120]
ldp x9, x10, [x19, #136]
ldp x11, x12, [sp, #80]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #136]
ldr x9, [x19, #152]
ldr x10, [sp, #96]
eor x9, x9, x10
str x9, [x19, #152]
mov w0, #9
mov w1, #18
mov x2, x19
bl PERM
ldp x19, x30, [sp, #112]
add sp, sp, #128
ret
.globl F(1024)
F(1024):
sub sp, sp, #160
stp x19, x30, [sp, #144]
mov x19, x0
ldp x9, x10, [x19, #24]
stp x9, x10, [sp, #0]
ldp x9, x10, [x19, #40]
stp x9, x10, [sp, #16]
ldp x9, x10, [x19, #56]
stp x9, x10, [sp, #32]
ldp x9, x10, [x19, #72]
stp x9, x10, [sp, #48]
ldp x9, x10, [x19, #88]
stp x9, x10, [sp, #64]
ldp x9, x10, [x19, #104]
stp x9, x10, [sp, #80]
ldp x9, x10, [x19, #120]
stp x9, x10, [sp, #96]
ldp x9, x10, [x19, #136]
stp x9, x10, [sp, #112]
ldr x9, [x19, #152]
str x9, [sp, #128]
mov w0, #0
mov w1, #9
mov x2, x19
bl PERM
ldp x9, x10, [x19, #24]
ldp x11, x12, [sp, #0]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #24]
ldp x9, x10, [x19, #40]
ldp x11, x12, [sp, #16]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #40]
ldp x9, x10, [x19, #56]
ldp x11, x12, [sp, #32]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #56]
ldp x9, x10, [x19, #72]
ldp x11, x12, [sp, #48]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #72]
ldp x9, x10, [x19, #88]
ldp x11, x12, [sp, #64]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #88]
ldp x9, x10, [x19, #104]
ldp x11, x12, [sp, #80]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #104]
ldp x9, x10, [x19, #120]
ldp x11, x12, [sp, #96]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #120]
ldp x9, x10, [x19, #136]
ldp x11, x12, [sp, #112]
eor x9, x9, x11
eor x10, x10, x12
stp x9, x10, [x19, #136]
ldr x9, [x19, #152]
ldr x10, [sp, #128]
eor x9, x9, x10
str x9, [x19, #152]
mov w0, #9
mov w1, #18
mov x2, x19
bl PERM
ldp x19, x30, [sp, #144]
add sp, sp, #160
ret
