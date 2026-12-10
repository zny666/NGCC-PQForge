# 候选名称与目录编号索引

[English](CANDIDATES-en.md)

本索引覆盖全部 119 个候选。编号沿用 NGCC harness 的候选标识，数字部分用于区分候选；安全参数和具体算法实例见候选源码中的参数定义。基线与各目标架构优化目录使用相同编号。

名称与编号来自 [候选元数据](../metadata/ngcc/candidates.json)。按算法名称或目录编号查找可使用页面搜索或编辑器搜索；点击源码链接可直接进入对应目录。各类别内部按算法名称排序。

常用对应：**Scloud+ → `kem-35`**，**MAMBA-Frost → `kem-20`**，**Aigis-Enc+ → `kem-01`**。

| 前缀 | 类别 | 数量 |
|---|---|---:|
| `kem` | 密钥封装 | 41 |
| `sign` | 数字签名 | 34 |
| `kex` | 密钥交换 | 9 |
| `hash` | 哈希 | 35 |

优化目录按“目标 / 候选编号 / 后端”组织，例如 `ngcc-opt-aarch64/kem-35/neon/` 表示 Scloud+ 的 AArch64 NEON 实现。表中优化列对应当前架构目录内的源码，`—` 表示该候选尚未在架构优化目录中接入；RVA23 实现状态见 [目标说明](ngcc-opt-rva23/README.md)。

## 密钥封装（KEM）

- **Aigis-Enc+** · `kem-01` · 基线：[源码](ngcc/kem-01) · 优化：—
- **Amoeba** · `kem-02` · 基线：[源码](ngcc/kem-02) · 优化：—
- **BAG-Loong** · `kem-03` · 基线：[源码](ngcc/kem-03) · 优化：—
- **BAG-Piglet** · `kem-04` · 基线：[源码](ngcc/kem-04) · 优化：—
- **BIKE-MLThre** · `kem-05` · 基线：[源码](ngcc/kem-05) · 优化：—
- **BRA** · `kem-06` · 基线：[源码](ngcc/kem-06) · 优化：—
- **BRQC** · `kem-07` · 基线：[源码](ngcc/kem-07) · 优化：—
- **BW-KEM** · `kem-08` · 基线：[源码](ngcc/kem-08) · 优化：—
- **C-Multi-UR-AG** · `kem-10` · 基线：[源码](ngcc/kem-10) · 优化：—
- **CheetahKEM** · `kem-09` · 基线：[源码](ngcc/kem-09) · 优化：—
- **COMPASS-KEM** · `kem-11` · 基线：[源码](ngcc/kem-11) · 优化：—
- **CTL Algorithm** · `kem-12` · 基线：[源码](ngcc/kem-12) · 优化：—
- **DKEM (Ding Key Encapsulation)** · `kem-13` · 基线：[源码](ngcc/kem-13) · 优化：—
- **DTRU** · `kem-14` · 基线：[源码](ngcc/kem-14) · 优化：—
- **FLIT** · `kem-15` · 基线：[源码](ngcc/kem-15) · 优化：—
- **HARE** · `kem-16` · 基线：[源码](ngcc/kem-16) · 优化：—
- **Hybrid Equivalent Punctured and Quasi-Cyclic** · `kem-17` · 基线：[源码](ngcc/kem-17) · 优化：—
- **LoongKEM** · `kem-18` · 基线：[源码](ngcc/kem-18) · 优化：—
- **Lore** · `kem-19` · 基线：[源码](ngcc/kem-19) · 优化：—
- **MAMBA-Frost** · `kem-20` · 基线：[源码](ngcc/kem-20) · 优化：—
- **MAMBA-Viper** · `kem-21` · 基线：[源码](ngcc/kem-21) · 优化：—
- **Mithril** · `kem-22` · 基线：[源码](ngcc/kem-22) · 优化：—
- **Mito** · `kem-23` · 基线：[源码](ngcc/kem-23) · 优化：—
- **MORNING-Scabbard** · `kem-24` · 基线：[源码](ngcc/kem-24) · 优化：—
- **NEV** · `kem-25` · 基线：[源码](ngcc/kem-25) · 优化：—
- **NSS-HQC** · `kem-26` · 基线：[源码](ngcc/kem-26) · 优化：—
- **NTRE Key Encapsulation Mechanism** · `kem-27` · 基线：[源码](ngcc/kem-27) · 优化：—
- **OAEP-NTRU** · `kem-28` · 基线：[源码](ngcc/kem-28) · 优化：—
- **Polar-KEM** · `kem-29` · 基线：[源码](ngcc/kem-29) · 优化：—
- **PolarLAC** · `kem-30` · 基线：[源码](ngcc/kem-30) · 优化：—
- **QIMEN-PIKE** · `kem-31` · 基线：[源码](ngcc/kem-31) · 优化：—
- **Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism** · `kem-32` · 基线：[源码](ngcc/kem-32) · 优化：—
- **QUBE** · `kem-33` · 基线：[源码](ngcc/kem-33) · 优化：—
- **Rudraksh2** · `kem-34` · 基线：[源码](ngcc/kem-34) · 优化：—
- **Scloud+** · `kem-35` · 基线：[源码](ngcc/kem-35) · 优化：[x86_64 / avx2](ngcc-opt-x86_64/kem-35/avx2)、[aarch64 / neon](ngcc-opt-aarch64/kem-35/neon)
- **TRIKE** · `kem-36` · 基线：[源码](ngcc/kem-36) · 优化：—
- **TriQ-KEM** · `kem-37` · 基线：[源码](ngcc/kem-37) · 优化：—
- **UVW Key Encapsulation Mechanism** · `kem-38` · 基线：[源码](ngcc/kem-38) · 优化：—
- **Weaver** · `kem-39` · 基线：[源码](ngcc/kem-39) · 优化：—
- **YuanYang.KEM** · `kem-40` · 基线：[源码](ngcc/kem-40) · 优化：—
- **ZEN** · `kem-41` · 基线：[源码](ngcc/kem-41) · 优化：—

