# sign-34 YuanYang.DSA：算法概要

[English](pseudocode-en.md)

YuanYang.DSA 是定义在 R = Z[X]/(X^d+1) 中 NTRU 格上的 GPV 哈希后签名格方案，属于 Falcon/Antrag/Solmae 族。KeyGen 产生短 NTRU 基 B = [(f,g) | (F,G)]，满足 f·G − g·F = q，公钥 h = g/f mod q；签名在目标 c = (0, H(ω‖M‖pk)) 附近采样格高斯，并输出短综合 s。两个设计特点：Antrag 的*环带*陷门生成（通过 FFT 幅度直接在环带中采样 f、g），以及**不使用浮点的在线采样器**：Gram 根在 KeyGen 中计算一次，舍入至固定精度（Â），量化误差通过第二次拒绝步骤修正。安全性归约至相对于 NTRU 陷门生成器的 t-R-ISIS 假设（规范定义 5.1、定理 5.2）。

规范：`sign-34-spec.pdf`（40 页），§4（算法 1–24；KeyGen 算法 1、PairGen 算法 2、UnifCrown 算法 3、SecurityLoss 算法 4、NTRUSolver 算法 5、SamplerPrecomp 算法 7、Sign 算法 8、Sample 算法 10、Verif 算法 14、SamplerZ 算法 17、BaseSampler 算法 18、rANS 算法 21–24）、表 3（§4.5）参数、表 6（§6.2）大小。

## 参数

| 参数 | YuanYang.DSA-512 | -1024 | -2048 | 含义 |
|---|---|---|---|---|
| d | 512 | 1024 | 2048 | 环次数；格维度 2d |
| q | 2689 | 4481 | 7681 | NTRU 模数 |
| λ | 128 | 256 | 512 | 安全参数 |
| 盐（λ+80 位） | 208 b = 26 B | 336 b = 42 B | 592 b = **74 B**（实现 72 B） | ω |
| η（平滑） | 1.026 | 0.974 | 0.928 | 基础高斯宽度 |
| ϵ | 2⁻²⁹ | 2⁻²⁶ | 2⁻²³·⁵ | 平滑性 |
| (p1, p2) | (2¹¹, 2²²) | (2¹¹, 2²²) | (2¹¹, 2²²) | û / Â 的精度 |
| Norm_fg | 2840 | 5076 | 9000 | 接受的最小 ‖(f,g)‖² |
| LossBound | 3.8 | 22 | 128 | SecurityLoss 过滤器 |
| α（质量） | 1.29 | 1.4 | 1.43 | 环带目标质量 |
| R⁻ / R⁺ | 49.1 / 58.0 | 63.12 / 78.41 | 82.63 / 103.98 | 环带半径 |
| σ_sig | 69.768 | 92.40825 | **128.262**（见下文） | 签名宽度 |
| τ（裕量） | 1.047 | 1.033 | 1.010 | γ = τ·σ_sig·√(2d) |
| γ | 2337 | 4317 | 7641 | 范数界 |

大小（字节），规范表 6 与已构建参考库对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| yuanyang-512 | 738 | 738 | 15 584 | 15 584 | 561 | 561 | 是 |
| yuanyang-1024 | 1570 | 1570 | 31 264 | 31 264 | 1150 | 1150 | 是 |
| yuanyang-2048 | 3330 | 3330 | 62 720 | 62 720 | 2364 | 2364 | 是 |

## 伪代码

