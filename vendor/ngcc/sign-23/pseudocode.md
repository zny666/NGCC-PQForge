# sign-23 Shuttle：算法概要

[English](pseudocode-en.md)

定义在 `R_q = Z_q[X]/(X^n+1)` 上、采用带中止 Fiat–Shamir 范式的模格签名；安全性归约至 MLWE（密钥不可区分性、零知识）和 MSIS / Self-Target-MSIS（不可伪造性），见 §3.1。特点：采用 Gärtner 方法的*无拒绝*迭代拒绝采样器（IRS）替代数据相关的中止循环，非对称公钥舍入（`RoundB`），MakeHint/UseHint 承诺压缩，以及静态 rANS 编码签名。

规范：`sign-23-spec.pdf`（109 页），§2.3–2.7；参数见 §2.7 表 10。

**语言说明。** 任务说明将此候选标为中文，但实际并非如此。`sign-23-spec.pdf` 与 `Algorithm specifications/Shuttle 算法设计文档（V4）.pdf` 是同一份*英文*文档（标题页相同，2026-06-30）。只有 `中文资料/` 补充材料（基本信息表、知识产权声明、算法文本）为中文。以下各“规范”列和全部伪代码均读取自英文算法框，而非从代码推断。

## 参数

规范列逐项对应 §2.7 表 10；实现抽查列于末节。

| 参数 | SHUTTLE-128 | SHUTTLE-256 | SHUTTLE-512 | 含义 |
|---|---|---|---|---|
| λ | 128 | 256 | 512 | 设计等级；决定种子/摘要长度 |
| n / q | 256 / 15361 | 512 / 61441 | 1024 / 59393 | 环维度、模数 |
| ℓ / m | 3 / 3 | 3 / 2 | 3 / 2 | `s1` / `s2` 的分量 |
| σ1, σ2 | 0.85, 0.85 | 0.9, 1.0 | 0.9, 0.9 | `s1`、`s2` 的高斯宽度 |
| r | 825 | 825 | 825 | 掩码向量高斯参数 |
| τ | 42 | 58 | 115 | 二元挑战 `c` 的汉明重量 |
| α_h / α_b | 1024 / 2 | 1024 / 2 | 2048 / 4 | 承诺 / 公钥压缩 |
| α1, α_s, α_e | 90, 10, 5 | 135, 5, 5 | 144, 3, 3 | CompressY / StretchS 除数 |
| d_s, d_e | 5, 5 | 5, 5 | 5, 5 | `s1`、`s'2` 的打包系数位宽 |
| B_s^enc, B_e^enc | 9, 10 | 10, 12 | 10, 12 | 编码偏移 |
| B_k / B_k' | 295.06 / 290 | 296.19 / 290 | 292.76 / 290 | KeyGen 范数窗口 |
| B_v | 7356.68 | 10385.53 | 25194.90 | 验证 ℓ2 界 |
| N, B_bdry | 29, 15 | 29, 15 | 29, 15 | IRS 级数截断、边界对 |
| κ_a, κ_b | 80, 57 | 80, 57 | 80, 57 | SamplerU 指数 / 尾数位数 |
| 声称的安全性 | 128 | 256 | 512 | 位；MLWE 经典 Core-SVP 为 138.0/279.7/625.0 |

大小（字节），规范（表 10 / 表 8）与已构建参考库（实测）对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| SHUTTLE-128 | 1264 | 1264 | 2288 | 2288 | 1183 | 1183 | 是 |
| SHUTTLE-256 | 1952 | 1952 | 3680 | 3680 | 2417 | 2417 | 是 |
| SHUTTLE-512 | 3648 | 3648 | 7104 | 7104 | 5001 | 5001 | 是 |

## 伪代码

### KeyGen：规范算法 1（§2.4.1）
```
KeyGen(xi in B_lambda):
  kappa <- 0
  repeat:
    kappa <- kappa + 1
    (seedA, seedsk, K) <- ExpandSeeds(xi || I2B(m,2) || I2B(kappa,4), 5*lambda/8)
        # |seedA| = lambda/8 bytes, |seedsk| = |K| = lambda/4 bytes
    (a_gen, Ahat_gen) <- ExpandA(seedA)            # Ahat_gen in NTT domain
    (s1, s2)          <- ExpandS(seedsk)           # discrete Gaussians sigma1 / sigma2
    b0  <- a_gen + NTT^-1(Ahat_gen o NTT(s1)) + s2          (mod q)
    b   <- RoundB(b0, alpha_b)        # Alg 14: zero the centered low part mod alpha_b
    s2' <- s2 + ((b - b0) mod^± q)    # absorb the rounding error into the error vector
  until  B_k' <= ||StretchS(1, s1, s2')||_2 <= B_k          # Alg 1, lines 12-14
  pk <- pkEncode(seedA, b)            # Alg 10: seedA || PolyToBytes(b/alpha_b, d_b) x m
  tr <- H_pk(pk)                      # XOF tag 0x05, lambda/4 bytes
  sk <- skEncode(seedA, b, K, tr, s1, s2')                  # Alg 12
  return (pk, sk)
```
Sign/Verify 使用的派生公开矩阵：`A = [ 2(a_gen - b) + q·j | 2A_gen | 2I_m ]`，满足 `A·[1,s1,s2']^T ≡ q·j (mod 2q)`；引理 1 给出 `LSB(A·u) = LSB(u_0)·j`。

