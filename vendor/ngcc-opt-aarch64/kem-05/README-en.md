# BIKE/MLThre AArch64 Optimized Implementation

[中文](README.md)

All three parameters passed formal builds, independent mathematical oracles, complete strict KAT, ABI,
protected pages, and protocol regression. Four exclusive end-to-end measurement rounds each used
30 samples × 3 batches; raw samples were independently recomputed.
Only this candidate's 12 operation entries were replaced in the complete performance table, retaining all 2,050 entries.

## Scope and Provenance

The original implementation is `vendor/ngcc/kem-05/Implementations/reference/ntl.c`, with interfaces from
`ntl.h` in the same directory. The three entry points are determined by `BIKE_SRCS` and parameter definitions
in `kem-05/Makefile`:

| Instance | r | R_SIZE | ELL_SIZE | PK/SK/CT/SS Bytes |
|---|---:|---:|---:|---|
| BIKE_v2_128 | 12323 | 1541 | 32 | 1541/3114/1573/32 |
| BIKE_v2_256 | 40973 | 5122 | 32 | 5122/10276/5154/32 |
| BIKE_v2_512 | 150001 | 18751 | 64 | 18751/37566/18815/64 |

`implementation.json` adds only an `ntl.c` replacement for each parameter. Existing `auxfunc.c` and `drng.c`
replacements and `asm/sm3.S` retain their published contents and depend on `_shared/sm3`.
Static assertions in the three glue files pin the actual parameter mapping; public function signatures and packed structures remain unchanged.
The architecture is restricted to AArch64, little-endian, and AdvSIMD, retaining the parent builder's existing `FEAT_SHA3` gate.

## GF(2) Implementation

`poly/ntl_core.inc` retains the reference extended Euclidean and sparse multiplication algorithms:

- Load r-bit polynomials into zeroed 64-bit word arrays, copying only valid bytes and masking tail bits.
- To compute `x^s p mod (x^r+1)`, XOR the left-shift and wraparound windows; NEON processes two 64-bit words
  at a time, with tails writing only actual bytes inside the object.
- Multiplication scans only the sparse operand's valid support bits, enumerated using `ctzll` and clearing the lowest set bit.
- Swap inverse u/v and g1/g2 through pointers; cache v's degree until the next swap, search u's degree downward
  from its known upper bound, and scan only the source's effective degree for shift-XOR.
- Addition and split retain byte-by-byte/bit-by-bit order; multiplication retains the bitwise path when output overlaps input.
  The reference order of clearing output before reading input is retained, including special results for exact aliasing and partial overlap.

Rotation for each sparse multiplication bit changes from r bitwise reads/writes to approximately r/64 word-window operations.
Formal modules passed generated-instruction and ABI checks; end-to-end measurements appear below.
Euclidean iterations, support-bit enumeration, and the original protocol still contain secret-dependent control flow;
this candidate makes no constant-time claim. Parameters, sampling, ML model, decoding thresholds,
reference, KAT, FO protocol, and packing are unchanged.

## Independent Oracle

- `tools/poly_oracle.c` calls the actual `ntl_*` in each parameter's glue. Multiplication and rotation use
  independent coefficient convolution; inversion includes independent trinomial periodic solutions and monomial reciprocals;
  addition and split are checked by coefficient. The reference object renames only four public symbols,
  serving as the differential and overlap-behavior control.
- `tools/rotation_probe.c` exposes only an internal rotation test entry, preventing mathematical tools from bypassing the real interface.
- `tools/guard.h` mmaps each object separately, with one leading/trailing protected-page round and region canaries,
  covering actual R_SIZE/N_SIZE, unaligned tails, and input/output boundaries.
- `tools/abi_probe.S` seeds x19-x28 and the low halves of d8-d15 before real callbacks, checking registers
  and SP/x29 afterward; it avoids Darwin-reserved x18. C tools cover four ntl interfaces and single-/four-stream SM3 compression.
  OpenSSL SM3 independently verifies SM3 results for four different messages.
- `tools/protocol_probe.c` links reference and complete candidate separately, comparing every PK/SK/CT/SS byte,
  return codes, lengths, three ICCS DRNG fields, NIST DRBG fields, and subsequent random output.
  It includes valid ciphertext, corrupted c0/c1, tail bits, all-zero/all-ff, invalid lengths, and exact SS/CT aliasing.
  The all-zero ciphertext sigma fallback key is independently recomputed with OpenSSL SM3/HMAC;
  512-bit pseudohash uses the fixed key and 0x0200 domain from reference `auxfunc.c:pseudohash_512`.

