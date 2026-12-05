// GF(2^8), modulus 0x1f5. Fixed chain and fixed instruction schedule.
// Byte input/output in w0; only caller-saved integer registers, no memory.
.text
.p2align 2
.macro square
    and w2, w0, #1
    ubfx w3, w0, #1, #1
    eor w2, w2, w3, lsl #2
    ubfx w3, w0, #2, #1
    eor w2, w2, w3, lsl #4
    ubfx w3, w0, #3, #1
    eor w2, w2, w3, lsl #6
    ubfx w3, w0, #4, #1
    neg w3, w3
    mov w4, #0xf5
    and w3, w3, w4
    eor w2, w2, w3
    ubfx w3, w0, #5, #1
    neg w3, w3
    mov w4, #0x3e
    and w3, w3, w4
    eor w2, w2, w3
    ubfx w3, w0, #6, #1
    neg w3, w3
    mov w4, #0xf8
    and w3, w3, w4
    eor w2, w2, w3
    ubfx w3, w0, #7, #1
    neg w3, w3
    mov w4, #0x0a
    and w3, w3, w4
    eor w0, w2, w3
.endm
.macro multiply
    and w2, w1, #1
    neg w2, w2
    and w2, w2, w0
    mov w5, #0xf5
    .rept 7
        lsr w3, w0, #7
        neg w3, w3
        and w3, w3, w5
        lsl w0, w0, #1
        eor w0, w0, w3
        and w0, w0, #255
        lsr w1, w1, #1
        and w4, w1, #1
        neg w4, w4
        and w4, w4, w0
        eor w2, w2, w4
    .endr
    mov w0, w2
.endm
.globl _bf8_inv_sm4
_bf8_inv_sm4:
    and w0, w0, #255
    mov w14, w0
    square
    mov w12, w0
    mov w1, w12
    mov w0, w14
    multiply
    mov w1, w12
    multiply
    mov w1, w12
    multiply
    mov w13, w0
    square
    square
    square
    mov w1, w13
    multiply
    square
    square
    mov w1, w12
    multiply
    ret
