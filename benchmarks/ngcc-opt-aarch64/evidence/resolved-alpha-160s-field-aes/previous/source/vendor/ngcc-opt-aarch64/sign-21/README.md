# ReSolveD-alpha AArch64 Overlay

160f/256f additionally use PMULL field multiplication and AES instructions.
384f/384s now include the GF384 component candidate described in
[GF384.md](GF384.md): full/narrow PMULL multiplication and VOLE/ZK Horner updates.
The four other parameters retain the existing SM3 aux/DRNG overlay. Parameter
identities, field headers, key/signature packing and protocol source are unchanged.

The GF384 candidate has passed all-eight full KAT and component arithmetic,
transcript, page/alias and ABI checks. Its component measurements and complete
raw samples are in [the component results](../../../benchmarks/ngcc-opt-aarch64/components/sign-21/).
Full algorithm acceptance and end-to-end measurements remain pending; the
384f/384s rows in the main performance table still describe the preceding code.

- GF64: `X^64 + X^4 + X^3 + X + 1`.
- GF160: `X^160 + X^5 + X^3 + X^2 + 1`, canonical 20-byte packing.
- GF256: original Karatsuba and reduction with PMULL replacing `poly64_mul`.
- 160f encryption: AES-192, 24-byte key, 12 rounds; PRG zero-pads its 20-byte seed.
- 256f encryption: AES-256, 32-byte key, 14 rounds.
- PRG: four independent blocks share the expanded key; the original 15-byte IV,
  single-byte tweak/counter wrap and tail truncation are preserved.
- TCCR: key/input construction and two-block feed-forward are unchanged.
- AES cache is thread-local; no process-global key races are introduced.

`glue/fields.c`, `enc.c`, `prg.c`, and `tccr.c` originate from byte-identical
160f/256f reference files and compile against each parameter's own headers.
No replacement of `fields.h`, namespace, ABI, alignment or type definitions occurs.

## Published 160f/256f verification

The parent built with `-j14` and completed:

1. `tests/math_oracle.py` with `field_bridge.c` compiled against each parameter's
   exact headers. Covers all nine exported binary fields; exhaustive monomial
   products for GF64/160/256, randomized values, narrow operands, aliases and
   canaries. Retained wide-field exports are checked even though only 160f/256f
   enable the new source replacement.
2. `tests/protocol_oracle.py` in isolated module processes. Checks independent
   integer AES/PRG/TCCR, deterministic full key/signature bytes, DRNG state,
   length/message/signature rejection; `--full-rejection` flips every signature
   byte for the 56-byte message.
3. `tests/page_abi.c` plus `abi_probe.S`: guard pages, exact packed field loads and
   stores, valid alias cases and AAPCS64 integer-argument API preservation.
   Aggregate-return field ABI is exercised by the header-typed C bridge; it is
   not passed through the generic integer-register assembly probe.
4. All eight frozen KAT manifests, including the unchanged slow parameters.
5. Serial paired end-to-end timing and independent confirmation: 30 samples
   per batch, three batches, 56-byte messages, one operation per sample.
   Every batch's raw measurements and public-byte digests were checked.

Confirmed KeyGen+Sign+Verify wall-time speedups are 10.529x for 160f and
10.440x for 256f against the frozen reference, and 10.259x/10.307x against
the independently rebuilt published predecessor. The performance table uses
the confirmation samples. The six unchanged profiles retain their published
measurements and raw evidence.

Source pins, full KAT outputs, exhaustive signature-byte rejection results,
ABI/page logs and raw timing batches are retained outside the repository in
the parent-owned `round2-resume/resolved-parent` cache. Its release ledger
binds the source and eight-profile correctness evidence to the measured modules.
The original static handoff and pins remain in `round2-resume/sign-21`.
