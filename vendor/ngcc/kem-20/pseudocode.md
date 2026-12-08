# kem-20 MAMBA-Frost：算法概述

[English](pseudocode-en.md)

非结构化（FrodoKEM 形态）格 KEM，困难性假设为**量化学习问题（LWQ）**：方案**完全不加入显式误差**。每个 LWE 误差项是**公开抖动量化器**的残差，该量化器同时进行密文/公钥压缩。`Frost.PKE` 在 Split-LWQ 下为 IND-CPA；`Frost.KEM` 是带隐式拒绝的 FO 变换。消息通过 **E8 格码**嵌入（每块 8 个坐标），以扩大正确性余量。

规范：`kem-20-spec.pdf`（33 页），§2（算法 1–8）、§3（表 3–4）、§9.7–§9.8（逐位精确的量化器及编解码器）、附录 A/B（LWQ 定义及证明）。

## 量化函数（创新组件）

对每个分量 `x ∈ {pk, u, v}`，配置固定宽度 `t_x`；设 `p_x = 2^{t_x}`、`Δ_x = q/p_x`、`g_x = log2 Δ_x` 及乘积格 `Λ_x = Δ_x Z^d`。**公开抖动** `D_x` 从公开种子展开，在 `{0,…,Δ_x−1}` 上均匀分布。规范 §9.7 给出精确规则：

```
label       b  = Q_{Λ_x, d}(a) / Δ_x = ((a + d + 2^{g_x-1}) >> g_x) & (2^{t_x} - 1)
compensate  â  = Δ_x·b - d           = ((b << g_x) - d) & (q - 1)
```

因此 `â = a + e_Q`，其中 `e_Q = Q_Λ(a+d) − (a+d)`。**定理 5**（规范第 26 页）：对任意固定 `a`，若 `d` 在模 `Δ` 的完整剩余系上均匀，则 `e_Q` *独立于 `a`*，且均匀分布于 `{−Δ/2+1,…,Δ/2}`。**定理 6** 随后声明，LWQ 标准形式 `Q_Λ(As+d) − d = As + e_Q` 与误差分布 `χ_{q,p} = U({−Δ/2+1,…,Δ/2})` 的 LWE *同分布*；Split-LWQ（如方案一样公开 `(A, Q_Λ(As+d), d)`）通过公开逐坐标双射 `(a,d) ↦ Δa − d mod q` 与其关联，因此两个判定问题的优势*相同*。

它如何替代通常的 LWE 噪声，以及需要关注的事项：
- **不存在噪声采样器。** `frost_mul_add_as_plus_e(B_raw, S, E_zero, ρ)`（`Frost/src/kem.c:262`，以及 `kem.c:372,395` 的两次加密调用）始终接收全零误差矩阵 `E_zero`。CBD 采样器（`noise.c:frost_sample_n`）**仅用于秘密 `S` 和 `R`**。
- 因此误差是**均匀分布，而非高斯/二项分布**，且其宽度*不是自由参数*：`Δ_x = q/2^{t_x}` 将噪声幅度与压缩率绑定，因此噪声和带宽由同一参数调节。Frost-128 中 `Δ_pk = Δ_u = 2^5 = 32`，但 `Δ_v = 2^10 = 1024`。
- 这与 LWR 的确定性舍入产生的结果相同，**区别**在于 LWR 的舍入误差是 `As` 的确定性函数（因此不独立，这也是 LWR 需要自身归约的原因）。抖动是其全部贡献：恢复加性噪声结构。
- **假设边界。** 定理 5/6 假设 `d ← U(S)` 真正均匀且独立于 `A`。方案中 `D_pk` 与 `A` 均从*同一*种子 `ρ` 展开，`(D_u, D_v)` 则从密文盐展开。IND-CPA 证明（附录 B.3）仅通过“将具体种子展开过程替换为理想展开过程”处理此事，计入未量化的 `Adv_Exp(C_Exp)` 项。因此 LWQ ⇒ LWE 的证明清晰，但*实例化*方案的归约经过理想化 XOF，文档没有给出 `Adv_Exp` 的界。定理 5/6 自身证明简短且正确。

## 参数