### Sign：规范算法 2（§2.4.2）
```
Sign(sk, M, rnd):
  (seedA, b, K, tr, s1, s2') <- skDecode(sk);   s <- [1, s1, s2']^T
  (a_gen, Ahat_gen) <- ExpandA(seedA)
  Ahat <- [ NTT(2(a_gen-b) + q*j) | 2*Ahat_gen | 2*Ihat_m ]
  mu <- H_msg(tr || M);   kappa <- 0              # tag 0x06
  loop:
    seedy <- ExpandSigningSeeds(K || rnd || mu || I2B(kappa,4), lambda/8);  kappa++
    y  <- SampleY(seedy)                          # Alg 17, tag 0x08, wide Gaussian rate r
    y' <- CompressY(y)                            # Alg 18: round(x_i / alpha_i)
    w  <- NTT^-1(Ahat . NTT(y')) mod q
    w  <- LiftToModTwoQ(w, LSB(y'_0)*j)           # lift to [0,2q) via Lemma 1
    w0 <- LSB(w);   w_h <- round(w / alpha_h) mod H_h
    seedc <- H_ch(EncodeCom(w_h, w0) || mu)       # tag 0x04, 2*lambda bits, sent verbatim
    c     <- SampleC(seedc)                       # Alg 24: tau entries = +1, rest 0
    s~    <- StretchS(s)                          # Alg 19: exact integer scaling by alpha_i
    ctx_R <- XOF.Init(0x09 || seedy)
    (ctx_R, z~) <- RejectSample(ctx_R, y, c, s~)  # Alg 23
    z <- CompressY(z~);   (z1, z2) <- z           # z1 = first ell+1 polys, z2 = next m
    h   <- MakeHint(z2, w)                        # Alg 20
    w0' <- LSB(z_0 - c)*j                         # z_0 = first poly of z1; verifier's formula
    w~  <- w - 2*z2 mod 2q
    w_app <- alpha_h*( h + round(w~/alpha_h) mod H_h ) + w0'
    z2'   <- (w_app - w~)/2 mod^± q               # reconstructed exactly as UseHint does
    if ||(z1, z2')||_2 > B_v: continue
    sigma <- sigEncode(seedc, z1, h)              # Alg 32, static rANS (§2.5.10)
    if sigma != FAIL: return sigma
```
IRS 核心，算法 22–23（§2.5.6）：`RejectSample` 按固定升序遍历 `j = 0..n-1`，对每个 `c_j = 1` 应用一次转移 `R(ctx, z, s~·X^j, V)`，其中 `V = <s~,s~>`。`R` 通过 `SamplerU(ctx, κ_a, κ_b)` 获取 `ℓ ≈ log2 U`，设置 `u = 2r²ln2·ℓ` 和 `t = <y,v>`（符号归一化使 `t>0`），当且仅当存在 `i ∈ [0, ceil(N/2))` 满足 `-2(2i+1)t - (2i+1)²V < u <= -4i·t - 4i²V` 时设置 `flg = +1`；返回 `y + flg·v`。没有中止分支，控制流与数据无关，这是方案的核心声明（§4.4.1）。

### Verify：规范算法 3（§2.4.3）
```
Verify(pk, M, sigma):
  (seedA, b) <- pkDecode(pk);  tr <- H_pk(pk);  mu <- H_msg(tr || M)
  (seedc, z1, h) <- sigDecode(sigma)            # reject if any field is out of range
  c <- SampleC(seedc);   (a_gen, Ahat_gen) <- ExpandA(seedA)
  w0'    <- LSB(z_0 - c)*j                      # z_0 = first poly of z1
  Ahat_1 <- [ NTT(2(a_gen - b) + q*j) | 2*Ahat_gen ]
  (w_h, z2') <- UseHint(h, z1, w0', Ahat_1, c)  # Alg 21
  seedc' <- H_ch(EncodeCom(w_h, w0') || mu)
  accept iff seedc' = seedc  and  ||(z1, z2')||_2 <= B_v
```
`UseHint`（算法 21）：`w~ <- LiftToModTwoQ(NTT^-1(Ahat_1·NTT(z1)) - q·c·j, w0')`；`w_h <- h + round(w~/alpha_h) mod H_h`；`z2' <- (alpha_h·w_h + w0' - w~)/2 mod^± q`。

