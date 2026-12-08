# kem-30 PolarLAC：算法概述

[English](pseudocode-en.md)

LAC 风格模 LWE KEM，在 R_q = Z_q[x]/(x^n + 1) 上采用很小模数（q = 257，512* 组为 769）、秩 k = 2、三元秘密/噪声与码率 1/2 纠错码。其特点是用**带软判决连续消除解码的极化码**替换 LAC 的 BCH + D2 纠错，并配合两种抵御 DFR 攻击的方法：秘密与噪声的*频谱（频域）拒绝采样*，以及计算解码器似然比的*退化虚拟信道*。IND-CCA 来自对 PolarLAC.PKE.CPA 应用带隐式拒绝的 FO 变换。

规范：`kem-30-spec.pdf`（44 页，英文），§4.1（算法 8–10，PKE）、§4.2（算法 11–13 KEM，14–15 带盐变体），极化子程序在算法 1–2，压缩在 3–4，采样在 5–7；参数见 §5.5 表 3 和 §5.4 表 2。

## 参数

| 参数 | Light | 128 | 256 | 512 | 512* | 含义 |
|---|---|---|---|---|---|---|
| k | 2 | 2 | 2 | 2 | 2 | 模秩 |
| n | 256 | 256 | 512 | 1024 | 1024 | 环次数，x^n + 1 |
| q | 257 | 257 | 257 | 257 | 769 | 模数 |
| dis（Ψ_σ） | Ψ_{1/4} | Ψ_{3/8} | Ψ_{1/4} | Ψ_{11/64} | Ψ_{3/8} | 三元秘密/噪声分布 |
| R | 1/2 | 1/2 | 1/2 | 1/2 | 1/2 | 消息长度 / 码长 |
| l_v | 256 | 256 | 512 | 1024 | 1024 | 极化码长度 |
| l_m = l_k | 128 | 128 | 256 | 512 | 512 | 消息 / 会话密钥位数 |
| d1 | 8 | 8 | 8 | 8 | 9.60 | 每 c1 系数位数 |
| d2 | 3 | 4 | 4 | 4 | 4 | 每 c2 系数位数 |
| T0（频谱阈值） | 24 | 30 | 36 | 43 | 64 | 实际使用的 ‖FFT(x)‖_∞ 界 |
| T（分析阈值） | 36 | 42 | 58 | 80 | 116 | DFR 证明中的保守界 |
| DFR | 2^−159 | 2^−146 | 2^−265 | 2^−324 | 2^−545 | 规范声明 |
| 声称安全性（core-SVP 经典/量子） | 121.6/111.7 | 132.5/122.6 | 261.6/240.8 | 512.1/482.5 | 527.1/484.7 | 比特 |
| 声称安全性（精细 BKZ） | 143.8/138.8 | 154.5/148.1 | 280.8/263.4 | 527.3/499.3 | 540.1/500.3 | 比特 |

尺寸（字节）：规范（表 3）与构建出的参考库对照：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| POLARLAC-Light | 530 | 530 | 1570 | 1570 | 608 | 608 | 16 | 是 |
| POLARLAC-128 | 530 | 530 | 1570 | 1570 | 640 | 640 | 16 | 是 |
| POLARLAC-256 | 1060 | 1060 | 3140 | 3140 | 1280 | 1280 | 32 | 是 |
| POLARLAC-512 | 2116 | 2116 | 6276 | 6276 | 2560 | 2560 | 64 | 是 |
| POLARLAC-512-Star | 2522 | 2522 | 6682 | 6682 | 2970 | 2970 | 64 | 是 |

十五个值全部一致。表 3 不单列 ss；规范设 l_k = l_m = n/2 位，即 16/16/32/64/64 字节，与库报告一致。结构：pk = seed_a（Light/128/256/512/512* 分别 16/16/32/64/64 字节）‖ 零选择器打包 b（q=257，Light/128 为 k·(n+1) 字节，256/512 为 k·(n+2)）；sk = s_ntt(2kn 字节) ‖ pk ‖ z(l_m/8)；ct = c1(k·n·d1/8) ‖ c2(l_v·d2/8)。

## 伪代码

### PolarEnc / PolarDec — 算法 1–2（§4.1）
```
PolarEnc(m):  u <- 0;  u_I <- m  (I = information set of Polar[l_v, I])
              m̂ <- u^t · G ;  return m̂ ∈ {0,1}^{l_v}
PolarDec(y):  LR_i <- P(y_i | m̂_i = 0) / P(y_i | m̂_i = 1),  i = 0..l_v-1
              u <- SCDecoder(LR);  return m <- u_I
```

