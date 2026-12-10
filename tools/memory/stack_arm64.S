.text
.p2align 2
.globl _paint_stack
_paint_stack:
    mov x1, sp
    sub x2, x1, #128
    mov x3, #0xa5a5
    movk x3, #0xa5a5, lsl #16
    movk x3, #0xa5a5, lsl #32
    movk x3, #0xa5a5, lsl #48
1:
    cmp x0, x2
    b.hs 2f
    str x3, [x0], #8
    b 1b
2:
    mov x0, x1
    ret