| 参数 | Frost-128 | Frost-192 | Frost-256 | Frost-384 | Frost-512 | 含义 |
|---|---|---|---|---|---|---|
| λ | 128 | 192 | 256 | 384 | 512 | 安全级别；亦有 `κ_m = κ_ss = λ` |
| n = m | 512 | 880 | 1288 | 1928 | 2600 | 非结构化矩阵维度 |
| (ℓr, ℓs) | (8,8) | (8,8) | (8,8) | (8,12) | (8,16) | 消息矩阵形状（CC 变体交换两者） |
| q | 2^15 | 2^16 | 2^16 | 2^16 | 2^16 | 二次幂模数 |
| (η_s, η_r) | (2,2) | (1,1) | (1,1) | (1,1) | (1,1) | CBD 参数，*仅用于秘密* |
| b_msg | 2 | 3 | 4 | 4 | 4 | 每 E8 坐标消息位数；`b_msg·ℓr·ℓs = λ` |
| (t_pk, t_u, t_v) | (10,10,5) | (11,11,6) | (13,12,8) | (13,13,9) | (14,14,7) | 量化宽度 → `Δ = q/2^t` |
| log2 δ_dec | −169.44 | −199.84 | −266.61 | −440.52 | −581.12 | DFR 上界（命题 1） |
| 声称的安全性 | 131.85 | 197.65 | 257.08 | 393.79 | 512.97 | 位数，MATZOV（CoreSVP-C 107.8 / 175.3 / 236.4 / 376.8 / 498.7） |

`Frost-CC-*` 变体保留全部其他设置，仅交换 `ℓr ↔ ℓs`（§3.2），保持 `|pk|+|ct|`，将字节从 ct 转至 pk。级别 128/192/256 下交换不改变形状，因此这三个 CC 实例是重复实例（见下文）。

大小（字节），规范（表 3/4/5）与实际构建参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| MAMBA-Frost-128 | 5152 | 5152 | 6736 | 6736 | 5192 | 5192 | 16 | 是 |
| MAMBA-Frost-192 | 9712 | 9712 | 11528 | 11528 | 9760 | 9760 | 24 | 是 |
| MAMBA-Frost-256 | 16776 | 16776 | 19416 | 19416 | 15552 | 15552 | 32 | 是 |
| MAMBA-Frost-384 | 25096 | 25096 | 29032 | 29032 | 37736 | 37736 | 48 | 是 |
| MAMBA-Frost-512 | 36432 | 36432 | 41728 | 41728 | 72944 | 72944 | 64 | 是 |
| MAMBA-Frost-CC-128 | 5152 | 5152 | 6736 | 6736 | 5192 | 5192 | 16 | 是 |
| MAMBA-Frost-CC-192 | 9712 | 9712 | 11528 | 11528 | 9760 | 9760 | 24 | 是 |
| MAMBA-Frost-CC-256 | 16776 | 16776 | 19416 | 19416 | 15552 | 15552 | 32 | 是 |
| MAMBA-Frost-CC-384 | 37628 | 37628 | 43492 | 43492 | 25204 | 25204 | 48 | 是 |
| MAMBA-Frost-CC-512 | 72832 | 72832 | 83328 | 83328 | 36544 | 36544 | 64 | 是 |

全部十个实例均符合规范公式 `|pk| = 32 + mℓ_r t_pk/8`、`|ct| = 32 + (nℓ_s t_u + ℓ_r ℓ_s t_v)/8`、`|sk| = |pk| + nℓ_r t_s/8 + 32 + κ_ss/8`，其中 `t_s = ⌈log2(2η_s+1)⌉`，并符合规范自身 KAT 表（表 5）。全部 10 个实例通过 KAT。

## 伪代码

### Frost.PKE.KeyGen：规范算法 1
```
ρ            <- U({0,1}^256)
(A, D_pk)    <- GenPublic(ρ)                # A in Z_q^{m x n}, D_pk in {0..Δ_pk-1}^{m x ℓr}
S            <- SampleCBD_{η_s}(n, ℓr)      # the ONLY sampled randomness besides seeds
B            <- Q_{Λ_pk, D_pk}(A S) / Δ_pk  # label matrix in Z_{p_pk}^{m x ℓr}
pk <- (ρ, B) ;  sk_PKE <- S
```

