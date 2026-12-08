# kem-21 MAMBA-Viper：算法概述

[English](pseudocode-en.md)

在 `R_q = Z_q[X]/(X^256+1)` 上、采用二的幂次 `q` 的模格 KEM，其困难性假设是**模量化学习（MLWQ）**：与同系列 kem-20 Frost 一样，Viper **不显式采样误差**，每个误差项都来自同时执行压缩的**公开抖动量化器**的残差。`Viper.PKE` 在 Split-MLWQ 下满足 IND-CPA（规范证明其判定形式与正规形 MLWE 等价）；`Viper.KEM` 是采用隐式拒绝的 FO 变换，在 ROM 与 QROM 中得到证明。消息通过**缩放 E8 格编码**嵌入，再通过最近邻解码恢复。

规范：`kem-21-spec.pdf`（38 页），§2（算法 1–8）、§3（表 3–5）、§8.5–§8.8（位级精确的抖动、量化器、E8 映射）、附录 A（MLWQ 定义，定理 A.4–A.7）。

## 量化函数（创新组件）

对 `x ∈ {pk, u, v}`：`p_x = 2^{t_x}`、`Δ_x = q/p_x`、`g_x = log2 Δ_x`、`Λ_x = Δ_x Z^n`，抖动 `d_x` 的系数均匀分布于 `{0,…,Δ_x−1}`。规范 §8.7 固定位级精确规则（逐系数，`q = 2^{QLOG}`）：

```
label        b  = Q_{Δ_x Z, d}(a)/Δ_x = ((a + d + 2^{g_x-1}) >> g_x) & (2^{t_x} - 1)
compensate   â  = Δ_x·b - d           = ((b << g_x) - d) & (q - 1)
```

**定理 A.4**：对任意固定的 `y ∈ Z_q`，若 `d ← U({0,…,Δ−1})`，则 `e = Q_{ΔZ,d}(y) − d − y` 均匀分布于 `{−Δ/2+1,…,Δ/2}`，*与 `y` 独立*，**均值为 1/2**、方差为 `(Δ²−1)/12`。推论 A.5 将其逐系数推广至 `R_q^m`。**定理 A.6**：正规形 MLWQ *就是*误差分布为 `χ_{q,p} = U({−Δ/2+1,…,Δ/2})` 的 MLWE，“归约是恒等映射”。**定理 A.7**：Split-MLWQ（Viper 传输的形式：标签 `c` 与公开抖动 `d`）和正规形 MLWQ 通过逐系数双射 `(c,d) ↦ Δc − d mod q` 关联，两方向优势相等。因此公开的“量化标签”是 MLWE 记录的*无损重编码*，所有新意均在定理 A.4。

替代了什么，以及成本是什么：
- **没有误差采样器。** `viper_pke_keypair` 计算 `b ← A s` 后立即量化（`viper.c:502-504`）；任何位置都没有加上 `e`。CBD 采样器 `viper_sample_secret` 仅用于 `s` 与 `r`。
- 误差**均匀且有偏**（均值为 1/2，而非 0），其宽度*不是自由参数*：`Δ_x = q/2^{t_x}` 将噪声幅度与压缩率绑定。Viper-128 中 `Δ_pk = Δ_u = 8`，而 `Δ_v = 256`。
- 与 MLWR 的差别恰在抖动：若没有抖动，舍入误差就是 `As` 的确定性函数，定理 A.4 不成立。因此，**抖动必须均匀覆盖模 Δ 的完整剩余系**；见偏差 1，实现在 Viper-128 中未满足这一点。
- **假设边界。** `A` 与 `d_pk` 均从同一种子 `ρ` 展开，`(d_u, d_v)` 从 `µ` 展开；定理 A.4 假设抖动真正均匀且独立。定理 6.1 仅通过将展开理想化覆盖“种子化实现”，文档未给出展开优势的界。

## 参数

