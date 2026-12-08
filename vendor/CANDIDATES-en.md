# Candidate names and directory IDs

[中文](CANDIDATES.md)

This index covers all 119 candidates. IDs retain NGCC harness candidate identifiers; the numeric portion distinguishes candidates. See parameter definitions in candidate sources for security parameters and concrete algorithm instances. Baseline and architecture optimization directories use matching IDs.

Names and IDs come from [candidate metadata](../metadata/ngcc/candidates.json). Use page or editor search to find an algorithm name or directory ID, and click source links to open the corresponding directory. Each category is sorted by algorithm name.

Common mappings: **Scloud+ → `kem-35`**, **MAMBA-Frost → `kem-20`**, **Aigis-Enc+ → `kem-01`**.

| Prefix | Category | Count |
|---|---|---:|
| `kem` | Key encapsulation | 41 |
| `sign` | Digital signatures | 34 |
| `kex` | Key exchange | 9 |
| `hash` | Hashing | 35 |

Optimization directories follow “target / candidate ID / backend”: for example, `ngcc-opt-aarch64/kem-35/neon/` is the Scloud+ AArch64 NEON implementation. Optimization columns link to sources currently in architecture directories. `—` indicates that the candidate has not yet been integrated into an architecture optimization directory. See the [target guide](ngcc-opt-rva23/README-en.md) for RVA23 implementation status.

## Key encapsulation (KEM)

| Algorithm name | Candidate ID | Baseline sources | Integrated optimized sources |
|---|---|---|---|
| Aigis-Enc+ | `kem-01` | [Source](ngcc/kem-01) | — |
| Amoeba | `kem-02` | [Source](ngcc/kem-02) | — |
| BAG-Loong | `kem-03` | [Source](ngcc/kem-03) | — |
| BAG-Piglet | `kem-04` | [Source](ngcc/kem-04) | — |
| BIKE-MLThre | `kem-05` | [Source](ngcc/kem-05) | — |
| BRA | `kem-06` | [Source](ngcc/kem-06) | — |
| BRQC | `kem-07` | [Source](ngcc/kem-07) | — |
| BW-KEM | `kem-08` | [Source](ngcc/kem-08) | — |
| C-Multi-UR-AG | `kem-10` | [Source](ngcc/kem-10) | — |
| CheetahKEM | `kem-09` | [Source](ngcc/kem-09) | — |
| COMPASS-KEM | `kem-11` | [Source](ngcc/kem-11) | — |
| CTL Algorithm | `kem-12` | [Source](ngcc/kem-12) | — |
| DKEM (Ding Key Encapsulation) | `kem-13` | [Source](ngcc/kem-13) | — |
| DTRU | `kem-14` | [Source](ngcc/kem-14) | — |
| FLIT | `kem-15` | [Source](ngcc/kem-15) | — |
| HARE | `kem-16` | [Source](ngcc/kem-16) | — |
| Hybrid Equivalent Punctured and Quasi-Cyclic | `kem-17` | [Source](ngcc/kem-17) | — |
| LoongKEM | `kem-18` | [Source](ngcc/kem-18) | — |
| Lore | `kem-19` | [Source](ngcc/kem-19) | — |
| MAMBA-Frost | `kem-20` | [Source](ngcc/kem-20) | — |
| MAMBA-Viper | `kem-21` | [Source](ngcc/kem-21) | — |
| Mithril | `kem-22` | [Source](ngcc/kem-22) | — |
| Mito | `kem-23` | [Source](ngcc/kem-23) | — |
| MORNING-Scabbard | `kem-24` | [Source](ngcc/kem-24) | — |
| NEV | `kem-25` | [Source](ngcc/kem-25) | — |
| NSS-HQC | `kem-26` | [Source](ngcc/kem-26) | — |
| NTRE Key Encapsulation Mechanism | `kem-27` | [Source](ngcc/kem-27) | — |
| OAEP-NTRU | `kem-28` | [Source](ngcc/kem-28) | — |
| Polar-KEM | `kem-29` | [Source](ngcc/kem-29) | — |
| PolarLAC | `kem-30` | [Source](ngcc/kem-30) | — |
| QIMEN-PIKE | `kem-31` | [Source](ngcc/kem-31) | — |
| Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | `kem-32` | [Source](ngcc/kem-32) | — |
| QUBE | `kem-33` | [Source](ngcc/kem-33) | — |
| Rudraksh2 | `kem-34` | [Source](ngcc/kem-34) | — |
| Scloud+ | `kem-35` | [Source](ngcc/kem-35) | [x86_64 / avx2](ngcc-opt-x86_64/kem-35/avx2)、[aarch64 / neon](ngcc-opt-aarch64/kem-35/neon) |
| TRIKE | `kem-36` | [Source](ngcc/kem-36) | — |
| TriQ-KEM | `kem-37` | [Source](ngcc/kem-37) | — |
| UVW Key Encapsulation Mechanism | `kem-38` | [Source](ngcc/kem-38) | — |
| Weaver | `kem-39` | [Source](ngcc/kem-39) | — |
| YuanYang.KEM | `kem-40` | [Source](ngcc/kem-40) | — |
| ZEN | `kem-41` | [Source](ngcc/kem-41) | — |

