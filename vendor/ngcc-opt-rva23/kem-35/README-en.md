# kem-35 Scloud+: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. Measured platform: SpacemiT K3 (VLEN=256, RVA23U64 subset).
The baseline is the K3 reference module frozen in `benchmarks/data/rva23/performance.json`.

## Kernels

| File | Description | Applicable Parameters |
|---|---|---|
| `asm/matrix.S` | `pqf_scloud_rvv_dot8` (8-column dot products, 8 accumulators vectorized over k), `pqf_scloud_rvv_dotn` (arbitrary column count, outer k loop with one accumulator), `pqf_scloud_rvv_sa` (broadcast multiply-add, runtime mbar), `pqf_scloud_rvv_sb` (runtime nbar blocking) | All 15 parameter sets |
| `matrix_rvv.c` | Matrix glue: A-row generation retains the reference hash family; uint16 wraparound accumulation is congruent to mod 2^10 (2^10 \| 2^16), matching reference semantics bit-for-bit | All |
| `aes_hw.c` + `asm/aes_hw.S` | Hardware AES-128 CTR (zvkned `vaesz.vs/vaesem.vs/vaesef.vs`, 8 blocks/iteration e32 m4, `_shared/aes/hw_ctr.S`); sbox/key expansion retain reference semantics verbatim; FIPS-197 single-block probe + 300 randomized CTR differential tests (including odd/large block counts) all agree | AES family, 5 parameter sets |

Baseline fallback for hosts without zvkned: `_shared/aes/aes_word.c` (Te0-3 word tables, previously measured at 3.571–4.305× with a complete archive), selected at build time; see `_shared/aes/README.md`.
| `asm/sm3.S` | SM3 8-way parallel compression (e32 8 lanes, zvbb vror, fully unrolled 64 rounds, register renaming eliminates moves); **round constant T16..63 = 0x7a879d8a (reference variant, not standard 0x7a8799a9)** | SM3 family, 5 parameter sets |
| `sm3_xof_rvv.c` | Row XOF: seed‖row_le32‖ct_be32 single-block message, independent counter blocks → parallel compression of 8 consecutive counters; the include technique retains the portable adapter's other functions | SM3 family |

The SHAKE family is not yet optimized (reference Keccak is already fast, baseline ~3.9ms; reaching the 2.5× end-to-end threshold requires optimization of sampling/packing as well, deferred to future work).

## VLEN Assumptions

All kernels are driven by `vsetvli` and independent of VLEN (SEW=16/32, LMUL=1); functionally correct at VLEN 128/256/512.
Measured K3 VLEN=256: dot8/sa use 16 lanes; SM3 uses 8 lanes.

## K3 Cryptographic Instruction Constraints

- `/proc/cpuinfo` advertises zvkned/zvksh/zvknha/zvksed; user-mode measurements show:
  - **Ratified zvkned encodings work**: `vaesz.vs/vaesem.vs/vaesef.vs` verified by a FIPS-197 single-block probe and 300 randomized CTR differential tests. The early "SIGILL" diagnosis was actually `vrgather.vv vd==vs2` overlap (forbidden by the specification), unrelated to AES instructions.
  - Ratified `vsm3me/vsm3rnds2` encodings (binutils 2.46): **SIGILL**; draft encodings extracted from OpenSSL (embedded through .byte) work (see `_shared/sm3/hw_compress.S`). Ratified `vsha2ms` (zvknha) also raises SIGILL.
  - **All zvbb instructions (vror/vrol/vwsll/vbrev) work**.
- Conclusion: AES uses zvkned hardware CTR; SM3 uses the hardware-compression kernel extracted from OpenSSL (draft encodings) or RVV 8-way software compression (zvbb rotations); Keccak can use zvbb.
- **march lesson**: retain the board gcc default march (including zvl256b) and `-mtune=spacemit-x100`; a hand-written reduced march once slowed the AES-generation path by 2× (the tool now detects compiler defaults automatically and appends cryptographic extensions).

## Validation and Measurements

- Per parameter: complete KAT (ngcc_kat, frozen manifest) + paired measurements (30 samples×3 batches, alternating AB/BA, --cpu 2 affinity at 2.2GHz).
- See the [complete table](../../../benchmarks/ngcc-opt-rva23/comparison.csv) for final performance. Complete confirmation and intermediate validation materials are stored in a cache outside the workspace; serial `--qualify` confirmation is required before adoption.
