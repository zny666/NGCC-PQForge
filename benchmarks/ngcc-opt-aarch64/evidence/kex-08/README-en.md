# NIIKE (kex-08) Full Protocol and Arithmetic Optimization

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| NIIKE-lv128 | 1.22x | 9 |
| NIIKE-lv256 | 1.05x | 9 |

The adopted implementation covers `NIIKE-lv128` and `NIIKE-lv256`. Parameter integration is defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kex-08/implementation.json).

## Adopted Method

- Field arithmetic: the submitted radix-52/radix-57 representation, Montgomery arithmetic, lazy reduction, and fixed exponentiation chains are preserved. lv128 inlines multiplication, squaring, and operations inside the exponentiation chain while retaining repeated-squaring loops. lv256 inlines squaring separately and provides multiplication, squaring, and small field operations in the same compilation unit for extension-field arithmetic.
- NEON assembly: `asm/select.S` uses 128-bit vectors for `fp2_select` at both levels and for lv256 `fp_select`. Mask sign-extension semantics are preserved. Shifted overlapping inputs that subsequent stores could overwrite use a limb-by-limb path. Branches depend only on the address layout; selection still uses masks.
- Encoding and decoding: `codec.inc` assembles 64-bit words directly while preserving the original Montgomery conversion, canonicality checks, and invalid-input masks. Overlapping decoding uses the original submitted entry point.
- Extension-field square roots: the parity bit is extracted from the lowest limb after Montgomery reduction, avoiding full encoding. `fp2_batched_inv` preserves the original prefix products and zero-element semantics, using a rolling inverse to reduce temporary arrays and copying.
- `bundlefp2_inv`: each extension-field element's norm is mapped to Fp, and prefix products share one Fp inversion. Each norm's inverse then reconstructs the real and negated imaginary parts. Batched norm inversion requires one inversion and `3n-3` multiplications, in addition to computing the norms and reconstructing results. Zero norms are temporarily masked to one and independently restored to zero at the end; length-one batches retain the original inversion path.
- Curve operations: `bundlexDBLv2`, `bundlexADD`, and `bundlexDBLADD` are fused within each bundle lane, preserving the submitted operand order within each lane and removing repeated additions in double-doubling-and-addition. Calls with shifted overlap use the original submitted entry points in `curve_reference.c`.

Sources are in the [adopted implementation directory](../../../../vendor/ngcc-opt-aarch64/kex-08).

## Full Protocol Performance

Measurements used Apple M4 Pro/macOS and Clang `-O2 -fPIC -std=gnu11 -fwrapv -fno-strict-aliasing`; the AArch64 build additionally included the target ISA and macOS compatibility configuration. Execution was single-threaded without hard CPU affinity, using `QOS_CLASS_USER_INITIATED`. At most four single-threaded measurement processes ran concurrently.
The public NGCC API was measured with alternating pairs in the same process using matching seeds, with exactly **9 full protocol samples** per side at each level and no warmup or sample removal. The reference side used the published reference module; the table below is in ms.

| Parameter Set | Reference Wall-Time Mean | Adopted Wall-Time Mean | Mean Reduction | Reference Wall-Time Median | Adopted Wall-Time Median | Median Reduction |
|---|---:|---:|---:|---:|---:|---:|
| NIIKE-lv128 | 8784.379417 | 7175.569551 | 18.314440% | 8752.311291 | 7194.551625 | 17.798266% |
| NIIKE-lv256 | 147293.320023 | 136342.261333 | 7.434864% | 147263.598916 | 136311.730166 | 7.436915% |

| Parameter Set | Process CPU Mean Reduction | Process CPU Median Reduction |
|---|---:|---:|
| NIIKE-lv128 | 18.477341% | 18.337362% |
| NIIKE-lv256 | 7.434243% | 7.486697% |

`complete_protocol` measures from before initialization of both parties until both finish derivation, covering the full flow. The CSV's `end_to_end` uses this measured value directly. The other stepwise operations and the full protocol row are all retained; statistical aggregation does not add full protocol and stepwise timings together. See the [complete CSV](../../comparison.csv) for full protocol and stepwise statistics.

## Field Component Performance