### PolarLAC.PKE.CPA — 算法 8–10（§4.1）
```
KG():
  repeat
      seed_a, seed <-$ S
      A    <- RejSampU(R_q; seed_a) ∈ R_q^{k×k}                 // Alg. 6, rejection-free variant
      s, e <- RejSamp(T, Ψ_σ; seed) ∈ R_q^{k}                   // Alg. 7, spectral rejection: ‖FFT(x)‖∞ <= T
      b    <- A·s + e
      cnt  <- (q = 257) ? #{coefficients of b equal to 0 or 256} : 0
  until cnt <= γ                                                // zero-selector budget, §5.3
  return pk = (seed_a, b), sk = s

Enc(pk, m; seed):
  A      <- RejSampU(R_q; seed_a)
  m̂      <- PolarEnc(m) ∈ {0,1}^n
  r, e1  <- RejSamp(T, Ψ_σ; seed) ;  e2 <- Samp(Ψ_σ; seed)
  c1     <- A^t·r + e1 ∈ R_q^k
  c2'    <- b^t·r + e2 + q̄·m̂ ∈ R_q                              // q̄ = round(q/2) = 129
  c2     <- Compr_d(c2') ∈ Z_{2^d}^n                            // Alg. 3: round(x·2^d/q) mod 2^d
  return c = (c1, c2)

Dec(sk = s, c):
  u    <- s^t·c1 ;  c2'' <- DeCompr_d(c2) ;  c_m <- c2'' - u ∈ R_q
  return PolarDec(c_m)
```

### PolarLAC.KEM.CCA — 算法 11–13（§4.2）
```
KG():   (pk, sk') <- PKE.KG();  z <-$ S;  sk := (sk', pk, z)

Enc(pk; seed_m):
  m <- Samp(U(M); seed_m)
  (seed, K) <- G(m ‖ pk)
  c <- PKE.Enc(pk, m; seed)
  return (c, K)

Dec(sk, c):                                       // FO with implicit rejection
  m       <- PKE.Dec(sk', c)
  (K,seed)<- G(m ‖ pk) ;  K' <- H(z ‖ c)
  c'      <- PKE.Enc(pk, m; seed)
  if c' != c then K <- K'
  return K
```

规范还给出**带盐**变体（算法 14–15），用 (seed, K) <- G(m ‖ pk ‖ salt)，c = (salt, ĉ) 抵御多目标攻击；这是可选项，按表 3 密文大小，不是所核算版本。

## 极化码解码步骤（突出特点）

根据 §4.1 与 §6，分为三部分：

1. **冻结/信息集。** 每参数组固定 Polar[l_v, I]；I 按合成信道 W_n 的可靠性选择（§2.4，图 1），|I| = l_m = l_v/2（码率恰为 1/2）。规范讨论容量与*可靠性*的极化，声明 KEM 设计目标为可靠性；未给出具体 I，也未说明用 Bhattacharyya 参数、密度演化还是高斯近似排序信道。这是规范缺口，信息集只能从实现表恢复。
2. **来自退化虚拟信道的 LLR（§6）。** 规范不假设解密噪声 h = e^t·r − s^t·e1 + e2 + n_{c1} + n_{c2} 独立同分布，CCA 对手可选择频谱相关的 r、e 破坏该假设；而是通过频域论证的两步退化流程构造*虚拟*噪声 e_vir，使其无记忆、对称，且可证明幅度大于真实噪声 e_real（图 5）。算法 2 的似然比 LR_i 针对 e_vir 计算，因此解码器有意向安全方向失配。
3. **SC 解码。** 似然比传给连续消除解码器（§4.1，引 Arıkan）。规范仅指定 SC，没有列表解码、没有 BP，声称极化现象与软判决解码给出表 3 的 DFR 界。

## 实现与规范的对照

已检查（按 `kem-30/Makefile` 构建的源码：`Implementations/Reference_Implementation/x86/<inst>/` 中的 `polar.c`、`poly.c`、`pke.c`、`sample.c`、`ntt.c`、`fft.c`、`symmetric.c`、`fips202.c`、`KEM_AlgorithmInstance.c`、`auxfunc.c`、`drng.c`，构建选项 `-DBIT_USE_SHAKE=0 -DRL_KEM_USE_CONJ_NTT_REJECTION=0`）。