### Frost.PKE.Enc(pk, M, r_Enc)：规范算法 2（Encode 另见 4）
```
parse r_Enc as (σ, µ)
(A, D_pk) <- GenPublic(ρ) ;  R <- SampleCBD_{η_r}(σ, m, ℓs)
(D_u, D_v) <- GenDither(µ)
B̂ <- Δ_pk·B - D_pk                (mod q)   # compensated normal form = A S + E_pk
U <- Q_{Λ_u, D_u}(A^T R) / Δ_u
V <- Q_{Λ_v, D_v}(B̂^T R + Encode(M)) / Δ_v
ct <- (µ, U, V)
```

### Frost.PKE.Dec(sk, ct)：规范算法 3（Decode 另见 5）
```
(D_u, D_v) <- GenDither(µ)
Û <- Δ_u·U - D_u ;  V̂ <- Δ_v·V - D_v        (mod q)
W  <- V̂ - S^T Û                             (mod q)
M' <- Decode(W)
```

### E8 消息编解码：规范算法 4、5、9、10（§9.8）
```
α = q / 2^{b_msg} ;  C_E8 = α·E8 ∩ [0,q)^8
b = (b_msg-1, b_msg, b_msg, b_msg, b_msg, b_msg, b_msg, b_msg+1)   # sums to 8·b_msg
p_E8 = (2^{b_0}, ..., 2^{b_7});  rows of diag(p_E8)·G_E8 generate 2^{b_msg} Z^8,
  so prod_h {0..p_h-1} is a complete set of representatives for E8 / P Z^8.

Label(a_0..a_7):   y <- a·G_E8 ;  c <- α·y mod q            # c in C_E8
Delabel(c):        y <- c/α ;  ã <- y·G_E8^{-1} ;  a_h <- ã_h mod p_h
Encode(M):  split M into N_blk = ℓr·ℓs/8 blocks of 8·b_msg bits, Label each,
            place as a column of Y if ℓr = 8, else as a row.
Decode(W):  per column (resp. row) take the E8 nearest-neighbour point
            Q_{α E8}(w) then Delabel. Decoding succeeds iff the error e obeys
            |<e,r>| < α for every root r of R(E8).
```

### Frost.KEM.KeyGen / Encaps / Decaps：规范算法 6、7、8
```
KeyGen:  z <- U({0,1}^κss) ; (pk, sk_PKE) <- PKE.KeyGen()
         h_pk <- H_pk(pk) ;  sk_KEM <- (sk_PKE, pk, h_pk, z)

Encaps:  h_pk <- H_pk(pk) ;  M <- U({0,1}^κm)
         (r_Enc, K') <- G_FO(h_pk || M)
         ct <- PKE.Enc(pk, M, r_Enc)
         K  <- H_K( H_ct(ct) || K' )

Decaps:  M'            <- PKE.Dec(sk_PKE, ct)
         (r'_Enc, K')  <- G_FO(h_pk || M')
         ct'           <- PKE.Enc(pk, M', r'_Enc)
         K <- H_K(H_ct(ct) || K')  if ct' = ct,  else  H_K(H_ct(ct) || z)
         (constant-time comparison and selection are mandated by §2.3 and §9.9)
```

## 实现与规范的对照

已检查：`Frost{,-CC}/src/frost*.c`（各配置常量）、`Frost/src/kem.c`（KeyGen/Encaps/Decaps、量化器、抖动展开、打包）、`noise.c`（CBD）、`frost_e8.h`（Label/Delabel/最近邻解码）、`util.c`（`ct_verify`/`ct_select`）、`frost_macrify_reference.c`（矩阵运算）、`config.h`（后端选择）。抽查常量：完整检查 Frost-128 与 Frost-CC-384 的 `PARAMS_N`、`PARAMS_NBAR_R/S`、`PARAMS_LOGQ`、`PARAMS_ETA_S/R`、`PARAMS_EXTRACTED_BITS`、`PARAMS_PK_LOGP/U_LOGP/V_LOGP`，以及编译器逐配置检查的派生静态断言。

