# sign-10 Facto-DSA：算法概要

[English](pseudocode-en.md)

Facto-DSA 是 `T ∘ F ∘ S` 范式下的多变量（MQ 家族）哈希后签名，其中心映射为 F_q[t] 中的*多项式乘法*：`F_{Q,R}(X,Y) = M_n((Q(X)+R(Y)) ⊗ Y)`，其中 `Q` 为三角二次映射，`R` 为随机二次映射（规范 §1.1.2、§1.3.3）。公钥是 `r = 2n` 个变量上的 `m` 个齐次**三次**形式组成的稠密系统；签名通过将次数 `D` 的多项式分解为两个次数 `<n` 的因子，再通过求平方根解三角系统（`q ≡ 3 mod 4`）来求逆。声称 ROM 下 EUF-CMA 安全性（规范 §1.1.1、§3.1），依赖新的“Facto-DSA 公钥求逆”假设及 MinRank/Gröbner 抗性（§2.1、§3.2.4）。输出删减（`s = D − m` 个隐藏行）提供签名自由度。

规范：`sign-10-spec.pdf`（58 页），§1.4（算法 1–11）、§2.2（参数表）。

## 参数

| 参数 | Facto-DSA-128 | Facto-DSA-256 | Facto-DSA-512 | 含义 |
|---|---|---|---|---|
| q | 65519 | 65519 | 65519 | 素数域，q ≡ 3 (mod 4) |
| n | 10 | 17 | 32 | 因子向量长度 |
| r = 2n | 20 | 34 | 64 | 公开变量数 |
| D = 2n−1 | 19 | 33 | 63 | 乘积长度 |
| m | 13 | 32 | 62 | 公开三次方程数 |
| s = D−m | 6 | 1 | 1 | 输出删减 / 补全维度 |
| R_max | 512 | 1024 | 2048 | 签名尝试次数 |
| 声称的安全性 | 128 | 256 | 512 | 经典位数（量子：80/128/256） |

大小（字节）：规范 §2.2 表 2 与已构建参考库的对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| Facto-DSA-128 | 40,040 | 40040 | 3,094 | 3094 | 40 | 40 | 是 |
| Facto-DSA-256 | 456,960 | 456960 | 11,662 | 11662 | 68 | 68 | 是 |
| Facto-DSA-512 | 5,674,240 | 5674240 | 61,922 | 61922 | 128 | 128 | 是 |

三个实例均遵循规范自身的公式：pk = `2m·C(r+2,3)`、签名 = `2r`、sk = `2(r² + D² + N_Q(n) + N_R(n)) + 32`（§2.2）。没有大小差异。

## 伪代码

### KeyGen（规范算法 9，§1.4.3）
```
S  ← SampleInvertibleMatrix(q, r);  S^-1 ← MatrixInverse(S)
(L1, L2) ← SplitRows(S, n, n)                  # X = L1 z, Y = L2 z
U  ← SampleInvertibleMatrix(q, D);  U^-1 ← MatrixInverse(U)
T  ← FirstRows(U, m)                           # m × D, full row rank
Q  ← SampleTriangularQuadraticMap(q, n)        # Alg. 4: Qi = ai Xi² + bi(X<i)Xi + ci(X<i), ai ≠ 0
R  ← SampleHomogeneousQuadraticMap(q, n, n)    # Alg. 2
C  ← ExpandCubicPublicKey(...)                 # Alg. 8: coeffs of T·Mn(Q(L1z)+R(L2z), L2z)
                                               #   in basis za zb zc, 0 ≤ a ≤ b ≤ c < r
pk ← EncodePublicKey(param, C);  pkh ← Hpk(Encode(pk))
sk ← EncodeSecretKey(param, S^-1, U^-1, Q, R, pkh)
```

