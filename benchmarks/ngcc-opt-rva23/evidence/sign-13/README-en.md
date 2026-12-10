# sign-13 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-13/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| GreatWall128f<br>GreatWall128s<br>GreatWall192f<br>GreatWall192s<br>GreatWall256f<br>GreatWall256s | [aes_impl_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-13/aes_impl_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| GreatWall128f | 3.25x | 15 |
| GreatWall128s | 5.77x | 15 |
| GreatWall192f | 2.72x | 15 |
| GreatWall192s | 6.36x | 15 |
| GreatWall256f | 2.65x | 15 |
| GreatWall256s | 7.02x | 15 |
Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.

## Coverage extension and exclusion

This round measures and publishes `GreatWall128s/192s/256s`, which the config had long declared but never published (+3 modules). The three "s" variants gain substantially: **5.77x / 6.36x / 7.02x, all `target`** - their signing path leans much harder on AES-CTR expansion, which is exactly what `aes_impl_rvv.c` replaces.

**`GreatWall512f` and `GreatWall512s` are excluded**: they use the same `aes_impl.c` and the substitution does apply, but measures only **1.01x / 1.00x**, so AES is not their bottleneck at the 512 level. Following the existing discipline (e.g. DTRU-Prime excluded at 0.996x), parameters with no gain are not counted as adopted coverage and were removed from `implementation.json` and the CSV. Full KAT passes 8/8, including the two excluded ones.