| 参数 | Viper-128 | Viper-192 | Viper-256 | Viper-384 | Viper-512 | 含义 |
|---|---|---|---|---|---|---|
| 目标 λ | 128 | 192 | 256 | 384 | 512 | 亦为 `ℓ_K = \|ss\| bits` |
| n | 256 | 256 | 256 | 256 | 256 | 环次数，`X^n+1` |
| q | 2^12 | 2^12 | 2^12 | 2^13 | 2^13 | 二次幂模数 |
| k | 2 | 3 | 4 | 7 | 9 | 模秩 |
| (η_s, η_r) | (2,2) | (3,3) | (3,3) | (1,1) | (1,1) | CBD 参数，*仅用于秘密* |
| (t_pk, t_u, t_v) | (9,9,4) | (10,9,6) | (10,10,5) | (11,11,5) | (11,11,8) | 量化宽度 |
| ⇒ (g_pk, g_u, g_v) | (3,3,8) | (2,3,6) | (2,2,7) | (2,2,8) | (2,2,5) | 每系数抖动位数 = log2 Δ |
| b_msg | 1 | 1 | 1 | 2 | 2 | 每个 E8 坐标的消息位数（实现） |
| 有效 E8 块 | 16 | 24 | 32 | 24 | 32 | 共 32 块；其余清零 |
| log2 δ_dec | −177.91 | −172.22 | −272.99 | −351.83 | −421.06 | 规范表 5 |
| 声称的安全性 | 141.9 | 199.4 | 266.0 | 410.2 | 564.6 | MATZOV；CoreSVP 经典/量子 118.6/108.7、177.5/162.1、246.2/225.3、393.7/361.1、549.5/521.0 |

尺寸（字节），规范（表 4）与构建的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| MAMBA-Viper-128 | 608 | 608 | 1424 | 1424 | 736 | 736 | 16 | 是 |
| MAMBA-Viper-192 | 992 | 992 | 2200 | 2200 | 1088 | 1088 | 24 | 是 |
| MAMBA-Viper-256 | 1312 | 1312 | 2912 | 2912 | 1472 | 1472 | 32 | 是 |
| MAMBA-Viper-384 | 2496 | 2496 | 5488 | 5488 | 2656 | 2656 | 48 | 是 |
| MAMBA-Viper-512 | 3200 | 3200 | 7040 | 7040 | 3456 | 3456 | 64 | 是 |

所有五档均与规范公式 `|pk| = 32 + k·n·t_pk/8`、`|ct| = 32 + (k·n·t_u + n·t_v)/8`、`|sk| = k·n·log2 q/8 + |pk| + 32 + |ss|` 一致（注意秘密*未经压缩*存储，每系数 `log2 q` 位）。全部 5 个实例通过 KAT。

## 伪代码

### Viper.PKE.KeyGen — 规范算法 3
```
ρ          <- U({0,1}^256)
(A, d_pk)  <- GenPublic(ρ)          # A in R_q^{k x k}, d_pk in D_pk^k
s          <- B_{η_s}^k             # the only sampled randomness
b          <- Q*_{Λ_pk, d_pk}(A s) / Δ_pk      # label vector in R_{p_pk}^k
pk <- (ρ, b) ;  sk_PKE <- s
```

### Viper.PKE.Enc(pk, m, ω) — 规范算法 4（另用算法 1 执行编码）
```
ω -> (σ, µ) in {0,1}^256 x {0,1}^256
(A, d_pk) <- GenPublic(ρ)
b̂ <- Δ_pk·b - d_pk            (mod q)      # normal form: b̂ = A s + e_pk
r <- GenSecret_{η_r}(σ)
(d_u, d_v) <- GenDither(µ)
u <- Q*_{Λ_u, d_u}(A^T r) / Δ_u
v <- Q*_{Λ_v, d_v}(b̂^T r + Encode(m)) / Δ_v
ct <- (u, v, µ)
```

### Viper.PKE.Dec(sk, ct) — 规范算法 5（另用算法 2 执行解码）
```
(d_u, d_v) <- GenDither(µ)
û <- Δ_u·u - d_u ;  v̂ <- Δ_v·v - d_v       (mod q)
w  <- v̂ - s^T û
m' <- Decode(w)
# w - Encode(m) = e_pk^T r - s^T e_u + e_v  (the DFR object, §2.3)
```

