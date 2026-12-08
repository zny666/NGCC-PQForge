# hash-05 uHash: RVA23 Whole-Round Nibble SPN Vectorization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. uHash is a sponge hash built from a 52-round nibble SPN block cipher with a 32-byte state (X[16]‖Y[16]); its three parameter sets (512/768/1024) share RoundFunction/KeySchedule and differ only in branch count A and IV, so one glue implementation covers all parameters.

## Kernels (asm/gen_uhash.py → asm/uhash.S, e8 m1)
The 32-byte state fits exactly in one m1 vector at VLEN=256.
- `pqf_uhash_round(P,C,RK)`: PK=P^RK (32-byte vxor); the S-box is nibble-wise (both high and low nibbles use the same 4-bit permutation P4), replacing a 256-entry lookup with 16-entry vrgather; X/Y splitting uses vslidedown 16; the linear layer ROL32_4/8/20 uses vrgather within 4-byte groups (IDX8/IDX16/IDX3) + nibble shifts + vxor; NibblePermuitation(X,PL)/(Y,PR) uses hi‖lo expansion (vslideup 16) + two composite-index IE/IO vrgather operations to permute and pack 32 nibbles in one step; C=CL‖CR.
- `pqf_uhash_nibperm_f/g(x,y)`: F/G permutations used by KeySchedule, with the same composite-index method.

## Glue (uhash_rvv.c)
RoundFunction → whole-round assembly; NibblePermuitation dispatches to assembly according to P==F/G. **Eliminates fixed-size heap allocation**: BlockCipher round keys become stack arrays (the reference malloc/free allocates 54 blocks per call), and 18 top-level fixed-size buffers become stack arrays (only variable-length message M retains malloc). Since the whole round loads P before storing C, alias safety permits in-place iteration and removes copying back after every round. This improves acceleration from ~2.7× to ~4.7–4.9×.

## K3 Notes
vsetivli immediates must be ≤31 (vl=32 uses li+vsetvli); vrgather table indices can reach VLMAX−1, so hi‖lo expansion requires 32 valid lanes.

## Validation
Bit-for-bit agreement in 900 differential tests across 3 parameter sets × 300 runs (including non-byte-aligned bit lengths, random messages, and bounds guards); complete KAT + 30×3 measurements confirm 4.69×/4.79×/4.94× (target).
