#ifdef __APPLE__
#define FN _permutation
#define BLOCKS _pqf_dragon_blocks
#define SQUEEZE _pqf_dragon_squeeze
#else
#define FN permutation
#define BLOCKS pqf_dragon_blocks
#define SQUEEZE pqf_dragon_squeeze
#endif
.text
.p2align 4

/* x18 is reserved on Darwin. d8-d15 are callee-saved and remain untouched. */
.macro dragon_save
sub sp, sp, #112
stp x19, x20, [sp, #0]
stp x21, x22, [sp, #16]
stp x23, x24, [sp, #32]
stp x25, x26, [sp, #48]
stp x27, x28, [sp, #64]
.endm

.macro dragon_restore
ldp x19, x20, [sp, #0]
ldp x21, x22, [sp, #16]
ldp x23, x24, [sp, #32]
ldp x25, x26, [sp, #48]
ldp x27, x28, [sp, #64]
add sp, sp, #112
.endm

.macro dragon_load
ldp x1, x2, [x0, #0]
ldp x3, x4, [x0, #16]
ldp x5, x6, [x0, #32]
ldp x7, x8, [x0, #48]
ldp x9, x10, [x0, #64]
ldp x11, x12, [x0, #80]
ldp x13, x14, [x0, #96]
ldp x15, x16, [x0, #112]
ldp x17, x19, [x0, #128]
ldp x20, x21, [x0, #144]
ldp x22, x23, [x0, #160]
ldp x24, x25, [x0, #176]
ldr x26, [x0, #192]
.endm

.macro dragon_store
stp x1, x2, [x0, #0]
stp x3, x4, [x0, #16]
stp x5, x6, [x0, #32]
stp x7, x8, [x0, #48]
stp x9, x10, [x0, #64]
stp x11, x12, [x0, #80]
stp x13, x14, [x0, #96]
stp x15, x16, [x0, #112]
stp x17, x19, [x0, #128]
stp x20, x21, [x0, #144]
stp x22, x23, [x0, #160]
stp x24, x25, [x0, #176]
str x26, [x0, #192]
.endm

/* Inline the original 16-round schedule; each expansion has a local label. */
.macro dragon_permutation
mov x27, #15
Ldragon_round\@:
eor x1, x1, x27
add x7, x7, x26
add x8, x8, x22
add x9, x9, x23
add x10, x10, x24
add x6, x6, x25
eor x20, x7, x20, ror #31
eor x21, x8, x21, ror #31
eor x16, x9, x16, ror #31
eor x17, x10, x17, ror #31
eor x19, x6, x19, ror #31
add x1, x1, x20
add x2, x2, x21
add x3, x3, x16
add x4, x4, x17
add x5, x5, x19
eor x13, x1, x13, ror #40
eor x14, x2, x14, ror #40
eor x15, x3, x15, ror #40
eor x11, x4, x11, ror #40
eor x12, x5, x12, ror #40
add x26, x26, x13
add x22, x22, x14
add x23, x23, x15
add x24, x24, x11
add x25, x25, x12
eor x7, x26, x7, ror #54
eor x8, x22, x8, ror #54
eor x9, x23, x9, ror #54
eor x10, x24, x10, ror #54
eor x6, x25, x6, ror #54
add x20, x20, x7
add x21, x21, x8
add x16, x16, x9
add x17, x17, x10
add x19, x19, x6
eor x1, x20, x1, ror #63
eor x2, x21, x2, ror #63
eor x3, x16, x3, ror #63
eor x4, x17, x4, ror #63
eor x5, x19, x5, ror #63
add x13, x13, x1
add x14, x14, x2
add x15, x15, x3
add x11, x11, x4
add x12, x12, x5
eor x26, x13, x26, ror #15
eor x22, x14, x22, ror #15
eor x23, x15, x23, ror #15
eor x24, x11, x24, ror #15
eor x25, x12, x25, ror #15
add x2, x2, x5
add x7, x7, x10
add x12, x12, x15
add x17, x17, x21
add x23, x23, x26
eor x4, x2, x4, ror #31
eor x9, x7, x9, ror #31
eor x14, x12, x14, ror #31
eor x20, x17, x20, ror #31
eor x25, x23, x25, ror #31
add x1, x1, x4
add x6, x6, x9
add x11, x11, x14
add x16, x16, x20
add x22, x22, x25
eor x3, x1, x3, ror #40
eor x8, x6, x8, ror #40
eor x13, x11, x13, ror #40
eor x19, x16, x19, ror #40
eor x24, x22, x24, ror #40
add x5, x5, x3
add x10, x10, x8
add x15, x15, x13
add x21, x21, x19
add x26, x26, x24
eor x2, x5, x2, ror #54
eor x7, x10, x7, ror #54
eor x12, x15, x12, ror #54
eor x17, x21, x17, ror #54
eor x23, x26, x23, ror #54
add x4, x4, x2
add x9, x9, x7
add x14, x14, x12
add x20, x20, x17
add x25, x25, x23
eor x1, x4, x1, ror #63
eor x6, x9, x6, ror #63
eor x11, x14, x11, ror #63
eor x16, x20, x16, ror #63
eor x22, x25, x22, ror #63
add x3, x3, x1
add x8, x8, x6
add x13, x13, x11
add x19, x19, x16
add x24, x24, x22
eor x5, x3, x5, ror #15
eor x10, x8, x10, ror #15
eor x15, x13, x15, ror #15
eor x21, x19, x21, ror #15
eor x26, x24, x26, ror #15
add x27, x27, #15
cmp x27, #255
b.ne Ldragon_round\@
.endm

.globl FN
FN:
dragon_save
dragon_load
dragon_permutation
dragon_store
dragon_restore
ret

.macro dragon_absorb lane
ldr x27, [x28], #8
rev x27, x27
eor \lane, \lane, x27
.endm

.macro dragon_forward lane, saved
fmov x27, \saved
eor \lane, \lane, x27
.endm

/*
 * (X, message-or-NULL, block_count, capacity_lanes)
 * capacity_lanes is 9, 13 or 17. NULL means permutation + feed-forward
 * only, used after glue has absorbed a partial/final block or for squeezing.
 * The C-array layout is row-major; logical capacity lanes are column-major.
 * State and saved capacity stay in registers across every complete block.
 */
.p2align 4
.globl BLOCKS
BLOCKS:
cbz x2, Ldragon_empty
dragon_save
mov x28, x1
str x2, [sp, #88]
str x3, [sp, #96]
str xzr, [sp, #104]
dragon_load
Ldragon_block:
cbz x28, Ldragon_snapshot
/* Wire word i goes to logical lane 24-i. */
dragon_absorb x26
dragon_absorb x21
dragon_absorb x15
dragon_absorb x10
dragon_absorb x5
dragon_absorb x25
dragon_absorb x20
dragon_absorb x14
ldr x27, [sp, #96]
cmp x27, #17
b.eq Ldragon_snapshot
dragon_absorb x9
dragon_absorb x4
dragon_absorb x24
dragon_absorb x19
ldr x27, [sp, #96]
cmp x27, #13
b.eq Ldragon_snapshot
dragon_absorb x13
dragon_absorb x8
dragon_absorb x3
dragon_absorb x23

Ldragon_snapshot:
/* Save AFTER any domain XOR in glue; rate lanes never overlap capacity. */
fmov d0, x1
fmov d1, x6
fmov d2, x11
fmov d3, x16
fmov d4, x22
fmov d5, x2
fmov d6, x7
fmov d7, x12
fmov d16, x17
ldr x27, [sp, #96]
cmp x27, #9
b.eq Ldragon_permute
fmov d17, x23
fmov d18, x3
fmov d19, x8
fmov d20, x13
cmp x27, #13
b.eq Ldragon_permute
fmov d21, x19
fmov d22, x24
fmov d23, x4
fmov d24, x9
Ldragon_permute:
dragon_permutation
dragon_forward x1, d0
dragon_forward x6, d1
dragon_forward x11, d2
dragon_forward x16, d3
dragon_forward x22, d4
dragon_forward x2, d5
dragon_forward x7, d6
dragon_forward x12, d7
dragon_forward x17, d16
ldr x27, [sp, #96]
cmp x27, #9
b.eq Ldragon_next
dragon_forward x23, d17
dragon_forward x3, d18
dragon_forward x8, d19
dragon_forward x13, d20
ldr x27, [sp, #96]
cmp x27, #13
b.eq Ldragon_next
dragon_forward x19, d21
dragon_forward x24, d22
dragon_forward x4, d23
dragon_forward x9, d24
Ldragon_next:
ldr x27, [sp, #104]
cbnz x27, Ldragon_squeeze_block
ldr x27, [sp, #88]
subs x27, x27, #1
str x27, [sp, #88]
b.ne Ldragon_block
Ldragon_done:
dragon_store
dragon_restore
Ldragon_empty:
ret

.macro dragon_emit lane
rev x27, \lane
str x27, [x28], #8
.endm

/*
 * (X, output, complete_squeeze_blocks, capacity_lanes, squeeze_lanes)
 * Emits the current state first. Applies Sponge-F only BETWEEN outputs,
 * returning the last emitted state for glue to handle any partial block.
 * squeeze_lanes is 20, 18 or 16; the matching capacities are 9, 13 or 17.
 */
.p2align 4
.globl SQUEEZE
SQUEEZE:
cbz x2, Ldragon_empty
dragon_save
mov x28, x1
str x2, [sp, #88]
str x3, [sp, #96]
str x4, [sp, #104]
dragon_load
Ldragon_squeeze_block:
ldr x27, [sp, #104]
cmp x27, #20
b.ne Ldragon_squeeze18
dragon_emit x25
dragon_emit x20
Ldragon_squeeze18:
ldr x27, [sp, #104]
cmp x27, #16
b.eq Ldragon_squeeze16
dragon_emit x14
dragon_emit x9
Ldragon_squeeze16:
dragon_emit x4
dragon_emit x24
dragon_emit x19
dragon_emit x13
dragon_emit x8
dragon_emit x3
dragon_emit x23
dragon_emit x17
dragon_emit x12
dragon_emit x7
dragon_emit x2
dragon_emit x22
dragon_emit x16
dragon_emit x11
dragon_emit x6
dragon_emit x1
ldr x27, [sp, #88]
subs x27, x27, #1
str x27, [sp, #88]
b.eq Ldragon_done
b Ldragon_snapshot