### Sign（规范算法 10，§1.4.4）
```
(param, S^-1, U^-1, Q, R, pkh) ← DecodeSecretKey(sk)
h ← HashToField_q^m(FDSA-H, pkh ‖ M)           # deterministic target, Alg. 3
for j = 0 .. Rmax-1:
    c ← SampleVector(q, s)                     # random completion (empty if s = 0)
    y ← U^-1 · Concat(h, c) ∈ F_q^D            # so that T y = h
    if y = 0: continue
    f ← VectorToPolynomial(y, D)
    for (A0, Y0) ∈ BoundedFactorSplits(f, n):  # Alg. 5: f = A0·Y0, deg A0 < n, deg Y0 < n
        for λ ∈ F*_q:                          # spec text §1.4.4(d): "rescaling schedule Λ ⊆ F*_q"
            A ← λ A0;  Y ← λ^-1 Y0;  W ← A − R(Y)
            X ← TriangularInvert(Q, W)         # Alg. 7, below; ⊥ on failure
            if X ≠ ⊥:
                z ← S^-1 · Concat(X, Y)
                if T·Mn(Q(L1 z) + R(L2 z), L2 z) = h:   # internal re-check
                    return σ = Encode(z)       # 2r bytes
return ⊥
```

### TriangularInvert(Q, W)（规范算法 7）
```
B ← {()}                                       # branch list
for i = 0 .. n-1:
    for each partial x ∈ B:
        β ← bi(x0..x_{i-1});  γ ← ci(x0..x_{i-1})
        Δ ← β² − 4 ai (γ − Wi)
        for each v ∈ SquareRoots(Δ):           # Alg. 6: v = Δ^((q+1)/4), uses q ≡ 3 mod 4
            extend x with u = (−β + v)(2ai)^-1
    if no extension survives: return ⊥
    B ← BranchSchedule(B')                     # fixed order + implementation branch cap
return SelectBranch(B)
```

### Verify（规范算法 11，§1.4.5）
```
(param, C) ← DecodePublicKey(pk)
if ByteLength(σ) ≠ 2r: reject
z ← Decode_q^r(σ);  reject if any limb ≥ q
pkh ← Hpk(Encode(pk))
h   ← HashToField_q^m(FDSA-H, pkh ‖ M)
µ   ← CubicMonomialVector(z, CanonicalCubicOrder(r))    # all za zb zc, a ≤ b ≤ c
accept iff C·µ = h
```

### 哈希 / XOF 层（规范 §1.4.2，算法 3）
```
Hpk(b)                   = fixed-length digest of the canonical pk encoding (32 bytes)
HashToField_q^m(ℓ, d):   B ← XOF(ℓ ‖ d);  repeat { w ← ReadUInt16(B); accept if w < q }
                         until m elements collected      # rejection sampling, 2-byte limbs
Domain label: "FDSA-H" (the spec lists exactly one label)
```

## 实现与规范对照

已检查：`src/<inst>/SIG_AlgorithmInstance.{h,c}`（每个实例一个文件，另加原样的 ICCS `drng.c` / `auxfunc.c`）；`Makefile` 从 `Reference_Implementation/Facto-DSA-{128,256,512}` 构建全部三个实例。

参数抽样（6 个常量 × 3 个实例，均位于 `src/<inst>/SIG_AlgorithmInstance.{h,c}`）：`FACTO_N` = 10/17/32、`FACTO_M` = 13/32/62、`FACTO_Q` = 65519，以及派生 `FACTO_D = 2N−1`、`FACTO_S = D−M`（= 6/1/1）、`FACTO_RMAX` = 512/1024/2048，**全部符合规范表 2**。`PK_BYTES`、`SK_BYTES`、`SN_BYTES`（第 82–84 行）精确复现规范大小公式及库实测大小。

一致项：三次单项式顺序 `0 ≤ a ≤ b ≤ c < r` 及 `FACTO_CUBIC_TERMS =
C(r+2,3)`；`invert_Q_rec` 的判别式 `Δ = β² + 4a(W_i − γ)` 符合算法 7 第 7 行；`f_sqrt` 使用 `q ≡ 3 mod 4` 的幂运算；验证强制 `sn_len == 2r`，拒绝 σ、pk 中 ≥ q 的字，从整个 pk 重算 `pkh`，且当且仅当 `P(z) = h` 时接受（逐步遵循算法 11）。

差异 / 偏离：

