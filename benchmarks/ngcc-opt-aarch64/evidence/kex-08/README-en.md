# NIIKE (kex-08) Full Protocol and Arithmetic Optimization

[中文](README.md)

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

Each of the two levels has 21 components, with exactly 9 groups per side. The table below is in ns/call and compares against the same published reference module. Timings for in-place square roots and inversion include input copying; component gains cannot be added together or treated directly as full protocol gains.

| Level | Operation | Reference Wall-Time Mean | Adopted Wall-Time Mean | Mean Reduction | Median Reduction | CPU Mean Reduction | CPU Median Reduction |
|---|---|---:|---:|---:|---:|---:|---:|
| 128 | fp_mul | 13.305523 | 13.055378 | 1.880015% | 2.238053% | 1.687548% | 2.309469% |
| 128 | fp_sqr | 12.797533 | 12.508182 | 2.260988% | 2.901520% | 1.844673% | 2.791262% |
| 128 | fp_inv | 5087.827257 | 4492.187500 | 11.707154% | 10.322054% | 11.441687% | 10.218835% |
| 128 | fp_sqrt | 5038.682400 | 4491.974826 | 10.850209% | 11.377050% | 10.863015% | 11.807975% |
| 128 | fp_add | 3.930549 | 3.991160 | -1.542057% | -1.378881% | -1.593454% | -1.550388% |
| 128 | fp_sub | 3.665005 | 3.724843 | -1.632690% | -1.364797% | -1.337638% | -1.659751% |
| 128 | fp_neg | 3.224764 | 3.454700 | -7.130333% | -0.330390% | -4.107425% | -0.465116% |
| 128 | fp_copy | 2.523282 | 2.561568 | -1.517310% | -1.579817% | -1.137124% | -1.219512% |
| 128 | fp_select | 3.342241 | 3.295756 | 1.390835% | 0.504674% | 1.916288% | 0.465116% |
| 128 | fp_swap | 10.665682 | 10.819826 | -1.445236% | -0.997525% | -0.556881% | -1.154401% |
| 128 | fp_exp3div4 | 5088.939562 | 4448.879774 | 12.577469% | 12.383349% | 12.606393% | 12.574163% |
| 128 | fp2_mul | 56.386736 | 45.594460 | 19.139741% | 18.405513% | 19.258590% | 18.415301% |
| 128 | fp2_sqr | 34.619295 | 31.286101 | 9.628140% | 12.252433% | 10.538951% | 12.194056% |
| 128 | fp2_inv | 5195.624457 | 4573.373372 | 11.976445% | 12.935598% | 12.053628% | 12.621905% |
| 128 | fp2_sqrt | 10406.336046 | 9117.069987 | 12.389241% | 12.562720% | 12.483493% | 12.638141% |
| 128 | fp2_add | 6.934626 | 5.920695 | 14.621282% | 15.464172% | 14.537877% | 15.418502% |
| 128 | fp2_sub | 5.811900 | 5.191238 | 10.679149% | 10.724298% | 10.580607% | 10.933333% |
| 128 | fp2_neg | 5.455512 | 4.681481 | 14.188052% | 14.338900% | 14.103759% | 13.927577% |
| 128 | fp2_copy | 3.665358 | 3.439019 | 6.175078% | 7.511830% | 6.694367% | 7.949791% |
| 128 | fp2_select | 4.514060 | 3.635337 | 19.466359% | 23.510088% | 20.995100% | 23.404255% |
| 128 | fp2_swap | 11.777310 | 11.688093 | 0.757528% | 4.578426% | 2.207155% | 4.539559% |
| 256 | fp_mul | 52.656670 | 53.286585 | -1.196268% | 0.268964% | -0.923623% | 1.527431% |
| 256 | fp_sqr | 33.537830 | 32.707923 | 2.474540% | 2.962907% | 2.142785% | 2.053857% |
| 256 | fp_inv | 18186.392578 | 17316.528320 | 4.783050% | 5.377350% | 4.870734% | 5.171205% |
| 256 | fp_sqrt | 18356.422635 | 17210.141819 | 6.244576% | 6.502250% | 5.429539% | 6.269121% |
| 256 | fp_add | 6.697976 | 6.782956 | -1.268735% | -0.762699% | -0.632751% | -0.928074% |
| 256 | fp_sub | 5.344320 | 5.694282 | -6.548299% | 0.213018% | -4.090044% | 0.566572% |
| 256 | fp_neg | 5.008767 | 4.913194 | 1.908106% | 2.258857% | 1.795393% | 2.409639% |
| 256 | fp_copy | 3.437397 | 3.277956 | 4.638417% | 5.894782% | 4.705300% | 6.696429% |
| 256 | fp_select | 4.013558 | 3.518848 | 12.325977% | 8.187064% | 12.436762% | 8.494208% |
| 256 | fp_swap | 10.632411 | 10.480877 | 1.425202% | 1.694082% | 1.151631% | 1.461988% |
| 256 | fp_exp3div4 | 18244.764865 | 17198.165365 | 5.736437% | 6.002706% | 5.809818% | 5.938625% |
| 256 | fp2_mul | 136.698334 | 124.196723 | 9.145401% | 9.311854% | 9.213240% | 9.367287% |
| 256 | fp2_sqr | 84.991099 | 80.954875 | 4.748997% | 4.184861% | 4.596781% | 3.926891% |
| 256 | fp2_inv | 18392.379123 | 17354.125868 | 5.645019% | 5.697854% | 5.678282% | 5.564762% |
| 256 | fp2_sqrt | 37090.273220 | 34727.692817 | 6.369811% | 6.393966% | 6.402597% | 6.275897% |
| 256 | fp2_add | 12.379681 | 12.543148 | -1.320449% | -0.573549% | -0.919698% | -0.495663% |
| 256 | fp2_sub | 9.635571 | 9.707272 | -0.744129% | -2.298316% | -0.563777% | -2.400000% |
| 256 | fp2_neg | 9.094521 | 8.459586 | 6.981513% | 8.188659% | 7.214953% | 8.040201% |
| 256 | fp2_copy | 4.573186 | 4.165931 | 8.905288% | 8.227732% | 8.919319% | 8.333333% |
| 256 | fp2_select | 6.500880 | 4.166923 | 35.902174% | 35.137155% | 35.253881% | 34.844869% |
| 256 | fp2_swap | 16.160192 | 15.516000 | 3.986290% | 4.002535% | 3.864328% | 3.897338% |