Each of the two levels has 21 components, with exactly 9 groups per side. The CSV details is in ns/call and compares against the same published reference module. Timings for in-place square roots and inversion include input copying; component gains cannot be added together or treated directly as full protocol gains.

[Per-parameter CSV](../../details/kex-08-field-operations.csv) — 42 rows, preserving the original values and precision.

Some short operations regressed; adoption was determined by the paired full protocol results.

## Encoding, Decoding, Curves, and Batched Inversion

The fully integrated module was paired against the same reference module, with 9 groups per side for all measurements. Each encoding/decoding group used 65536 calls, each curve group used 4096 calls, and each batched-inversion group used 1024 input batches. Timings include input copying.

[Per-parameter CSV](../../details/kex-08-batches.csv) — 32 rows, preserving the original values and precision.

## Output Checks and Validation Scope

- Each field component was checked with 1024 input pairs and 3072 in-place/same-operand cases, including zero, `p-1`, and `2p-1`; outputs matched the reference limb by limb.
- `fp2_select` at the two levels was additionally checked with 5324/27436 shifted-overlap and noncanonical-mask cases; the full buffers matched.
- Encoding and decoding were each checked with 1024 inputs, including zero, all ones, every single-bit encoding, and 578 shifted-overlap cases. Output bytes, decoded limbs, and validity masks all matched. Another 7 boundary encodings per level were compared, including `p-1`, `p`, `p+1`, and `2p-1`.
- Each of the three curve operations was checked with 256 aliasing layouts at batch lengths 1 and 13/14; results matched byte for byte. Another 192 shifted-overlap layouts per level were compared, with full buffers matching. Additional validation records are in the cached `shifted-curves.json`.
- `fp2_batched_inv` was checked with 1024 input batches at each batch length of 1, 5, 16, 64, and 65/70, including zero factors; results matched limb by limb.
- `bundlefp2_inv` was checked with 1024 input batches at each batch length of 1, 5, and 13/14, including zero elements. This algebraic transformation can produce lazy representatives differing by p, so comparisons used canonical `fp2_encode` outputs. Another 3072 checks per level during exploration found raw limb differences but zero differences in canonical encodings.
- Python integer-field arithmetic independently verified 2432/2560 inversion results for lv128/lv256: multiplying a nonzero input by its output must yield `1+0i`, and zero inputs must map to zero. All checks passed, including all-zero batches and the `p-1` boundary; records are in `inverse-math.json`.
- All 9 full protocol pairs passed shared-secret agreement checks between the parties and comparisons of both parties' public output digests between the reference and adopted implementations. The three lv256 chunks were combined using global seed indices 0–8 and the same frozen module.

Validation in this round included the checks built into the component and full protocol tools described above; no additional full KAT, ABI, or model test suite was run.

## Candidates Not Adopted

Exploration tested hand-written AArch64 Montgomery multiplication/squaring (`mul`/`umulh` and carry chains), small-radix NEON extension-field multiplication, fully unrolled exponentiation chains, alternative convolution/split schedules, and lane-only fusion. Hand-written Montgomery and small-radix NEON multiplication regressed substantially on this platform, while lane-only fusion did not produce a stable improvement. Only combinations shown beneficial by paired validation were adopted. Exploratory results are cached in `niike-components/asm-results.json`, `simd-results.json`, `curves/`, and related locations, separately from the final full protocol samples.

## Reproduction and Digests

The full protocol tool is [benchmark_niike_paired.c](../../../../tools/benchmark_niike_paired.c); the field, encoding/decoding, curve, and batch tools are respectively `tools/benchmark_niike_{components,codec,curves,batch}.c`.

```sh
clang -O2 -Iinclude -Itools tools/benchmark_niike_paired.c \
  -L/path/to/pqforge/lib -lpqforge -Wl,-rpath,/path/to/pqforge/lib \
  -o /path/to/cache/benchmark-niike
/path/to/cache/benchmark-niike reference.so optimized.so \
  /path/to/cache/reference.json /path/to/cache/optimized.json 0 0 9
```

The last three arguments are the starting order, global sample start index, and sample count. Seeds use the global index, and the tool saves raw wall/CPU measurements and public output digests after each completed pair. Build records include the actual serial `make -B -j1` commands, source snapshots, compiler options, and all input digests.

