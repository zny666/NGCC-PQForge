/* CTL overlay marker.  The adopted gain is the ISA-neutral balanced Kronecker
 * substitution in the GMP NTRU solver; this leaf reserves the assembly slot for
 * an RVV polynomial row kernel. */
.text
.p2align 4
.globl pqf_ctl_marker
.type pqf_ctl_marker,@function
pqf_ctl_marker:
    ret
.size pqf_ctl_marker, .-pqf_ctl_marker
.section .note.GNU-stack,"",@progbits
