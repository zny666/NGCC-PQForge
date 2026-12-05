# TSUOV_256 / sign-31: PROMOTE

Cache-only, pending independent parent review. Frozen HEAD `4b3a7cd11303037397425bde4b4fe79fd4db4ef2`, CSV 2070 rows. One parameter-specific NEON four-dot leaf approach; promoted TSUOV128 source/config entry preserved exactly.

E2E wall mean reduction **11.2871%**, median **11.1660%**; CPU mean **11.2530%**, median **11.1904%**. One formal sequence, 30 samples x three paired batches per side. E2E is each sample's complete keygen+sign+verify sum, without filtering.

Ordinary O2 reference configure/build/install and unchanged candidate builder passed, jobs=1. Installed reference bytes equal built bytes. Actual selected physical modules are libTSUOV_256.so, with Reference_Implementation and AArch64_Assembly metadata respectively.

Correctness: 100 complete generated KAT records per side, 1043284 bytes each, exact; 16 direct API cases, 47 actual verification rejections; full pk2170/sk64/signature2412 bytes and lengths, cross-verification, guards, offsets and immutable inputs. Exact 165-byte DRNG state and next64, two/three 256-bit draws replayed for keygen/sign. Independent integer oracle: 131460 cases, repeated under ASan/UBSan. Untimed full-output replay: 30 seeds per side, all six formal checksum lists match.

ARITHMETIC.md records source selection, dimensions, ranges, reduction, alias/tail and ABI reasoning. promotion.patch is parameter-only and replayed exactly. source-manifest.json, proof-manifest.json, commands.json and FINAL-BINDING.json bind source closure, tools, SDK, install/build receipts, actual modules, raw timings and full outputs. No main edits, commits, pushes or publication.

## Limitations

- Official submitted vectors not compared; generated parity is 100 records/side and official status NOKAT.
- ASan/UBSan instruments the independent oracle C harness only, not assembly or complete API libraries.
- No DRNG allocation-failure injection; actual verification failures and ignored-length contracts tested with fully backed buffers.
- ABI is static source and actual-disassembly audit; no dynamic callee-save sentinel probe.
- libSystem shared-cache runtime bytes not extracted; OS/SDK and actual load identities retained.
- Full timing-seed outputs are an explicitly untimed deterministic replay; the frozen timing runner itself emits checksums only.
- macOS single-thread execution is not hard CPU affinity; no exclusive retiming performed.
