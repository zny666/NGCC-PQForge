# sign-02 BiT：算法概要

[English](pseudocode-en.md)

BiT（“双峰三角”）是在 `R_q = Z_q[x]/(x^d+1)` 上采用 Fiat–Shamir 中止机制的格签名，其安全性归约到 MLWE（密钥不可区分性）与 BimodalSelfTargetMSIS / MSIS（不可伪造性）。特色是*双峰*响应 `z = y + (-1)^b s c`，其中掩码向量 `y` 来自**三角**分布（两个均匀整数之差，无需高斯分布或浮点运算），并通过拒绝采样从三角源分布转换为梯形目标分布。双峰技巧要求密钥关系 `A s = q̂ j_n + b_0`，其中 `q̂ = 2^-1 mod q`。

规范：`sign-02-spec.pdf`，39 个 PDF 页。框架见 §1.2 图 2（印刷第 8 页）；压缩方案见 §3.2 图 4（印刷第 15 页 / PDF 第 16 页）；具体伪代码见 §3.5 图 5（印刷第 18 页 / PDF 第 19 页）。参数见表 3（印刷第 21 页）及表 9（印刷第 33 页）。

## 参数

规范表 9（印刷第 33 页）：三个提交实例：

| 参数 | BiT-128 | BiT-256 | BiT-512 | 含义 |
|---|---|---|---|---|
| d | 256 | 512 | 1024 | 多项式次数（`BIT_N`） |
| q | 26881 | 119297 | 520193 | 适于 NTT 的素数模数 |
| (n, m) | (3,3) | (3,3) | (3,3) | 模维度（`BIT_K`、`BIT_L`） |
| η | 1 | 1 | 1 | 秘密系数界，`s0,e ∈ S_η` |
| τ | 30 | 58 | 115 | 挑战 `c ∈ B_τ` 的汉明重量 |
| β = ητ | 30 | 58 | 115 | `‖sc‖_∞` 界 |
| γ_{1,0} | 2^3 | 2^4 | 2^4 | `y_0` 的掩码宽度（掩蔽常数 1） |
| γ_{1,1} | 2^10 | 2^12 | 2^13 | `y_1` 的掩码宽度（掩蔽 `s_0 c`） |
| γ_{1,2} | 2^11 | 2^13 | 2^15 | `y_2` 的掩码宽度（掩蔽 `e c`） |
| γ_2 | 682 | 5517 | 69481 | HighBits 粒度 |
| γ_b | 2^4 | 2^6 | 2^6 | 公钥压缩粒度 |
| B_∞ | 2^11 | 2^13 | 2^17 | 签名范数界 |
| ‖h‖_∞ (B_h) | 3 | 3 | 1 | 提示界 |
| 接受率 | 18% | 53% | 33% | 预期 1/M |
| 声称的安全性 | 128（MLWE 129 / MSIS 155，SUF 128） | 256（256 / 301，SUF 256） | 512（512 / 597，SUF 512） | 经典 core-SVP 位 |

大小（字节）：规范（印刷第 9 页表 1 = 表 9）与已构建参考库（实测）的对比。规范未给出私钥大小。

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| BiT-128 | 1048 | 1048 | — | 1864 | 1504 | 1504 | 是 |
| BiT-256 | 2144 | 2144 | — | 4160 | 3456 | 3456 | 是 |
| BiT-512 | 5056 | 5056 | — | 9024 | 6695 | 6695 | 是 |

六项公布大小均完全一致。（表 9 中等级 128 的 `pk+sig` 单元格写作 `332552`；表 1 给出 `2552 = 1048+1504`，因此表 9 是排印错误，而非大小不一致。）

## 伪代码

转录自 §3.5 图 5（印刷第 18 页）。`H` = SM3（表 2）；`XOF` = 基于 SM3 的流；`q̂ = 2^-1 mod q`；`j_n = (1,0,…,0)^T`；`HighBits(w,γ) = (w − (w mod γ))/γ`、`LowBits(w,γ) = w mod γ`（§2.6）。`SampleInBall`（§2.5）通过 Fisher–Yates 风格的循环 `for i = d−τ … d−1: j ← {0..i}; c_i := c_j; c_j := 1` 将 `c̃` 展开为 `c ∈ B_τ`（§1.2 概述将非零系数描述为 {±1}；§2.5 与 `poly.c:200` 使用 1）。

### KeyGen（图 5，KGen）
```
1:  ρ, ρ' ← {0,1}^κ
2:  A_0 ∈ R_q^{n×m} := ExpandA(ρ)
3:  (s_0, e) ∈ S_η^m × S_η^n := ExpandS(ρ')
4:  b := A_0 s_0 + e
5:  (b_1, b_0) := (HighBits(b, γ_b), LowBits(b, γ_b))
6:  tr := H(pk)
7:  return pk := (ρ, b_1),  sk := (ρ, b_1, ρ', tr, s_0, e, b_0)
    # implied verification matrix A = (q̂ j_n − γ_b b_1, A_0, I_n) = (A_1, I_n),
    # signing key s = (1, s_0, e), so that A s = q̂ j_n + b_0.
```

