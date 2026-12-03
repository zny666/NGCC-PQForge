#ifdef __APPLE__
#define FN _afs_lmds1600_s6
#else
#define FN afs_lmds1600_s6
#endif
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
sub sp, sp, #208
mov w2, #6
udiv w3, w1, w2
msub w1, w3, w2, w1
adr x2, Lafs_dispatch
ldr w3, [x2, w1, uxtw #2]
add x2, x2, w3, sxtw
br x2
.p2align 2
Lafs_dispatch:
.long Lafs_dir0-Lafs_dispatch
.long Lafs_dir1-Lafs_dispatch
.long Lafs_dir2-Lafs_dispatch
.long Lafs_dir3-Lafs_dispatch
.long Lafs_dir4-Lafs_dispatch
.long Lafs_dir5-Lafs_dispatch
Lafs_dir0:
ldr x1, [x0, #0]
ldr x2, [x0, #8]
ldr x3, [x0, #16]
ldr x4, [x0, #24]
ldr x5, [x0, #32]
ldr x6, [x0, #40]
ldr x7, [x0, #48]
ldr x8, [x0, #56]
ldr x9, [x0, #64]
ldr x10, [x0, #72]
ldr x11, [x0, #80]
ldr x12, [x0, #88]
ldr x13, [x0, #96]
ldr x14, [x0, #104]
ldr x15, [x0, #112]
ldr x16, [x0, #120]
ldr x17, [x0, #128]
ldr x19, [x0, #136]
ldr x20, [x0, #144]
ldr x21, [x0, #152]
ldr x22, [x0, #160]
ldr x23, [x0, #168]
ldr x24, [x0, #176]
ldr x25, [x0, #184]
ldr x26, [x0, #192]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x24
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #0]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x26
ror x27, x27, #1
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #8]
mov x27, x5
eor x27, x27, x6
eor x27, x27, x8
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x24
ror x27, x27, #3
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #16]
mov x27, x10
eor x27, x27, x11
eor x27, x27, x13
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x26
ror x27, x27, #7
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #24]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x19
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #19
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #32]
mov x27, x3
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x25
ror x27, x27, #5
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #128]
mov x27, x2
eor x27, x27, x4
eor x27, x27, x8
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x21
eor x27, x27, x23
ror x27, x27, #9
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #136]
mov x27, x2
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x9
eor x27, x27, x13
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #23
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #144]
mov x27, x5
eor x27, x27, x7
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x19
eor x27, x27, x22
eor x27, x27, x23
ror x27, x27, #11
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #152]
mov x27, x1
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x24
ror x27, x27, #24
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #120]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x3
eor x27, x27, x4
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x14
eor x27, x27, x19
eor x27, x27, x23
eor x27, x27, x26
ror x27, x27, #14
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #56]
mov x27, x1
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x20
eor x27, x27, x24
ror x27, x27, #6
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #64]
mov x27, x3
eor x27, x27, x7
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x23
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #25
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #72]
mov x27, x4
eor x27, x27, x8
eor x27, x27, x12
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x24
ror x27, x27, #8
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #40]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x9
eor x27, x27, x13
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x24
ror x27, x27, #21
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #48]
mov x27, x3
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x7
eor x27, x27, x13
eor x27, x27, x16
eor x27, x27, x20
eor x27, x27, x22
eor x27, x27, x23
ror x27, x27, #10
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #184]
mov x27, x1
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x19
eor x27, x27, x22
eor x27, x27, x25
ror x27, x27, #15
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #192]
mov x27, x1
eor x27, x27, x4
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x24
ror x27, x27, #29
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #160]
mov x27, x3
eor x27, x27, x6
eor x27, x27, x9
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x25
ror x27, x27, #37
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #168]
mov x27, x2
eor x27, x27, x8
eor x27, x27, x11
eor x27, x27, x14
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #34
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #176]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x4
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x12
eor x27, x27, x21
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #28
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #112]
mov x27, x5
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x9
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x17
eor x27, x27, x26
ror x27, x27, #33
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #80]
mov x27, x5
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x14
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x23
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #39
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #88]
mov x27, x2
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x20
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #43
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #96]
mov x27, x3
eor x27, x27, x4
eor x27, x27, x7
eor x27, x27, x15
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x25
ror x27, x27, #27
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #104]
b Lafs_store
Lafs_dir1:
ldr x1, [x0, #0]
ldr x2, [x0, #8]
ldr x3, [x0, #16]
ldr x4, [x0, #24]
ldr x5, [x0, #32]
ldr x6, [x0, #40]
ldr x7, [x0, #48]
ldr x8, [x0, #56]
ldr x9, [x0, #64]
ldr x10, [x0, #72]
ldr x11, [x0, #80]
ldr x12, [x0, #88]
ldr x13, [x0, #96]
ldr x14, [x0, #104]
ldr x15, [x0, #112]
ldr x16, [x0, #120]
ldr x17, [x0, #128]
ldr x19, [x0, #136]
ldr x20, [x0, #144]
ldr x21, [x0, #152]
ldr x22, [x0, #160]
ldr x23, [x0, #168]
ldr x24, [x0, #176]
ldr x25, [x0, #184]
ldr x26, [x0, #192]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x22
eor x27, x27, x25
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #0]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x11
eor x27, x27, x17
eor x27, x27, x23
eor x27, x27, x26
ror x27, x27, #1
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #40]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x12
eor x27, x27, x15
eor x27, x27, x19
eor x27, x27, x22
eor x27, x27, x24
eor x27, x27, x25
ror x27, x27, #3
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #80]
mov x27, x3
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x20
eor x27, x27, x23
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #7
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #120]
mov x27, x1
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x10
eor x27, x27, x14
eor x27, x27, x21
eor x27, x27, x24
eor x27, x27, x26
ror x27, x27, #19
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #160]
mov x27, x2
eor x27, x27, x5
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x24
ror x27, x27, #5
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #64]
mov x27, x3
eor x27, x27, x6
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x16
eor x27, x27, x23
eor x27, x27, x25
ror x27, x27, #9
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #104]
mov x27, x2
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x26
ror x27, x27, #23
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #144]
mov x27, x3
eor x27, x27, x5
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x10
eor x27, x27, x14
eor x27, x27, x19
eor x27, x27, x22
ror x27, x27, #11
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #184]
mov x27, x1
eor x27, x27, x4
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x15
eor x27, x27, x20
eor x27, x27, x23
ror x27, x27, #24
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #24]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x14
eor x27, x27, x16
eor x27, x27, x19
eor x27, x27, x26
ror x27, x27, #14
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #88]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x3
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x12
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x22
ror x27, x27, #6
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #128]
mov x27, x3
eor x27, x27, x4
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x21
eor x27, x27, x23
eor x27, x27, x26
ror x27, x27, #25
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #168]
mov x27, x4
eor x27, x27, x5
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x24
ror x27, x27, #8
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #8]
mov x27, x1
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x25
ror x27, x27, #21
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #48]
mov x27, x4
eor x27, x27, x5
eor x27, x27, x7
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x13
eor x27, x27, x16
eor x27, x27, x20
eor x27, x27, x22
ror x27, x27, #10
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #152]
mov x27, x1
eor x27, x27, x5
eor x27, x27, x8
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x23
ror x27, x27, #15
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #192]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x7
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x24
ror x27, x27, #29
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #32]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x5
eor x27, x27, x8
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x25
ror x27, x27, #37
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #72]
mov x27, x3
eor x27, x27, x4
eor x27, x27, x6
eor x27, x27, x9
eor x27, x27, x12
eor x27, x27, x19
eor x27, x27, x21
eor x27, x27, x26
ror x27, x27, #34
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #112]
mov x27, x1
eor x27, x27, x6
eor x27, x27, x8
eor x27, x27, x12
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #28
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #176]
mov x27, x2
eor x27, x27, x7
eor x27, x27, x9
eor x27, x27, x13
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x22
eor x27, x27, x26
ror x27, x27, #33
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #16]
mov x27, x3
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #39
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #56]
mov x27, x4
eor x27, x27, x6
eor x27, x27, x13
eor x27, x27, x15
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x23
eor x27, x27, x24
eor x27, x27, x26
ror x27, x27, #43
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #96]
mov x27, x5
eor x27, x27, x7
eor x27, x27, x11
eor x27, x27, x14
eor x27, x27, x16
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x24
eor x27, x27, x25
ror x27, x27, #27
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #136]
b Lafs_store
Lafs_dir2:
ldr x1, [x0, #0]
ldr x2, [x0, #8]
ldr x3, [x0, #16]
ldr x4, [x0, #24]
ldr x5, [x0, #32]
ldr x6, [x0, #40]
ldr x7, [x0, #48]
ldr x8, [x0, #56]
ldr x9, [x0, #64]
ldr x10, [x0, #72]
ldr x11, [x0, #80]
ldr x12, [x0, #88]
ldr x13, [x0, #96]
ldr x14, [x0, #104]
ldr x15, [x0, #112]
ldr x16, [x0, #120]
ldr x17, [x0, #128]
ldr x19, [x0, #136]
ldr x20, [x0, #144]
ldr x21, [x0, #152]
ldr x22, [x0, #160]
ldr x23, [x0, #168]
ldr x24, [x0, #176]
ldr x25, [x0, #184]
ldr x26, [x0, #192]
mov x27, x1
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x16
eor x27, x27, x22
eor x27, x27, x26
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #0]
mov x27, x2
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x19
eor x27, x27, x21
eor x27, x27, x23
ror x27, x27, #1
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #40]
mov x27, x3
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x22
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #3
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #80]
mov x27, x2
eor x27, x27, x5
eor x27, x27, x9
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #7
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #120]
mov x27, x1
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x8
eor x27, x27, x15
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x26
ror x27, x27, #19
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #160]
mov x27, x5
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x11
eor x27, x27, x15
eor x27, x27, x22
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #5
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #184]
mov x27, x2
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x16
eor x27, x27, x17
ror x27, x27, #9
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #24]
mov x27, x5
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x12
eor x27, x27, x15
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x23
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #23
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #64]
mov x27, x3
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x19
eor x27, x27, x22
eor x27, x27, x26
ror x27, x27, #11
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #104]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x25
ror x27, x27, #24
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #144]
mov x27, x1
eor x27, x27, x3
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x16
eor x27, x27, x21
ror x27, x27, #14
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #128]
mov x27, x1
eor x27, x27, x7
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x22
eor x27, x27, x23
ror x27, x27, #6
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #168]
mov x27, x2
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x15
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x24
eor x27, x27, x25
ror x27, x27, #25
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #8]
mov x27, x4
eor x27, x27, x5
eor x27, x27, x8
eor x27, x27, x10
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #8
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #48]
mov x27, x1
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x10
eor x27, x27, x14
eor x27, x27, x23
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #21
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #88]
mov x27, x5
eor x27, x27, x9
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x16
eor x27, x27, x20
eor x27, x27, x22
eor x27, x27, x24
eor x27, x27, x26
ror x27, x27, #10
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #112]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x4
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x23
eor x27, x27, x26
ror x27, x27, #15
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #152]
mov x27, x1
eor x27, x27, x3
eor x27, x27, x5
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x16
eor x27, x27, x20
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #29
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #192]
mov x27, x5
eor x27, x27, x7
eor x27, x27, x9
eor x27, x27, x11
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x19
eor x27, x27, x23
eor x27, x27, x26
ror x27, x27, #37
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #32]
mov x27, x3
eor x27, x27, x6
eor x27, x27, x13
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x25
ror x27, x27, #34
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #72]
mov x27, x1
eor x27, x27, x6
eor x27, x27, x10
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x21
eor x27, x27, x23
ror x27, x27, #28
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #56]
mov x27, x3
eor x27, x27, x7
eor x27, x27, x12
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x24
eor x27, x27, x25
ror x27, x27, #33
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #96]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x23
ror x27, x27, #39
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #136]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x6
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x15
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x24
ror x27, x27, #43
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #176]
mov x27, x4
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x26
ror x27, x27, #27
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #16]
b Lafs_store
Lafs_dir3:
ldr x1, [x0, #0]
ldr x2, [x0, #8]
ldr x3, [x0, #16]
ldr x4, [x0, #24]
ldr x5, [x0, #32]
ldr x6, [x0, #40]
ldr x7, [x0, #48]
ldr x8, [x0, #56]
ldr x9, [x0, #64]
ldr x10, [x0, #72]
ldr x11, [x0, #80]
ldr x12, [x0, #88]
ldr x13, [x0, #96]
ldr x14, [x0, #104]
ldr x15, [x0, #112]
ldr x16, [x0, #120]
ldr x17, [x0, #128]
ldr x19, [x0, #136]
ldr x20, [x0, #144]
ldr x21, [x0, #152]
ldr x22, [x0, #160]
ldr x23, [x0, #168]
ldr x24, [x0, #176]
ldr x25, [x0, #184]
ldr x26, [x0, #192]
mov x27, x1
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x12
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x22
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #0]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x24
ror x27, x27, #1
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #40]
mov x27, x3
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x9
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x19
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x24
ror x27, x27, #3
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #80]
mov x27, x4
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x21
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #7
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #120]
mov x27, x1
eor x27, x27, x6
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x15
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x26
ror x27, x27, #19
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #160]
mov x27, x10
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x19
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x26
ror x27, x27, #5
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #104]
mov x27, x4
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x16
eor x27, x27, x23
eor x27, x27, x24
eor x27, x27, x26
ror x27, x27, #9
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #144]
mov x27, x2
eor x27, x27, x6
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x26
ror x27, x27, #23
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #184]
mov x27, x3
eor x27, x27, x13
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x24
eor x27, x27, x26
ror x27, x27, #11
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #24]
mov x27, x1
eor x27, x27, x3
eor x27, x27, x5
eor x27, x27, x7
eor x27, x27, x9
eor x27, x27, x14
eor x27, x27, x25
ror x27, x27, #24
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #64]
mov x27, x1
eor x27, x27, x6
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x26
ror x27, x27, #14
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #168]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x3
eor x27, x27, x5
eor x27, x27, x12
eor x27, x27, x17
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x24
eor x27, x27, x25
ror x27, x27, #6
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #8]
mov x27, x3
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x24
eor x27, x27, x26
ror x27, x27, #25
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #48]
mov x27, x3
eor x27, x27, x5
eor x27, x27, x9
eor x27, x27, x14
eor x27, x27, x16
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x23
eor x27, x27, x26
ror x27, x27, #8
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #88]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x8
eor x27, x27, x14
eor x27, x27, x21
eor x27, x27, x26
ror x27, x27, #21
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #128]
mov x27, x8
eor x27, x27, x9
eor x27, x27, x11
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #10
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #72]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x3
eor x27, x27, x7
eor x27, x27, x10
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x23
ror x27, x27, #15
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #112]
mov x27, x1
eor x27, x27, x5
eor x27, x27, x9
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x21
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #29
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #152]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x4
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x21
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #37
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #192]
mov x27, x6
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x23
eor x27, x27, x24
ror x27, x27, #34
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #32]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x3
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x10
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x23
ror x27, x27, #28
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #136]
mov x27, x2
eor x27, x27, x8
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x22
ror x27, x27, #33
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #176]
mov x27, x2
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x7
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x15
eor x27, x27, x20
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #39
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #16]
mov x27, x5
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x15
eor x27, x27, x19
eor x27, x27, x25
ror x27, x27, #43
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #56]
mov x27, x4
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x25
ror x27, x27, #27
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #96]
b Lafs_store
Lafs_dir4:
ldr x1, [x0, #0]
ldr x2, [x0, #8]
ldr x3, [x0, #16]
ldr x4, [x0, #24]
ldr x5, [x0, #32]
ldr x6, [x0, #40]
ldr x7, [x0, #48]
ldr x8, [x0, #56]
ldr x9, [x0, #64]
ldr x10, [x0, #72]
ldr x11, [x0, #80]
ldr x12, [x0, #88]
ldr x13, [x0, #96]
ldr x14, [x0, #104]
ldr x15, [x0, #112]
ldr x16, [x0, #120]
ldr x17, [x0, #128]
ldr x19, [x0, #136]
ldr x20, [x0, #144]
ldr x21, [x0, #152]
ldr x22, [x0, #160]
ldr x23, [x0, #168]
ldr x24, [x0, #176]
ldr x25, [x0, #184]
ldr x26, [x0, #192]
mov x27, x1
eor x27, x27, x6
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x26
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #0]
mov x27, x6
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x17
eor x27, x27, x23
ror x27, x27, #1
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #40]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x4
eor x27, x27, x8
eor x27, x27, x13
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x22
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #3
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #80]
mov x27, x4
eor x27, x27, x8
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x25
ror x27, x27, #7
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #120]
mov x27, x1
eor x27, x27, x3
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x15
eor x27, x27, x21
eor x27, x27, x25
ror x27, x27, #19
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #160]
mov x27, x3
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x11
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x22
ror x27, x27, #5
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #24]
mov x27, x2
eor x27, x27, x6
eor x27, x27, x8
eor x27, x27, x12
eor x27, x27, x16
eor x27, x27, x20
eor x27, x27, x21
ror x27, x27, #9
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #64]
mov x27, x4
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x10
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x21
eor x27, x27, x23
eor x27, x27, x25
ror x27, x27, #23
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #104]
mov x27, x8
eor x27, x27, x9
eor x27, x27, x13
eor x27, x27, x15
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x24
ror x27, x27, #11
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #144]
mov x27, x1
eor x27, x27, x4
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #24
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #184]
mov x27, x1
eor x27, x27, x6
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x23
eor x27, x27, x24
ror x27, x27, #14
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #8]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x17
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x26
ror x27, x27, #6
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #48]
mov x27, x4
eor x27, x27, x5
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x19
eor x27, x27, x21
eor x27, x27, x23
eor x27, x27, x25
ror x27, x27, #25
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #88]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x4
eor x27, x27, x9
eor x27, x27, x13
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x21
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #8
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #128]
mov x27, x1
eor x27, x27, x4
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x15
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x26
ror x27, x27, #21
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #168]
mov x27, x11
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x19
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x25
ror x27, x27, #10
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #32]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x5
eor x27, x27, x7
eor x27, x27, x9
eor x27, x27, x12
eor x27, x27, x13
eor x27, x27, x15
ror x27, x27, #15
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #72]
mov x27, x1
eor x27, x27, x3
eor x27, x27, x4
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x23
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #29
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #112]
mov x27, x5
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x11
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x21
ror x27, x27, #37
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #152]
mov x27, x2
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x8
eor x27, x27, x10
eor x27, x27, x24
eor x27, x27, x25
ror x27, x27, #34
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #192]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x16
eor x27, x27, x20
eor x27, x27, x26
ror x27, x27, #28
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #16]
mov x27, x4
eor x27, x27, x7
eor x27, x27, x10
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x24
ror x27, x27, #33
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #56]
mov x27, x2
eor x27, x27, x5
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x24
eor x27, x27, x26
ror x27, x27, #39
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #96]
mov x27, x3
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x19
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #43
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #136]
mov x27, x3
eor x27, x27, x5
eor x27, x27, x9
eor x27, x27, x11
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x20
eor x27, x27, x23
ror x27, x27, #27
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #176]
b Lafs_store
Lafs_dir5:
ldr x1, [x0, #0]
ldr x2, [x0, #8]
ldr x3, [x0, #16]
ldr x4, [x0, #24]
ldr x5, [x0, #32]
ldr x6, [x0, #40]
ldr x7, [x0, #48]
ldr x8, [x0, #56]
ldr x9, [x0, #64]
ldr x10, [x0, #72]
ldr x11, [x0, #80]
ldr x12, [x0, #88]
ldr x13, [x0, #96]
ldr x14, [x0, #104]
ldr x15, [x0, #112]
ldr x16, [x0, #120]
ldr x17, [x0, #128]
ldr x19, [x0, #136]
ldr x20, [x0, #144]
ldr x21, [x0, #152]
ldr x22, [x0, #160]
ldr x23, [x0, #168]
ldr x24, [x0, #176]
ldr x25, [x0, #184]
ldr x26, [x0, #192]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x6
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x16
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x23
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #0]
mov x27, x2
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x23
eor x27, x27, x24
ror x27, x27, #1
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #40]
mov x27, x7
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x24
ror x27, x27, #3
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #80]
mov x27, x3
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x20
ror x27, x27, #7
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #120]
mov x27, x1
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #19
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #160]
mov x27, x10
eor x27, x27, x11
eor x27, x27, x13
eor x27, x27, x15
eor x27, x27, x20
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x26
ror x27, x27, #5
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #144]
mov x27, x6
eor x27, x27, x7
eor x27, x27, x9
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x17
eor x27, x27, x19
ror x27, x27, #9
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #184]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x20
eor x27, x27, x23
eor x27, x27, x26
ror x27, x27, #23
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #24]
mov x27, x2
eor x27, x27, x8
eor x27, x27, x10
eor x27, x27, x15
eor x27, x27, x19
eor x27, x27, x22
eor x27, x27, x24
eor x27, x27, x25
ror x27, x27, #11
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #64]
mov x27, x1
eor x27, x27, x4
eor x27, x27, x14
eor x27, x27, x17
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x24
ror x27, x27, #24
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #104]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x8
eor x27, x27, x11
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x23
eor x27, x27, x25
ror x27, x27, #14
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #48]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x4
eor x27, x27, x7
eor x27, x27, x12
eor x27, x27, x19
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x23
eor x27, x27, x24
ror x27, x27, #6
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #88]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x5
eor x27, x27, x11
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #25
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #128]
mov x27, x7
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x24
eor x27, x27, x25
ror x27, x27, #8
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #168]
mov x27, x1
eor x27, x27, x3
eor x27, x27, x6
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x15
eor x27, x27, x20
eor x27, x27, x21
ror x27, x27, #21
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #8]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x4
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x22
ror x27, x27, #10
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #192]
mov x27, x1
eor x27, x27, x7
eor x27, x27, x10
eor x27, x27, x12
eor x27, x27, x17
eor x27, x27, x24
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #15
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #32]
mov x27, x1
eor x27, x27, x2
eor x27, x27, x4
eor x27, x27, x8
eor x27, x27, x10
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x15
eor x27, x27, x16
eor x27, x27, x20
eor x27, x27, x21
eor x27, x27, x23
ror x27, x27, #29
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #72]
mov x27, x4
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x12
eor x27, x27, x15
eor x27, x27, x19
eor x27, x27, x23
eor x27, x27, x24
eor x27, x27, x26
ror x27, x27, #37
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #112]
mov x27, x5
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x14
eor x27, x27, x19
eor x27, x27, x20
eor x27, x27, x26
ror x27, x27, #34
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #152]
mov x27, x1
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x7
eor x27, x27, x9
eor x27, x27, x12
eor x27, x27, x16
eor x27, x27, x21
eor x27, x27, x24
eor x27, x27, x26
ror x27, x27, #28
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #96]
mov x27, x2
eor x27, x27, x3
eor x27, x27, x5
eor x27, x27, x8
eor x27, x27, x12
eor x27, x27, x20
eor x27, x27, x22
eor x27, x27, x23
ror x27, x27, #33
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #136]
mov x27, x4
eor x27, x27, x5
eor x27, x27, x7
eor x27, x27, x8
eor x27, x27, x9
eor x27, x27, x12
eor x27, x27, x15
eor x27, x27, x17
eor x27, x27, x19
eor x27, x27, x21
eor x27, x27, x22
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #39
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #176]
mov x27, x3
eor x27, x27, x4
eor x27, x27, x5
eor x27, x27, x6
eor x27, x27, x8
eor x27, x27, x13
eor x27, x27, x14
eor x27, x27, x17
eor x27, x27, x21
eor x27, x27, x26
ror x27, x27, #43
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #16]
mov x27, x2
eor x27, x27, x4
eor x27, x27, x9
eor x27, x27, x10
eor x27, x27, x11
eor x27, x27, x13
eor x27, x27, x16
eor x27, x27, x25
eor x27, x27, x26
ror x27, x27, #27
eor x28, x27, x27, ror #17
eor x28, x28, x27, ror #32
str x28, [sp, #56]
b Lafs_store
Lafs_store:
ldp x4, x5, [sp, #0]
stp x4, x5, [x0, #0]
ldp x4, x5, [sp, #16]
stp x4, x5, [x0, #16]
ldp x4, x5, [sp, #32]
stp x4, x5, [x0, #32]
ldp x4, x5, [sp, #48]
stp x4, x5, [x0, #48]
ldp x4, x5, [sp, #64]
stp x4, x5, [x0, #64]
ldp x4, x5, [sp, #80]
stp x4, x5, [x0, #80]
ldp x4, x5, [sp, #96]
stp x4, x5, [x0, #96]
ldp x4, x5, [sp, #112]
stp x4, x5, [x0, #112]
ldp x4, x5, [sp, #128]
stp x4, x5, [x0, #128]
ldp x4, x5, [sp, #144]
stp x4, x5, [x0, #144]
ldp x4, x5, [sp, #160]
stp x4, x5, [x0, #160]
ldp x4, x5, [sp, #176]
stp x4, x5, [x0, #176]
ldr x4, [sp, #192]
str x4, [x0, #192]
add sp, sp, #208
ldp x19, x20, [sp, #0]
ldp x21, x22, [sp, #16]
ldp x23, x24, [sp, #32]
ldp x25, x26, [sp, #48]
ldp x27, x28, [sp, #64]
add sp, sp, #96
ret
