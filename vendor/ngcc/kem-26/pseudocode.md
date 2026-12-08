# kem-26 NSS-HQC：算法概述

[English](pseudocode-en.md)

HQC 系列的基于编码的 KEM：IND-CPA PKE 的安全性依赖循环环 R = F2[X]/(X^n - 1) 上的判定准循环综合译码（DQCSD）问题，经带盐、采用隐式拒绝的 Fujisaki–Okamoto 变换提升为 IND-CCA2。NSS-HQC 与标准 HQC 的差别是三项声称为创新的“核心修改”：(M1) *不对称临时重量*，总重量不变时 w_r1 = w_r2 < w_r^std，w_e > w_e^std；(M2) 对第二密文分量 v 作带公开*抖动*的*分块量化*（Q = 4 级，b = 2 位/符号）；(M3) *基于可靠性的外码解码*，即由 Reed–Muller 内解码器每块可靠性分数驱动的 RS 擦除解码。

规范：`kem-26-spec.pdf`（53 页，英文），§2.8（PKE）与 §2.9（KEM）；参数见 §2.11 表 1–4；大小见表 15。

## 参数

| 参数 | HQC-128 | HQC-256 | HQC-384 | HQC-512 | 含义 |
|---|---|---|---|---|---|
| n | 29443 | 54493 | 122579 | 217901 | 环长（素数，ord_n(2)=n-1） |
| w_sk | 73 | 117 | 175 | 233 | 各秘密向量 x、y 的重量 |
| w_r1 = w_r2 | 66 | 106 | 159 | 213 | 临时重量（M1，降低） |
| w_e | 117 | 187 | 279 | 372 | 错误重量（M1，提高） |
| n1, k1 | 46, 16 | 70, 32 | 100, 48 | 130, 64 | F256 上的缩短 RS 码 |
| mult | 5 | 5 | 5 | 5 | RM 重复因子 |
| n2 | 128 | 128 | 128 | 128 | RM(1,7) 块长 |
| n_C = n1·n2·mult | 29440 | 44800 | 64000 | 83200 | 级联码长度 |
| Q, b | 4, 2 | 4, 2 | 4, 2 | 4, 2 | 量化级数 / 位数（M2） |
| τ | 0.30 | 0.28 | 0.26 | 0.25 | 擦除阈值（M3） |
| ε_max = ⌊(δ1−1)/2⌋ | 15 | 19 | 26 | 33 | 擦除上限，δ1 = n1−k1+1 |
| κ (= \|ss\|) | 256 | 256 | 384 | 512 | 共享秘密位数 |
| λ_salt, λ_seed | 256 | 256 | 384 | 512 | 盐 / 种子位数 |
| 声称的安全性 | 128 经典 / 80 量子 | 256 / 128 | 384 / 192 | 512 / 256 | 比特数（规范自身声明） |

哈希：G = I = SHA3-512，H_κ = SHAKE256，Expand = SHAKE256 XOF（§2.4）。

大小（字节），规范（表 15）与构建后的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| HQC-128 | 3713 | 3713 | 3777 | 3777 | 5185 | 5185 | 32 | 32 | 是 |
| HQC-256 | 6844 | 6844 | 6908 | 6908 | 9084 | 9084 | 32 | 32 | 是 |
| HQC-384 | 15371 | 15371 | 15467 | 15467 | 18571 | 18571 | 48 | 48 | 是 |
| HQC-512 | 27302 | 27302 | 27430 | 27430 | 31462 | 31462 | 64 | 64 | 是 |

四组均完全一致。结构：pk = seed_PKE ∥ s（λ_seed/8 + ⌈n/8⌉）；sk = seed_sk ∥ σ ∥ pk；ct_full = u ∥ v̂ ∥ salt，其中 |v̂| = n1·n2·b 位。

## 伪代码

### PKE.KeyGen — 算法 1（§2.8.1）
```
seed_PKE, seed_sk <-$ {0,1}^λseed ;  σ <-$ {0,1}^κ
h            <- Expand(seed_PKE ∥ "h", n)                  // h ∈ R
(seed_x, seed_y) <- I(seed_sk)                             // SHA3-512, two 256-bit halves
x <- R_{w_sk} via Expand(seed_x, ·)                        // constant-time rejection sampling
y <- R_{w_sk} via Expand(seed_y, ·)
s <- x + h·y                                               // XOR + cyclic convolution in R
return pk = (seed_PKE, s), sk = (seed_sk, σ, pk)
```