## 数字签名

- **Aigis-Sig+** · `sign-01` · 基线：[源码](ngcc/sign-01) · 优化：—
- **BIT: Bimodal Triangular distribution based lattice signatures** · `sign-02` · 基线：[源码](ngcc/sign-02) · 优化：—
- **CEDRUS+C** · `sign-03` · 基线：[源码](ngcc/sign-03) · 优化：—
- **CEDRUSɑ** · `sign-04` · 基线：[源码](ngcc/sign-04) · 优化：—
- **Chinith** · `sign-05` · 基线：[源码](ngcc/sign-05) · 优化：—
- **COMPASS-SIG** · `sign-06` · 基线：[源码](ngcc/sign-06) · 优化：—
- **CS** · `sign-07` · 基线：[源码](ngcc/sign-07) · 优化：—
- **DARTS** · `sign-08` · 基线：[源码](ngcc/sign-08) · 优化：—
- **DOVE** · `sign-09` · 基线：[源码](ngcc/sign-09) · 优化：—
- **Facto-DSA** · `sign-10` · 基线：[源码](ngcc/sign-10) · 优化：—
- **FlexTree** · `sign-11` · 基线：[源码](ngcc/sign-11) · 优化：—
- **Galas Signature Scheme** · `sign-12` · 基线：[源码](ngcc/sign-12) · 优化：—
- **GreatWall Signature Algorithm** · `sign-13` · 基线：[源码](ngcc/sign-13) · 优化：—
- **Lynxer** · `sign-14` · 基线：[源码](ngcc/sign-14) · 优化：—
- **MORNING-ATLAS** · `sign-15` · 基线：[源码](ngcc/sign-15) · 优化：—
- **Octarine** · `sign-16` · 基线：[源码](ngcc/sign-16) · 优化：—
- **OPS Digital Signature Algorithm** · `sign-17` · 基线：[源码](ngcc/sign-17) · 优化：—
- **Origami** · `sign-18` · 基线：[源码](ngcc/sign-18) · 优化：—
- **Phoenix** · `sign-19` · 基线：[源码](ngcc/sign-19) · 优化：—
- **Qing Luan** · `sign-20` · 基线：[源码](ngcc/sign-20) · 优化：—
- **ReSolveD-ɑ** · `sign-21` · 基线：[源码](ngcc/sign-21) · 优化：—
- **Rhyme** · `sign-22` · 基线：[源码](ngcc/sign-22) · 优化：—
- **Shuttle** · `sign-23` · 基线：[源码](ngcc/sign-23) · 优化：—
- **Sigurd** · `sign-24` · 基线：[源码](ngcc/sign-24) · 优化：—
- **SQIsign2D-push1/2** · `sign-26` · 基线：[源码](ngcc/sign-26) · 优化：—
- **SQIsign2D2** · `sign-25` · 基线：[源码](ngcc/sign-25) · 优化：—
- **SQIsignTriangle** · `sign-27` · 基线：[源码](ngcc/sign-27) · 优化：—
- **SYDO** · `sign-28` · 基线：[源码](ngcc/sign-28) · 优化：—
- **Tins** · `sign-29` · 基线：[源码](ngcc/sign-29) · 优化：—
- **TRINE** · `sign-30` · 基线：[源码](ngcc/sign-30) · 优化：—
- **TSUOV** · `sign-31` · 基线：[源码](ngcc/sign-31) · 优化：—
- **UVW signature** · `sign-32` · 基线：[源码](ngcc/sign-32) · 优化：—
- **VDOO: Vinegar-Diagonal-Oil-Oil** · `sign-33` · 基线：[源码](ngcc/sign-33) · 优化：—
- **YuanYang.DSA** · `sign-34` · 基线：[源码](ngcc/sign-34) · 优化：—