### 哈希
单个 XOF 使用互不重叠的单字节域标签（§2.3.2–2.3.3）：`0x00 ExpandSeeds,
0x01 ExpandSigningSeeds, 0x02 ExpandA, 0x03 ExpandS, 0x04 H_ch, 0x05 H_pk, 0x06 H_msg,
0x07 SampleC, 0x08 SampleY, 0x09 IRS`。三个摘要均为 `H_x(S) := XOF(tag || S, λ/4)`，即 2λ 位。有两种实例化：SHA-3 模式（标签 0x02 使用 SHAKE128，其余使用 SHAKE256）和默认 NGCC 模式，即 SM3 Hash-DRBG，后者将两个强度类别合并为同一原语，每次 `XOF.Squeeze` 对应一次 DRBG 生成，因此固定提取分组大小（每个 ExpandS 小批次 392 B 等）成为字节调度的一部分。

## 实现与规范对照

构建源码（`sign-23/Makefile`）：`Reference_Implementation/SHUTTLE-{128,256,512}`，方案源码加 `ntt/<qset>/ntt_ref.c`。仅阅读源码，此处未构建或运行二进制。

- **步骤对应。** `sign.c:222 keygen_from_xi` = 算法 1（范数窗口位于 `stretch_s` 调用，`sign.c:294`）；`sign.c:362 sign_internal` 逐行对应算法 2，包括通过 `use_hint`（`sign.c:575`）有意“按验证端方式重建 z2'”，而非独立使用 `+2·z2` 公式，注释说明了原因；`sign.c:640 crypto_sign_verify` = 算法 3，在 `sign.c:774` 重新检查 `BV_SQ`。算法 22/23 → `irs.c`（`reject_sample`、`sign.c:526`）；算法 17 → `sampler.c`；算法 10–13 → `packing.c`；算法 32/33 → `rans.c`。
- **参数抽查（表 10 中抽查 6+ 项，除注明外为模式 128）；全部一致。** `params.h` 对每个主要常量附有明确的 `tab:suf-parameters` 来源注释：`N 256` / `Q 15361`、`TAU 42`（模式 512 为 `115`）、`ALPHA_H 1024`（512 为 `2048`）、`ALPHA_B 2`（512 为 `4`）、`(ALPHA_1, ALPHA_S, ALPHA_E) = (90,10,5)`、`RY 825`、`IRS_N 29`/`IRS_BDRY 15`、`KAPPA_A 80`/`KAPPA_B 57`。σ1,σ2 是 RCDT 表选择器而非 `#define`：`sampler.h:142-158` 对 128/256/512 映射为 (0.85,0.85)/(0.90,1.00)/(0.90,0.90)，与表 10 完全一致。
- **范数界（c：等价编码）。** 实数 `B_k`、`B_k'`、`B_v` 表示为精确整数平方 `BK_SQ 87060`、`BK_LOW_SQ 84100`、`BV_SQ 54120740`（`@@AUTOGEN:bounds@@`），直接比较平方而不使用 `sqrt`。84100 = 290²；295.06² = 87060.4，因此上界取平方的向下取整，属于保守处理，并非偏差。
- **大小端到端一致，无偏差。** `CRYPTO_PUBLICKEYBYTES = SEEDBYTES + m·416 = 1264` 和 `CRYPTO_SECRETKEYBYTES = 16+32+32+480+480+1248 = 2288` 复现算法 10/12 布局；`CRYPTO_BYTES` 固定为 1183/2417/5001，与表 8 的 `|σ|` 列及实测一致。
- **域标签一致。** `xof.h:45-52` 准确列出 §2.3.2 的 0x00–0x09 分配，并说明 IRS（0x09）对 `0x09 || seed_y` 开启*新*上下文，而非继续 SampleY（0x08）的上下文，与算法 2 第 21 行一致。
- **已记录的规范变动（并非偏差）。** `params.h:88-90`：模式 512 的 τ 在 2026-06-25 更新中从 114 → 115，以满足 `binom(1024,τ) ≥ 2^512`；随附表 10 已写作 115。`params.h:346-352`：旧签名目标 1005/2155/4552 低于源分布熵（Shannon 下界约 1115/2316/4866 B），规范已替换为 1183/2417/5001。审查版本中两项均自洽。
- **未验证（受时间限制）。** rANS 频率表构造（§2.5.10，算法 27–33）与 `rans.c` 的对应；ApproxLog/ApproxExp 系数（§2.5.8，表 1，`(g,d,Q) = (2,13,62)`）与 `approx_*_poly.h` 的对应；NTT 旋转因子表与算法 4/5 的对应，仅阅读派生标量 `ZETA`/`NINV`/`HH`/`DH_BITS`。KAT 状态（通过 ×3）来自 RESULTS.md。
