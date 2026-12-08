# kem-03 BAG-Loong：算法概述

[English](pseudocode-en.md)

基于秩度量编码的 KEM（“采用混合块误差和增广 Gabidulin 码的 Loong”）。困难性为 F_{q^m} 上的 2-BRSL / ℓ-BRSD 混合块秩（综合征）解码问题，q = 2；这是*无结构*的秩实例（没有理想 / 准循环结构）。辅助码为**增广 Gabidulin** 码的 IND-CPA PKE，通过带隐式拒绝的**加盐 FO（SFO）**变换提升为 IND-CCA2 KEM。

规范：`kem-03-spec.pdf`（26 页，英文），§1.3 算法 1（PKE）、§1.4 算法 2（KEM）、§1.5 表 1–3（参数 / 尺寸）、§2.3（AG 解码）。

## 参数

| 参数 | 128 | 256 | 384 | 512 | 含义 |
|---|---|---|---|---|---|
| n | 42 | 65 | 83 | 104 | H 是 F_{q^m} 上的 n×n 矩阵 |
| m | 47 | 67 | 83 | 97 | 扩张次数（素数，抗代数攻击） |
| n′ | 46 | 67 | 83 | 97 | AG 码内的 Gabidulin 长度（n′ ≤ m） |
| n₁ | 10 | 12 | 14 | 15 | X,Y 为 n×n₁；AG 长度为 n₁n₂ |
| n₂ | 10 | 13 | 15 | 15 | 密文块行数 |
| ε | 33 | 51 | 66 | 73 | 增广 / 尾部支撑维度 |
| k | 3 | 4 | 5 | 6 | AG 码维度 = F_{q^m} 中的消息长度 |
| A_{X,Y} | [[5,4],[4,5]] | [[5,3],[3,6]] | [[6,3],[3,6]] | [[7,4],[4,7]] | 密钥生成混合秩矩阵 |
| A_{R1,E|R2} | [[5,3],[3,5]] | [[6,3],[3,6]] | [[7,4],[4,7]] | [[7,4],[4,7]] | 加密混合秩矩阵 |
| f(X) | X⁴⁷+X⁵+1 | X⁶⁷+X⁵+X²+X+1 | X⁸³+X⁷+X⁴+X²+1 | （见注释） | F_{q^m} = F_q[X]/⟨f⟩（表 2） |
| 声称的安全性 | 128 | 256 | 384 | 512 | 经典比特安全性（量子为 80/128/192/256） |

全程 q = 2。解码半径 δ = ⌊(n′ − k + ε)/2⌋（§1.2、§2.2）。

尺寸（字节）：规范（表 3）与构建出的参考库对照：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| BAG-Loong-128 | 2500 | 2500 | — | 5064 | 3055 | 3071 | 16 | pk 一致，**ct +16** |
| BAG-Loong-256 | 6597 | 6597 | — | 13258 | 8384 | 8400 | 32 | pk 一致，**ct +16** |
| BAG-Loong-384 | 12152 | 12152 | — | 24368 | 15096 | 15112 | 48 | pk 一致，**ct +16** |
| BAG-Loong-512 | 19043 | 19043 | — | 38150 | 21644 | 21660 | 64 | pk 一致，**ct +16** |

规范的 ct 列恰为 ⌈(n·n₂ + n₁·n₂)·m/8⌉，即仅包含 (C₁,C₂)；算法 2 还输出 128 比特 `salt`，因此随附实现的密文在每个等级都多 16 字节。规范没有私钥尺寸列。

## 伪代码

### 密钥生成 KeyGen：规范算法 1（PKE）+ 算法 2（KEM）
```
PKE.KeyGen(1^λ):
  ρ_H  <-$ {0,1}^{2λ}                       # spec text says {0,1}^512; size formula uses 2λ/8
  H    := shake256(ρ_H) in F_{q^m}^{n×n}
  (X,Y) <-$ S_A^{n×n1}(F_{q^m}) with A_(X,Y) = A and 1 in Supp(Y)   # blended-block rank pair
  S    := H·X + Y                           # (§2.2 eq.(1) writes S = X·H + Y — spec inconsistency)
  return pk' := (ρ_H, S), sk' := X          # code stores sk' = (ρ_H, X); ρ_H regenerates g and H; the keygen seed is not stored
KEM.KeyGen:
  (pk',sk') <- PKE.KeyGen(1^λ);  ξ <-$ {0,1}^512
  return pk := pk',  sk := (sk', pk', ξ)
```