## 密钥交换

| 算法名称 | 候选编号 | 基线源码 | 已有优化源码 |
|---|---|---|---|
| ADKEX (Authenticated Ding Key Exchange) | `kex-01` | [源码](ngcc/kex-01) | — |
| AFS-KEX | `kex-02` | [源码](ngcc/kex-02) | — |
| CreTAKE | `kex-03` | [源码](ngcc/kex-03) | — |
| DKEX (Ding Key Exchange) | `kex-04` | [源码](ngcc/kex-04) | — |
| Loom | `kex-05` | [源码](ngcc/kex-05) | — |
| MAMBA-NIKE | `kex-06` | [源码](ngcc/kex-06) | — |
| NEV-AKE | `kex-07` | [源码](ngcc/kex-07) | — |
| NIIKE | `kex-08` | [源码](ngcc/kex-08) | — |
| TriQ-KEX | `kex-09` | [源码](ngcc/kex-09) | — |

## 哈希

- **AFS-TrEDM** · `hash-01` · 基线：[源码](ngcc/hash-01) · 优化：—
- **AXIS: Advanced eXpandable Iterative Stream-based Hash** · `hash-02` · 基线：[源码](ngcc/hash-02) · 优化：—
- **C Hash** · `hash-03` · 基线：[源码](ngcc/hash-03) · 优化：—
- **CHAMP** · `hash-04` · 基线：[源码](ngcc/hash-04) · 优化：—
- **Cryptographic Hash Algorithm uHash** · `hash-05` · 基线：[源码](ngcc/hash-05) · 优化：—
- **Cuishen** · `hash-06` · 基线：[源码](ngcc/hash-06) · 优化：—
- **Dragon Hash Family** · `hash-07` · 基线：[源码](ngcc/hash-07) · 优化：—
- **Duet** · `hash-08` · 基线：[源码](ngcc/hash-08) · 优化：—
- **Eijen Hash Function** · `hash-09` · 基线：[源码](ngcc/hash-09) · 优化：—
- **FEILIAN** · `hash-10` · 基线：[源码](ngcc/hash-10) · 优化：—
- **Garnet** · `hash-11` · 基线：[源码](ngcc/hash-11) · 优化：—
- **Iphe** · `hash-12` · 基线：[源码](ngcc/hash-12) · 优化：—
- **JuziHash** · `hash-13` · 基线：[源码](ngcc/hash-13) · 优化：—
- **Laurus** · `hash-14` · 基线：[源码](ngcc/hash-14) · 优化：—
- **Litchi** · `hash-15` · 基线：[源码](ngcc/hash-15) · 优化：—
- **LLH** · `hash-16` · 基线：[源码](ngcc/hash-16) · 优化：—
- **MasterCube** · `hash-17` · 基线：[源码](ngcc/hash-17) · 优化：—
- **Megascon Hash Function** · `hash-18` · 基线：[源码](ngcc/hash-18) · 优化：—
- **MoFang Hash Function** · `hash-19` · 基线：[源码](ngcc/hash-19) · 优化：—
- **Mozi Hash Function** · `hash-20` · 基线：[源码](ngcc/hash-20) · 优化：—
- **Neulaser** · `hash-21` · 基线：[源码](ngcc/hash-21) · 优化：—
- **Pavelor: A Highly Secure Hash Algorithm for Software Implementation** · `hash-22` · 基线：[源码](ngcc/hash-22) · 优化：—
- **QILIN** · `hash-23` · 基线：[源码](ngcc/hash-23) · 优化：—
- **QuantaSylva Hash** · `hash-24` · 基线：[源码](ngcc/hash-24) · 优化：—
- **TaiChi** · `hash-25` · 基线：[源码](ngcc/hash-25) · 优化：—
- **The Hash Function CHIME** · `hash-26` · 基线：[源码](ngcc/hash-26) · 优化：—
- **The Vedak Hash Function Family** · `hash-27` · 基线：[源码](ngcc/hash-27) · 优化：—
- **The XRH-1 Hash Function** · `hash-28` · 基线：[源码](ngcc/hash-28) · 优化：—
- **The XRH-2 Hash Function** · `hash-29` · 基线：[源码](ngcc/hash-29) · 优化：—
- **The ZC-DM Hash Function** · `hash-30` · 基线：[源码](ngcc/hash-30) · 优化：—
- **The ZC-DMC Hash Function** · `hash-31` · 基线：[源码](ngcc/hash-31) · 优化：—
- **The ZC-EDMC Hash Function** · `hash-32` · 基线：[源码](ngcc/hash-32) · 优化：—
- **Thunder Hash Family** · `hash-33` · 基线：[源码](ngcc/hash-33) · 优化：—
- **WChain Hash Function** · `hash-34` · 基线：[源码](ngcc/hash-34) · 优化：—
- **Wish Hash Function** · `hash-35` · 基线：[源码](ngcc/hash-35) · 优化：—
