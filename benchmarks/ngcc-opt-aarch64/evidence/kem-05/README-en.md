# BIKE-MLThre (kem-05) optimization evidence

[中文](README.md) · [Adopted CSV](../../comparison.csv) · [Source configuration](../../../../vendor/ngcc-opt-aarch64/kem-05/implementation.json)

For BIKE_v2_256 and BIKE_v2_512, sparse multiplication uses contiguous-span word rotations. Extended Euclid inversion tracks degree bounds for both coefficient polynomials and updates only their active word spans, retaining cyclic rotation as a fallback at the ring boundary. Decoder counting splits each cyclic shift into two contiguous spans and accumulates all position counts with NEON. uint16 counters cover DV=273 in the 512 parameter. Threshold metrics and the main flip decision share the same per-iteration counts; masked flips skip unselected positions. Syndrome update timing, model inputs, threshold policy and iteration order are retained. The 128 parameter retains its existing source paths.

| Parameter | End-to-end mean speedup | Median speedup | Samples per side |
| --- | ---: | ---: | ---: |
| BIKE_v2_256 | 1.148× | 1.168× | 15 |
| BIKE_v2_512 | 1.299× | 1.260× | 15 |

Ratios compare against the frozen AArch64 implementation adopted at task start. Measurements alternate baseline/optimized order by batch, with 56-byte messages and one API thread on Apple M4 Pro/macOS. Each end-to-end sample sums the three API operation times. CSV times use µs; estimated cycles assume 4.5 GHz.

Native kernel comparisons passed 58 boundary and random cases. Full API comparisons passed 24 cases, checking all output bytes, lengths, return values, RNG states and mutated ciphertexts/signatures. Both parameter-specific full KATs passed.

External cache: `/Users/bytedance/Library/Caches/pqforge-arm-optimization/hep-vdoo-bike-deeper/`. Evidence: `confirmation/kem-05/<parameter>/receipt.json`, `optimized/kem-05/kem-05.build.json`, `oracle.json`, `api-diff.json`, `kat.json`. Raw samples, module binaries, source snapshots and build options remain outside the repository. Only adopted sources, final CSVs and bilingual notes are published.

Polynomial shift-XOR in inversion combines adjacent words with NEON and accesses the next tail word only when a carry exists. The kernel and inversion function passed 90 ASan/UBSan comparisons, covering 0/63/64-bit shifts, maximum-degree boundaries, monomial inverses and noninvertible inputs. Native inversion additionally matches the frozen module on dense, low-degree and noncanonical inputs; see `sanitize-poly.json` and `oracle.json` in the cache.

Decoder counting passed 8 additional ASan/UBSan comparisons covering ring boundaries, the full counter range and noncanonical syndrome bytes. See `sanitize-deep.json` in the cache.