### E8 编解码器 — 规范算法 1、2、9、10（§8.8）
```
M = 2^{b_msg} ;  α = q / M
β = (b_msg-1, b_msg, ..., b_msg, b_msg+1)      # 8 entries, sum 8·b_msg
  equivalently (p_0..p_7) = (M/2, M, M, M, M, M, M, 2M),  M/2 = 1 when b_msg = 1
B_E8 = rectangular-form basis = U·diag(2,1,1,1,1,1,1,1/2), U in GL_8(Z),
       so M·Z^8 = B_E8 · diag(p_0..p_7) · Z^8 and prod_i {0..p_i-1} labels E8/(M Z^8)

Label(a_0..a_7):  λ <- B_E8 · a  mod M Z^8      # stored in R_q as α·λ mod q
Delabel(λ):       a* <- B_E8^{-1} λ ;  a_i <- a*_i mod p_i

Encode(m): for each of B_msg active blocks, parse the next 8·b_msg bits into
           (a_0..a_7) little-endian with widths β, Label, write into
           coefficients 8j..8j+7 of M. Remaining coefficients are set to 0.
Decode(w): per block y = (τ(w)_{8j..8j+7}); λ <- Q_{α E8}(y) mod q Z^8 on
           CENTERED representatives; Delabel; re-serialize the bits.
Correct decoding iff the error block lies in the Voronoi region of α·E8.
```

### Viper.KEM.KeyGen / Encaps / Decaps — 规范算法 6、7、8
```
KeyGen:  z <- U({0,1}^ℓK) ; (pk, sk_PKE) <- PKE.KeyGen()
         h_pk <- H(pk) ;  sk <- (sk_PKE, pk, h_pk, z)

Encaps:  h_pk <- H(pk) ;  m <- U({0,1}^ℓK)
         (K̄, ω) <- G(h_pk, m)
         ct <- PKE.Enc(pk, m, ω)
         K  <- H_{ℓK}( K̄ , H(ct) )

Decaps:  m'       <- PKE.Dec(sk_PKE, ct)
         (K̄', ω') <- G(h_pk, m')
         ct'      <- PKE.Enc(pk, m', ω')
         K <- H_{ℓK}(K̄', H(ct))  if ct' = ct,  else  H_{ℓK}(z, H(ct))
         (§2.4 and §8.10: both candidates must be computed, the comparison must
          scan the full ciphertext, and the selection must be a mask/cmov)
```

## 实现与规范的对照

已检查：`viper_params.h`（全部五档常量）、`kem.c`（FO 层）、`viper.c`（GenPublic、GenDither、量化/重构、CBD、KeyGen/Enc/Dec、重加密检查）、`viper_e8.c` + `viper_message_codec.c`（编解码器）、`verify.c`（`verify`/`cmov`）、`viper_api_hash.c`（对称后端）。抽查常量：`VIPER_N`、`VIPER_Q/QLOG`、`VIPER_K`、`VIPER_ETA_S/R`、`VIPER_T_PK/T_U/T_V` 和 `VIPER_MSG_BITS_PER_COEFF`，覆盖**全部五档**（它们位于一个串联 `#if` 的头文件）。

- **一致项。** 每个参数都与表 3 完全一致：(128) `256, 2^12, k=2,
  η=2, (9,9,4)`；(192) `k=3, η=3, (10,9,6)`；(256) `k=4, η=3, (10,10,5)`；(384) `2^13, k=7, η=1, (11,11,5)`；(512) `2^13, k=9, η=1, (11,11,8)`。`viper_quantize`/`viper_reconstruct`（`viper.c:51-70`）直接实现 §8.7 公式，按宽度展开的变体也使用相同的 `quantize_shift`。η=2 的 CBD 半字节查找表（`viper.c:423-430`）与通用位切片路径均按 §8.6 计算 `Σb_j − Σb'_j`。`verify()` 和 `cmov()`（`verify.c`）是正确的常量时间原语；`viper_reencrypt_check`（`viper.c:554-585`）先累积重算 `u`、`v` 的差异再返回，然后 `kem.c:62` 使用 `cmov` 选择。其 `µ` 项（`viper.c:583`）将密文的 `µ` 与自身比较（`mu` 指向 `ct`，`viper.c:562`），解封装不重算 `µ = H_32(K̄')`，所以没有检查 `µ`。所有五个大小公式均精确重现实测长度。