### KeyGen（规范算法 1；子例程算法 2–7）
```
 1  repeat
 2      repeat
 3          (f,g) <- PairGen(q, α, R⁻, R⁺)            # Alg. 2
 4          loss  <- SecurityLoss(f,g)                # Alg. 4
 5      until ‖(f,g)‖² ≥ Norm_fg ∧ loss ≤ LossBound ∧ f ∈ R₂ˣ ∧ f ∈ R_qˣ
 6      (F,G) <- NTRUSolver(q, f, g)                  # Alg. 5, f·G − g·F = q
 7  until (F,G) != ⊥
 8  B <- [(f,g) | (F,G)]
 9  h <- g/f mod q
10  (û, B̂⁻¹, Â, Σ_δ, r, C) <- SamplerPrecomp(B, σ, η, p1, p2)   # Alg. 7
11  sk <- (B, û, B̂⁻¹, Â, Σ_δ, r, C) ;  pk <- (q, h, σ_sig, η, γ)

PairGen (Alg. 2):
  for i = 1..d/2:  (x_i, y_i) <- UnifCrown(R⁻, R⁺); θx, θy <-$ U(0,1)
                   φ_{f,i} <- |x_i|·e^{2iπθx} ;  φ_{g,i} <- |y_i|·e^{2iπθy}
  (f_R, g_R) <- FFT⁻¹(φ_f), FFT⁻¹(φ_g);  (f,g) <- (round f_R, round g_R)
  restart unless  q/α² ≤ |φ_i(f)|² + |φ_i(g)|² ≤ α²q  for all i ≤ d/2
  # R⁻ = ((1/3)α + (2/3)/α)√q ,  R⁺ = ((2/3)α + (1/3)/α)√q  (narrowed for rounding)
```

### Sign（规范算法 8）
```
 1  repeat
 2      repeat
 3          ω <-$ {0,1}^{λ+80}
 4          m <- H(ω ‖ M ‖ pk)
 5          c <- (0, m)
 6          v <- Sample(c, sk)              # Alg. 10, v ~ D_{L_NTRU, c, σ_sig}
 7          (s1, s2) <- c − v
 8      until ‖(s1,s2)‖² ≤ γ²
 9      str <- Compress(s1)                 # Alg. 23, rANS, fixed length s_len
10  until str != ⊥
11  return (ω, str)

Sample (Alg. 10): p <- Presampler(Â)           # perturbation, covariance ÂÂᵗ+I
                  ĉ <- B̂⁻¹(c − p)
                  z2 <- RingSamp(ĉ2); c1' <- ĉ1 − z2·û; z1 <- RingSamp(c1')
                  two rejection steps with
                     Δ1 = ρ_{η,c'}(R²)/ρ_η(R²)
                     Δ2 = (1/C)·exp( (z−c)ᵗ T (z−c) / (2σ_sig²) ),  T = Σ_{i≤k}(Σ_δ/σ²)^i
```

### Verify（规范算法 14）
```
1  s1 <- Decompress(s)                 # Alg. 24; ⊥ -> Reject
2  c  <- H(ω ‖ M ‖ pk)
3  s2 <- c + h·s1 mod q                # from the relation s2 − h·s1 ≡ c
4  if ‖(s1, s2)‖² > γ² : Reject
5  Accept
```

### 整数高斯采样 / 编码
```
SamplerZ(µ, η̄) (Alg. 17):  a=⌊µ⌋; c=µ−a
   loop: z0 <- BaseSampler(η̄); b <-$ {0,1}; z <- b + (2b−1)z0
         x <- ((z−c)² − z0²)/(2η̄²)
         if BerExp(x,1)=1: return z+a
BaseSampler (Alg. 18): u <-$ {0..2⁹⁶−1}; z0 = Σ_i [u < RCDT_{η̄}[i]]
   (96-bit thresholds as three 32-bit limbs; separate tables for η and 4η)

Compress (Alg. 23): per coefficient — sign bit σ_i, ℓ low bits l_i, high part
   h_i = |s_i| >> ℓ; h's rANS-coded, σ‖l stored raw; str = rANS ‖ aux ‖ 1 ‖ 0*,
   padded to s_len; ⊥ if h_i ∉ H or |str| > s_len.
Decompress (Alg. 24) mirrors it and rejects on: wrong length, no terminator,
   short body, rANS ⊥, or a_i = 0 with σ_i = 1 (negative zero).
rANSDecode (Alg. 22) additionally rejects unless the final state equals x_init
   and the input is fully consumed.
```

