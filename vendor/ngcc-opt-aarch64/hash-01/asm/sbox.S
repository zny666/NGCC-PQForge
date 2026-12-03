#ifdef __APPLE__
#define FN _afs64_t5_k2
#else
#define FN afs64_t5_k2
#endif
.text
.p2align 4
.globl FN
FN:
lsr x2, x0, #32
ror w3, w0, #17
add w2, w2, w3
eor w2, w2, w1
ror w3, w2, #24
add w0, w0, w3
eor w0, w0, w1
eor w2, w2, w0, ror #1
eor w0, w0, w2, ror #1
eor w2, w2, w0, ror #16
eor w0, w0, w2, ror #31
ror w3, w0, #24
add w2, w2, w3
eor w2, w2, w1
add w0, w0, w2
eor w0, w0, w1
orr x0, x0, x2, lsl #32
ret
