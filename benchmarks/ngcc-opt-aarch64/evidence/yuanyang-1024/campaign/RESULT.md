# Yuanyang-1024 AArch64 Result

Decision: PROMOTE, cache-only pending independent parent verification.
Physical parameter: kem-40 / yuanyang-1024. Metadata instance: YuanYang-KEM.
Frozen HEAD: 4b3a7cd11303037397425bde4b4fe79fd4db4ef2; baseline CSV: 2070 rows. Main may advance externally.

One approach and one formal sequence. Genuine 4-lane NEON Montgomery forward
butterfly; ht>=4 only, scalar ht1/2 and canonical reduction cadence unchanged.
1024 bitrev10 roots independently generated and checked. Promoted 512 source
bytes and config entry exactly preserved. Patch changes three overlay files only.

## Performance
30 samples x 3 paired batches per side, original 48-byte sample-index seed,
56-byte message argument. E2E is actual keygen+encaps+decaps per sample.
Wall mean reduction 5.977821%; median 6.148103%.
CPU mean reduction 5.857707%; median 6.137184%.
All wall thresholds >=1%, CPU reductions positive. No second approach or retiming.
540 wall and 540 CPU stage times retained in raw/stage-times.csv and original JSON.

## Correctness
100 complete generated KAT records per side, exact full files and lengths.
First 10 match the frozen strict submitted KAT manifest; no claim of 100 official vectors.
PK/SK/CT/SS lengths: 1568/3168/1344/32 bytes.
450 paired exact API checks, 60 cross-decapsulations, 180 real length failures,
90 independently derived implicit rejection cases; offsets 0/1/3/7/15, guards,
input immutability, exact post-operation 165-byte DRNG state and next64.
Complete 30-record replay per side reconstructs all 90 formal checksums per side;
full keys, ciphertexts, secrets, statuses, lengths and DRNG bytes retained.
Oracle: 11280 kernel cases, 640 partial forwards,
2560 alias cases, 41130609 scalar checks.

## Binding
Ordinary O2/jobs1 reference build, real CMake install, exact installed library bytes.
Unchanged arm_optimization.py candidate build; complete receipts and native commands,
exits, full outputs, source/dependency/SDK/tool identities, objects and disassemblies.
source-manifest.json, proof-manifest.json and FINAL-BINDING.json bind the evidence.
Parent must independently verify patch, arithmetic, full bytes, raw statistics,
ordinary parent rebuild and ABI before publication. No main writes, commit or push.

## Limits
- 100 generated KAT records exact per side; only first 10 match submitted strict KAT manifest.
- ASAN/UBSAN covers C oracle and glue only. Assembly uninstrumented; guards and protected pages exercise accesses.
- Complete API libraries ordinary O2, not sanitizer builds. Static ABI/disassembly audit only; no dynamic ABI sentinel.
- No NULL or physically short buffers; full buffers with changed claims and byte offsets tested.
- Unchanged qntt_inverse_residue has 512-style stages for 1024; no 1024 mathematical inverse claim for that helper.
- Reference encapsulation hashes claimed pk length without validation; preserved, not hardened.
- Implicit rejection oracle derives H(Kprime||ct||43) independently but uses the installed pseudohash primitive.
- Full native reference build stdout/stderr combined; actual make command retained in tool-build_ngcc command record.
- One shared-budget formal sequence, no retiming; unpinned macOS, no cross-OS or big-endian claim.
- libSystem runtime in dyld cache; SDK stub and OS identity retained rather than standalone runtime hash.
- Promoted 512 config entry and source bytes exactly preserved; shared assembly list gains separate 1024 leaf.
- Supplied baseline.json table_rows is stale at 2054; frozen CSV independently parsed and bound at 2070.
- Seal/verification self logs excluded from their own hashes to avoid circular binding.