## Digital signatures

| Algorithm name | Candidate ID | Baseline sources | Integrated optimized sources |
|---|---|---|---|
| Aigis-Sig+ | `sign-01` | [Source](ngcc/sign-01) | — |
| BIT: Bimodal Triangular distribution based lattice signatures | `sign-02` | [Source](ngcc/sign-02) | — |
| CEDRUS+C | `sign-03` | [Source](ngcc/sign-03) | — |
| CEDRUSɑ | `sign-04` | [Source](ngcc/sign-04) | — |
| Chinith | `sign-05` | [Source](ngcc/sign-05) | — |
| COMPASS-SIG | `sign-06` | [Source](ngcc/sign-06) | — |
| CS | `sign-07` | [Source](ngcc/sign-07) | — |
| DARTS | `sign-08` | [Source](ngcc/sign-08) | — |
| DOVE | `sign-09` | [Source](ngcc/sign-09) | — |
| Facto-DSA | `sign-10` | [Source](ngcc/sign-10) | — |
| FlexTree | `sign-11` | [Source](ngcc/sign-11) | — |
| Galas Signature Scheme | `sign-12` | [Source](ngcc/sign-12) | — |
| GreatWall Signature Algorithm | `sign-13` | [Source](ngcc/sign-13) | — |
| Lynxer | `sign-14` | [Source](ngcc/sign-14) | — |
| MORNING-ATLAS | `sign-15` | [Source](ngcc/sign-15) | — |
| Octarine | `sign-16` | [Source](ngcc/sign-16) | — |
| OPS Digital Signature Algorithm | `sign-17` | [Source](ngcc/sign-17) | — |
| Origami | `sign-18` | [Source](ngcc/sign-18) | — |
| Phoenix | `sign-19` | [Source](ngcc/sign-19) | — |
| Qing Luan | `sign-20` | [Source](ngcc/sign-20) | — |
| ReSolveD-ɑ | `sign-21` | [Source](ngcc/sign-21) | — |
| Rhyme | `sign-22` | [Source](ngcc/sign-22) | — |
| Shuttle | `sign-23` | [Source](ngcc/sign-23) | — |
| Sigurd | `sign-24` | [Source](ngcc/sign-24) | — |
| SQIsign2D-push1/2 | `sign-26` | [Source](ngcc/sign-26) | — |
| SQIsign2D2 | `sign-25` | [Source](ngcc/sign-25) | — |
| SQIsignTriangle | `sign-27` | [Source](ngcc/sign-27) | — |
| SYDO | `sign-28` | [Source](ngcc/sign-28) | — |
| Tins | `sign-29` | [Source](ngcc/sign-29) | — |
| TRINE | `sign-30` | [Source](ngcc/sign-30) | — |
| TSUOV | `sign-31` | [Source](ngcc/sign-31) | — |
| UVW signature | `sign-32` | [Source](ngcc/sign-32) | — |
| VDOO: Vinegar-Diagonal-Oil-Oil | `sign-33` | [Source](ngcc/sign-33) | — |
| YuanYang.DSA | `sign-34` | [Source](ngcc/sign-34) | — |

## Key exchange

