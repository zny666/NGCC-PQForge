# Native performance results

Processed 619 profiles: 5 excluded, 610 pass, 4 restricted.

`performance.json` retains verified raw operation samples and source/binary fingerprints. `performance.csv` provides per-operation statistics; `statuses.csv` includes exclusions and failures.

[Data quality audit](data-quality.md) independently checks coverage, source hashes, all statistics and CSV fields, and records sampling and timing limitations.

This macOS collection uses one worker without hard CPU binding or asserted core isolation. UVW signature and the two TRINE-512 profiles remain excluded by policy. Zero durations are explicitly clock-limited observations. Warmup, validation and result I/O are excluded from operation timings; the complete KEX protocol includes both peers and protocol bookkeeping.

Full execution logs, process identities and invalidated samples remain in the local collection cache. API sample validation and full KAT coverage are recorded separately.
