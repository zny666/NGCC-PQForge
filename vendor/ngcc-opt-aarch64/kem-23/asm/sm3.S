/* kem-23 SM3 kernels: shared four-lane ring compressor plus a private
 * scalar compressor whose message schedule is interleaved with the rounds. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.macro trace_call name
#ifdef PQF_SM3_TRACE
#ifdef __APPLE__
    adrp x3, \name@PAGE
    add x3, x3, \name@PAGEOFF
#else
    adrp x3, \name
    add x3, x3, :lo12:\name
#endif
    ldr x4, [x3]
    add x4, x4, #1
    str x4, [x3]
#endif
.endm
.macro rol dst, src, n, tmp
    shl \dst\().4s, \src\().4s, #\n
    usra \dst\().4s, \src\().4s, #(32-\n)
.endm
#include "../../_shared/sm3/ring.inc"
#include "sm3_scalar_fast.inc"
