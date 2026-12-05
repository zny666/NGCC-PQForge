# PROMOTE: sign-13 GreatWall128f

Baseline HEAD: `5e5bbf74b7e136b780136d93e1b3cdfbd1033b61`. One approach, parameter-scoped ARM AES encryptor replacement.

## Outcome

90 ordinary complete-API samples per side (30 x 3), 56-byte messages, identical original 48-byte seed schedule.
E2E is the per-sample keygen + sign + verify sum. All 90 paired public checksums match.
Wall E2E mean reduction: 44.003%; median reduction: 43.558%.
CPU E2E mean reduction: 43.414%; median reduction: 43.537%.
Installed wall mean/median: 21.547793/21.326332 ms.
Candidate wall mean/median: 12.066057/12.037062 ms.
Every actual sample retained, including scheduler outliers. Per-operation, per-batch, P95/max/stddev and smoke results: `statistics.json`.

## Source Selection

GreatWall128f is VOLE-in-the-head, not a WOTS scheme. `config.h` selects AES-CTR tree and VOLE PRGs;
the SM3 backend implements leaf XOF/hash and challenge grinding. The installed overlay only accelerated SM3.
`aes_impl.h:aes_keygen_ctr/aes_ctr` call `aes_impl.c:aes_encrypt_block_portable`, which used scalar SubBytes,
ShiftRows and MixColumns. Candidate uses nine AESE/AESMC rounds, one AESE, and final key XOR.
Existing key expansion, IV counter addition, proof-round after-S-box values, wide Rijndael, hash domains,
failure behavior, algorithms, parameters and DRNG schedule remain unchanged.
The only source-map delta is GreatWall128f's `src/GreatWall128f/aes_impl.c` replacement.
The full replacement file preserves the other routines verbatim and compile-time asserts AES-128/10 rounds.
Compiler flags match the installed ordinary builder after project-root normalization. No CEDRUS contract used.

## Correctness

Complete KAT files: 100 records per side, exact 807484 bytes match,
SHA-256 `026ebf9b458cd1dc7f11e48a1667c519cc0ec235119184da7986ffc19097377a`. Harness returned 2/NOKAT because no submitted vector was requested;
generation and guarded self-verification succeeded, then installed/candidate full bytes were compared.
Six real API seeds: exact pk/sk/signature and subsequent 512-bit DRNG bytes match, messages 0/1/56/65/128/257 bytes.
24 self/cross-verifications and 118 malformed rejections across both implementations.
Independent OpenSSL EVP AES-128-ECB oracle: 1,003 cases per side, 16,048 guarded alignment outputs per side,
1,003 by-value input/output alias cases per side, and 36 integer-oracle IV/counter boundary cases per side.
Global exports, undefined imports and dependency install names match. Disassembly confirms AESE/AESMC.
No allocation-failure injection; kernel performs no allocations. Restrict key-schedule/output overlap is outside contract.

## Evidence And Promotion

`result.json` binds libraries/build receipts, harnesses, raw timing hashes, correctness and patch.
`source-manifest.json` contains expanded sources, snapshot digests, normalized flags and exact source mappings.
`proof-manifest.json` hashes commands/exits/logs, runner source/binary, KAT source/binary,
OpenSSL oracle dependency, native admission code and API/KAT outputs.
Complete HEAD archive: `head.tar`; compiled source snapshots: `proof-source/` and each side's `build/sources/`.
Apply-patch-compatible `promotion.patch` adds one parameter-local file and one mapping entry.
All native work admitted through the existing shared FOUR budget, builds at jobs=1, threads=1.
No repository files or performance tables edited; no commit, push or publication. Parent reviews/applies/rebuilds.
