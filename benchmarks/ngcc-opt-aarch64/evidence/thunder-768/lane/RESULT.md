# Thunder-768 Cache Result: PROMOTE

Frozen HEAD `4b3a7cd11303037397425bde4b4fe79fd4db4ef2`; verified CSV has 2070 rows and matches the frozen SHA-256. Baseline JSON retains a stale `table_rows=2054`; both counts are recorded without modifying supervision files. Candidate `hash-33`, physical and metadata parameter `Thunder-768`.

## Implementation
One narrow approach: add `glue/thunder768/CryptHash_AlgorithmInstance.c` and its exact parameter header, replacing only the C PHO definition with a declaration. The accepted `asm/pho.S`, Thunder-512 source bytes, assembly list, description, features and old override remain unchanged. The selected reference is Thunder-X86; supplied ARM C/header bytes match. PHO rotates 25 uint64 lanes with exact fixed offsets/immediates, caller-saved x1/x2 only, no stack and no out-of-state access.

Thunder-768 has a 768-bit rate, 832-bit capacity, 13 IV lanes, 12 digest lanes and 12 rounds. The submitted API ignores runtime digest requests and writes exactly 96 bytes. All domains, IVs, bit padding including the extra-zero-block case, feed-forward and byte order remain intact.

## Measured Complete Hash
Frozen runner binary and all source hashes match the prior source-bound runner. Original 48-byte sample-index seeds, 56-byte messages, 256 complete calls/sample, 30 samples in each of three paired batches. Exactly one formal sequence. All 90 raw wall/CPU samples per side, per-sample 256-call batch durations and public checksums are retained in `formal-*.json`. Full original messages and 96-byte digests bind every checksum in `formal-full-checksums.json`.

| Clock | Reference Mean (us) | Candidate Mean (us) | Mean Reduction | Median Reduction |
| --- | ---: | ---: | ---: | ---: |
| Wall | 0.310753212 | 0.278848264 | 10.2670% | 9.9373% |
| CPU | 0.313802083 | 0.281380208 | 10.3320% | 10.0000% |

Gate: >=1% wall mean and median, positive CPU mean and median. Observed gate `PASS`.

## Correctness
4100 complete generated KAT records per side match byte-for-byte: 4097 messages of 0..4096 bits and three full 2^23-bit messages. The cache harness changes only large-message printing from abbreviated to full; original generated files are also retained. Exit 2 denotes NOKAT because official vector comparison was not requested.

1496 direct API paired cases retain full messages, 96-byte digests, allocation bytes, exact return codes, guards, input immutability, offsets, negative/int-extreme runtime requests, all 165 DRNG state bytes and post-operation random bytes. The state is unchanged by each hash call. Independent Python integer arithmetic checks 300 PHO and full-permutation states plus 86 complete hashes including rate boundaries and extra padding. Full arithmetic input/output records are retained.

ASAN/UBSAN pass 65552 complete C-hash cases per side with offsets 0..7 and bit lengths 0..8193. Assembly is uninstrumented. Installed wrapper tests match 80 rejection cases, eight full successful outputs and three seed failures per side. Failure tests check exact status and unchanged buffers/lengths. The initial wrapper assertion expected -1 for NULL context; frozen source returns -7. That harness correction and failed attempt are archived.

## Build And Evidence
Reference: ordinary `build_ngcc.py`, jobs/workers 1, real CMake installation, installed module byte-identical to ordinary builder output. Candidate: unchanged `arm_optimization.py build`, parameter 768 only, O2/jobs1. Compiler/link argv, receipts, source dependency closure, tool hashes, SDK identity, install manifest, dynamic library identities, disassembly, full command exits/stdout/stderr and frozen source snapshots are retained.

`promotion.patch` contains only the new 768 glue/header and additive implementation configuration. Main repository was not edited; no commit, push, publication or spawned agents.

## Limits
- Official submitted vectors, optional 2^33-bit and million-iteration KAT not compared.
- ASAN/UBSAN instrument the hash C and C harness; assembly is uninstrumented and checked by explicit guards/oracle. Installed dynamic bridge/core are covered by parity/failure tests, not sanitizers.
- Raw upstream API tests use valid input/output allocations; no NULL upstream pointers, physically short allocations or huge message bits. Negative/int-extreme digest requests are tested and retain fixed96 behavior.
- Single-thread timing without hard CPU affinity; 90 samples per side, 256 complete calls/sample, one formal sequence.
- Parent independent review/rebuild and publication pending; all artifacts cache-only.