### Sign（图 5，Sign）
```
 1: A_0 := ExpandA(ρ);  A := (q̂ j_n − γ_b b_1, A_0, I_n);  s := (1, s_0, e)
 4: µ := H(tr ‖ M)
 6: rnd ← {0,1}^κ ;  seed_y := XOF(ρ' ‖ rnd ‖ µ) ;  counter := 0
 8: y := (y_0, y_1, y_2) ∈ T_{γ1,0} × T_{γ1,1}^m × T_{γ1,2}^n := ExpandMask(seed_y, counter)
 9: w := A y ;  counter := counter + m
10: w_1 := HighBits(w, γ_2)
11: c̃ := H(µ ‖ w_1)
12: c := SampleInBall(c̃) ∈ B_τ
13: b ← {0,1}
14: z := y + (−1)^b s c ;  (z_{1,0}, z_{1,1}, z_2) := Split(z)
16: z_{1,0} := RejectSample(z_{1,0}, γ_{1,0}, c,      1)     # only the τ nonzero coeffs
17: z_{1,1} := RejectSample(z_{1,1}, γ_{1,1}, s_0 c,  β)
18: z_2     := RejectSample(z_2,     γ_{1,2}, e c,    β)     # any ⊥ ⇒ restart at 8
19: if HighBits(w, γ_2) ≠ HighBits(w + (−1)^b j_n c, γ_2): restart at 8   # hides b
20: ŵ := w − z_2 + (1−b) j_n c + (−1)^b b_0 c
21: h := HighBits(w, γ_2) − HighBits(ŵ, γ_2)
22: if ‖h‖_∞ ≥ B_h: restart at 8
23: if ‖(z_1, γ_2 h)‖_∞ > B_∞: restart at 8
24: return σ := (z_1, h, c̃)            where z_1 = (z_{1,0}, z_{1,1})
```
`RejectSample`（图 3，印刷第 12 页）：对偏移为 `v_i` 的每个系数，令 `β_1,i := |v_i|`；以概率 `G(z_i, γ, β_2)/F(z_i, γ, β_1,i)` 接受 `z_i`，其中 `F` 为双峰三角源分布，`G` 为梯形目标分布（§2.4）；重叠区域 `[−γ+β_1, −β_2] ∪ [β_2, γ−β_1]` 中的系数直接接受，其余才需随机抛币。

### Verify（图 5，Verify）
```
1: A_0 := ExpandA(ρ) ;  A_1 := (q̂ j_n − γ_b b_1, A_0)
3: tr := H(pk) ;  µ := H(tr ‖ M)
5: c := SampleInBall(c̃)
6: ŵ' := A_1 z_1 + q̂ j_n c
7: w'  := HighBits(ŵ', γ_2) + h
8: accept iff  ‖(z_1, γ_2 h)‖_∞ ≤ B_∞   and   c̃ = H(µ ‖ w')
```

哈希：`H` “实例化为 SM3”（表 2，印刷第 17 页），图 5 将 `µ`、`c̃` 定义为 κ 位字符串；实现中的 `H` 输出在 BiT-128 为 256 位，在 BiT-256/BiT-512 为 512 位（见下文）。转录为先 `µ = H(H(pk) ‖ M)`，再 `c̃ = H(µ ‖ w_1)`，即公钥仅通过 `tr` 间接绑定。挑战压缩分两阶段：`c̃`（签名中的短值）→ `SampleInBall`/XOF → `c ∈ B_τ`（§2.5）。

## 实现与规范对照

已对照 NGCC `Makefile` 不带 `DEFS_` 构建的 `src/BiT-128`（= `Implementations/Reference_Implementation/BiT-128`）检查，并与 `BiT-256`/`BiT-512` 比较参数。步骤到文件的对应：`sign.c:24`
`bit_sig_keygen`（图 5 KGen）、`sign.c:62`
`bit_sig_sign`、`sign.c:217`
`bit_sig_verify`；拒绝测试位于 `sample.c:235,263,278,300`；编码位于 `packing.c`；`HighBits`/提示位于 `polyvec.c`；`symmetric.c` 实现 `H`/XOF。

