# Yuanyang-512 AArch64 Lane Result

Decision: PROMOTE candidate for independent parent review, not publication.
Frozen HEAD: `fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73`. Only physical `kem-40/yuanyang-512`; metadata alias `YuanYang-KEM` retained separately.

## Change
One approach: four-lane NEON Montgomery forward butterflies in a genuine `.S` leaf.
Only forward stages with ht >= 4 dispatch to assembly. Original partial logn 1..9
assertion, scalar ht=1/2, inverse transforms, pointwise alias behavior, vendor reference
bytes, and all API/DRNG paths are preserved. See scope-proof.json and dependency-audit.json.

## Measurement
One formal campaign, 30 samples x 3 paired batches per side, original runner/seed schedule,
56 bytes, jobs=1/maththreads=1, same existing shared four-worker admission.
E2E = actual complete keygen + encaps + decaps per sample, not a kernel microbenchmark.
Wall mean reduction 1.637901%, median 2.121717%.
CPU mean reduction 1.570681%, median 2.397260%.
Both wall thresholds >=1% and CPU reductions positive. No second approach or retiming.
All 90 public checksums per side equal; full wall/CPU operation samples retained in raw/.

## Correctness
- 100 complete generated KAT records per side, full files byte-identical.
- Frozen submitted physical-parameter KAT manifest matches exactly the first 10 records.
- 450 paired full API exact checks, 60 cross decapsulations, offsets 0/1/3/7/15.
- 180 length failures return -1, retain output/length sentinels, consume no DRNG.
- 90 corrupt-ciphertext cases match independently derived H(K' || ct || 43) implicit rejection.
- Exact pk/sk/ct/ss, lengths, statuses, immutable inputs, >=32 byte guards.
- Full 165-byte actual DRNG state before next random, 37 next bytes, full state after, exact.
- 9870 kernel, 576 partial forward,
  2304 pointwise alias cases; 18780143 scalar checks.
  Oracle uses uint64 modular arithmetic, Fermat inverse R, independently generated root table.

## Evidence
Ordinary O2 reference builder plus real CMake build/install; installed library equals ordinary
reference bytes. Candidate built with unchanged tools/arm_optimization.py and jobs=1.
Selected source bytes checked against frozen archive and baseline hashes where available.
All source/SDK dependencies snapshotted, compiler/tool identities and actual linked libraries
retained, immutable runner build lineage, objects and full disassemblies retained.
Source_commit in ordinary build report is inventory harness metadata, not frozen lane HEAD.

result.json contains precise counts, paths and limitations. promotion.patch adds only three
overlay files. Source/proof manifests and FINAL-BINDING.json bind selected source, tools,
libraries, raw samples and correctness proof. Parent independently reviews and publishes.
No main repository edits, commit or push.

## Limits
ASAN/UBSAN covers C oracle/glue, assembly uninstrumented; page/guard tests cover its accesses.
Full API libraries are ordinary O2, not sanitizer builds. ABI audit is static plus disassembly.
No NULL/physically short inputs, cross-OS or big-endian claims. 100 generated parity records
must not be described as 100 submitted official vectors. Shared campaign is not an isolated
noise study. Full native reference build stdout/stderr is combined, with reconstructed
make argv explicitly labeled. Seal/verification coordinator self-logs are excluded from
their own hashes to avoid circular binding; all original build/test/timing commands retained.
