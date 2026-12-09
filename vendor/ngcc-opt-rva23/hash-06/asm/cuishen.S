/* Cuishen overlay marker.  The adopted gain is the shared key schedule and
 * pointer-swapped double buffering in the C glue; this leaf reserves the
 * assembly slot for a register-resident OCTARX pair kernel. */
.text
.p2align 4
.globl pqf_cuishen_marker
.type pqf_cuishen_marker,@function
pqf_cuishen_marker:
    ret
.size pqf_cuishen_marker, .-pqf_cuishen_marker
.section .note.GNU-stack,"",@progbits