## Validation and Measurement

All 128, 256, and 512 parameters ran native `check` and `extended`, including all r rotation offsets,
mathematical differentials, input/output overlap, registers and stack, protected pages,
and complete byte-for-byte protocol comparisons. Full KAT for all three parameters of candidate,
published predecessor, and frozen reference matched the original strict digests.
Formal-module validation retains `FEAT_SHA3`, checking actual SM3 EOR3 and single-/four-stream entries;
the failed gate that originally required XAR/BCAX in this SM3 and its correction records are preserved.

Native validation entry points follow. Timing must run exclusively; validation and compilation stay outside the timing window:

```sh
make -f vendor/ngcc-opt-aarch64/kem-05/tools/Makefile LEVEL=128 PARENT_RUNTIME_AUTHORIZED=1 check
make -f vendor/ngcc-opt-aarch64/kem-05/tools/Makefile LEVEL=256 PARENT_RUNTIME_AUTHORIZED=1 check
make -f vendor/ngcc-opt-aarch64/kem-05/tools/Makefile LEVEL=512 PARENT_RUNTIME_AUTHORIZED=1 check
```

The Makefile is serial by default and uses the same core options as the parent builder:
`-O2 -std=gnu11 -fwrapv
-fno-strict-aliasing -march=armv8.4-a+crypto+sha3`, with default OpenSSL path
`/opt/homebrew/opt/openssl@3`. Artifacts reside only in this candidate's cache at `runtime/<level>`.
`extended` additionally enumerates all r rotation offsets; default checks cover every 64-bit shift remainder,
leading/trailing wraparound boundaries, and intermediate offsets.
Full coefficient-oracle enumeration for the 512 parameter is expensive.

The three strict digests in `kat.sha256` remain unchanged. Native tools establish correctness only;
performance sampling uses formal modules and an independent timing driver.

| Instance | KeyGen Mean ms | Encaps Mean ms | Decaps Mean ms | Total Mean ms | Conservative Reference End-to-End Ratio | Conservative Predecessor End-to-End Ratio |
|---|---:|---:|---:|---:|---:|---:|
| BIKE_v2_128 | 2.403219 | 0.046711 | 7.672494 | 10.122424 | 25.892592× | 25.715683× |
| BIKE_v2_256 | 26.159794 | 0.177478 | 35.988871 | 62.326143 | 48.117518× | 48.114454× |
| BIKE_v2_512 | 367.750589 | 1.064285 | 274.728302 | 643.543176 | 62.450872× | 62.383680× |

Times are arithmetic means of 90 samples in the reference-control confirmation round.
Ratios follow the project's existing definition: end-to-end median ratios, taking the smaller of formal and
confirmation rounds separately. All three meet the 3.5× campaign target and show positive gains in both
published-predecessor comparisons. Per-operation results remain independently recorded in the complete table.

Evidence resides in the local cache at `round2-resume/bike-parent/`: `archive-c01r02` fully retains source,
predecessor backups, formal modules, three-way full KAT, four rounds of raw data, mathematical/ABI/page/protocol/instruction gates,
and compiler, SDK, and OpenSSL identities. All 32,286 archive members were read back and SHA-256-verified.
The archive SHA-256 is
`540aed5b8ea13b59d585e8c99501e13d724818e1d99400967eaddb2a387c8c23`.
The status of three unrelated missing kem-40 links in associated directories is recorded separately.

`pins.sha256` and `FROZEN.md` preserve the pre-validation freeze; the original README digest corresponds
to the archived old document. The current README digest is recorded independently in `final-install-c01.json`;
final documents, tables, pre-update table backups, and installation receipts are retained in `final-annex-c01`.

## History

The published overlay originated at commit `d85a9f4`. Earlier 37 local tool operations prepared poly/ntl/glue
and five oracle/ABI/protocol tools but did not freeze them. This continuation retained that work and added
real-interface linking, independent OpenSSL fallback checks, SM3 ABI/page checks, degree caching,
the parent Makefile, provenance notes, and pins. Old overlay and reference backups remain in this candidate's
cache at `backup`; static comparison of reference and backup showed no differences at continuation.