Cache root outside the workspace:
`<external-evidence-cache>/niike-xrh-current/`。

- `niike-upper-build/`: frozen sources, full build records, and final modules.
- `niike-components/upper-final/`: all final component samples, output checks, compilation records, and digests.
- `niike-upper-complete9/`: final full protocol samples and command/provenance records for each chunk.
- `published-summary.json`: wall/CPU means and medians for the full protocol and individual steps.

| Parameter Set | Adopted Module SHA-256 |
|---|---|
| NIIKE-lv128 | `4e9b7176fc01e917d041175f79897bc54e0ce942bef5a77549ea9979e10fcc6a` |
| NIIKE-lv256 | `377a8bc34e63c81a89101633e64ac3f45757cd0d299ec0c129e4480d9d894339` |

| Parameter Set | Published Reference Module SHA-256 |
|---|---|
| NIIKE-lv128 | `676ac272ec4dd1c95f86c19d306a67b7024accd8dba31fd7bbdb34932afb58d2` |
| NIIKE-lv256 | `0aa54d50e4f6c4f38c9926515980a20b9061e730b7b42471c2abe4f8cbc3c522` |

| Integration Input | SHA-256 |
|---|---|
| [select.S](../../../../vendor/ngcc-opt-aarch64/kex-08/asm/select.S) | `2dd7171632cba11d0b59131b9abb540ac340831e8b61bef0f7cf99937ef20b68` |
| [bundle_arithmetic.inc](../../../../vendor/ngcc-opt-aarch64/kex-08/bundle_arithmetic.inc) | `53a1d352ae456b2d058d05ee50d22d13127ad042886de680cd14fb47262d30e2` |
| [bundle_fused.c](../../../../vendor/ngcc-opt-aarch64/kex-08/bundle_fused.c) | `29c3ae5ca41997add3c09dec014b8590928e9f4d6c8e2b028975a18ae0bc1c5a` |
| [codec.inc](../../../../vendor/ngcc-opt-aarch64/kex-08/codec.inc) | `3ef290412247a5c133600a3cedab6627e3a441158e596670b358d728330de2c2` |
| [fp2_mul128.c](../../../../vendor/ngcc-opt-aarch64/kex-08/components/fp2_mul128.c) | `1a70decb79e372577e03fd5fb06962a37959d73132d78bbf5e60abf2248f3393` |
| [radix52.inc](../../../../vendor/ngcc-opt-aarch64/kex-08/components/radix52.inc) | `bb9e8e687e05841005bc87d1ff49a41f0237b22521875bb179306b0896c489d5` |
| [curve_arithmetic.inc](../../../../vendor/ngcc-opt-aarch64/kex-08/curve_arithmetic.inc) | `9d65ec93b6c6d6badd056910465d7b9ec1ebe8dc73f541c642398b083ba9c8a5` |
| [curve_reference.c](../../../../vendor/ngcc-opt-aarch64/kex-08/curve_reference.c) | `1b922d2ae8e5c77e57e704ca426b71f2d298079322e01999e029b97efa599136` |
| [field128.c](../../../../vendor/ngcc-opt-aarch64/kex-08/field128.c) | `563fd47e64590f64e9e00f45f011ce2ef790ebca1ede2ff13d4b8409934c8f7c` |
| [field256.c](../../../../vendor/ngcc-opt-aarch64/kex-08/field256.c) | `d3d75b2401236e75d0e4db3c5d072df838022fdc6b6dc90ec7f7206e21f48b63` |
| [fp2_arithmetic.inc](../../../../vendor/ngcc-opt-aarch64/kex-08/fp2_arithmetic.inc) | `4cce1fc053b25dd5a31c035011bc1da51532af9e7c5585b04c4fb1758653d474` |
| [fp2_fused.c](../../../../vendor/ngcc-opt-aarch64/kex-08/fp2_fused.c) | `110165d8fb3fb5fbdeb5c47349c8a47d788a8663560b6f43ebbf4448fd5d1dd5` |
| [implementation.json](../../../../vendor/ngcc-opt-aarch64/kex-08/implementation.json) | `8cdeb23fbe598d0c37f73233429fa97c8b3b33157d628f66936f674023e306ec` |

This algorithm's evidence directory publishes only the README files.
