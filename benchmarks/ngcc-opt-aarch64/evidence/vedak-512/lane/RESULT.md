# Vedak-512: PROMOTE

One parameter-local approach replaces `apply_S` with a 320-byte leaf AArch64
NEON routine. Each byte is split into two nibbles, substituted through a
register-resident 16-entry table, and recombined. All bytes of the surrounding
reference implementation remain unchanged, including 40-round scheduling,
linear/permutation layers, padding, bit tails, runtime digest selection and
squeezing. The new overlay maps only `Vedak-512`.

Frozen PQForge HEAD: `408916e27cced1a6814ae0e7cb9815bef505b5f0`.
The ordinary build receipts retain upstream source identity separately:
`455fed5b6879ad7d5e2dbc4af68b73dc0ca5d999`.
Reference uses `build_ngcc.py`; candidate uses `arm_optimization.py build`.
Both compile at O2 with their actual normal flags and true backend metadata.

## Correctness

- 4,100 generated complete KAT records per side compare byte-for-byte:
  4,097 message lengths 0..4096 bits and three 2^23-bit messages.
  Both harness exits are 2/NOKAT because submitted vectors were not supplied.
- The unchanged parent verifier passes 1,988 exact paired API/DRNG checks:
  complete output allocations, return codes, input immutability, guards,
  unaligned byte offsets, tails, rate boundaries, multiple blocks, invalid
  requested digest lengths and supported 512/768/1024-bit requests.
- Independent Boolean-minterm arithmetic verifies every byte substitution;
  independent matrix/bitwise rotation code verifies 128 complete p40 states.
  Round constants are the frozen vendor constants.
- 4,096 guarded assembly offset cases and two inaccessible-page boundaries
  pass. The assembly leaf uses x0-x2/v0-v3 only and leaves callee-saved
  registers, x18 and the stack untouched. Public exports/imports match.
- ASan+UBSan instruments the C oracle and included candidate hash C, including
  18,435 dense valid API bit-length cases. Assembly and dynamically loaded
  production modules are uninstrumented; the guard/page tests cover assembly
  access bounds separately.

The initial oracle run caught two transcribed truth-mask errors in the test
oracle. Its source, stderr, exit and binaries are retained. Correcting those
test constants required no candidate change and no second approach.

## Complete API Timing

One formal series: three paired batches, 30 samples per side per batch,
alternating installed/candidate, candidate/installed, installed/candidate.
Each sample times 256 complete `pqf_ngcc_hash` calls on a 56-byte message.
The retained native wall/CPU batch totals are normalized by 256; all paired
full public checksums match. The shared four-slot allocation and one thread
per native task were retained; there was no exclusive formal rerun.

| Clock | Reference Mean / Median | Candidate Mean / Median | Reduction Mean / Median |
| --- | --- | --- | --- |
| Wall | 3.132429 / 3.124918 us | 1.967960 / 1.962402 us | 37.174637% / 37.201477% |
| CPU | 3.133854 / 3.125000 us | 1.969141 / 1.964844 us | 37.165531% / 37.125000% |

The supplied `review_hash_samples.py` recomputes the PASS gate from all six
raw files. Wall mean and median exceed the 1% threshold; CPU mean and median
are positive. Hash and end-to-end denote the same complete API operation.
Allocation/setup, seed schedule, validation and checksum computation occur
outside timed regions. Formal instance metadata requests 512 bits; the
separate direct API checks cover the other accepted runtime digest requests.
No hard CPU affinity was applied.

## Sealed Artifacts

`result.json` has schema 1 and status `PROMOTE`, with `summary` in normalized
nanoseconds, the parent `statistics` in microseconds, `raw` bindings,
`libraries`, correctness, limitations and manifest/patch references.
`source-manifest.json` binds the frozen archive, selected sources, expanded
compiler dependencies, cached headers/toolchain and frozen runner lineage.
`proof-manifest.json` binds build/probe/test/timing command argv, exits,
separate stdout/stderr, binaries and raw evidence.
`sealed.json` hashes the result, report, manifests and promotion patch.

Each raw timing JSON uses schema 1: `measurements` and `cpu_measurements`
contain 30 `{hash: normalized_ns}` objects; `hash_batch_elapsed_ns` and
`hash_batch_cpu_elapsed_ns` retain 30 integer native batch totals.
`hash_repetitions` is 256, `public_case_fnv1a64` contains 30 full message/digest
checksums including lengths, and `actual_backend` comes from module metadata.
The frozen runner's original build receipts include its fifth source unit,
`support.c`, as well as its four main units and dependency closure.

`promotion.patch` creates exactly three files under
`vendor/ngcc-opt-aarch64/hash-27`: the assembly, parameter-local C bridge and
one-parameter mapping. Patch application was checked against the frozen
installed project. Source snapshots, original/failed binaries and dependency
archives remain in this lane cache. Parent alone applies and publishes;
the main repository was not edited, committed or pushed.
