# kem-23 Mito: RVA23 zvbc Carryless Ring Multiplication Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. Mito is a code-based KEM using ring multiplication in GF(2)[x]/(x^n−1); 9 parameter sets (Mito-1/1-E/2-E × 128/256/512) share the same `gf2x.c`.

## Kernel (asm/gf2.S → _shared/gf2/clmul.S)
`pqf_clmul_acc(r,a,b)`: zvbc `vclmul.vv`/`vclmulh.vv` compute a 64×64→128 GF(2)[x] product in one operation, XOR-accumulating lo/hi into r[0]/r[1].

## Glue (gf2x_rvv.c)
The reference `gf2x.c` Karatsuba base case `schoolbook_mul` (bitwise shifts/masked XOR) becomes a double loop over `pqf_clmul_acc(c+i+j,a[i],b[j])`, reducing inner-loop operation count by 64×; Karatsuba threshold 16→8 reduces recursion. reduce/vect_mul_1/2/4 remain unchanged.

## Validation
Bit-for-bit agreement in 4 representative parameter sets (VN=161/241/1021/1661) × 60 differential tests; complete KAT + 30×3 measurements confirm 9/9 target, 4.74–8.40×.
