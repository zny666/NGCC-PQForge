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

- **Aigis-Enc+** · `kem-01` · Reference：[Source](ngcc/kem-01) · Optimized：—
- **Amoeba** · `kem-02` · Reference：[Source](ngcc/kem-02) · Optimized：—
- **BAG-Loong** · `kem-03` · Reference：[Source](ngcc/kem-03) · Optimized：—
- **BAG-Piglet** · `kem-04` · Reference：[Source](ngcc/kem-04) · Optimized：—
- **BIKE-MLThre** · `kem-05` · Reference：[Source](ngcc/kem-05) · Optimized：—
- **BRA** · `kem-06` · Reference：[Source](ngcc/kem-06) · Optimized：—
- **BRQC** · `kem-07` · Reference：[Source](ngcc/kem-07) · Optimized：—
- **BW-KEM** · `kem-08` · Reference：[Source](ngcc/kem-08) · Optimized：—
- **C-Multi-UR-AG** · `kem-10` · Reference：[Source](ngcc/kem-10) · Optimized：—
- **CheetahKEM** · `kem-09` · Reference：[Source](ngcc/kem-09) · Optimized：—
- **COMPASS-KEM** · `kem-11` · Reference：[Source](ngcc/kem-11) · Optimized：—
- **CTL Algorithm** · `kem-12` · Reference：[Source](ngcc/kem-12) · Optimized：—
- **DKEM (Ding Key Encapsulation)** · `kem-13` · Reference：[Source](ngcc/kem-13) · Optimized：—
- **DTRU** · `kem-14` · Reference：[Source](ngcc/kem-14) · Optimized：—
- **FLIT** · `kem-15` · Reference：[Source](ngcc/kem-15) · Optimized：—
- **HARE** · `kem-16` · Reference：[Source](ngcc/kem-16) · Optimized：—
- **Hybrid Equivalent Punctured and Quasi-Cyclic** · `kem-17` · Reference：[Source](ngcc/kem-17) · Optimized：—
- **LoongKEM** · `kem-18` · Reference：[Source](ngcc/kem-18) · Optimized：—
- **Lore** · `kem-19` · Reference：[Source](ngcc/kem-19) · Optimized：—
- **MAMBA-Frost** · `kem-20` · Reference：[Source](ngcc/kem-20) · Optimized：—
- **MAMBA-Viper** · `kem-21` · Reference：[Source](ngcc/kem-21) · Optimized：—
- **Mithril** · `kem-22` · Reference：[Source](ngcc/kem-22) · Optimized：—
- **Mito** · `kem-23` · Reference：[Source](ngcc/kem-23) · Optimized：—
- **MORNING-Scabbard** · `kem-24` · Reference：[Source](ngcc/kem-24) · Optimized：—
- **NEV** · `kem-25` · Reference：[Source](ngcc/kem-25) · Optimized：—
- **NSS-HQC** · `kem-26` · Reference：[Source](ngcc/kem-26) · Optimized：—
- **NTRE Key Encapsulation Mechanism** · `kem-27` · Reference：[Source](ngcc/kem-27) · Optimized：—
- **OAEP-NTRU** · `kem-28` · Reference：[Source](ngcc/kem-28) · Optimized：—
- **Polar-KEM** · `kem-29` · Reference：[Source](ngcc/kem-29) · Optimized：—
- **PolarLAC** · `kem-30` · Reference：[Source](ngcc/kem-30) · Optimized：—
- **QIMEN-PIKE** · `kem-31` · Reference：[Source](ngcc/kem-31) · Optimized：—
- **Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism** · `kem-32` · Reference：[Source](ngcc/kem-32) · Optimized：—
- **QUBE** · `kem-33` · Reference：[Source](ngcc/kem-33) · Optimized：—
- **Rudraksh2** · `kem-34` · Reference：[Source](ngcc/kem-34) · Optimized：—
- **Scloud+** · `kem-35` · Reference：[Source](ngcc/kem-35) · Optimized：[x86_64 / avx2](ngcc-opt-x86_64/kem-35/avx2)、[aarch64 / neon](ngcc-opt-aarch64/kem-35/neon)
- **TRIKE** · `kem-36` · Reference：[Source](ngcc/kem-36) · Optimized：—
- **TriQ-KEM** · `kem-37` · Reference：[Source](ngcc/kem-37) · Optimized：—
- **UVW Key Encapsulation Mechanism** · `kem-38` · Reference：[Source](ngcc/kem-38) · Optimized：—
- **Weaver** · `kem-39` · Reference：[Source](ngcc/kem-39) · Optimized：—
- **YuanYang.KEM** · `kem-40` · Reference：[Source](ngcc/kem-40) · Optimized：—
- **ZEN** · `kem-41` · Reference：[Source](ngcc/kem-41) · Optimized：—