一致项：
- 参数抽查（13 个常量，BiT-128 `params.h:11–61`，并交叉检查 256/512）：`BIT_N 256`、`BIT_Q 26881`、`BIT_K 3`、`BIT_L 3`、`BIT_TAU 30`、`BIT_BETA 30`、`BIT_GAMMA1_0 8`、`BIT_GAMMA1 1024`、`BIT_GAMMA1_2 2048`、`BIT_GAMMA2 682`、`BIT_GAMMA_B 16`、`BIT_B_INF 2048`、`BIT_H_INF 3`，均与表 9 完全一致。`BIT_Q_HAT 13441 = 2^-1 mod 26881` ✓。
- 转录顺序符合图 5：`µ = H(tr‖M)`（`sign.c:93`，验证的 `sign.c:249–250` 从 `pk` 重算 `tr`）、`c̃ = H(µ‖w1)`（`sign.c:94–95,130–131`；验证为 `sign.c:264–268`）、`seed_y = XOF(ρ'‖rnd‖µ)`（`sign.c:100–103`）。签名按所述进行了随机化。
- `H` 默认采用 SM3（`symmetric.h:14`
`BIT_USE_SHAKE 0`、`symmetric.c:31`），符合表 2；BiT-256、BiT-512 则调用 `bit_h512` = `pseudohash(512, …)`（`BiT-256/symmetric.c:65–70`、`BiT-256/sign.c:53,94,129`；`BIT_CHALLENGEBYTES`/`BIT_MESSAGEBYTES`/`BIT_TRBYTES` = 64）；表 8 的 FIPS-202 变体是编译时选项，NGCC 并未采用。
- 签名布局（`packing.c:266`
`pack_sig`）为 `c̃ ‖ z_{1,0} ‖ z_{1,1} ‖ h`，大小为 32 + 128 + 3·352 + 3·96 = 1504，与 `BIT_SIGNBYTES` 及规范的 1504 一致。
- 提示解码检查规范唯一性：`unpack_polyveck_h_bits`（`packing.c:28–43`）拒绝未使用的 3 位编码 7（`packing.c:38`），`unpack_sig` 传递失败结果（`packing.c:343`）。`bit_sig_verify` 拒绝 `siglen != BIT_SIGNBYTES`（`sign.c:238`），因此没有尾随或歧义字节。这与 `security_findings.md` 中已记录的“未发现明显可塑性”一致；sign-02 没有 `review-o48.md`。
- 大小：实测全部 pk/签名值均精确等于 `params.h` 表达式及规范表 9 的数值。不存在大小不匹配。

差异 / 说明：
- **(a) 掩码仅部分重新随机化。** 图 5 步骤 16–18 要求每次拒绝均返回步骤 8，即生成*全新*的 `y = (y_0, y_1, y_2)`。实现的首个拒绝分支（`z_{1,0}/z_{1,1}`）仅重采样 `y_0`、`y_1`（`sign.c:154–157`、`polyvecy_sample_y0`/`_y1`），并**复用被拒绝迭代的 `y_2`**。由于 `c` 依赖 `w`，而 w 依赖 `y_2`，以拒绝事件为条件可能使复用的 `y_2` 产生偏差。后续分支（`sign.c:167–196`）确实重采样整个 `y`。§3.1.2 说明了分区拒绝采样的动机，却未授权跨迭代复用掩码分量，规范也未分析这项优化。此处尚未利用，标记为未经分析的偏离。
- **(b) 规范内部范数界不一致。** §3.2.1(3) 定义 `B_∞ = max{γ_{1,1} − 1, γ_2‖h‖_∞}`，但表 9 的 `B_∞` 仅等于 `γ_{1,1}`（例如 BiT-256 为 2^13，而 `γ_2‖h‖_∞ = 5517·3 = 16551`）。实现一次遍历中*分别*检查两个界：`‖z_1‖_∞ ≤ B_∞`、`‖h‖_∞ ≤ B_h`（`sample.c:278–298`、`check_reject_norm`），而非图 5 步骤 23 的单个 `‖(z_1, γ_2 h)‖_∞ ≤ B_∞`。验证采用相同联合测试（`sign.c:246`），故签名与验证一致，正确性不受影响；歧义来自规范。
- **(b) 参数表陈旧。** 表 3（印刷第 21 页）与表 9（印刷第 33 页）在 256 参数集上不一致：`γ_{1,0} = 2^3` 对 `2^4`，`‖h‖_∞ = 2` 对 `3`。实现（`BiT-256/params.h`：`BIT_GAMMA1_0 16`、`BIT_H_INF 3`）遵循表 9；表 3 似乎未更新。
- **(c) 无害冗余。** `check_reject_hint_range`（`sample.c:300`）恰好重复 `check_reject_norm` 的提示部分；因此图 5 步骤 22 被应用两次（`sign.c:188`、`sign.c:193`）。不影响输出。
- 本轮未验证：`reject_sample_coeffs`（`sample.c`）内部的系数级概率运算是否符合 §2.4/图 3 的精确 `G/F` 比值；公钥 `b_1` 的 1681 进制打包（`packing.c:45–…`）是否具规范唯一解码；NTT 正确性及 Barrett 常量；表 10 的 80/192/384 位参数集（未构建）。