### 封装 Encaps：规范算法 2
```
Encap(pk):
  m    <-$ F_{q^m}^k ;  salt <-$ {0,1}^128
  (k,θ) <- G(ID(pk), m, salt)               # G: {0,1}* -> {0,1}^512, spec says SHA3-512
  ct   <- PKE.Enc(pk, m; θ)
  K    <- K(k, ct)                          # K: SHAKE256, truncated to λ/8 bytes
  return (ct, salt, K)

PKE.Enc(pk=(ρ_H,S), m; θ):
  H := shake256(ρ_H); G_AG := generator of the augmented Gabidulin code G_g^+(n1 n2, n', k, m)
  (R1, E, R2) <-$ S_{A'}^{n2×n'}(F_{q^m}) from seed θ, with A_(R1,E|R2) = A'
  C1 := R2·H + R1
  C2 := R2·S + E + Fold(m·G_AG)
  return C = (C1, C2)
```

### 解封装 Decaps：规范算法 2，采用 §2.3 的 AG 解码器
```
Decap(sk=(sk',pk',ξ), ct, salt):
  m' <- PKE.Dec(sk', ct)
  (k',θ') <- G(ID(pk'), m', salt)
  ct'     <- PKE.Enc(pk', m'; θ')
  if ct' = ct: return K(k', ct')  else: return K(ξ, ct')      # implicit rejection

PKE.Dec(sk'=X, C=(C1,C2)):
  Ybar := Unfold(C2 - C1·X)  in F_{q^m}^{n1 n2}
       =  m·G_AG + (R2·Y + E - R1·X)      # correctness needs w_R(R2Y - R1X) <= ⌊(n'-k+ε)/2⌋ = δ
  return m := D_{G_g^+}(Ybar)

# D_{G_g^+}: augmented-Gabidulin decoding, spec §2.3 ("new fast decoding algorithm", O(n^2) ops)
# The "augmented" part: gbar = (g | 0^{n1n2-n'}) — the Gabidulin code of length n' is padded
# with n1n2-n' zero coordinates, so those tail positions of the received word are PURE ERROR.
# That free error window is what lets the radius grow from ⌊(n'-k)/2⌋ (plain Gabidulin) to
# ⌊(n'-k+ε)/2⌋, at the cost of a nonzero DFR (§1.2 formula).
D_{G_g^+}(ybar):
  1. split ybar = (y | tail), |y| = n', |tail| = n1 n2 - n'
  2. E2 := <tail>_{F_q};  ε' := dim E2   (assumed <= ε)
  3. V2 := unique monic q-polynomial annihilating E2      # linearized annihilator
  4. z_i := V2(y_i), i = 1..n'                            # eq. (*) : V2(y_i)=V2∘f(g_i)+V2(e_i)
  5. decode z in the Gabidulin code G(g, n', ε'+k)        # d' = n'-ε'+k+1, corrects δ-ε' errors
     -> recovers the q-polynomial (V2 ∘ f)
  6. f := left-Euclidean-divide (V2 ∘ f) by V2 ; reject if remainder != 0
  7. return m = coefficients of f (k elements of F_{q^m})
```
规范**未**明确第 5 步内部的 Gabidulin 解码器，仅说“应用 G(g, n′, ε+k) 的解码算法”；这是真实的规范空缺。

哈希（规范 §1.2）：`G = SHA3-512`、`K = SHAKE256`，ρ_H 与误差采样器通过 `shake256(·)` 扩展，`ID(·)` 为从 pk 确定性提取熵。

## 实现与规范的对照

已完整阅读 `src/BAG-Loong-128/`，并对全部四个实例进行参数差异检查（`src/<label>/src/loong_parameters.h`）。对应关系：`loong_kem.c` 为算法 2，`loong_pke.c` 为算法 1（`loong_pke.c:1017` 调用解码器），`augabidulin.c` 为 §2.3 第 1–5 步，`gabidulin.c`/`qpoly.c` 为内部 q 多项式解码器与第 6 步，`parsing.c` 为打包，`lib/rbc-<m>/` 为 F_{q^m} 运算。

