# COMPASS-KEM AArch64

[中文](README.md)

The overlay combines exact eight-lane 16-bit Montgomery/Barrett arithmetic
with a private matrix XOF stream. It requires AdvSIMD and FEAT_SHA3.

The arithmetic keeps every reference int16 narrowing boundary. Fixed,
bounded multipliers use SQDMULH/SHSUB; variable products use widening
multiplication, including the `-32768 * -32768` corner. The final inverse
stage incorporates its scale multiplication. Exact aliases retain the
predecessor load-before-store contract, and partial overlaps use the
previous kernel.

Matrix generation computes only the SM3 digests consumed by the unchanged
rejection sampler. It preserves digest carry across 504/1008/168-byte
requests and restarts the 13-bit sampler at each reference chunk.
Serialization, seed and nonce order, public XOF, random number generation,
and rejection shared-secret derivation retain their existing implementations.
The adapter continues to ignore stated input lengths; callers must provide
physically complete input buffers.

Two serial runs used 30 samples in each of three alternating batches,
with wall and process CPU times, deterministic public output checks, and
the complete frozen KAT ledger. Confirmation end-to-end wall speedups:

| Parameter | Reference | Published predecessor |
| --- | ---: | ---: |
| COMPASS-KEM-128 | 9.536× | 4.868× |
| COMPASS-KEM-256 | 11.697× | 6.089× |
| COMPASS-KEM-384 | 6.041× | 2.890× |
| COMPASS-KEM-512 | 6.004× | 2.958× |

All four parameters passed independent integer, SM3, XOF, DRNG and matrix
models; full protocol byte comparisons; mutated ciphertext rejection;
aliases; protected pages at offsets 0–15; and callee-saved register checks.
These measurements describe the full public KEM operation sum on Apple
M4 Pro, with one protocol execution per sample.

Build a fresh receipt with `tools/arm_optimization.py build --id kem-11
--jobs 14 --work <fresh-work> --output <fresh-build>`. Reproduce the checks:

```bash
python3 vendor/ngcc-opt-aarch64/kem-11/tests/verify.py \
  --build-report <fresh-build>/kem-11.build.json \
  --predecessor-plan <pinned-predecessor-plan.json> \
  --baseline <frozen-reference-modules> \
  --harness <ngcc-kat> \
  --output <fresh-evidence-directory>
```

The predecessor plan contains a `profiles` array with `label`,
`optimized_path`, and `sha256` for each independently built predecessor.
The driver accepts explicit libraries, records complete byte transcripts,
and runs the full frozen KEM ledger without timing or publishing.