### PKE.Encrypt(pk, m, θ, salt) — 算法 2（§2.8.2）
```
h  <- Expand(seed_PKE ∥ "h", n)
r1 <- R_{w_r1} via Expand(θ ∥ "r1", ·)                     // M1: asymmetric weights
r2 <- R_{w_r2} via Expand(θ ∥ "r2", ·)
e  <- R_{w_e}  via Expand(θ ∥ "e",  ·)
u      <- r1 + h·r2
v_raw  <- C.Encode(m) + π_{n_C}(s·r2 + e)                  // C = dup_mult ∘ RM(1,7) ∘ RS(n1,k1)
d_base <- Expand(salt ∥ pk ∥ "dither", n1·n2); d <- dup_mult(d_base)   // M2 dither
v̂      <- Q.CompressBlockwise(v_raw ⊕ d)                   // b = 2 bits per RM block
return ct = (u, v̂)
```

### PKE.Decrypt(sk, ct, salt) — 算法 3（§2.8.3）
```
(seed_x, seed_y) <- I(seed_sk);  y <- R_{w_sk} via Expand(seed_y,·)   // only y is needed
d  <- dup_mult(Expand(salt ∥ pk ∥ "dither", n1·n2))
ṽ  <- Q.DecompressBlockwise(v̂) ⊕ d
w  <- ṽ - π_{n_C}(u·y)
for i = 1..n1:  (s_i, ρ_i) <- RM.Decode(w[block_i])        // symbol + reliability ρ_i
candidates   <- { i : ρ_i < τ }
erasure_mask <- the ε_max least reliable of candidates     // capped at ⌊(δ1-1)/2⌋
m' <- RS.DecodeErrorsAndErasures((s_1..s_n1), erasure_mask) // spec: Berlekamp-Massey + Forney
return m' or ⊥ on FAIL
```

### KEM.KeyGen / Encaps / Decaps — 算法 4、5、6（§2.9）
```
KeyGen:  (ek, dk) <- PKE.KeyGen()                          // thin wrapper, ek = pk, dk = sk

Encaps(ek):
  m <-$ {0,1}^{8k1} ;  salt <-$ {0,1}^λsalt
  θ       <- G(m ∥ salt ∥ ek)                              // SHA3-512, derandomisation
  ct      <- PKE.Encrypt(ek, m, θ, salt)
  ct_full <- ct ∥ salt
  K       <- H_κ(m ∥ ct_full)                              // SHAKE256
  return (K, ct_full)

Decaps(dk, ct_full):                                       // FO with implicit rejection
  m'   <- PKE.Decrypt(dk, ct, salt)
  m̄    <- Select(m' = ⊥, 0^{8k1}, m')
  θ'   <- G(m̄ ∥ salt ∥ pk) ;  ct' <- PKE.Encrypt(pk, m̄, θ', salt)
  b_ok <- (m' ≠ ⊥) ∧ (ct' = ct)                            // byte-string compare
  K_acc <- H_κ(m̄ ∥ ct_full) ;  K_rej <- H_κ(σ ∥ ct_full)
  return CTSelect(b_ok, K_acc, K_rej)
```

## 实现与规范的对照

已检查（按 `kem-26/Makefile` 构建的源码：`.../Reference_Implementation/<inst>/` 的 `nss_hqc_core.c`、`code_layer.c`、`KEM_AlgorithmInstance.c`、`auxfunc.c`、`drng.c`）：`nss_hqc_core.c` 实现 §2.8/§2.9（`nss_hqc_keygen/enc/dec`、`hash_g`、`hash_kappa`、`derive_h`、`derive_dither`），`code_layer.c` 实现 §2.6（RS 编码/解码、带可靠性的 RM(1,7) 编码/解码、擦除选择）。

