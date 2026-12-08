# kem-17 HEP-QC：算法概述

[English](pseudocode-en.md)

HEP-QC（“混合等价穿孔与准循环”）是在准循环环 R = F2[x]/(x^n − 1) 上的 HQC 式编码 KEM，通过*隐藏可解码的码*增强安全性：公开生成矩阵为 G′ = T·ExpandMat(G)·P，其中 G 生成级联 Reed–Solomon ∘ 重复 Reed–Muller 码，T ∈ GL(k, F2) 为秘密扰乱矩阵，P 为 n′ = 64⌈n/64⌉ 个坐标的秘密置换。因此攻击者面对看似随机的 [n′, k] 码（解码困难），持有 (T, P) 者则将问题归约为解码 C。其上还使用针对 u = r1 + h·r2 的通常 2-QCSD 伴随式译码假设及 Fujisaki–Okamoto 变换（HHK、隐式拒绝、加盐），达到 IND-CCA2。

规范：`kem-17-spec.pdf`（34 页），§3（算法 1–6：PKE.KeyGen/Encrypt/Decrypt 及 KEM.KeyGen/Encaps/Decaps）、§3.2–3.5（采样、矩阵/置换生成、Expand/Truncate、级联码），§4 表 4.1–4.2（参数及大小）。

## 参数

| 参数 | HEP-QC-1 | HEP-QC-3 | HEP-QC-5 | HEP-QC-7 | 含义 |
|---|---|---|---|---|---|
| n | 17669 | 35851 | 57637 | 197123 | 大于 n1·n2 的最小本原素数 |
| n1 | 46 | 56 | 90 | 220 | Reed–Solomon 长度 |
| n2 | 384 | 640 | 640 | 896 | 重复 Reed–Muller 长度 |
| k | 128 | 192 | 256 | 512 | 消息位数（RS 维度 = k/8 个符号） |
| ω | 66 | 100 | 131 | 261 | x、y 的权重 |
| ω_r = ω_e | 75 | 114 | 149 | 297 | r1、r2、e 的权重 |
| δ（RS） | 15 | 16 | 29 | 78 | RS 纠错能力 |
| \|seed\| / \|salt\| / \|K\| | 32 / 16 / 32 | 相同 | 相同 | 相同 | 字节（§4.2） |
| 安全性 | 128 | 192 | 256 | 512 | 比特 |
| DFR | < 2⁻¹²⁸ | < 2⁻¹⁹² | < 2⁻²⁵⁶ | < 2⁻⁵¹² | 规范自身的界 |

大小（字节），规范表 4.2 与实际构建的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| hep-qc-1 | 285 889 | 285 889 | 285 969 | 285 969 | 4433 | 4433 | 32 | 32 | 是 |
| hep-qc-3 | 866 210 | 866 210 | 866 298 | 866 298 | 8978 | 8978 | 32 | 32 | 是 |
| hep-qc-5 | 1 852 485 | 1 852 485 | 1 852 581 | 1 852 581 | 14421 | 14421 | 32 | 32 | 是 |
| hep-qc-7 | 12 644 449 | 12 644 449 | 12 644 577 | 12 644 577 | 49297 | 49297 | 32 | 32 | 是 |

§4.2 公式由代码精确复现：
pk = |seed| + ⌈n/8⌉ + 8k·⌈n/64⌉（稠密 k × n′ 矩阵 G′ 占主导），
sk = pk + |seed| + ⌈k/8⌉ + |seed|，ct = ⌈n/8⌉ + ⌈n1n2/8⌉ + |salt|。

## 伪代码