哈希：规范抽象写作 `H : {0,1}* -> R_q`。提交代码实现为 `seed = SM3(M ‖ h)`，随后计算 `c = KDF-SM3(ω ‖ seed)`，通过模 q 拒绝采样解析（均来自 ICCS auxfunc）。

## 实现与规范对照

已检查，位于 `Implementations/Reference_Implementation/yuanyang-{512,1024,2048}`：`yuanyang_params.h` 和 `keygen/constants.h`（参数、大小）、`keygen/{keygen,pairgen,security_loss}.c` 和 `keygen/ntrugen/*`（算法 1–7）、`sign.c`/`sign_ntt.c`/`sampler.c`（算法 8、10、17–20）、`vrfy.c`（算法 14）、`codec.c`（算法 21–24 和密钥编码）、`prng.c`、`SIG_AlgorithmInstance.c`。未执行。

一致项：
- 全部三组参数的 d、q、α、R⁻、R⁺、Norm_fg（`YYKG_NORM_FG_MIN` = 2840 / 5076 / 9000）、LossBound（`YUANYANG_SL_LOSS_BOUND` = 3.8 / 22 / 128）、γ（`YUANYANG_REJECTION_BOUND` = 2337 / 4317 / 7641）均与表 3 一致。已对全部三个实例逐项抽查。
- 大小：`YUANYANG_PK_BYTES = 2 + (d/4)·{46,49,52}/8` = 738/1570/3330；`YUANYANG_SK_BYTES`（打包 h + 4·d 个有符号 8 位基系数 + 每系数 2 B 的 û + 每系数 4 B 的三个 Â 多项式 + 每系数 22 位的 2×2 Σ_δ）= 15584/31264/62720；`salt + COMP_SIG_BYTES` = 561/1150/2364。全部与表 6 和已构建库完全一致。
- 验证（vrfy.c）对应算法 14，无遗漏：精确 `sn_len_bytes == YUANYANG_SIGNATURE_BYTES` 检查；Decompress 包含算法 22/24 全部拒绝条件（`codec.c:1006` 的 `if (state != YUANYANG_RANS_BYTE_L || ptr != end) reject`，以及负零和长度检查）；强制公钥规范性（`yuanyang_decode_public_key` 拒绝 `h[i] >= q` 和错误 q 前缀）；随后计算 `s2 = c + h·s1 mod q`、中心提升、检查 `‖(s1,s2)‖² ≤ γ²`。结果由 `sig_verify` 传播（SIG_AlgorithmInstance.c:64）。
- KeyGen 和 Sign 的随机性均来自共用有种子 DRNG：`prng_init(&rng, drng_randombytes, &drng_algorithm)`（`keygen/keygen.c:79`、`sign.c:590`）。可选 `getrandom()` 后端未编译，因为它要求 `YUANYANG_FORCE_SYSTEM_RANDOMNESS` *且*不存在 `NGCC_KATS`，而构建定义 `-DNGCC_KATS`（prng.c:12）。