| Algorithm name | Candidate ID | Baseline sources | Integrated optimized sources |
|---|---|---|---|
| ADKEX (Authenticated Ding Key Exchange) | `kex-01` | [Source](ngcc/kex-01) | — |
| AFS-KEX | `kex-02` | [Source](ngcc/kex-02) | — |
| CreTAKE | `kex-03` | [Source](ngcc/kex-03) | — |
| DKEX (Ding Key Exchange) | `kex-04` | [Source](ngcc/kex-04) | — |
| Loom | `kex-05` | [Source](ngcc/kex-05) | — |
| MAMBA-NIKE | `kex-06` | [Source](ngcc/kex-06) | — |
| NEV-AKE | `kex-07` | [Source](ngcc/kex-07) | — |
| NIIKE | `kex-08` | [Source](ngcc/kex-08) | — |
| TriQ-KEX | `kex-09` | [Source](ngcc/kex-09) | — |

## Hashing

| Algorithm name | Candidate ID | Baseline sources | Integrated optimized sources |
|---|---|---|---|
| AFS-TrEDM | `hash-01` | [Source](ngcc/hash-01) | — |
| AXIS: Advanced eXpandable Iterative Stream-based Hash | `hash-02` | [Source](ngcc/hash-02) | — |
| C Hash | `hash-03` | [Source](ngcc/hash-03) | — |
| CHAMP | `hash-04` | [Source](ngcc/hash-04) | — |
| Cryptographic Hash Algorithm uHash | `hash-05` | [Source](ngcc/hash-05) | — |
| Cuishen | `hash-06` | [Source](ngcc/hash-06) | — |
| Dragon Hash Family | `hash-07` | [Source](ngcc/hash-07) | — |
| Duet | `hash-08` | [Source](ngcc/hash-08) | — |
| Eijen Hash Function | `hash-09` | [Source](ngcc/hash-09) | — |
| FEILIAN | `hash-10` | [Source](ngcc/hash-10) | — |
| Garnet | `hash-11` | [Source](ngcc/hash-11) | — |
| Iphe | `hash-12` | [Source](ngcc/hash-12) | — |
| JuziHash | `hash-13` | [Source](ngcc/hash-13) | — |
| Laurus | `hash-14` | [Source](ngcc/hash-14) | — |
| Litchi | `hash-15` | [Source](ngcc/hash-15) | — |
| LLH | `hash-16` | [Source](ngcc/hash-16) | — |
| MasterCube | `hash-17` | [Source](ngcc/hash-17) | — |
| Megascon Hash Function | `hash-18` | [Source](ngcc/hash-18) | — |
| MoFang Hash Function | `hash-19` | [Source](ngcc/hash-19) | — |
| Mozi Hash Function | `hash-20` | [Source](ngcc/hash-20) | — |
| Neulaser | `hash-21` | [Source](ngcc/hash-21) | — |
| Pavelor: A Highly Secure Hash Algorithm for Software Implementation | `hash-22` | [Source](ngcc/hash-22) | — |
| QILIN | `hash-23` | [Source](ngcc/hash-23) | — |
| QuantaSylva Hash | `hash-24` | [Source](ngcc/hash-24) | — |
| TaiChi | `hash-25` | [Source](ngcc/hash-25) | — |
| The Hash Function CHIME | `hash-26` | [Source](ngcc/hash-26) | — |
| The Vedak Hash Function Family | `hash-27` | [Source](ngcc/hash-27) | — |
| The XRH-1 Hash Function | `hash-28` | [Source](ngcc/hash-28) | — |
| The XRH-2 Hash Function | `hash-29` | [Source](ngcc/hash-29) | — |
| The ZC-DM Hash Function | `hash-30` | [Source](ngcc/hash-30) | — |
| The ZC-DMC Hash Function | `hash-31` | [Source](ngcc/hash-31) | — |
| The ZC-EDMC Hash Function | `hash-32` | [Source](ngcc/hash-32) | — |
| Thunder Hash Family | `hash-33` | [Source](ngcc/hash-33) | — |
| WChain Hash Function | `hash-34` | [Source](ngcc/hash-34) | — |
| Wish Hash Function | `hash-35` | [Source](ngcc/hash-35) | — |
