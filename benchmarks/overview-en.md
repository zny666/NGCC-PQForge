# Three-platform performance Overview CSV guide

[中文](overview.md)

[Complete CSV](overview.csv) · [Platform data index](README-en.md)

`overview.csv` aligns each platform's reference and currently adopted optimized performance by operation, showing optimization ratios within each platform and measurements across platforms. It covers 119 candidates, 589 parameters, and 2295 operation rows, with 22 columns.

The first 7 columns are `category`, `candidate_id`, `algorithm`, `parameter`, `backend`, `api`, and `operation`, using reference-table identities. Data are aligned by candidate ID, parameter, API, and operation; `backend` is `Reference_Implementation`.

The next 5 columns for each of `aarch64`, `rva23`, and `x86_64` are: `baseline_us`, the reference mean; `best_us`, the mean of the currently adopted optimized implementation; `speedup`, their ratio; and `baseline_cycles_estimated` and `best_cycles_estimated`, the corresponding estimated cycle counts. Times are in µs. Ratios have an x suffix; values below 1 mean the adopted implementation is slower than the reference baseline. `best_us` is a mean; the lowest individual time is `min_us` in each platform CSV.

Values without measurements, excluded values, and restricted values are blank. Ratios are blank when either mean is missing or the optimized mean is zero. Measured x86_64 data have not yet been published.

`end_to_end` sums keygen, encaps, and decaps for KEMs, and keygen, sign, and verify for signatures; it uses complete_protocol for key exchange and hash for hashes. Existing end_to_end rows in optimized CSVs are used directly; otherwise the above rule applies. Missing required operations leave the result blank.

Estimated cycles = mean µs × frequency GHz × 1000, rounded to an integer. ARM uses an assumed 4.5 GHz for M4 Pro performance cores, and RVA23 uses K3's recorded 2.2 GHz. See the [configuration](overview-frequencies.json) for frequencies and their basis. These are frequency estimates: the original measurements did not record hardware cycle counts, and ARM measurements did not pin cores or record effective frequency.

Inputs are each platform's reference and adopted optimized CSVs; see the [performance index](README-en.md). Each platform uses its own reference baseline, and sampling conditions may differ. The corresponding algorithm evidence documents describe paired gains and validation scope for specific changes.

Generate with `python3 tools/generate_benchmark_overview.py`. `python3 tools/generate_optimized_comparison.py` also updates this CSV and guide.


## Memory and size data

The [AArch64 combined memory and size table](ngcc-opt-aarch64/memory/comparison.csv) provides resource usage and output lengths for both sides.
See the [memory collection guide](../docs/en/memory-collection.md) for its methods.