具体解码器：
- `polar.c:395 decode_polar` 是真正的 **Fast-SSC（简化连续消除）**解码器，而非切片器：最小和 `f`/`g` 递归是 `polar.c:20-21` 的 `f_macro`/`g_macro`，LLR/位递归深度来自 `llr_layer_vec` / `bit_layer_vec` / `lambda_offset` 表（`polar.c:35-47`）；代码在 `node_type_matrix`（`polar.c:52`）中预分解为 47 个分量节点，类型 R0（−1）、R1（1）、Rep（2）、Type-I（3），各由专用例程而非逐位解码。功能上是 SC（这些节点类型输出与普通 SC 相同），只是更快，属 (c) 等价优化。**列表大小为 1**；按规范没有 SCL。
- 信息集是硬编码 `info_nodes[]` 位图与 `data_pos_sorted[128]`（`polar.c:30`、`polar.c:59`），POLARLAC-128 的 |I| = 128 = l_v/2，与 R = 1/2 一致。
- “更差虚拟信道”实现为**预计算定点 LLR 表**：`poly.c:26 llr_table[]` 含 256 个 int64 项，`poly.c:332` 执行 `llr[i] = llr_table[centered + RATIO - 1]`，即 LLR 纯粹按 c_m 的中心化系数查表，“0 调制为 −q/4，1 为 +q/4”。表内容固定，但地址由解密系数索引。因此查表是依赖秘密的缓存访问，不是常量时间 LLR 计算；从 e_vir 推导该表也无法根据规范复现（见下文）。

一致之处：
- 抽查的表 3 参数在五个实例中均与 `params.h` 一致：k = 2（`RL_KEM_K`）、n = 256/256/512/1024/1024（`RL_KEM_N`）、4 组 q = 257，512* 为 769（`RL_KEM_Q`）、l_v = n（`RL_KEM_Lv`）、Light 的 d2 = 3，其余为 4（`D_C2_BITS`）、l_m/8 = 16/16/32/64/64（`MESSAGE_LEN_BYTES`）、q̄ = 129（`RATIO`）。
- 表 2 的频谱阈值一致，以平方存储：`RL_KEM_T` = 576、900（写为 `30*30`）、1296、1849、4096 = T0²，对应 T0 = 24、30、36、43、64。实现使用**T0**，即实测约 ~1–1.7 % 拒绝阈值，而非 DFR 证明的保守 T；这正是规范所述（§5.4：“T0 是实现所用阈值，T 用于分析”）。
- 算法 11–13 的 FO 变换忠实且以常量时间实现：`derive_g` 计算 (ss, seed) = XOF(m ‖ pk)（`KEM_AlgorithmInstance.c:59-75`），`derive_reject_key` 计算 H(z ‖ ct)（`:77-91`），`kem_dec` 重加密，以 `ct_verify` 比较，以 `ct_cmov` 选择（`:217-220`）；不对解密结果分支。
- 存在 §5.3 零选择器公钥压缩（`PK_ZERO_SELECTOR_BYTES`、`PK_POLY_BYTES = RL_KEM_N + PK_ZERO_SELECTOR_BYTES`），n = 256 时 pk = 16 + k(n+1) = 530，与表 3 完全一致。

差异／说明：
- **(b) 哈希后端由构建时开关选择，规范 §5 的选择不同于所有目录中“BIT_USE_SHAKE”的默认值。** `symmetric.c` 与 `random_fips.h` 按 `BIT_USE_SHAKE` 在 SHAKE（经 `fips202.c`）和 SM3（经 `auxfunc.c`）间选择。候选自己的 Makefile 默认 `BIT_USE_SHAKE=0`（SM3 + NGCC `drng_algorithm`），也是 `kem-30/Makefile` 固定值与提交 KAT 的生成配置；`BIT_USE_SHAKE=1` 时目录会从 OS（`getrandom` / `/dev/urandom`）而非 NGCC DRNG 获取熵，造成 KAT 可复现性符合问题。这与 `RESULTS.md` 已记录说明一致（kem-30“`BIT_USE_SHAKE=1` 路径”）；此处仅交叉引用，并非重新发现。
- **(b) 规范缺口 — 无法从规范推导信息集与 LLR 表。** §2.4/§4.1 说极化码“由 l_v 与 I 唯一确定”，但从未列出 I；§6 定性描述 e_vir（球形、无记忆、幅度更大），未给出实际标准差或 LLR 量化。因此实现的 `data_pos_sorted[]` 和 `llr_table[]` 无法与文档核验；独立实现者不能重现该方案密文。未能验证这两张表。
- **(b) 规定了带盐变体，但未实现。** 算法 14–15 增加公开盐，以防规范本身对 FrodoKEM-640 和 HQC-128 引用的多目标攻击（§4.2）。参考实现是无盐算法 12–13，ct = c1 ‖ c2，无盐字段，与表 3 密文大小一致。因此规范描述了提交参数组与代码未包含的防御。
- **(c) SSC 节点分解。** 如上，`node_type_matrix` 用分量码解码替换逐位 SC。输出等价，规范未记录。

未验证：§6 DFR 分析与 §6.4 新攻击分析；`fft.c` 频谱拒绝采样器与算法 7 的对应仅确认 T0² 常量；ARM/SVE 与 AVX2 目录（未构建）；512-Star 的 9.6 位 c1 打包细节（其 pk/ct 大小与表 3 一致，此处认为足够）。未执行库；KAT 符合性见 `kem-30/security_findings.md` 与 `RESULTS.md`。
