# Functional validation and delivery evidence

[中文](README.md)

- [ngcc/verification.json](ngcc/verification.json) and [ngcc/verification.tsv](ngcc/verification.tsv): current functional and KAT evidence by candidate and parameter, retaining restricted and pending states.
- [source-delivery.json](source-delivery.json): acceptance summary for compilation, loading, installation, and consumer programs in the initial source delivery.
- [source-layout-validation.json](source-layout-validation.json): acceptance summary after source directory reorganization.

Each record describes its own validation scope. Passing source delivery acceptance does not establish completion of full KATs for every parameter. Performance measurements are stored in `benchmarks/`.

`tools/complete_ngcc_stage4.py` writes subsequent summaries to fixed filenames under `ngcc/`: `integration.json`, `verification.json`, `verification.tsv`, `completion.json`, `source-promotion.json`, `deployment.json`, and `uvw.json`. Raw logs and stage snapshots remain in external caches.
