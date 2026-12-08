# kem-29 Polar-KEM：算法概述

[English](pseudocode-en.md)

按规范：KEM 声称的困难性假设是*极化格*上的**格同构问题（LIP）**，该格是从极化码嵌套链 C0 ⊇ C1 ⊇ … ⊇ C_{L−1} 构建的 Construction-D 格。KeyGen 公布秘密旋转的基 B_pk = O·B_red；Encaps 将消息编码为格点并加短误差；Decaps 用秘密等距映射 O 逆旋转，再运行多阶段极化连续消除解码器。声称通过带隐式拒绝的 FO 变换获得 IND-CCA2（§3.3）。

**实际实现是另一种完全被攻破的方案**，见“实现与规范对比”。解封装没有格、没有基、没有等距映射，也不使用任何秘密。

规范：`kem-29-spec.pdf`（35 页，英文），§4.2–§4.6（算法 1–4），参数见 §4.1 表 1，API 大小见 §7.2.1 表 9。旁边还附有两份 Markdown 文档：`polar_kem_specification.md`（更详细的极化格构造与 SC / SC-List / BP 解码器设计）、`polar_kem_security_analysis.md`。两者不一致时会注明所引来源。

## 参数

| 参数 | PolarKEM-128 | PolarKEM-256 | PolarKEM-512 | 含义 |
|---|---|---|---|---|
| N（维度）— 规范表 1 | 512 | 1024 | 2048 | 极化变换长度，N = 2^m |
| N — 实现 `POLARKEM_N` | 512 | 1024 | 2048 | 一致 |
| q — 规范 / 实现 | 12289 | 12289 | 18433 | 模数（实现一致） |
| L（Construction-D 层数） | 5 | 5 | 6 | **仅规范有，实现中缺失** |
| 误差界 B | 1 | 1 | 1 | 规范 |
| 译码半径 ρ | 15.0 | 31.0 | 63.0 | 规范 |
| δ（失败概率） | < 2^−128 | < 2^−256 | < 2^−512 | 规范声明 |
| 共享秘密 | 128 位 | 256 比特 | 512 比特 | = 实现 `SS_BYTES` 16/32/64 |
| 实现：消息 / 信息位数 K | 128 | 256 | 512 | `MESSAGE_BYTES`·8；码率 K/N = 1/4 |
| 实现：`QUANT_BITS` | 11 | 9 | 8 | 密文系数压缩 |
| 实现：幅度 | q/4 = 3072 | 3072 | 4608 | 码字位 → ±q/4 |
| 声称的安全性 | ~150 经典 / ~134 量子 | ~296 / ~269 | ~618 / ~561 | 比特数（规范自身声明） |

大小（字节），规范（表 8/9）与构建后的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| PolarKEM-128 | 1024 | 1024 | 2048 | 2048 | 768 | 768 | 16 | 16 | 是 |
| PolarKEM-256 | 2048 | 2048 | 4096 | 4096 | 1280 | 1280 | 32 | 32 | 是 |
| PolarKEM-512 | 4096 | 4096 | 8192 | 8192 | 2304 | 2304 | 64 | 64 | 是 |

数值完全一致但**毫无意义**：这些二幂大小通过填充达到。实现实际密钥材料只有 32 字节。`pk = header(16) ‖ seed(32) ‖ XOF-pad(976)`，`sk = header(16) ‖ z(32) ‖ pk(1024) ‖ XOF-pad(976)`，`ct = header(16) ‖ payload(N·QUANT_BITS/8 = 704) ‖ tag(32) ‖ XOF-pad(16)`（`polarkem_params.h`、`polarkem_ct.c:223-243`）。填充字节为种子的 XOF 输出，不携带信息。规范自身 §4.2 要求 pk = B_pk ∈ Z^{N×N}，N = 512 时任何编码下都不可能只有 1024 字节；表 9 与 §4.2 在规范内部已不可调和。

## 伪代码（来自规范）

### Core.KEM.KeyGen — 算法 1（§4.2）
```
m <- log2 N
Construct polar code chain C0 ⊇ C1 ⊇ ... ⊇ C_{L-1}, frozen sets F0 ⊆ F1 ⊆ ... ⊆ F_{L-1}
B     <- Construction D from the code chain:  B = [G0^T | 2 G1^T | ... | 2^{L-1} G_{L-1}^T | 2^L I_N]^T
B_red <- LLL(B)
O     <-$ O_N(R)                      // orthogonal matrix, sampled uniformly (spec's words)
B_pk  <- O · B_red
return pk = B_pk, sk = O
```