- **偏差 1 — Viper-128 的公钥抖动少一位（真实偏差，使该档的 MLWQ→MLWE 步骤失效）。** `VIPER_PUBLIC_DPK_POLYBYTES` 硬编码为 `VIPER_N * 2u / 8u`（`viper.c:319`），`viper_gen_public_parse_dpk`（`viper.c:368-379`，在 `viper.c:410-416` 重复）解包时**每系数恰好 2 位**：
  ```c
  dpk[i][l+0] = b & 3u;  dpk[i][l+1] = (b >> 2) & 3u;  ...
  ```
  不论参数档均如此。但公钥量化器调用使用 `VIPER_T_PK`（`viper.c:504`、`:519`、`:571`），即移位 `g_pk = QLOG − T_PK`。Viper-192/256/384/512 的值为 2，正确；而 **Viper-128 的值为 3**（`QLOG = 12`、`T_PK = 9`、`Δ_pk = 8`）。因此 Viper-128 的公钥抖动仅覆盖 `{0,1,2,3}`，而非 `{0,…,7}`。定理 A.4 的假设（“`d` 均匀分布于 `{0,…,Δ−1}`”）失效：令 `c = (a+4) mod 8`，则误差为 `e = 4 − ((c+d) mod 8)`，其中 `d ∈ {0..3}`，因此 `e` 仅取其 8 个可能值中的 4 个，且*具体哪四个取决于 `a mod 8`*；当 `a ≡ 4 (mod 8)` 时误差总为正（`e ∈ {1,2,3,4}`），当 `a ≡ 0 (mod 8)` 时总为非正。因此公钥**不是**正规形 MLWE 样本，而是部分去随机化、类似 MLWR 的样本，每系数误差熵比参数表假设少一位。定理 A.4/A.6，即表 5 安全估计的全部依据，不适用于 Viper-128 的公钥。注意 `viper_gen_dither`（`viper.c:303-316`）*确实*根据 `QLOG − T_U` / `QLOG − T_V` 正确计算宽度，故密文侧抖动正确，只有 `d_pk` 被硬编码。未尝试将此转化为具体攻击；MLWR 本身也被认为困难，因此这是失效的证明步骤和减少的噪声预算，而非已证明的攻破。

- **偏差 2 — `µ` 从 FO 预密钥而非 `G` 派生（真实偏差）。** 规范算法 4 将 `G` 的*输出*解析为 `ω = (σ, µ)`。实现将 `kr = G(m ‖ h_pk)` 计算为 `K̄ ‖ σ`，然后设置 `µ = H_32(K̄)`（`kem.c:40`）并在密文中传输。因此密文携带 FO 预密钥 `K̄` 的 32 字节哈希承诺。由于 `ss = H(K̄ ‖ H(ct))` 且 `|K̄| = |ss|`，通过 `µ` 穷举 `K̄` 与直接穷举 `ss` 成本相同，尚未证明安全损失；但这一构造未被文档记录，使预密钥成为可离线验证的目标，而 §6.3 的 FO 证明未对此建模。

- **偏差 3 — 随机币长度（真实偏差）。** 算法 4 固定 `ω ∈ {0,1}^512`，其中 `σ, µ` 各为 256 位。实现对 `σ` 使用 `VIPER_FALLBACK_KEY_BYTES = VIPER_SSBYTES`（`viper_params.h:98`），即 **Viper-128 为 128 位**，Viper-192 为 192 位。`µ` 按规范为 32 字节。

- **偏差 4 — 消息 `m` 使用前经过哈希（轻微）。** 算法 7 要求 `m ← U(M_FO)`；`kem.c:33-35` 抽取 `m` 后将其替换为 `H(m)`。对分布无害。

- **对称后端（规范允许，但命名有误导性）。** 此构建中的 `shake128()` 与 `shake256()` **不是** Keccak：`viper_api_hash.c` 将它们实现为带 ASCII 域标签前缀（`"Viper-shake128"` / `"Viper-shake256"`）的 ICCS `pseudoXOF`，`sha3_256()` 则为 `sm3hash`。§8.5 说明 API_PKC 路径通过 `sm3hash`/`pseudohash`/`pseudoXOF`，因此符合规范；但头文件 `fips202.h` 与 `kem.c` 文件级注释（“使用 SHAKE128 哈希/KDF 的 FO KEM”）描述了不同内容。一个健壮性细节：`malloc` 失败时，`ds_xof`（`viper_api_hash.c:12-19`）回退到**不带**标签的 `pseudoXOF`，静默丢弃域分离。

- **未验证。** 附录 B 的 DFR 计算、表 5 的 Core-SVP/MATZOV 数值、ROM/QROM FO 证明（定理 6.2/6.3，仅读过），以及 `viper_e8.c` 的最近邻解码器相对算法 10 的逐系数正确性。E8 编解码器不是常量时间（见 `constant_time.md`）。