### PKE.KeyGen（规范算法 1）
```
 1  (seed_sk, seed_pk) <- H(seed_PKE)
 2  ctx_sk <- XOF.Init(seed_sk)
 3  y <- SampleFixedWeightVect$(ctx_sk, R_ω)        # rejection-sampled, unbiased
 4  x <- SampleFixedWeightVect$(ctx_sk, R_ω)
 5  P <- GeneratePerm$(ctx_sk, R)                   # permutation of n′ = 64⌈n/64⌉ coords
 6  T <- GenerateMat$(ctx_sk, R2)                   # non-singular k×k over F2
 7  sk_PKE <- seed_sk                               # 32 bytes only
 8  ctx_pk <- XOF.Init(seed_pk)
 9  h <- SampleVect(ctx_pk, R)
10  s <- x + h·y
11  G″ <- ExpandMat$(G, n′ − n)                     # G: concatenated RS ∘ dup-RM
12  G′ <- T·G″·P                                    # the "hidden equivalent" code
13  pk_PKE <- (seed_pk, s, G′)
```

### PKE.Encrypt（规范算法 2）
```
 1  parse pk = (seed_pk, s, G′) ;  ctx_pk <- XOF.Init(seed_pk) ;  h <- SampleVect(ctx_pk, R)
 2  ctx_θ <- XOF.Init(θ)
 3  r2 <- SampleFixedWeightVect(ctx_θ, R_{ω_r})     # biased (non-rejection) sampler
 4  e  <- SampleFixedWeightVect(ctx_θ, R_{ω_e})
 5  r1 <- SampleFixedWeightVect(ctx_θ, R_{ω_r})
 6  u <- r1 + h·r2
 7  v <- m·G′ + ExpandVect(s·r2 + e, n′ − n)
 8  c <- (u, v)
```

### PKE.Decrypt（规范算法 3）
```
1  ctx_sk <- XOF.Init(sk) ; regenerate y, P, T
2  parse c = (u, v)
3  c′ <- v − ExpandVect(u·y, n′ − n)
4  m′ <- C.Decode( TruncateVect(c′·P⁻¹, n′ − n1n2) )
5  m  <- m′·T⁻¹
```
正确性在以下条件下成立：
ω( TruncateVect( ExpandVect(x·r2 − r1·y + e, n′−n)·P, n′−n ) ) ≤ Δ。

### KEM（规范算法 4–6；带隐式拒绝的 FO/HHK）
```
KeyGen:                                    Encaps(ek):
 1 seed_KEM <-$ B^{|seed|}                  1 m    <-$ B^{|k|}
 2 ctx <- XOF.Init(seed_KEM)                2 salt <-$ B^{|salt|}
 3 seed_PKE <- XOF.GetBytes(ctx, |seed|)    3 (K, θ) <- G( H(ek) ‖ m ‖ salt )
 4 σ        <- XOF.GetBytes(ctx, |k|)       4 c_PKE <- PKE.Encrypt(ek, m, θ)
 5 (pk, sk_PKE) <- PKE.KeyGen(seed_PKE)     5 c_KEM <- (c_PKE, salt)
 6 ek <- pk ; dk <- (ek, sk_PKE, σ, seed_KEM)

Decaps(dk, c):
 1 parse dk = (ek, sk_PKE, σ, …) ; parse c = (c_PKE, salt)
 2 m′ <- PKE.Decrypt(sk_PKE, c_PKE)
 3 (K′, θ′) <- G( H(ek) ‖ m′ ‖ salt )
 4 c′_KEM <- (PKE.Encrypt(ek, m′, θ′), salt)
 5 K̄ <- J( H(ek) ‖ σ ‖ c_KEM )
 6 if m′ = ⊥ or c′_KEM ≠ c_KEM :  K′ <- K̄
 7 return K′
```

### 对称原语（规范 §3.1）
规范明确说明，API_PKC 函数“仅用于正确性验证和初步性能测试”，并将在后续轮次“替换为密码学安全的散列函数及 XOF”。具体而言：XOF = KDF-SM3（`pseudoXOF`），H = SM3-256，G 和 J = 输出 512/768/1024 位的 SM3/HMAC-SM3 构造。

## 实现与规范的对照

已检查 `Implementations/Implementations/` 下的：`common/hep-qc-<n>/api.h` 与 `ref/hep-qc-<n>/parameters.h`（全部四个实例）、`ref/KEM_HEP_QC.{c,h}`（算法 4–6）、`ref/PKE_HEP_QC.c`（算法 1–3）、`common/symmetric.c`（XOF/PRNG/散列）、`common/parsing.c`、`common/vector.c`、`common/{code,reed_muller,reed_solomon,gf,gf2x,fft}.c`。未执行。