- **一致项。** Frost-128 `(512, 8, 8, 2^15, η=2, b_msg=2, t=(10,10,5))` 与 Frost-CC-384 `(1928, ℓr=12, ℓs=8, 2^16, η=1, b_msg=4, t=(13,13,9))` 精确匹配表 3/4。量化器 `frost_quantize_local`（`kem.c:131-137`）及 `frost_reconstruct_dithered_profile`（`kem.c:203`）的补偿逐字对应 §9.7 公式。抖动展开（`kem.c:140-152`）将 16 位小端 XOF 字掩蔽为 `Δ−1`，由于 `Δ` 为二次幂，这是*精确*均匀分布，没有拒绝采样偏差。抖动种子遵循表 13：`D_pk` 使用 `ρ`，`D_u`/`D_v` 使用密文盐，并加单字节域标签。CBD（`noise.c:12-28`）为 §9.6 位切片映射。按 §9.5，Frost-128 的 XOF 为 SHAKE128，其他为 SHAKE256。E8 解码器（`frost_e8.h:127-187`）在两个陪集上执行常数时间 `D8` 最近邻搜索，采用掩码选择；`ct_verify`/`ct_select`（`util.c:112-133`）为正确的 0/−1 FrodoKEM 惯用实现，此处隐式拒绝正确执行。全部十个大小公式精确复现实测长度。

- **差异 1（实质偏差，FO 输入连接）。** 规范算法 7 从 FO 散列派生抖动种子：`r_Enc = (σ, µ) ← G_FO(h_pk‖M)`；§2.3 再次说明“`G_FO` 输出的 `r_Enc` 解析为 `(σ, µ)`”。实现却在消息旁从 RNG 抽取盐，`randombytes(mu, BYTES_MU + BYTES_SALT)`（`kem.c:346`），将它*输入*散列 `G2in = h_pk ‖ M ‖ salt`（`kem.c:354`），输出只有 `(seedSE, K')`。盐随后附加到密文。这是 FrodoKEM 的加盐 FO 构造，而非书面算法；解封装从密文重新读取盐，重新加密检查仍具有绑定性，因此不是攻击，但规范未描述实际使用的变换。

- **差异 2（有意的等价优化）。** 算法 7/8 定义 `K = H_K(H_ct(ct) ‖ K')`；实现散列*密文本身*，`shake(ss, ‖ss‖, ct ‖ K')`（`kem.c:413` 和 `kem.c:573`）。等价或更强，但使 Frost-512 最终散列吸收最多 73 KB。

- **差异 3（规范等价，值得说明）。** §2.3 要求相等性测试比较“完整密文，包括 ... 公开种子 µ”。实现只比较 `U` 和 `V` 标签数组（`kem.c:569`）；盐从输入密文原样复制至重新加密结果，因此比较盐没有意义。效果等价。

- **差异 4（打包）。** `MAMBA-Frost-CC-128` 除符号名称及注释横幅外，与 `MAMBA-Frost-128` 逐字节相同，提交 KAT 文件也相同（两者 `md5 05853e50…`）。192、256 同理。规范公开说明此事（§4 最后段：这些目录存在是“为保持统一 API 与 KAT 结构”），因此十个“实例”中三个不是独立参数集。

- **构建说明（非规范问题）。** 源码通过 `USE_REFERENCE` 选择可移植矩阵后端，`config.h:82-83` 从测试框架传入的 `-D_REFERENCE_` 派生该宏；`-D_AES128_FOR_A_` 选择 `A` 的 AES128 展开（`config.h:90-93`）。§9.5 明确允许 AES128 或 SHAKE 矩阵后端，只要始终一致使用，因此选择在规范许可内，但也意味着 KAT 依赖后端。

- **未验证。** 命题 1 的 Chernoff/CGF DFR 界、表 3 的 Lattice Estimator 数字、附录 B.3 的 IND-CPA 游戏跳转（仅阅读），及优化编译器下 E8 解码器的常数时间行为。`frost_quantize_dithered_profile` 每次调用都用 `malloc` 分配抖动缓冲区，失败返回 1；未测试该失败路径。
