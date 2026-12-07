#ifdef __APPLE__
#define SYM(n) _##n
#else
#define SYM(n) n
#endif
.text
.p2align 4
.globl SYM(XRH1280)
SYM(XRH1280):
    b SYM(pqf_xrh_triplets)