一致之处：
- 每个 `parameters.h` 精确匹配规范表 4.1 的对应行（n、n1、n2、ω、ω_r = ω_e、安全级别），`MSG_BIT` = k，`PARAM_K` = k/8 个 RS 符号，`PARAM_DELTA` = ⌊(n1 − k/8)/2⌋；`SEED_BYTES 32`、`SALT_BYTES 16`、`CRYPTO_BYTES 32` 符合 §4.2。全部四个实例的 `api.h` 四个字节数均匹配表 4.2 及库。
- PKE 逐步遵循算法 1–3，包括从 ctx_θ 按 r2、e、r1 的顺序采样（`PKE_HEP_QC.c:129-131`，匹配算法 2 第 7–9 行）、`SampleFixedWeightVect$`/`SampleFixedWeightVect` 的区分（秘密 x、y 基于拒绝采样；加密随机性采用有偏采样，符合 §3.2.1）、解密中应用秘密置换（`vect_permute_columns_inplace`），以及最终 m = m′T⁻¹。
- `kem_dec` 中存在 FO 变换：重算 (K′, θ′)，重新加密并比较 u、v 和盐，再用无分支掩码选择 K′ 或 K̄ = J(H(ek)‖σ‖c)。密文解析精确消耗 ⌈n/8⌉ + ⌈n1n2/8⌉ + |salt| = CIPHERTEXT_BYTES 字节，比较区域内部没有未使用/未掩蔽的填充，因此没有明显的密文可塑性缺口。
- `sk_PKE` 确实只有 32 字节种子（每次解密重建 x、y、P、T），符合算法 1 第 7 行。

