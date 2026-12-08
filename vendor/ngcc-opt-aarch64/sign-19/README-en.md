# Phoenix AArch64 overlay

[中文](README.md)

`Phoenix-SHAKE-256f` uses the FEAT_SHA3 Keccak permutation and fused short PRF
and thash entries in `asm/keccak.S`. The glue preserves the original SHAKE256
state layout, context reset, address encoding, message processing and public
API. Other SHAKE profiles retain their published implementations. Global
assembly remains `asm/sm3.S`; Keccak is added only in the 256f override.

All 16 supported base profiles passed complete reference, published-predecessor
and candidate KATs: 48 full runs against the original strict digest anchors.
All 16 also passed protocol parity against both baselines, with eight cases
per baseline, plus mathematical, ABI, protected-page and ISA checks. The ten
SHAKE profiles include independent Keccak/SHAKE256, state/chunk, PRF/thash and
guard checks. Candidate-only Keccak symbols occur solely in the 256f module.
The four restricted SM3 profiles and their four failed Wide variants retain
their original status in the complete 24-profile source contract.

Isolated 256f timing used four serial, exclusive sets, each with 30 samples
in three batches per side and 56-byte messages. Formal/confirmation reference
speedups are 1.057336x / 1.057401x; published-predecessor speedups are
1.052700x / 1.054708x. This is a verified positive increment below the campaign
2.5x qualification threshold. Every raw sample, public-case digest and
statistical summary was independently recomputed. Exactly four operation rows
were replaced in the 2050-row comparison table.

The parent verification cache retains complete source and binary receipts,
all KAT/protocol/oracle logs, the four raw timing sets, native compiler/SDK/OS
and linked-library identities, and original non256f results and modules.
The normalized evidence archive passed member-by-member readback verification
for all 118,829 members. Supplemental recipe links have explicit target/member
hashes and regular-file archive copies. The production ledger records sampling
per profile, preserving original non256f sample counts and data.
