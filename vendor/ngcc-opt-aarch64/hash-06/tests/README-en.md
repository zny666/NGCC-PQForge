# Cuishen Validation

[中文](README.md)

The dual-stream OCTARX retains all 64 rounds, eight-round message-register renaming, and the original output-store order.
Chaining state and counters remain in SIMD registers; XAR fuses rotation and XOR, and EOR3 combines round keys.
d8/d9 are saved in unused space in the original 96 B stack frame. The implementation requires AdvSIMD and FEAT_SHA3,
with native instruction-set support checked by the builder.

The final key directly copies the numerical chaining state, then parses arbitrary tail lengths using the original partial-bit rules.
The integer model verifies round counts, constants, two-word counters, feed-forward, and input/output overlap semantics.

`oracle.py` reads IV and constant literals from the SHA-256-pinned reference source and independently implements
the 64-round recurrence and complete hash. Tests cover random constants, random counters, unaligned addresses,
input/key/constant aliasing, word-by-word output overlap, digest canaries, invalid public-API inputs,
basic AAPCS64 preservation, and macOS protected pages at exact tail addresses.

First build all three parameter modules with the repository builder, then build the test probe independently:

```sh
clang -arch arm64 -O2 -fPIC -march=armv8-a+simd \
  -dynamiclib tests/abi.S -o /tmp/cuishen-abi.dylib
python3 tests/oracle.py --parameter 512 \
  --module /absolute/path/to/libCuishen-512.so \
  --module-sha256 MODULE_SHA256 \
  --reference /absolute/path/to/CryptHash_Cuishen-512.c \
  --reference-sha256 REFERENCE_SHA256 \
  --witness /tmp/cuishen-abi.dylib \
  --output /absolute/path/to/new-oracle-512.json
```

The 768 and 1024 parameters use their respective modules and frozen reference sources. `verify.py` separately compares
the frozen modules, original C kernel, and public API. Before release, use all four frozen KAT families
(including long messages and loop) and check the final module's instruction set. Both formal and confirmation
measurements use 56 B, 256 repetitions, and 30×3 samples; also measure the direct predecessor and long messages
with 4096 B / 32 repetitions.

All three parameters passed the independent integer model, differential tests, ABI checks, protected-page checks,
and 12 complete frozen KATs. Two short-message measurements achieved 2.19–2.26× against the frozen reference
and 1.47–1.56× against the previous version; 4096 B long messages achieved 2.34–2.39× against the frozen reference
and 1.46–1.57× against the previous version. Every parameter improved, but none has yet reached 2.5×.