## Digital signatures

- **Aigis-Sig+** · `sign-01` · Reference：[Source](ngcc/sign-01) · Optimized：—
- **BIT: Bimodal Triangular distribution based lattice signatures** · `sign-02` · Reference：[Source](ngcc/sign-02) · Optimized：—
- **CEDRUS+C** · `sign-03` · Reference：[Source](ngcc/sign-03) · Optimized：—
- **CEDRUSɑ** · `sign-04` · Reference：[Source](ngcc/sign-04) · Optimized：—
- **Chinith** · `sign-05` · Reference：[Source](ngcc/sign-05) · Optimized：—
- **COMPASS-SIG** · `sign-06` · Reference：[Source](ngcc/sign-06) · Optimized：—
- **CS** · `sign-07` · Reference：[Source](ngcc/sign-07) · Optimized：—
- **DARTS** · `sign-08` · Reference：[Source](ngcc/sign-08) · Optimized：—
- **DOVE** · `sign-09` · Reference：[Source](ngcc/sign-09) · Optimized：—
- **Facto-DSA** · `sign-10` · Reference：[Source](ngcc/sign-10) · Optimized：—
- **FlexTree** · `sign-11` · Reference：[Source](ngcc/sign-11) · Optimized：—
- **Galas Signature Scheme** · `sign-12` · Reference：[Source](ngcc/sign-12) · Optimized：—
- **GreatWall Signature Algorithm** · `sign-13` · Reference：[Source](ngcc/sign-13) · Optimized：—
- **Lynxer** · `sign-14` · Reference：[Source](ngcc/sign-14) · Optimized：—
- **MORNING-ATLAS** · `sign-15` · Reference：[Source](ngcc/sign-15) · Optimized：—
- **Octarine** · `sign-16` · Reference：[Source](ngcc/sign-16) · Optimized：—
- **OPS Digital Signature Algorithm** · `sign-17` · Reference：[Source](ngcc/sign-17) · Optimized：—
- **Origami** · `sign-18` · Reference：[Source](ngcc/sign-18) · Optimized：—
- **Phoenix** · `sign-19` · Reference：[Source](ngcc/sign-19) · Optimized：—
- **Qing Luan** · `sign-20` · Reference：[Source](ngcc/sign-20) · Optimized：—
- **ReSolveD-ɑ** · `sign-21` · Reference：[Source](ngcc/sign-21) · Optimized：—
- **Rhyme** · `sign-22` · Reference：[Source](ngcc/sign-22) · Optimized：—
- **Shuttle** · `sign-23` · Reference：[Source](ngcc/sign-23) · Optimized：—
- **Sigurd** · `sign-24` · Reference：[Source](ngcc/sign-24) · Optimized：—
- **SQIsign2D-push1/2** · `sign-26` · Reference：[Source](ngcc/sign-26) · Optimized：—
- **SQIsign2D2** · `sign-25` · Reference：[Source](ngcc/sign-25) · Optimized：—
- **SQIsignTriangle** · `sign-27` · Reference：[Source](ngcc/sign-27) · Optimized：—
- **SYDO** · `sign-28` · Reference：[Source](ngcc/sign-28) · Optimized：—
- **Tins** · `sign-29` · Reference：[Source](ngcc/sign-29) · Optimized：—
- **TRINE** · `sign-30` · Reference：[Source](ngcc/sign-30) · Optimized：—
- **TSUOV** · `sign-31` · Reference：[Source](ngcc/sign-31) · Optimized：—
- **UVW signature** · `sign-32` · Reference：[Source](ngcc/sign-32) · Optimized：—
- **VDOO: Vinegar-Diagonal-Oil-Oil** · `sign-33` · Reference：[Source](ngcc/sign-33) · Optimized：—
- **YuanYang.DSA** · `sign-34` · Reference：[Source](ngcc/sign-34) · Optimized：—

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

