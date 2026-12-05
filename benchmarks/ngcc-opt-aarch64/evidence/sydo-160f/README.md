# SYDO160f Field Optimization

Fixed 3x3 PMULL multiplication in GF(2^160), with exact 8+8+4-byte input loads and the reference polynomial reduction. The installed SM3, auxfunc and drng paths remain unchanged.

The public API median end-to-end time falls by 5.38% (1.056874x) versus the installed overlay. This meets the incremental 1% gate. Statistics use all 90 actual candidate wall samples (30 x 3), in microseconds. End-to-end is the per-sample keygen + sign + verify sum; P95 uses linear interpolation and standard deviation uses n-1.

Correctness includes exact full KAT bytes, an independent bit-polynomial oracle (35,616 comparisons), alias and ABI checks, and exact public API key/signature parity with cross-verification and rejection checks.

[Result](result.json), [accepted bindings](correctnessbindings/bindings.json), [source/build maps](source-buildmaps/), [six raw batches](raw6/), [manifest](manifest.json).
