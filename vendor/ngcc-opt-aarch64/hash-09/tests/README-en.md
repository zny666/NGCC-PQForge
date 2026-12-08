# Eijen validation

[中文](README.md)

The fused permutation passed all five parameter modules:

- 195 independent arbitrary-state/round-constant cases per module, including
  unaligned buffers and guards.
- 2,363 public API differential cases per module, including partial bits,
  rate boundaries, input/output overlap, streaming, and argument handling.
- AAPCS64 preservation and all four frozen KAT families per module.

Two serial paired runs used 30 samples × 3 batches, with 256 hashes per
sample and time normalized per hash. The final run measured end-to-end
baseline/optimized ratios:

| Parameter | Speedup |
| --- | ---: |
| Eijen-256 | 1.078225× |
| Eijen-384 | 1.079364× |
| Eijen-512 | 1.073094× |
| Eijen-768 | 1.071195× |
| Eijen-1024 | 1.074917× |

These are modest gains below the 2.5× campaign threshold. The preceding
run measured 1.069–1.087× across all five parameters.

Run `kernel_round2.py --optimized MODULE_ROOT --output RECEIPT.json`,
then `validate.py --id hash-09 --baseline BASELINE_ROOT --optimized MODULE_ROOT
--harness KAT_HARNESS --output FRESH_CACHE_DIRECTORY --workers 5`.
Full raw build, correctness, and paired timing evidence remains in the
campaign cache under `round2-resume/hash-09/`.