- **AFS-TrEDM** · `hash-01` · Reference：[Source](ngcc/hash-01) · Optimized：—
- **AXIS: Advanced eXpandable Iterative Stream-based Hash** · `hash-02` · Reference：[Source](ngcc/hash-02) · Optimized：—
- **C Hash** · `hash-03` · Reference：[Source](ngcc/hash-03) · Optimized：—
- **CHAMP** · `hash-04` · Reference：[Source](ngcc/hash-04) · Optimized：—
- **Cryptographic Hash Algorithm uHash** · `hash-05` · Reference：[Source](ngcc/hash-05) · Optimized：—
- **Cuishen** · `hash-06` · Reference：[Source](ngcc/hash-06) · Optimized：—
- **Dragon Hash Family** · `hash-07` · Reference：[Source](ngcc/hash-07) · Optimized：—
- **Duet** · `hash-08` · Reference：[Source](ngcc/hash-08) · Optimized：—
- **Eijen Hash Function** · `hash-09` · Reference：[Source](ngcc/hash-09) · Optimized：—
- **FEILIAN** · `hash-10` · Reference：[Source](ngcc/hash-10) · Optimized：—
- **Garnet** · `hash-11` · Reference：[Source](ngcc/hash-11) · Optimized：—
- **Iphe** · `hash-12` · Reference：[Source](ngcc/hash-12) · Optimized：—
- **JuziHash** · `hash-13` · Reference：[Source](ngcc/hash-13) · Optimized：—
- **Laurus** · `hash-14` · Reference：[Source](ngcc/hash-14) · Optimized：—
- **Litchi** · `hash-15` · Reference：[Source](ngcc/hash-15) · Optimized：—
- **LLH** · `hash-16` · Reference：[Source](ngcc/hash-16) · Optimized：—
- **MasterCube** · `hash-17` · Reference：[Source](ngcc/hash-17) · Optimized：—
- **Megascon Hash Function** · `hash-18` · Reference：[Source](ngcc/hash-18) · Optimized：—
- **MoFang Hash Function** · `hash-19` · Reference：[Source](ngcc/hash-19) · Optimized：—
- **Mozi Hash Function** · `hash-20` · Reference：[Source](ngcc/hash-20) · Optimized：—
- **Neulaser** · `hash-21` · Reference：[Source](ngcc/hash-21) · Optimized：—
- **Pavelor: A Highly Secure Hash Algorithm for Software Implementation** · `hash-22` · Reference：[Source](ngcc/hash-22) · Optimized：—
- **QILIN** · `hash-23` · Reference：[Source](ngcc/hash-23) · Optimized：—
- **QuantaSylva Hash** · `hash-24` · Reference：[Source](ngcc/hash-24) · Optimized：—
- **TaiChi** · `hash-25` · Reference：[Source](ngcc/hash-25) · Optimized：—
- **The Hash Function CHIME** · `hash-26` · Reference：[Source](ngcc/hash-26) · Optimized：—
- **The Vedak Hash Function Family** · `hash-27` · Reference：[Source](ngcc/hash-27) · Optimized：—
- **The XRH-1 Hash Function** · `hash-28` · Reference：[Source](ngcc/hash-28) · Optimized：—
- **The XRH-2 Hash Function** · `hash-29` · Reference：[Source](ngcc/hash-29) · Optimized：—
- **The ZC-DM Hash Function** · `hash-30` · Reference：[Source](ngcc/hash-30) · Optimized：—
- **The ZC-DMC Hash Function** · `hash-31` · Reference：[Source](ngcc/hash-31) · Optimized：—
- **The ZC-EDMC Hash Function** · `hash-32` · Reference：[Source](ngcc/hash-32) · Optimized：—
- **Thunder Hash Family** · `hash-33` · Reference：[Source](ngcc/hash-33) · Optimized：—
- **WChain Hash Function** · `hash-34` · Reference：[Source](ngcc/hash-34) · Optimized：—
- **Wish Hash Function** · `hash-35` · Reference：[Source](ngcc/hash-35) · Optimized：—
