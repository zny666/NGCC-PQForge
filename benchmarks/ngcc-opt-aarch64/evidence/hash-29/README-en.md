# XRH-2 (hash-29) complete-hash optimization

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| XRH-2-1024 | 1.15x | 90 |
| XRH-2-512 | 2.43x | 90 |
| XRH-2-768 | 1.51x | 90 |

Covers `XRH-2-512`, `XRH-2-768`, and `XRH-2-1024`. The [integration manifest](../../../../vendor/ngcc-opt-aarch64/hash-29/implementation.json) selects each source file; the [adopted sources](../../../../vendor/ngcc-opt-aarch64/hash-29/) preserve the public interfaces.

## Implementation

Inline the eighteen-round permutation into the Davies–Meyer feedback path to reduce calls, state stores, and reloads. Preserve the submitted S-box, MDS, round constants, round count, full `volatile` initial-state snapshot, padding, non-byte-aligned handling, and squeezing rules. Feedback covers all twenty state words.

`asm/xrh.S` provides an AArch64 branch entry for public `XRH1280`; the gain comes from inlining the C permutation and its calling path. Parameter choices follow.

| Parameter | Adopted path |
|---|---|
| XRH-2-512 | Inline feedback and absorption; separate squeezing permutation |
| XRH-2-768 | Inline inside feedback; fuse feedback XOR with final stores |
| XRH-2-1024 | Inline inside feedback; separate squeezing permutation |

## Paired complete-hash performance

Apple M4 Pro/macOS, Clang `-O2 -fPIC -std=gnu11 -fwrapv -fno-strict-aliasing`; see the build receipt for target ISA and system compatibility flags. One thread, no fixed affinity, equal `QOS_CLASS_USER_INITIATED` QoS on both sides. Parameters ran serially.

Alternate the frozen reference and adopted modules in one process through the public NGCC API on 56-byte messages. Each parameter has 90 groups per side, each containing 262144 complete hashes. Divide group elapsed time by the call count. Timing includes absorption, permutation, padding, and squeezing. Retain every sample, with no extra warmup. Values below are ns per call.

| Parameter | Wall reference mean | Wall adopted mean | Mean reduction | Wall reference median | Wall adopted median | Median reduction |
|---|---:|---:|---:|---:|---:|---:|
| XRH-2-512 | 251.504644 | 250.565919 | 0.373244% | 250.976086 | 250.349998 | 0.249461% |
| XRH-2-768 | 729.795632 | 727.651794 | 0.293759% | 728.674810 | 726.033133 | 0.362532% |
| XRH-2-1024 | 1951.525688 | 1941.481221 | 0.514698% | 1949.406385 | 1940.790495 | 0.441975% |

| Parameter | CPU mean reduction | CPU median reduction |
|---|---:|---:|
| XRH-2-512 | 0.370944% | 0.424348% |
| XRH-2-768 | 0.267300% | 0.339919% |
| XRH-2-1024 | 0.481799% | 0.405163% |

Gains apply to this host, build configuration, and 56-byte messages. Overview uses historical reference means; this section uses reference timings from the same paired run. Their sampling conditions differ. Adoption is based on the paired gains here. The [complete CSV](../../comparison.csv) preserves all adopted statistics; `hash` and `end_to_end` use the same measured groups.

## Correctness and boundary validation

All three frozen full KAT suites passed. Differential tests compare reference and adopted bytes across every valid round interval from 0 to 24, 256 repeated-byte states, 1280 single-bit states, random states, and unaligned state addresses. Buffer guards remain unchanged. Complete-hash cases cover empty and non-byte-aligned messages, rate boundaries, multiple blocks, messages up to 32768 bits, and multiple output lengths. Input buffers remain unchanged.

| Parameter | Permutation cases | Full DM cases | Full hash cases | ABI calls |
|---|---:|---:|---:|---:|
| XRH-2-512 | 2885 | 1024 | 2620 | 6 |
| XRH-2-768 | 2885 | 1024 | 2595 | 6 |
| XRH-2-1024 | 2885 | 1024 | 2595 | 6 |

