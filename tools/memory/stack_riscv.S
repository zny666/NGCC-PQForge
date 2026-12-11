/* RV64 stack watermark paint, counterpart of stack_arm64.S.
 *
 * a0 = low bound of the private stack region to paint.
 * Paints 8-byte 0xa5 words from a0 up to (sp - 128), leaving 128 bytes below sp
 * untouched as a guard, and returns the original sp so the caller can compute
 * the touched depth afterwards.  Leaf function: no frame, sp unchanged.
 */
.text
.balign 4
.globl paint_stack
.type paint_stack, @function
paint_stack:
    mv   t0, sp                 /* origin */
    addi t1, t0, -128           /* limit = sp - 128 */
    li   t2, 0xa5a5a5a5a5a5a5a5
1:
    bgeu a0, t1, 2f             /* unsigned: low >= limit -> done */
    sd   t2, 0(a0)
    addi a0, a0, 8
    j    1b
2:
    mv   a0, t0                 /* return origin */
    ret
.size paint_stack, .-paint_stack
.section .note.GNU-stack,"",@progbits