一致之处：
- 表 1/3/4 全部内容在 `src/HQC-128/params.h` 中原样重现（n、n2、w_sk、w_r1、w_r2、w_e、n1、k1、mult、Q=4、b=2、τ=30/100、δ1=31、κ/λ_salt/λ_seed = 256），对 HQC-384 与 HQC-512 的抽查也一致（n = 122579/217901、w_e = 279/372、τ = 26/100 和 25/100、κ = 384/512）。未发现不匹配。
- 大小在 `params.h`（`NSS_HQC_PK_BYTES` 等）中硬编码，四个实例均与规范表 15 及库实测值一致。
- FO 变换存在且正确：`nss_hqc_dec`（核心文件 `nss_hqc_core.c:995`）重加密，以 `ct_verify` 比较，计算 K_acc 与 K_rej，再以常量时间 `ct_select` 选择，与算法 6 完全一致。
- 哈希输入与规范连接顺序一致：`hash_g` 构造 m ∥ salt ∥ pk（`nss_hqc_core.c:398-411`），`hash_kappa` 构造 prefix ∥ ct_full（`:418-430`）；θ 为 SHA3-512 截断至 κ/8 字节，K 为 SHAKE256。
- M2 抖动一致：`derive_dither_base` 请求 `NSS_HQC_NC / NSS_HQC_MULT` = n1·n2 位，再按 `mult` 重复（`nss_hqc_core.c:652-690`）。
- M3 擦除上限一致：`nss_hqc_code_decode` 取消最可靠位置的擦除标记，直至 `erasures <= (n1-k1)/2` = ε_max（`code_layer.c:904-915`）。

差异：
- **(a) 偏差，低严重性 — RS 解码器不是指定算法。** §2.6.3 明确指定“Berlekamp–Massey 算法……与 Forney 公式（式 22）”。实现却在 F256 上通过高斯消元求解 Welch–Berlekamp 密钥方程（`code_layer.c:252 gf_solve`、`:355
  rs_try_decode`、`:490 rs_decode`）。译码半径相同，因此最接近 (c) 有意的等价替换，但未记录，且规范所引算法未在目录任何位置出现。
- **(a) 该解码器的侧信道。** `rs_decode` 循环 `for errors = max_errors
  down to 0`，首次成功即返回（`code_layer.c:515-529`），因此解封装运行时间泄露 RS 符号错误数量。这是 CCA 解封装路径中的秘密相关分支，与规范反复声称采样“常量时间”不符；另见 `kem-26/security_findings.md`。
- **(a) 展开标签、抽取顺序与采样器不同于算法 1–2。** 规范以独立标签（“h”、“r1”、“r2”、“e”）展开 h、r1、r2、e。代码在每个展开输入后附加同一字节 0x01（`derive_h`，`nss_hqc_core.c:478`；`xof_stream_init`，`:500`），从 θ 的一条 SHAKE256 流按 r2、e、r1 顺序抽取（`:719-723`）。所有固定重量向量（x、y、r1、r2、e）都来自 `sample_fixed_weight1_stream`（`:532-577`），这是部分 Fisher–Yates 洗牌，带流拒绝循环（`:553-563`），并在采样索引处交换和写位（`:565-572`）；不是规范所称的“常量时间拒绝采样”。
- **(b) 规范歧义，忠实实现。** 子种子宽度固定为 256 位：`src/HQC-512/nss_hqc_core.c:25` 的 `#define NSS_HQC_I_SEED_BYTES 32u`（四个实例相同），因此 HQC-384/HQC-512 的秘密向量 x、y 从 32 字节子种子派生，尽管表 3 分别设 λ_seed = 384 和 512。规范算法 1 自身注释（“SHA3-512 将一个 256 位种子分为两个 256 位子种子”）也如此，所以规范与自己的参数表内部不一致，实现遵循注释。seed_sk 本身仍以完整 λ_seed/8 字节存储（`params.h`），因此存储私钥大于其所含熵。
- **（外观问题）** `params.h:4` 将自身来源记录为“从 ??????/??????/sections/06_params.tex 提取、暂定且与理论对齐的参数”，中文路径乱码，且提交的参考实现中标注“暂定”。

未验证：§3 的 DFR 分析；具体量化映射 Q（§2.7.1/2）仅读到 Q = 4 / b = 2 的块大小层次，未详细对照规范式 (13) 的可靠性度量检查 RM(1,7) 解码正确性。未执行库；KAT 符合性另见 `kem-26/security_findings.md` 与 `RESULTS.md`。
