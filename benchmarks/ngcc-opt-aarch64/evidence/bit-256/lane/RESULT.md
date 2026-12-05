# sign-02 / BiT-256: PROMOTE

Frozen HEAD `4b3a7cd11303037397425bde4b4fe79fd4db4ef2`; 2070 baseline rows.
One isolated eight-lane .S butterfly approach; one formal sequence, 3 paired batches of 30 per side.

| E2E Reduction | Wall | Process CPU |
|---|---:|---:|
| Mean | 3.660789% | 4.141247% |
| Median | 3.382563% | 3.624733% |

Complete keygen/sign/verify sum; 56-byte messages and original 48-byte sample-index seeds.
Gate: wall mean and median >=1%, CPU mean and median >0. No retiming.

Correctness: 100 generated KAT records/side, 1893484 bytes/side, exact full files. 12 direct API cases, 48 cross-verifications, 240 actual failure contracts and subsequent DRNG draws; guards, offsets and immutable inputs. 256 signed NTT pipelines match. Independent modular oracle: 116,136,720 lanes/run, all twiddles and legal layer bounds; 512 full transform and 256 incomplete base-multiplication checks. 46 additional full API records, including reconstruction of all 180 formal checksums with exact pk/sk/signatures/DRNG states and probes.

Full C ASan/UBSan passes without exclusions; BiT-256 DRNG rotate is corrected. Assembly and system libraries are uninstrumented. Official vectors were not compared.

Reference: ordinary O2 project builder and real CMake install, exact installed bytes. Candidate: unchanged arm_optimization.py, O2/jobs1/modulethreads1. All existing BiT-128 source bytes and default config entries preserved; only new BiT-256 selection and leaf/glue added.

Source/dependency closure, tool/SDK/library hashes, receipts, all commands/exits/full logs, raw wall/CPU samples and stages are sealed. See INSPECTION.md and result.json for scope and limitations. Cache only; no main edits, commit, push or publication. Parent independently reviews before promotion.
