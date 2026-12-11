# RVA23 optimized performance

[中文](README.md)

[Complete CSV](comparison.csv) · [Three-platform Overview](../overview-en.md) · [Candidate index](../../vendor/CANDIDATES-en.md)

The adopted implementations cover 104 candidates, 503 parameters, and 1996 operation rows.
The CSV is the complete adopted performance table, retaining operation and end-to-end means, medians, P95,
standard deviations, ranges, and sample counts. When multiple adopted measurements exist for the same
candidate, parameter, and API, the complete group with the lower valid end-to-end mean is selected together
with its corresponding source and evidence. Operation statistics remain paired with that implementation.
See the CSV and Overview for current gains.
Gain tables in the [evidence](evidence/) pages are synced to this CSV as the single source of truth
(the reference side comes from `benchmarks/ngcc/rva23/comparison.csv`; the ratio is the exact quotient of
the sums of operation means). Earlier exploratory values kept in page prose are labelled with their sample
counts so they can be told apart.
The two K3 measurement boards are the same model, pinned to 2.2 GHz by the `userspace` governor, with the
same kernel and toolchain, and are merged as one platform: a fresh reference rebuild reproduces the
published reference values (within 0.2% for sign-05 tight/loose, 0.07% for sign-13 GreatWall512s).

Measurements use SpacemiT K3, an RVA23U64 subset with VLEN=256, pinned to cpu2 at a recorded 2.2 GHz,
kernel 6.18.3, Bianbu GCC 15.2.0, and single-thread CLOCK_MONOTONIC_RAW timing.
The CSV records actual sample counts. Candidate notes in [evidence](evidence/) describe paired measurements,
API/KAT validation, and implementation methods. Performance statistics do not extend the recorded validation scope.

See the [RVA23 source overlays](../../vendor/ngcc-opt-rva23/) and [same-platform reference data](../ngcc/rva23/).
ISA evidence must record the RVA23U64 subset, actual ISA string, and missing extensions; kernels must not
depend on absent extensions. The current K3 reference conditions lack Zacas/Zabha/Zicclsm.

Raw samples, build/run records, and source/binary snapshots remain in the external cache.
Each candidate evidence directory is limited to 100,000 bytes. Check with `python3 tools/check_evidence_size.py`.

## Memory and size data

The **[combined table](memory/comparison.csv)** lists reference and optimized memory, sizes, statuses and
differences in each configuration row. The [memory directory](memory/README-en.md) holds optimized module and
operation data, both sides' size details, statuses, summaries and rebuildable samples.
The [reference memory directory](../ngcc/memory/rva23/README-en.md) holds the reference side;
see [memory collection](../../docs/en/memory-collection.md) for methods.
Memory is collected on Linux/glibc, so absolute byte counts are not comparable with the AArch64
macOS/Apple-allocator figures.
