# 候选名称与目录编号索引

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

| 算法名称 | 候选编号 | 基线源码 | 已有优化源码 |
|---|---|---|---|
| Aigis-Enc+ | `kem-01` | [源码](ngcc/kem-01/) | — |
| Amoeba | `kem-02` | [源码](ngcc/kem-02/) | — |
| BAG-Loong | `kem-03` | [源码](ngcc/kem-03/) | — |
| BAG-Piglet | `kem-04` | [源码](ngcc/kem-04/) | — |
| BIKE-MLThre | `kem-05` | [源码](ngcc/kem-05/) | — |
| BRA | `kem-06` | [源码](ngcc/kem-06/) | — |
| BRQC | `kem-07` | [源码](ngcc/kem-07/) | — |
| BW-KEM | `kem-08` | [源码](ngcc/kem-08/) | — |
| C-Multi-UR-AG | `kem-10` | [源码](ngcc/kem-10/) | — |
| CheetahKEM | `kem-09` | [源码](ngcc/kem-09/) | — |
| COMPASS-KEM | `kem-11` | [源码](ngcc/kem-11/) | — |
| CTL Algorithm | `kem-12` | [源码](ngcc/kem-12/) | — |
| DKEM (Ding Key Encapsulation) | `kem-13` | [源码](ngcc/kem-13/) | — |
| DTRU | `kem-14` | [源码](ngcc/kem-14/) | — |
| FLIT | `kem-15` | [源码](ngcc/kem-15/) | — |
| HARE | `kem-16` | [源码](ngcc/kem-16/) | — |
| Hybrid Equivalent Punctured and Quasi-Cyclic | `kem-17` | [源码](ngcc/kem-17/) | — |
| LoongKEM | `kem-18` | [源码](ngcc/kem-18/) | — |
| Lore | `kem-19` | [源码](ngcc/kem-19/) | — |
| MAMBA-Frost | `kem-20` | [源码](ngcc/kem-20/) | — |
| MAMBA-Viper | `kem-21` | [源码](ngcc/kem-21/) | — |
| Mithril | `kem-22` | [源码](ngcc/kem-22/) | — |
| Mito | `kem-23` | [源码](ngcc/kem-23/) | — |
| MORNING-Scabbard | `kem-24` | [源码](ngcc/kem-24/) | — |
| NEV | `kem-25` | [源码](ngcc/kem-25/) | — |
| NSS-HQC | `kem-26` | [源码](ngcc/kem-26/) | — |
| NTRE Key Encapsulation Mechanism | `kem-27` | [源码](ngcc/kem-27/) | — |
| OAEP-NTRU | `kem-28` | [源码](ngcc/kem-28/) | — |
| Polar-KEM | `kem-29` | [源码](ngcc/kem-29/) | — |
| PolarLAC | `kem-30` | [源码](ngcc/kem-30/) | — |
| QIMEN-PIKE | `kem-31` | [源码](ngcc/kem-31/) | — |
| Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | `kem-32` | [源码](ngcc/kem-32/) | — |
| QUBE | `kem-33` | [源码](ngcc/kem-33/) | — |
| Rudraksh2 | `kem-34` | [源码](ngcc/kem-34/) | — |
| Scloud+ | `kem-35` | [源码](ngcc/kem-35/) | [x86_64 / avx2](ngcc-opt-x86_64/kem-35/avx2/)、[aarch64 / neon](ngcc-opt-aarch64/kem-35/neon/) |
| TRIKE | `kem-36` | [源码](ngcc/kem-36/) | — |
| TriQ-KEM | `kem-37` | [源码](ngcc/kem-37/) | — |
| UVW Key Encapsulation Mechanism | `kem-38` | [源码](ngcc/kem-38/) | — |
| Weaver | `kem-39` | [源码](ngcc/kem-39/) | — |
| YuanYang.KEM | `kem-40` | [源码](ngcc/kem-40/) | — |
| ZEN | `kem-41` | [源码](ngcc/kem-41/) | — |

## 数字签名

| 算法名称 | 候选编号 | 基线源码 | 已有优化源码 |
|---|---|---|---|
| Aigis-Sig+ | `sign-01` | [源码](ngcc/sign-01/) | — |
| BIT: Bimodal Triangular distribution based lattice signatures | `sign-02` | [源码](ngcc/sign-02/) | — |
| CEDRUS+C | `sign-03` | [源码](ngcc/sign-03/) | — |
| CEDRUSɑ | `sign-04` | [源码](ngcc/sign-04/) | — |
| Chinith | `sign-05` | [源码](ngcc/sign-05/) | — |
| COMPASS-SIG | `sign-06` | [源码](ngcc/sign-06/) | — |
| CS | `sign-07` | [源码](ngcc/sign-07/) | — |
| DARTS | `sign-08` | [源码](ngcc/sign-08/) | — |
| DOVE | `sign-09` | [源码](ngcc/sign-09/) | — |
| Facto-DSA | `sign-10` | [源码](ngcc/sign-10/) | — |
| FlexTree | `sign-11` | [源码](ngcc/sign-11/) | — |
| Galas Signature Scheme | `sign-12` | [源码](ngcc/sign-12/) | — |
| GreatWall Signature Algorithm | `sign-13` | [源码](ngcc/sign-13/) | — |
| Lynxer | `sign-14` | [源码](ngcc/sign-14/) | — |
| MORNING-ATLAS | `sign-15` | [源码](ngcc/sign-15/) | — |
| Octarine | `sign-16` | [源码](ngcc/sign-16/) | — |
| OPS Digital Signature Algorithm | `sign-17` | [源码](ngcc/sign-17/) | — |
| Origami | `sign-18` | [源码](ngcc/sign-18/) | — |
| Phoenix | `sign-19` | [源码](ngcc/sign-19/) | — |
| Qing Luan | `sign-20` | [源码](ngcc/sign-20/) | — |
| ReSolveD-ɑ | `sign-21` | [源码](ngcc/sign-21/) | — |
| Rhyme | `sign-22` | [源码](ngcc/sign-22/) | — |
| Shuttle | `sign-23` | [源码](ngcc/sign-23/) | — |
| Sigurd | `sign-24` | [源码](ngcc/sign-24/) | — |
| SQIsign2D-push1/2 | `sign-26` | [源码](ngcc/sign-26/) | — |
| SQIsign2D2 | `sign-25` | [源码](ngcc/sign-25/) | — |
| SQIsignTriangle | `sign-27` | [源码](ngcc/sign-27/) | — |
| SYDO | `sign-28` | [源码](ngcc/sign-28/) | — |
| Tins | `sign-29` | [源码](ngcc/sign-29/) | — |
| TRINE | `sign-30` | [源码](ngcc/sign-30/) | — |
| TSUOV | `sign-31` | [源码](ngcc/sign-31/) | — |
| UVW signature | `sign-32` | [源码](ngcc/sign-32/) | — |
| VDOO: Vinegar-Diagonal-Oil-Oil | `sign-33` | [源码](ngcc/sign-33/) | — |
| YuanYang.DSA | `sign-34` | [源码](ngcc/sign-34/) | — |