- **(a) 偏离，影响无害乃至正面**：域标签。规范 §1.4.2 定义单一标签 `FDSA-H`；代码使用逐实例标签 `"FDSA-H-128"`、`"FDSA-H-256"`、`"FDSA-H-512"`（每个实例目录的 `SIG_AlgorithmInstance.c:1487`）。分离强于规范，但第三方重新实现会遵循规范文本，KAT 将无法互操作。
- **(a) 偏离**：哈希输入为 `label ‖ pkh ‖ M ‖ ctr32`，每个 XOF 分组末尾附加 4 字节大端计数器（`…:1495–1515`）；算法 3 指定不带计数器的单个 `XOF(label ‖ data)` 流。`M` 没有长度前缀，但尾部定宽计数器使编码无歧义。
- **(c) 等价表示**：私钥存储 `T` 的右逆 `U`（D×m）及核基 `K`（s×D），由均匀随机满秩 `T` 高斯消元得到（`SK_U_ELEMS`/`SK_K_ELEMS`，第 70–71 行；:1342 的 `random_matrix(T, M, D)`），而非规范的 `U ∈ GL_D(F_q)`、`T = FirstRows(U, m)` 及存储的 `U^-1`。补全为 `y = U·h + Σ_s β_s K_s`，使用随机 `β_s`（`sample_completion`，:1797）。仿射解集 `{y : T y = h}` 相同，元素数也相同（`D·m + s·D = D²`），所以 sk 大小一致。
- **(c) 受限搜索**：算法 10 遍历*所有*有界因子划分（算法 5）及所有 `λ ∈ F*_q`。代码每次尝试仅取**一种**划分（`split_factorisation`，子集和 DP 选择最接近 D/2 的合法 A 次数），最多尝试 `FACTO_MAX_SCALES = 64` 次缩放（λ = 1，随后 63 个随机非零值），然后重新抽取补全。规范自身的“缩放日程 Λ ⊆ F*_q”（§1.4.4 d）措辞允许此做法，但算法 10 的写法不允许；它降低每次尝试的成功概率，而 §2.3 失败分析未对此建模。
- **(a) 遗漏**：**未执行**内部复查 `P(z) = h`（算法 10 第 24–25 行，§1.4.4 步骤 3f）：`try_split_solution` 在 `invert_Q` 成功后立即返回 `z`，`sig_sign` 直接输出（:1818–1854、:2010–2030）。无故障时正确性使其冗余，但规范强制要求，且它是自然的故障攻击防护措施。
- **(a) 次要问题**：规范要求 `EncodePublicKey`/`EncodeSecretKey` 携带“参数标识符”（§1.4.2 例程表，算法 9 第 10 行）。实现仅编码原始域元素表（`PK_BYTES =
  m·C(r+2,3)·2`），实例在编译时固定；因此 `DecodePublicKey` 无法按规范允许的方式因参数不匹配而“拒绝”。
- **(c)** `invert_Q_rec` 通过对两个平方根进行深度优先回溯实现算法 7，而非带 `BranchSchedule` 上限的广度优先分支列表；它探索的分支至少同样多，因此等价或更强。

未验证（限定时间内）：`pseudoXOF`/`sm3` 与提交 API 规范的字节级一致性、受限划分/缩放搜索下 §2.3 的失败概率界，以及 §3.2 的任何估算器声明。

从 `security_findings.md` 已知（未重新推导）：Facto-DSA-512 **未提供 KAT 文件**（NOKAT）；-128、-256 通过 KAT。参数/估算器验证与哈希域审计在那里也尚未完成。

## 后续代数恢复审查

`sign-10-1` 观察到隐藏的 `n` 维线性子空间 `K2 = ker(L2)` 位于公钥零点集内。`2n` 维环境空间中的随机 `(n+1)` 维子空间必与之相交，从而将规范的 `q^n` 点搜索转化为受限多项式系统求解。`cryptanalysis/` 实现在公开缩小实例上恢复了直至 `n=7` 的精确 `K2`，并在 `n=6` 恢复等价三角映射。尚未展示完整规模的求解次数及最终容器识别步骤；因此 report.md (`report.md`) 将其记录为线索，而非已确认伪造。