### Core.KEM.Encaps — 算法 2（§4.3）
```
m <-$ {0,1}^K
v <- Embed(m, B_pk)        // m as the information bits of the code chain, then the polar transform
e <-$ D_err                // short error, bound B = 1
c <- v + e  (mod q)
K <- Extract(m)
return (c, K)
```

### Core.KEM.Decaps — 算法 3（§4.4）
```
c'  <- O^{-1} · c  (mod q)          // rotate back to the secret (non-rotated) lattice
c'' <- c' mod 2^L                   // reduce to the fundamental region
m̂   <- PolarSCDecode(c'', {F_ℓ})
return Extract(m̂)
```

### 极化码解码步骤 — 算法 4（§4.6）
```
PolarSCDecode(y ∈ R^N, {F_ℓ}_{ℓ=0}^{L-1}):
  û <- 0 ∈ Z^N ;  m <- log2 N
  for i = 0 to N-1:
      ℓ* <- min{ ℓ : i ∈ F_ℓ }               // coarsest level freezing index i
      if ℓ* exists:  û_i <- 0                // frozen bit
      else:
          LLR_i <- log( p(y_i | u_i = 0) / p(y_i | u_i = 1) )
          û_i   <- CTSelect(0, 1, LLR_i >= 0)
  m̂ <- û · G_N  (mod 2^L)                    // G_N = B_N · F^{⊗ m}
  return m̂
```

冻结集设计（§4.5.1）：每层 ℓ 为匹配误差分布的 BMS 信道计算 Bhattacharyya 参数 {Z_i^{(ℓ)}}，冻结 Z 最大的 N − K_ℓ 个索引；码率递进 R_ℓ = 2^{−ℓ}、K_ℓ = N/2^ℓ，顶层为重复码（K_L = 1）。Markdown 规范（`polar_kem_specification.md` §3.1–§3.5）还描述*多阶段*解码器，先解第 0 层，将硬判决传给第 1 层，并提供 SC、SC-List（L_list = 8）、BP（I_max = 50）变体，推荐“适合常量时间”的 SC；PDF 仅指定 SC 变体。

**算法 4 不是连续消除。** 每个 û_i 仅由 y_i 判定；没有递归 f/g（最小和或 tanh）蝶形，不使用先前判定位 û_0..û_{i−1}，即使循环名义上遍历 L 层链也没有层间信息流。算法 4 描述的是逐坐标硬判决切片器，随后执行一次 G_N。但规范仍声称其“连续消除”复杂度为 O(N log N)（§6.2，表 7）。这是规范缺陷，不仅是实现问题。

## 实现与规范的对照

已检查（按 `kem-29/Makefile` 构建的源码：`Submission_Package/Implementations/Reference_Implementation/<inst>/` 中的 `polarkem_core.c`、`polarkem_polar.c`、`polarkem_pack.c`、`polarkem_ct.c`、`KEM_AlgorithmInstance.c`、`auxfunc.c`、`drng.c`）。完整阅读 `polarkem_core.c`（120 行）、`polarkem_polar.c`（189）、`polarkem_pack.c`（76），以及 `polarkem_ct.c`（516）的相关部分。PolarKEM-128 与 PolarKEM-512 的 `polarkem_core.c`、`polarkem_ct.c` 逐字节一致；仅 `polarkem_polar.c` 不同（硬编码信息位置表）。

实现实际计算的内容：

```
KeyGen:  seed, z <-$ DRNG (32 bytes each)
         pk = hdr ‖ seed ‖ XOF("PolarKEM-PKPAD-v1" ‖ seed)
         sk = hdr ‖ z ‖ pk ‖ XOF("PolarKEM-SKPAD-v1" ‖ ...)
Encaps:  mu <-$ DRNG (K bits)
         cw       = PolarEncode(mu)                        // bits at hard-coded info positions, then F^{⊗m}
         (π, s)   = SignedPermutation(seed)                // Fisher-Yates + sign bits, from the PUBLIC seed
         err      = XOF("PolarKEM-ERR-v1" ‖ mu ‖ H(pk))    // deterministic ternary error
         c_i      = s_i · (cw[π(i)] ? -q/4 : +q/4) + err_i   mod q
         ct       = hdr ‖ Compress(c) ‖ Tag(mu,H(pk),payload) ‖ pad
         ss       = XOF("PolarKEM-SS-v1" ‖ mu ‖ H(ct))
Decaps:  mu       = RecoverMessage(pk, ct)                 // <-- pk only
         re-encapsulate, constant-time compare, implicit rejection with z
```