偏差（除最后三项外，均在规范侧）：
- **(a) d = 2048 的盐长度：规范表 3 为 λ+80 = 592 位（74 字节），代码使用 72 字节。** `yuanyang-2048/yuanyang_params.h:13` 的 `#define YUANYANG_SALT_BYTES 72u`，即 576 位 = λ+64。512 和 1024 参数组一致（26 B = 208 b、42 B = 336 b）。注意表 6 的签名大小 2364 B = 72 + 2292 与*代码*一致，因此表 3 盐行是异常项；但按文本，实现最高等级的盐比规范要求少 16 位。（576 位下，相关多目标/碰撞裕量在实践中不受影响。）
- **(b) 规范表 3 对 d = 2048 给出 σ_sig = 128.262，与自身 γ 及代码不一致。** γ = τ·σ_sig·√(2d)，τ = 1.010，√4096 = 64，得到 8290 而非表中 7641。实现常量 `fpr_yuanyang_sigma_sig` 解码为 σ_sig ≈ 118.22（且 `fpr_yuanyang_inv_2sqrsigma_sig` = 1/(2σ_sig²) 一致），精确复现 γ = 1.010·118.22·64 = 7641，并在 0.1 % 内等于 η·σ = 0.928·127.5。因此表 3 的 2048 参数组 σ_sig 条目为笔误，代码侧自洽。512 和 1024 行一致（1.026·68 = 69.768、0.974·(1518/16) = 92.408）。
- **(b) 规范表 1 和 2 将 d = 2048 列标为“η = 0.899” / “4η = 3.596”，与表 3 的 η = 0.928 矛盾。** 表中阈值与 `yuanyang-2048/sampler.c` 提交值逐字节相同（`yuanyang_small_rcdt[0..2]` 重组为 31588619392639700572488302970，与表 1 首个 d=2048 条目完全相同），该值对应 Pr[z₀ ≥ 1] = 0.39871，即 η = 0.928，而非 0.899（η = 0.899 会得到 0.3928）。代码的 `fpr_yuanyang_eta` 同样解码为 0.928，`fpr_yuanyang_inv_2sqr_large_sampler_sigma` 为 1/(2·3.712²)。因此表 1–2 列标题有误；表内容与代码正确且互相一致。
- **(a，轻微，未使用常量) `yuanyang-512/yuanyang_params.h:86` 的 `#define NORM_FG_MIN 2964u`** 与规范 Norm_fg = 2840 矛盾。它未被引用，`pairgen.c:185` 使用 `keygen/constants.h` 的 `YYKG_NORM_FG_MIN`，值为 2840，因此行为正确，但过时重复常量含不同数值，会误导重新调参者。1024/2048 的 params.h 文件没有该重复项。
- **(c，等价) 哈希为两阶段，而非规范单次 H(ω‖M‖pk)。** `vrfy.c` / `sign.c` 先计算 `seed = SM3(M ‖ h)`，再计算 `c = KDF-SM3(ω ‖ seed)`（与提交自身 Python 参考实现一致）。三个输入均绑定，盐在消息之后吸收，公钥仅通过 `h` 进入（不通过 q、σ_sig、η、γ，它们按实例固定）。对安全论证而言功能等价，但不是算法 8 第 4 行 / 算法 14 第 3 行的字面实现。
- **(a，轻微) `vrfy.c:31` 的 `signature_and_key_values_fit_ntt_input` 检查 `s1[i] > q || h[i] > q`**，存在差一错误（`>` 而非 `>=`），且有符号 `s1` 无下界。这是冗余保护：`h` 已由 `yuanyang_decode_public_key` 验证为 `< q`，`s1` 受 Decompress 符号集限制，又被范数检查限制。未发现可利用路径，但此保护与注释不符。
- **(a) PairGen/UnifCrown 的均匀样本是单字节。** 规范 §4.1.2 将 (0, 1) 内的均匀样本定义为在 (0, 1) 区间浮点数上均匀分布。`keygen/pairgen.c:21-30,120`（全部三个参考参数组行号相同）将 `u_ρ`、`u_θ`、`θ_x`、`θ_y` 各采样为一个字节乘 1/256，因此各自取包含 0 的 256 个值之一。`pairgen.c:39-43` 的注释（“有意保留 U53 采样”）未描述此代码。

后续审查确认 `SamplerPrecomp`（算法 7）采用错误矩阵乘积：`sigma_p_set_slot()` 减去 `B_hat^* B_hat`，即基向量 Gram 矩阵，而规范列基约定要求 `B_hat B_hat^*`。公开签名可复现由此产生的密钥相关各向异性；见 report.md (`report.md`) 中的 `sign-34-1`。同次审查还确认了 `sign-34-2` 记录的非单射 radix-`q` 公钥打包。

未对两个拒绝概率 Δ1 和 Δ2、其余定点 Q 格式算术以及 `ntrugen` 基补全（算法 5）进行数值检查。未重新推导 rANS 频率表。未审计 §5 其余部分。