差异：
- **(a) 严重：方案的随机性来源从未设种子；每个新进程产生相同密钥对及相同封装。** `ref/KEM_HEP_QC.c:31` 声明 `extern DRNG_ctx drng_algorithm`，`:34` 注释展示应如何使用它（`get_random_number(&drng_algorithm, …)`），但该调用被注释，整个源码树从不调用 `get_random_number`。`seed_KEM`（KeyGen）、`m` 与 `salt`（Encaps）均来自 `prng_get_bytes`（`common/symmetric.c:32`），它从文件作用域全局 `shake256_xof_ctx shake256_prng_ctx`（`symmetric.c:17`）挤出输出。唯一写入该全局的函数为 `prng_init`（`symmetric.c:23`），但 `prng_init` 在 KEM/PKE 路径中没有调用者：对全仓库搜索只发现其声明、定义及中间值测试。因此上下文从零填充的 BSS 开始，只由自身状态递进更新，整个输出流是一条固定且可公开计算的序列。规范明确禁止此情况：算法 4 第 1 行（`seed_KEM ←$ B^{|seed|}`）及算法 5 第 1–2 行（`m ←$ B^{|k|}`、`salt ←$ B^{|salt|}`）要求新的随机性，提交指南要求经已设种子的 DRNG 获取。KAT 仍能复现（每次运行的确定性流相同），这恰是 KAT 测试框架看不到该缺陷的原因。对比 kem-16 HARE，它将 `prng_get_bytes` 路由至 `get_random_number(&drng_algorithm, …)`。
- **(a) XOF 状态递进使用同一 XOF、同一输入派生输出及下一状态，因此输出是下一状态的前缀。** `xof_proc`（`common/symmetric.c:111-116`）先执行 `pseudoXOF(outlen·8, aux, …, h)`，再从相同 `aux` 执行 `pseudoXOF(CTX_LEN·8, aux, …, ctx)`。`pseudoXOF` 是 KDF 计数器模式的 SM3（`api/auxfunc.c:482`），具有前缀性质，因此 `output = XOF(aux)[0 : outlen]`，`new_ctx = XOF(aux)[0 : 26 bytes]`（`CTX_LEN·8` = 208 是位长度；208 字节上下文的其余 182 字节不重写）。后果：(i) 任何 ≥ 26 字节的挤出都会交给观察者完整的下一状态，从而揭示未来输出；代码确实为 `h` 挤出 ⌈n/8⌉ = 2 209…24 641 字节；(ii) 每个较短输出，例如 16 字节公开 `salt`，就是生成器下一内部状态的前 16 字节，密文未展示的状态只剩 10 字节；封装生成器的后果归为 kem-17-3。该构造无前向保密性，不符合基于 XOF 的 PRNG 应有形式。规范完全未定义该状态递进机制。
- **(a) API 契约：四个 `[out]` 长度参数从未写入。** `kem_keygen` 执行 `(void)pk_len_bytes; (void)sk_len_bytes;`，`kem_enc` 执行 `(void)ss_len_bytes; (void)ct_len_bytes;`，`kem_dec` 执行 `(void)ss_len_bytes;`（`ref/KEM_HEP_QC.c`），尽管 `KEM_HEP_QC.h:44-66` 将它们全部声明为 `@param[out]`。未通过 `kem_get_*_len_bytes()` 预填这些值的调用者会读取未初始化内存。同一组函数还忽略 `[in]` 长度（`pk_len_bytes`、`sk_len_bytes`、`ct_len_bytes`），因此短缓冲区会被越界读取，而非拒绝。
- **(a) `kem_dec` 总返回 0**，包括重新加密失败时，尽管 `KEM_HEP_QC.h:74` 声明“解封装失败时返回 −1”。隐式拒绝仍触发（返回的共享秘密是 K̄），因此这是契约偏差，而非安全攻破；kem-16 HARE 在同样情况下返回 −1。
- **(a) 全部四个实例的 `ALGORITHM_INSTANCE` 仍是未修改的模板占位符 `"AlgorithmInstance"`**（`ref/KEM_HEP_QC.h:21`），因此元数据块无法区分四个参数集，且其 KAT 文件名冲突。
- **(c，等价) Expand/Truncate 融入字运算。** `hep_qc_pke_encrypt` 在 `VEC_N1N2_SIZE_64` 个字上加 `s·r2 + e`，而非具体构造 `ExpandVect(·, n′ − n)`，`hep_qc_pke_decrypt` 同样如此。由于 n1n2 ≤ n ≤ n′ 且多余字为零，两者等价，但不逐字对应算法 2 第 11 行 / 算法 3 第 8–9 行。
- **（轻微，性能/侧信道）每次解密都重算 T⁻¹。** `hep_qc_pke_decrypt` 调用 `invertible_matrix(t_inverse, t, MSG_BIT)`，即每次解封装在秘密矩阵上做一次 k×k F2 求逆（k 最大 512），采用依赖数据的主元选择。
- **（轻微，未定义行为）`uint8_t m[…]` 被转为 `uint64_t *`**，再传给 `hep_qc_pke_encrypt`/`hep_qc_pke_decrypt`（`ref/KEM_HEP_QC.c`、`m`、`m_prime`），违反对齐要求，只是在 x86-64 上恰能运行。
- **(b，规范) §3.1 承认对称原语是占位实现**（“仅用于正确性验证 ... 将替换为满足所需安全级别的密码学安全散列函数及 XOF”）。因此 §6 的安全声明不针对所提交的实例化。
- 打包说明（已记录于 RESULTS.md）：KAT 文件达 507 MB（级别 7 的公钥为 12.6 MB）；忽略 CRLF 后，`Lib/drng` 与 `Lib/auxfunc` 同官方副本逐字节相同，链接的是官方 `api/` 副本。

未验证：对级联 RS ∘ 重复 RM 解码器（`common/{reed_solomon,reed_muller,code,fft}.c`）仅阅读结构，未按 §3.4 解码条件检查；未检查 `GenerateMat$`、`GeneratePerm$`、`ExpandMat$` 的采样偏差。未审计 §6 DFR 及安全性分析。