- **参数一致。** 对照表 1 抽查全部四个实例的 n、m、n′、n₁、n₂、ε、k、A 矩阵及安全比特数，完全一致（例如 128：n=42、m=47、n′=46、ε=33、k=3、A_{X,Y}=[[5,4],[4,5]]；512：n=104、m=97、n′=97、ε=73、k=6）。文件还包含再次断言各数值的 `LOONG_PARAM_STATIC_ASSERT` 行。
- **解码器符合 §2.3。** `augabidulin_code_decode()`（`augabidulin.c:107-179`）：对最后 n₁n₂−n′ 个坐标执行 `recover_support_basis`（第 2 步），对 V2 执行 `qpoly_set_interpolate_zero`（第 3 步），执行 `qpoly_evaluate` 循环（第 4 步），随后调用 `gabidulin_code_init(..., k + tail_rank, n_prime)` 和 `gabidulin_code_decode_with_annihilator`（第 5 步），最后针对零化多项式执行 `qpoly_left_div` 并检查余数为零（第 6 步，`gabidulin.c:415-422`）。初始化时强制检查 `k + ε ≤ n′`。
- **(a) 偏差：尾部秩。** 代码使用*实测*尾部秩，而非规范固定的 ε，内部码维度为 k+tail_rank，并在 `tail_rank > ε` 时拒绝（`augabidulin.c:30,145`）。规范在失败分析中把 ε 作为下限，而非解码器输入的上限；见 kem-03-5。
- **(a) 偏差：对称原语。** 规范指定 SHA3-512 / SHAKE256。实现改用 NGCC `lib/api_pkc` 原语：`loong_hash.c:187` 的 `ID = sm3hash(256, ...)`、`loong_hash.c:196` 的 `G = pseudohash(512, ...)`、`loong_hash.c:162/211` 的 `K` 及所有 XOF 扩展均为 `pseudoXOF(...)`。输入使用域标签和长度分帧（`build_tagged_message`），规范未描述。可能是竞赛 API 的要求，但规范未更新。
- **(a) 偏差：(k,θ) 未拆分。** 规范中的 `(k,θ) ← G(...)` 将一个 512 比特值拆成预密钥和加密随机币。`loong_kem.h:6-7` 设置 `LOONG_KEM_G_SECRET_BYTES = LOONG_KEM_THETA_BYTES = LOONG_G_BYTES = 64`，而 `loong_kem.c:148/159` 将*相同*的 64 字节同时作为 θ（加密种子）和 k（KDF 秘密）传入。两种用途仅由标签 `BAG-Loong/PKE-enc/v1` 和 `BAG-Loong/K/v1` 分离（`loong_hash.c:12,15,225,258`）。
- **(b) 规范歧义：KDF 绑定 ct′ 而非 ct。** 算法 2 原文写为 `K(k',ct')` 和 `K(ξ,ct')`；`loong_kem.c:241` 遵循这一表述（两个分支均使用 `ct_prime`）。后果：拒绝密钥绑定的是重新加密结果，而非收到的密文，且 `salt` 从未进入 K。这是规范自身的表述，但不是标准 SFO 绑定方式。
- **尺寸差异：** 每个实例的密文均为规范尺寸 +16（盐）；见上表。pk 完全一致（2λ/8 种子 + ⌈n·n₁·m/8⌉）；sk = 2λ/8 + |X| + |pk| + 64（ξ），内部自洽，但规范从未说明。
- **规范内部不一致：** 表 2 为 BAG-Loong-512 给出 f(X) = X¹⁰⁴+X⁴+X³+X+1，但该实例的 m = 97；实现使用 97 次多项式（`LOONG_FIELD_POLY_DEGREE 97`，并显式断言 `LOONG_FIELD_POLY_NEEDS_ERRATUM 0`）。表 2 的 512 行似乎需要勘误（用 n = 104 替代了 m = 97）。此外，§1.3 写为 S := H·X + Y，而 §2.2 公式 (1) 写为 (I H)(Y;X)ᵀ = S。
- **未验证 / 注意事项：** 支撑采样器 `sample_support_pair_logical`（`loong_pke.c:350-418`）丢弃其 XOF 读取器，并从固定池 1、β、β²、… 填充支撑（kem-03-3）；只有矩阵系数来自种子。未逐行追踪位置拒绝逻辑，也未重算 §1.2 的解密失败率公式。解码路径**不是常数时间**：`recover_support_basis` 按坐标分支，`augabidulin.c` 和 `gabidulin.c` 在依赖秘密的条件下提前返回 `LOONG_ERR_CRYPTO_REJECT`，`loong_kem.c:219-221` 按 `dec_status` 分支。仅最终比较 / 选择（`loong_ct_equal`/`loong_ct_select`）为常数时间。这与 `security_findings.md` 中仍标为 `not_tested` 的 `KEM-CONSTANT-TIME-REJECT-SELECT` 项一致。