## 密钥交换

| 算法名称 | 候选编号 | 基线源码 | 已有优化源码 |
|---|---|---|---|
| ADKEX (Authenticated Ding Key Exchange) | `kex-01` | [源码](ngcc/kex-01/) | — |
| AFS-KEX | `kex-02` | [源码](ngcc/kex-02/) | — |
| CreTAKE | `kex-03` | [源码](ngcc/kex-03/) | — |
| DKEX (Ding Key Exchange) | `kex-04` | [源码](ngcc/kex-04/) | — |
| Loom | `kex-05` | [源码](ngcc/kex-05/) | — |
| MAMBA-NIKE | `kex-06` | [源码](ngcc/kex-06/) | — |
| NEV-AKE | `kex-07` | [源码](ngcc/kex-07/) | — |
| NIIKE | `kex-08` | [源码](ngcc/kex-08/) | — |
| TriQ-KEX | `kex-09` | [源码](ngcc/kex-09/) | — |

## 哈希

| 算法名称 | 候选编号 | 基线源码 | 已有优化源码 |
|---|---|---|---|
| AFS-TrEDM | `hash-01` | [源码](ngcc/hash-01/) | — |
| AXIS: Advanced eXpandable Iterative Stream-based Hash | `hash-02` | [源码](ngcc/hash-02/) | — |
| C Hash | `hash-03` | [源码](ngcc/hash-03/) | — |
| CHAMP | `hash-04` | [源码](ngcc/hash-04/) | — |
| Cryptographic Hash Algorithm uHash | `hash-05` | [源码](ngcc/hash-05/) | — |
| Cuishen | `hash-06` | [源码](ngcc/hash-06/) | — |
| Dragon Hash Family | `hash-07` | [源码](ngcc/hash-07/) | — |
| Duet | `hash-08` | [源码](ngcc/hash-08/) | — |
| Eijen Hash Function | `hash-09` | [源码](ngcc/hash-09/) | — |
| FEILIAN | `hash-10` | [源码](ngcc/hash-10/) | — |
| Garnet | `hash-11` | [源码](ngcc/hash-11/) | — |
| Iphe | `hash-12` | [源码](ngcc/hash-12/) | — |
| JuziHash | `hash-13` | [源码](ngcc/hash-13/) | — |
| Laurus | `hash-14` | [源码](ngcc/hash-14/) | — |
| Litchi | `hash-15` | [源码](ngcc/hash-15/) | — |
| LLH | `hash-16` | [源码](ngcc/hash-16/) | — |
| MasterCube | `hash-17` | [源码](ngcc/hash-17/) | — |
| Megascon Hash Function | `hash-18` | [源码](ngcc/hash-18/) | — |
| MoFang Hash Function | `hash-19` | [源码](ngcc/hash-19/) | — |
| Mozi Hash Function | `hash-20` | [源码](ngcc/hash-20/) | — |
| Neulaser | `hash-21` | [源码](ngcc/hash-21/) | — |
| Pavelor: A Highly Secure Hash Algorithm for Software Implementation | `hash-22` | [源码](ngcc/hash-22/) | — |
| QILIN | `hash-23` | [源码](ngcc/hash-23/) | — |
| QuantaSylva Hash | `hash-24` | [源码](ngcc/hash-24/) | — |
| TaiChi | `hash-25` | [源码](ngcc/hash-25/) | — |
| The Hash Function CHIME | `hash-26` | [源码](ngcc/hash-26/) | — |
| The Vedak Hash Function Family | `hash-27` | [源码](ngcc/hash-27/) | — |
| The XRH-1 Hash Function | `hash-28` | [源码](ngcc/hash-28/) | — |
| The XRH-2 Hash Function | `hash-29` | [源码](ngcc/hash-29/) | — |
| The ZC-DM Hash Function | `hash-30` | [源码](ngcc/hash-30/) | — |
| The ZC-DMC Hash Function | `hash-31` | [源码](ngcc/hash-31/) | — |
| The ZC-EDMC Hash Function | `hash-32` | [源码](ngcc/hash-32/) | — |
| Thunder Hash Family | `hash-33` | [源码](ngcc/hash-33/) | — |
| WChain Hash Function | `hash-34` | [源码](ngcc/hash-34/) | — |
| Wish Hash Function | `hash-35` | [源码](ngcc/hash-35/) | — |
