#ifdef __APPLE__
#define F _pqf_wchain_fused
#else
#define F pqf_wchain_fused
#endif
.text
.p2align 4
.globl F
F:
sub sp, sp, #208
stp x19, x20, [sp, #144]
stp x21, x22, [sp, #160]
stp x23, x24, [sp, #176]
stp x0, x1, [sp, #192]
ldr x22, [x2, #0]
rev x22, x22
str x22, [sp, #0]
ldr x22, [x2, #8]
rev x22, x22
str x22, [sp, #8]
ldr x22, [x2, #16]
rev x22, x22
str x22, [sp, #16]
ldr x22, [x2, #24]
rev x22, x22
str x22, [sp, #24]
ldr x22, [x2, #32]
rev x22, x22
str x22, [sp, #32]
ldr x22, [x2, #40]
rev x22, x22
str x22, [sp, #40]
ldr x22, [x2, #48]
rev x22, x22
str x22, [sp, #48]
ldr x22, [x2, #56]
rev x22, x22
str x22, [sp, #56]
ldr x22, [x2, #64]
rev x22, x22
str x22, [sp, #64]
ldr x22, [x2, #72]
rev x22, x22
str x22, [sp, #72]
ldr x22, [x2, #80]
rev x22, x22
str x22, [sp, #80]
ldr x22, [x2, #88]
rev x22, x22
str x22, [sp, #88]
ldr x22, [x2, #96]
rev x22, x22
str x22, [sp, #96]
ldr x22, [x2, #104]
rev x22, x22
str x22, [sp, #104]
ldr x22, [x2, #112]
rev x22, x22
str x22, [sp, #112]
ldr x22, [x2, #120]
rev x22, x22
str x22, [sp, #120]
ldr x22, [x2, #128]
rev x22, x22
str x22, [sp, #128]
ldr x22, [x2, #136]
rev x22, x22
str x22, [sp, #136]
ldr x3, [x1, #0]
ldr x4, [x1, #8]
ldr x5, [x1, #16]
ldr x6, [x1, #24]
ldr x7, [x1, #32]
ldr x8, [x1, #40]
ldr x9, [x1, #48]
ldr x10, [x1, #56]
ldr x11, [x1, #64]
ldr x22, [sp, #0]
eor x3, x3, x22
ldr x22, [sp, #8]
eor x4, x4, x22
ldr x22, [sp, #16]
eor x5, x5, x22
ldr x22, [sp, #24]
eor x6, x6, x22
ldr x22, [sp, #32]
eor x7, x7, x22
ldr x22, [sp, #40]
eor x8, x8, x22
ldr x22, [sp, #48]
eor x9, x9, x22
ldr x22, [sp, #56]
eor x10, x10, x22
ldr x22, [sp, #64]
eor x11, x11, x22
mov x22, #9279
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x22, [sp, #72]
eor x3, x3, x22
ldr x22, [sp, #80]
eor x4, x4, x22
ldr x22, [sp, #88]
eor x5, x5, x22
ldr x22, [sp, #96]
eor x6, x6, x22
ldr x22, [sp, #104]
eor x7, x7, x22
ldr x22, [sp, #112]
eor x8, x8, x22
ldr x22, [sp, #120]
eor x9, x9, x22
ldr x22, [sp, #128]
eor x10, x10, x22
ldr x22, [sp, #136]
eor x11, x11, x22
mov x22, #27272
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #72]
ldr x13, [sp, #80]
ror x13, x13, #63
ldr x14, [sp, #88]
ror x14, x14, #54
ldr x15, [sp, #96]
ror x15, x15, #44
ldr x16, [sp, #104]
ror x16, x16, #39
ldr x17, [sp, #112]
ror x17, x17, #32
ldr x19, [sp, #120]
ror x19, x19, #23
ldr x20, [sp, #128]
ror x20, x20, #18
ldr x21, [sp, #136]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #0]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #0]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #8]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #8]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #16]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #16]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #24]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #24]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #32]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #32]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #40]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #40]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #48]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #48]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #56]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #56]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #64]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #64]
mov x22, #34211
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #0]
ldr x13, [sp, #8]
ror x13, x13, #63
ldr x14, [sp, #16]
ror x14, x14, #54
ldr x15, [sp, #24]
ror x15, x15, #44
ldr x16, [sp, #32]
ror x16, x16, #39
ldr x17, [sp, #40]
ror x17, x17, #32
ldr x19, [sp, #48]
ror x19, x19, #23
ldr x20, [sp, #56]
ror x20, x20, #18
ldr x21, [sp, #64]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #72]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #72]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #80]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #80]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #88]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #88]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #96]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #96]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #104]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #104]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #112]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #112]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #120]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #120]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #128]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #128]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #136]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #136]
mov x22, #2259
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #72]
ldr x13, [sp, #80]
ror x13, x13, #63
ldr x14, [sp, #88]
ror x14, x14, #54
ldr x15, [sp, #96]
ror x15, x15, #44
ldr x16, [sp, #104]
ror x16, x16, #39
ldr x17, [sp, #112]
ror x17, x17, #32
ldr x19, [sp, #120]
ror x19, x19, #23
ldr x20, [sp, #128]
ror x20, x20, #18
ldr x21, [sp, #136]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #0]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #0]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #8]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #8]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #16]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #16]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #24]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #24]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #32]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #32]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #40]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #40]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #48]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #48]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #56]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #56]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #64]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #64]
mov x22, #4889
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #0]
ldr x13, [sp, #8]
ror x13, x13, #63
ldr x14, [sp, #16]
ror x14, x14, #54
ldr x15, [sp, #24]
ror x15, x15, #44
ldr x16, [sp, #32]
ror x16, x16, #39
ldr x17, [sp, #40]
ror x17, x17, #32
ldr x19, [sp, #48]
ror x19, x19, #23
ldr x20, [sp, #56]
ror x20, x20, #18
ldr x21, [sp, #64]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #72]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #72]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #80]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #80]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #88]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #88]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #96]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #96]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #104]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #104]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #112]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #112]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #120]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #120]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #128]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #128]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #136]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #136]
mov x22, #35374
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #72]
ldr x13, [sp, #80]
ror x13, x13, #63
ldr x14, [sp, #88]
ror x14, x14, #54
ldr x15, [sp, #96]
ror x15, x15, #44
ldr x16, [sp, #104]
ror x16, x16, #39
ldr x17, [sp, #112]
ror x17, x17, #32
ldr x19, [sp, #120]
ror x19, x19, #23
ldr x20, [sp, #128]
ror x20, x20, #18
ldr x21, [sp, #136]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #0]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #0]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #8]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #8]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #16]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #16]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #24]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #24]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #32]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #32]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #40]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #40]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #48]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #48]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #56]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #56]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #64]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #64]
mov x22, #880
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #0]
ldr x13, [sp, #8]
ror x13, x13, #63
ldr x14, [sp, #16]
ror x14, x14, #54
ldr x15, [sp, #24]
ror x15, x15, #44
ldr x16, [sp, #32]
ror x16, x16, #39
ldr x17, [sp, #40]
ror x17, x17, #32
ldr x19, [sp, #48]
ror x19, x19, #23
ldr x20, [sp, #56]
ror x20, x20, #18
ldr x21, [sp, #64]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #72]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #72]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #80]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #80]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #88]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #88]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #96]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #96]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #104]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #104]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #112]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #112]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #120]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #120]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #128]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #128]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #136]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #136]
mov x22, #29508
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #72]
ldr x13, [sp, #80]
ror x13, x13, #63
ldr x14, [sp, #88]
ror x14, x14, #54
ldr x15, [sp, #96]
ror x15, x15, #44
ldr x16, [sp, #104]
ror x16, x16, #39
ldr x17, [sp, #112]
ror x17, x17, #32
ldr x19, [sp, #120]
ror x19, x19, #23
ldr x20, [sp, #128]
ror x20, x20, #18
ldr x21, [sp, #136]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #0]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #0]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #8]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #8]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #16]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #16]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #24]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #24]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #32]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #32]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #40]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #40]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #48]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #48]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #56]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #56]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #64]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #64]
mov x22, #41993
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #0]
ldr x13, [sp, #8]
ror x13, x13, #63
ldr x14, [sp, #16]
ror x14, x14, #54
ldr x15, [sp, #24]
ror x15, x15, #44
ldr x16, [sp, #32]
ror x16, x16, #39
ldr x17, [sp, #40]
ror x17, x17, #32
ldr x19, [sp, #48]
ror x19, x19, #23
ldr x20, [sp, #56]
ror x20, x20, #18
ldr x21, [sp, #64]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #72]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #72]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #80]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #80]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #88]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #88]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #96]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #96]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #104]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #104]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #112]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #112]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #120]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #120]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #128]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #128]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #136]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #136]
mov x22, #14370
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #72]
ldr x13, [sp, #80]
ror x13, x13, #63
ldr x14, [sp, #88]
ror x14, x14, #54
ldr x15, [sp, #96]
ror x15, x15, #44
ldr x16, [sp, #104]
ror x16, x16, #39
ldr x17, [sp, #112]
ror x17, x17, #32
ldr x19, [sp, #120]
ror x19, x19, #23
ldr x20, [sp, #128]
ror x20, x20, #18
ldr x21, [sp, #136]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #0]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #0]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #8]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #8]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #16]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #16]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #24]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #24]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #32]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #32]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #40]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #40]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #48]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #48]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #56]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #56]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #64]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #64]
mov x22, #10655
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #0]
ldr x13, [sp, #8]
ror x13, x13, #63
ldr x14, [sp, #16]
ror x14, x14, #54
ldr x15, [sp, #24]
ror x15, x15, #44
ldr x16, [sp, #32]
ror x16, x16, #39
ldr x17, [sp, #40]
ror x17, x17, #32
ldr x19, [sp, #48]
ror x19, x19, #23
ldr x20, [sp, #56]
ror x20, x20, #18
ldr x21, [sp, #64]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #72]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #72]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #80]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #80]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #88]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #88]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #96]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #96]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #104]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #104]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #112]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #112]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #120]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #120]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #128]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #128]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #136]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #136]
mov x22, #12752
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #72]
ldr x13, [sp, #80]
ror x13, x13, #63
ldr x14, [sp, #88]
ror x14, x14, #54
ldr x15, [sp, #96]
ror x15, x15, #44
ldr x16, [sp, #104]
ror x16, x16, #39
ldr x17, [sp, #112]
ror x17, x17, #32
ldr x19, [sp, #120]
ror x19, x19, #23
ldr x20, [sp, #128]
ror x20, x20, #18
ldr x21, [sp, #136]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #0]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #0]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #8]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #8]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #16]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #16]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #24]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #24]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #32]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #32]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #40]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #40]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #48]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #48]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #56]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #56]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #64]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #64]
mov x22, #2094
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #0]
ldr x13, [sp, #8]
ror x13, x13, #63
ldr x14, [sp, #16]
ror x14, x14, #54
ldr x15, [sp, #24]
ror x15, x15, #44
ldr x16, [sp, #32]
ror x16, x16, #39
ldr x17, [sp, #40]
ror x17, x17, #32
ldr x19, [sp, #48]
ror x19, x19, #23
ldr x20, [sp, #56]
ror x20, x20, #18
ldr x21, [sp, #64]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #72]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #72]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #80]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #80]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #88]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #88]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #96]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #96]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #104]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #104]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #112]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #112]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #120]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #120]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #128]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #128]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #136]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #136]
mov x22, #64152
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #72]
ldr x13, [sp, #80]
ror x13, x13, #63
ldr x14, [sp, #88]
ror x14, x14, #54
ldr x15, [sp, #96]
ror x15, x15, #44
ldr x16, [sp, #104]
ror x16, x16, #39
ldr x17, [sp, #112]
ror x17, x17, #32
ldr x19, [sp, #120]
ror x19, x19, #23
ldr x20, [sp, #128]
ror x20, x20, #18
ldr x21, [sp, #136]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #0]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #0]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #8]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #8]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #16]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #16]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #24]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #24]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #32]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #32]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #40]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #40]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #48]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #48]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #56]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #56]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #64]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #64]
mov x22, #60494
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #0]
ldr x13, [sp, #8]
ror x13, x13, #63
ldr x14, [sp, #16]
ror x14, x14, #54
ldr x15, [sp, #24]
ror x15, x15, #44
ldr x16, [sp, #32]
ror x16, x16, #39
ldr x17, [sp, #40]
ror x17, x17, #32
ldr x19, [sp, #48]
ror x19, x19, #23
ldr x20, [sp, #56]
ror x20, x20, #18
ldr x21, [sp, #64]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #72]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #72]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #80]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #80]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #88]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #88]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #96]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #96]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #104]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #104]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #112]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #112]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #120]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #120]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #128]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #128]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #136]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #136]
mov x22, #27785
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #72]
ldr x13, [sp, #80]
ror x13, x13, #63
ldr x14, [sp, #88]
ror x14, x14, #54
ldr x15, [sp, #96]
ror x15, x15, #44
ldr x16, [sp, #104]
ror x16, x16, #39
ldr x17, [sp, #112]
ror x17, x17, #32
ldr x19, [sp, #120]
ror x19, x19, #23
ldr x20, [sp, #128]
ror x20, x20, #18
ldr x21, [sp, #136]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #0]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #0]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #8]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #8]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #16]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #16]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #24]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #24]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #32]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #32]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #40]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #40]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #48]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #48]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #56]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #56]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #64]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #64]
mov x22, #17704
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #0]
ldr x13, [sp, #8]
ror x13, x13, #63
ldr x14, [sp, #16]
ror x14, x14, #54
ldr x15, [sp, #24]
ror x15, x15, #44
ldr x16, [sp, #32]
ror x16, x16, #39
ldr x17, [sp, #40]
ror x17, x17, #32
ldr x19, [sp, #48]
ror x19, x19, #23
ldr x20, [sp, #56]
ror x20, x20, #18
ldr x21, [sp, #64]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #72]
eor x22, x22, x23
eor x3, x3, x22
str x22, [sp, #72]
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #80]
eor x22, x22, x23
eor x4, x4, x22
str x22, [sp, #80]
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #88]
eor x22, x22, x23
eor x5, x5, x22
str x22, [sp, #88]
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #96]
eor x22, x22, x23
eor x6, x6, x22
str x22, [sp, #96]
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #104]
eor x22, x22, x23
eor x7, x7, x22
str x22, [sp, #104]
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #112]
eor x22, x22, x23
eor x8, x8, x22
str x22, [sp, #112]
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #120]
eor x22, x22, x23
eor x9, x9, x22
str x22, [sp, #120]
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #128]
eor x22, x22, x23
eor x10, x10, x22
str x22, [sp, #128]
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #136]
eor x22, x22, x23
eor x11, x11, x22
str x22, [sp, #136]
mov x22, #8678
eor x3, x3, x22, lsl #0
eor x4, x4, x22, lsl #1
eor x5, x5, x22, lsl #2
eor x6, x6, x22, lsl #3
eor x7, x7, x22, lsl #4
eor x8, x8, x22, lsl #5
eor x9, x9, x22, lsl #6
eor x10, x10, x22, lsl #7
eor x11, x11, x22, lsl #8
orn x12, x4, x5
eor x12, x12, x3
orn x13, x5, x6
eor x13, x13, x4
orn x14, x6, x7
eor x14, x14, x5
orn x15, x7, x8
eor x15, x15, x6
orn x16, x8, x9
eor x16, x16, x7
orn x17, x9, x10
eor x17, x17, x8
orn x19, x10, x11
eor x19, x19, x9
orn x20, x11, x3
eor x20, x20, x10
orn x21, x3, x4
eor x21, x21, x11
ror x3, x12, #59
eor x3, x3, x16, ror #42
eor x3, x3, x21, ror #61
eor x3, x3, x15, ror #36
eor x3, x3, x13, ror #37
ror x4, x16, #25
eor x4, x4, x21, ror #5
eor x4, x4, x15, ror #19
eor x4, x4, x20, ror #61
eor x4, x4, x17, ror #55
ror x5, x21, #10
eor x5, x5, x15, ror #58
eor x5, x5, x20, ror #44
eor x5, x5, x14, ror #56
eor x5, x5, x12, ror #16
mov x6, x15
eor x6, x6, x20, ror #7
eor x6, x6, x14, ror #9
eor x6, x6, x19, ror #18
eor x6, x6, x16, ror #36
ror x7, x20, #3
eor x7, x7, x14, ror #26
eor x7, x7, x19, ror #0
eor x7, x7, x13, ror #20
eor x7, x7, x21, ror #12
ror x8, x14, #35
eor x8, x8, x19, ror #54
eor x8, x8, x13, ror #27
eor x8, x8, x17, ror #45
eor x8, x8, x15, ror #57
ror x9, x19, #8
eor x9, x9, x13, ror #59
eor x9, x9, x17, ror #14
eor x9, x9, x12, ror #37
eor x9, x9, x20, ror #51
ror x10, x13, #24
eor x10, x10, x17, ror #54
eor x10, x10, x12, ror #53
eor x10, x10, x16, ror #10
eor x10, x10, x14, ror #50
ror x11, x17, #61
eor x11, x11, x12, ror #26
eor x11, x11, x16, ror #28
eor x11, x11, x21, ror #47
eor x11, x11, x19, ror #51
ldr x12, [sp, #72]
ldr x13, [sp, #80]
ror x13, x13, #63
ldr x14, [sp, #88]
ror x14, x14, #54
ldr x15, [sp, #96]
ror x15, x15, #44
ldr x16, [sp, #104]
ror x16, x16, #39
ldr x17, [sp, #112]
ror x17, x17, #32
ldr x19, [sp, #120]
ror x19, x19, #23
ldr x20, [sp, #128]
ror x20, x20, #18
ldr x21, [sp, #136]
ror x21, x21, #14
orn x22, x13, x14
eor x22, x22, x12
ldr x23, [sp, #0]
eor x22, x22, x23
eor x3, x3, x22
orn x22, x14, x15
eor x22, x22, x13
ldr x23, [sp, #8]
eor x22, x22, x23
eor x4, x4, x22
orn x22, x15, x16
eor x22, x22, x14
ldr x23, [sp, #16]
eor x22, x22, x23
eor x5, x5, x22
orn x22, x16, x17
eor x22, x22, x15
ldr x23, [sp, #24]
eor x22, x22, x23
eor x6, x6, x22
orn x22, x17, x19
eor x22, x22, x16
ldr x23, [sp, #32]
eor x22, x22, x23
eor x7, x7, x22
orn x22, x19, x20
eor x22, x22, x17
ldr x23, [sp, #40]
eor x22, x22, x23
eor x8, x8, x22
orn x22, x20, x21
eor x22, x22, x19
ldr x23, [sp, #48]
eor x22, x22, x23
eor x9, x9, x22
orn x22, x21, x12
eor x22, x22, x20
ldr x23, [sp, #56]
eor x22, x22, x23
eor x10, x10, x22
orn x22, x12, x13
eor x22, x22, x21
ldr x23, [sp, #64]
eor x22, x22, x23
eor x11, x11, x22
ldp x0, x1, [sp, #192]
ldr x22, [x1, #0]
eor x3, x3, x22
ldr x22, [x1, #8]
eor x4, x4, x22
ldr x22, [x1, #16]
eor x5, x5, x22
ldr x22, [x1, #24]
eor x6, x6, x22
ldr x22, [x1, #32]
eor x7, x7, x22
ldr x22, [x1, #40]
eor x8, x8, x22
ldr x22, [x1, #48]
eor x9, x9, x22
ldr x22, [x1, #56]
eor x10, x10, x22
ldr x22, [x1, #64]
eor x11, x11, x22
str x3, [x0, #0]
str x4, [x0, #8]
str x5, [x0, #16]
str x6, [x0, #24]
str x7, [x0, #32]
str x8, [x0, #40]
str x9, [x0, #48]
str x10, [x0, #56]
str x11, [x0, #64]
ldp x19, x20, [sp, #144]
ldp x21, x22, [sp, #160]
ldp x23, x24, [sp, #176]
add sp, sp, #208
ret
