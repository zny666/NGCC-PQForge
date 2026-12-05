# TRINE matrix component results

Two production AArch64 parameter modules are compared with their original
scalar matrix source compiled at O2. The benchmark binds the exact production
module exports and checks source snapshots, module hashes and every output.
These rows measure components; the main end-to-end table retains its prior measurements.

| Parameter | Component | Scalar median ns | Candidate median ns | Speedup |
|---|---|---:|---:|---:|
| TRINE-256-Balanced | matrix_mul | 18000.977 | 1916.992 | 9.390x |
| TRINE-256-Balanced | matrix_vec | 319.199 | 75.134 | 4.248x |
| TRINE-256-Balanced | transpose_vec | 448.547 | 54.146 | 8.284x |
| TRINE-256-Balanced | linear_combination | 13253.906 | 2194.824 | 6.039x |
| TRINE-256-ShortSig | matrix_mul | 17950.928 | 1873.291 | 9.583x |
| TRINE-256-ShortSig | matrix_vec | 318.542 | 75.104 | 4.241x |
| TRINE-256-ShortSig | transpose_vec | 448.761 | 54.359 | 8.255x |
| TRINE-256-ShortSig | linear_combination | 13177.246 | 2213.379 | 5.953x |

Each row contains 30 samples in each of three batches per side.
Raw samples are in [raw.csv](raw.csv); [results.json](results.json)
binds the compiler, production modules, source inputs and test drivers.

Each profile passed 710 arithmetic/alias cases and 1,443,340 checked output
elements, plus 80 production-module guard/ABI cases and 80 standalone
ASan/UBSan cases. Both 256 parameters passed three strict KAT records;
both 128 parameters passed ten records. The two 512 KAT runs and the
new full-algorithm acceptance/measurement remain pending.
See [validation.json](validation.json) for hashes, scope and logs.