Some short operations regressed; adoption was determined by the paired full protocol results.

## Encoding, Decoding, Curves, and Batched Inversion

The fully integrated module was paired against the same reference module, with 9 groups per side for all measurements. Each encoding/decoding group used 65536 calls, each curve group used 4096 calls, and each batched-inversion group used 1024 input batches. Timings include input copying.

| Level | Operation | Batch Length | Wall-Time Mean Reduction | Wall-Time Median Reduction | CPU Mean Reduction | CPU Median Reduction |
|---|---|---:|---:|---:|---:|---:|
| 128 | bundlefp2_inv | 1 | 11.996208% | 13.009918% | 11.937569% | 12.913263% |
| 128 | fp2_batched_inv | 1 | 11.387069% | 11.504268% | 11.553733% | 11.866216% |
| 128 | bundlefp2_inv | 13 | 91.060824% | 91.081521% | 91.064689% | 91.071455% |
| 128 | fp2_batched_inv | 16 | 15.064688% | 15.341224% | 14.963198% | 15.514184% |
| 128 | bundlefp2_inv | 5 | 80.466680% | 80.242244% | 80.476009% | 80.294072% |
| 128 | fp2_batched_inv | 5 | 11.566304% | 11.449987% | 11.730676% | 11.521852% |
| 128 | fp2_batched_inv | 64 | 18.103855% | 17.572296% | 18.157801% | 17.755216% |
| 128 | fp2_batched_inv | 65 | 18.552498% | 18.388060% | 18.515517% | 18.307352% |
| 128 | fp_encode | - | 68.572935% | 68.412627% | 68.507243% | 68.405797% |
| 128 | fp_decode | - | 55.258598% | 55.064672% | 55.144886% | 54.888268% |
| 128 | bundlexADD | 1 | 24.000298% | 24.398621% | 24.608069% | 24.370320% |
| 128 | bundlexDBLADD | 1 | 28.294928% | 27.831295% | 27.674922% | 27.592458% |
| 128 | bundlexDBLv2 | 1 | 25.544927% | 26.416133% | 25.088224% | 24.659965% |
| 128 | bundlexADD | 13 | 22.614150% | 22.076436% | 22.485744% | 22.164184% |
| 128 | bundlexDBLADD | 13 | 22.985583% | 22.912735% | 22.939753% | 22.798534% |
| 128 | bundlexDBLv2 | 13 | 21.531831% | 22.261151% | 21.521160% | 22.072045% |
| 256 | bundlefp2_inv | 1 | 5.865335% | 5.812744% | 5.782118% | 5.590851% |
| 256 | fp2_batched_inv | 1 | 6.636011% | 4.035403% | 5.891004% | 4.143558% |
| 256 | bundlefp2_inv | 14 | 91.579117% | 91.610130% | 91.591075% | 91.610607% |
| 256 | fp2_batched_inv | 16 | 6.421076% | 6.735811% | 6.515805% | 6.284988% |
| 256 | bundlefp2_inv | 5 | 79.317022% | 79.486397% | 79.376207% | 79.471648% |
| 256 | fp2_batched_inv | 5 | 6.005477% | 6.170161% | 5.998903% | 6.357989% |
| 256 | fp2_batched_inv | 64 | 0.819826% | 7.218531% | 6.528772% | 7.310670% |
| 256 | fp2_batched_inv | 70 | 8.746296% | 8.310149% | 8.647183% | 8.270241% |
| 256 | fp_encode | - | 79.894836% | 79.830751% | 79.948000% | 79.867921% |
| 256 | fp_decode | - | 58.091755% | 58.218554% | 58.015377% | 57.994541% |
| 256 | bundlexADD | 1 | 7.912324% | 8.217465% | 7.662310% | 7.420272% |
| 256 | bundlexDBLADD | 1 | 9.233142% | 9.783407% | 9.194154% | 9.339955% |
| 256 | bundlexDBLv2 | 1 | 9.713062% | 10.851830% | 9.953465% | 11.652340% |
| 256 | bundlexADD | 14 | 8.358062% | 8.369214% | 8.704110% | 8.267965% |
| 256 | bundlexDBLADD | 14 | 9.249403% | 8.504401% | 9.212042% | 8.452784% |
| 256 | bundlexDBLv2 | 14 | 8.868479% | 9.875526% | 9.133210% | 9.848520% |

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
`/Users/bytedance/Library/Caches/pqforge-arm-optimization/niike-xrh-current/`。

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