The ABI probe checks x19–x29 and the low 64 bits of v8–v15, covering public permutation, DM, and Hash entries. Separate ASan+UBSan builds pass 10240 full hashes, 2048 permutations, and 2048 DM cases per parameter. All 90 paired public-output checksums match for every formal parameter run.

## Rejected candidates

The old NEON candidate's Mach-O constant addressing was repaired, and native build, differential, guard, and ABI validation passed. Complete hashing takes approximately 2.2 times the reference duration, so it is not adopted. The fixed three-round loop also lacks consistent gains across all parameters. Screening records stay in the cache and are separate from formal samples.

## Reproduction and receipts

The [paired tool](../../../../tools/benchmark_xrh_paired.c) reuses the [NGCC runner](../../../../tools/ngcc_runner.c)'s complete API and output checks.

```sh
python3 tools/arm_optimization.py build --id hash-29 \
  --work /path/to/cache/work --output /path/to/cache/build \
  --module-root /path/to/cache/modules --jobs 1
clang -O2 -Iinclude -Itools tools/benchmark_xrh_paired.c \
  -L/path/to/pqforge/lib -lpqforge -Wl,-rpath,/path/to/pqforge/lib \
  -o /path/to/cache/benchmark-xrh
/path/to/cache/benchmark-xrh reference.so optimized.so \
  /path/to/cache/reference.json /path/to/cache/optimized.json 0
```

The final argument selects alternating starting order `0` or `1`. JSON retains raw group times for both clocks, normalized values, repetition counts, and checksums. Build records retain source snapshots, every input digest, and actual commands.

Full records remain outside the workspace at `<cache>/pqforge-arm-optimization/xrh2-complete-20261208/`: `final-report/`, `final-modules/`, `final-formal/`, `final-validation/`, and `final-sanitizer/`. `formal.py`, `verify.py`, and `sanitize.py` retain the executed steps.

| Parameter | Reference module SHA-256 | Adopted module SHA-256 |
|---|---|---|
| XRH-2-512 | `4b662609bd04453a6e51acf43c671fe2b5b67834576ccc35ae25552f73cf99bf` | `8bd421150502f23c94f3e541e554f25457db0ea1d0a50a55c4da26e6758a39b0` |
| XRH-2-768 | `c4f9a1d49bfea4f89aa02e380d0815a2a0cc6a4f0cb356d187f6dd4393cea0ad` | `c2891c823779618b8421dd9ea99ae2303e400f54a714d03210b40238fdf0433a` |
| XRH-2-1024 | `5525ef7c66c2014252c5a32e50b5faa227cab273445f3f676d94f7680e7a3c19` | `a7dcdd71e5be4d52d281b64b0d980d8aa5c6807f35ee859a33ecb7e203418c19` |

| Integration input | SHA-256 |
|---|---|
| [XRH-2-1024.c](../../../../vendor/ngcc-opt-aarch64/hash-29/XRH-2-1024.c) | `270bb8965d83605e0b8915d5b323cdebe2af218871dcca625aef80adc11ac20a` |
| [XRH-2-512.c](../../../../vendor/ngcc-opt-aarch64/hash-29/XRH-2-512.c) | `c77bf33420f2017bd1b3724fe64ac3ef9b906035ddc06a6954f6dddde2c1727e` |
| [XRH-2-768.c](../../../../vendor/ngcc-opt-aarch64/hash-29/XRH-2-768.c) | `dbe655bef38fb694ac98f3788efea9c9b2e1f54df0a14f15e0710ae5c6236838` |
| [xrh.S](../../../../vendor/ngcc-opt-aarch64/hash-29/asm/xrh.S) | `968512a92d341c7d8161b89cd1ab8e9e3cf9af4e8e5e1bd2b827a165e2343607` |
| [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-29/implementation.json) | `b36e88066457183ccb8c5b707bf121448ba83c51536f8432cc2a023813a29dc2` |

Module digests identify the artifacts measured in this run. Validate new builds using source identity, API behavior, and KAT results. This evidence directory publishes only the Chinese and English READMEs.