- **严重级 (a) — 解封装不使用秘密，KEM 可被轻易攻破。** `polarkem_dec` 用 `polarkem_recover_message(pk, ct, mu)` 恢复消息（`polarkem_core.c:95`），该函数唯一输入为**公钥**与密文（`polarkem_ct.c:401-439`）。它从 `pk + POLARKEM_PK_SEED_OFFSET`，即公开种子，派生带符号置换，取每个中心化系数的符号并应用极化变换。私钥 32 字节 `z` *仅*用于派生隐式拒绝秘密（`polarkem_derive_reject_secret`）。因此**任何持有公钥的参与方都能从任意密文恢复 mu 并计算共享秘密** ss = XOF("PolarKEM-SS-v1" ‖ mu ‖ H(ct))。这彻底破坏 IND-CPA 与 IND-CCA；无需密码分析，只需公钥。未在 `kem-29/security_findings.md`（其中 `KEM-LOW-EFFORT-KEY-RECOVERY` 为 `not_tested`）或 `RESULTS.md` 发现记录，因此似乎是新问题。这也解释了所有功能测试为何通过：方案正确往返，只是没有秘密。
- **(a) 规范构造完全缺失。** 构建源码任何位置都没有基矩阵、Construction D、LLL、正交矩阵 O、层链、Bhattacharyya 计算、LLR 或模 2^L 约简。规范 L 参数（5/5/6）在 `polarkem_params.h` 无对应项。“等距映射”被替换为从公开种子通过 Fisher–Yates 生成的带符号置换（`polarkem_signed_permutation`、`polarkem_polar.c:135-188`）。
- **(a) 代码是单个极化码，而非链。** `polarkem_info_positions` 是 K = 128/256/512 个索引的一张硬编码表（`polarkem_polar.c:11-19`），按索引汉明重量而非任何文档化 Bhattacharyya 规则选择，给出单一码率 1/4 的码，而非 §4.5.1 的 R_ℓ = 2^{−ℓ} 递进。
- **(a) 解码器是硬判决切片器。** `polarkem_polar_decode`（`polarkem_polar.c:119-132`）对位向量应用原地异或蝶形 `polarkem_polar_transform`，再读出信息位置。没有 LLR，没有列表，没有考虑冻结位的消除。这与规范算法 4 字面内容一致，却与规范及 Markdown 文档*对*算法 4 的全部描述不一致。
- **(a) 宣称大小来自填充。** pk 的 1024 字节中 976 字节、sk 的 2048 中 976（除嵌入 pk 外）、ct 的 16/80/208 字节，均为 XOF 派生填料（`polarkem_ct.c:223-243` 与 `polarkem_params.h` 中的 `*_PAD_*` 宏）。
- **(a) 给定 mu，封装是确定性的。** 误差向量为 XOF("PolarKEM-ERR-v1" ‖ mu ‖ H(pk))（`polarkem_ct.c:89-125`），而非算法 2 第 3 行要求的从 D_err 采样。这让 FO 重加密检查可用，但意味着“短误差”不携带熵。
- 仍值得列出的有限一致项：三个实例的 `polarkem_params.h` 中 N、q、共享秘密长度与表 1 完全一致；`polarkem_dec` 的隐式拒绝 FO 包装层（`polarkem_core.c:109-114`）正确采用常量时间（`valid` → 掩码 → 在 valid_ss 与 reject_ss 间选择）；密文压缩是标准 Kyber 风格 round(2^b·x/q)（`polarkem_pack.c:7-26`）。

未验证：§5 与 `polar_kem_security_analysis.md` 的安全分析（未重新推导）；`Optimized_Implementation` 目录（未构建、未读）；`polarkem_info_positions` 表的精确来源。未执行库；上述严重问题来自源码阅读，仅以公钥调用 `polarkem_recover_message` 即可直接确认。
