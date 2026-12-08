# kem-37 TriQ-KEM：算法概述

[English](pseudocode-en.md)

TriQ-KEM 是 HQC 风格的基于编码 IND-CCA2 KEM，在 `R = F2[X]/(X^n - 1)` 上工作，`n` 为本原素数。消息由级联 Reed–Solomon / 重复 Reed–Muller（RSRM）码保护；机密性来自带*逐块*重量约束的准循环伴随式译码（规范推广为 CW-QCSD）：对 `(x,y)` 的公钥恢复为 2-CW-QCSD，对 `(r1,r2,e)` 为以有界密度为条件的 3-CW-QCSD。相对 HQC 的三项区别是：不平衡的加密重量（`wr < we`）、对 `r1,r2` 的公开有界密度拒绝规则，以及根据考虑攻击的*累积* DFR 而非自然 DFR 选择参数。带隐式拒绝和每密文公开盐的 FO 变换得到 KEM。

规范：`kem-37-spec.pdf`（42 页），第 III 节（图 1、§III-A/B/C），参数见第 IV 节（表 2–5）。

## 参数

| 参数 | TriQ-KEM-128 | -256 | -384 | -512 | 含义 |
|---|---|---|---|---|---|
| n | 16301 | 50363 | 97651 | 157627 | 环长度（大于 n1n2 的最小本原素数） |
| n1 | 42 | 64 | 108 | 136 | F256 上的外层 RS 长度 |
| n2 | 384 | 768 | 896 | 1152 | 内层重复 RM 长度 |
| n1·n2 | 16128 | 49152 | 96768 | 156672 | RSRM 码字长度 |
| k | 128 | 256 | 384 | 512 | RSRM 维数 = 明文位数 |
| wx = wy = wr | 67 | 132 | 196 | 260 | 秘密和加密随机性的重量 |
| we | 106 | 234 | 350 | 475 | 加密错误重量 |
| δ（RS） | 13 | 16 | 30 | 36 | RS 纠错能力 |
| L_bd | 384 | 768 | 896 | 1152 | 有界密度窗口长度 |
| γ | 7 | 9 | 9 | 9 | 每窗口最大支撑点数 |
| N_max | 256 | 256 | 256 | 256 | 有界密度重采样上限 |
| \|salt\| | 32 | 32 | 32 | 32 | 字节 |
| \|seed\| | 16 | 32 | 48 | 64 | 字节（= k/8） |
| 声称的安全性 | 128 | 256 | 384 | 512 | 经典位数（经典 ISD 146.7/277.0/404.1/532.1） |
| 拒绝后的 CDFR | 2^-34.3 | 2^-85.6 | 2^-124.9 | 2^-146.6 | 规范表 6 |
| 自然 DFR | 2^-121.9 | 2^-173.4 | 2^-209.6 | 2^-230.0 | 规范表 6 |

外层/内层码（表 3）：`[42,16,27]_256`+`[384,8,192]_2`、`[64,32,33]_256`+`[768,8,384]_2`、`[108,48,61]_256`+`[896,8,448]_2`、`[136,64,73]_256`+`[1152,8,576]_2`。F256 使用 `x^8+x^4+x^3+x^2+1`。

大小（字节），规范表 5 与构建的参考库比较：

| 实例 | ek 规范值 | 封装密钥实现 | dk 规范值 | 解封装密钥实现 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| TriQ-KEM-128 | 2054 | 2054 | 2102 | 2102 | 4086 | 4086 | 16 | 是 |
| TriQ-KEM-256 | 6328 | 6328 | 6424 | 6424 | 12472 | 12472 | 32 | 是 |
| TriQ-KEM-384 | 12255 | 12255 | 12399 | 12399 | 24335 | 24335 | 48 | 是 |
| TriQ-KEM-512 | 19768 | 19768 | 19960 | 19960 | 39320 | 39320 | 64 | 是 |

四组均精确一致（`|ek| = |seed| + ⌈n/8⌉`、`|dk| = |ek| + 3|seed|`、`|ct| = ⌈n/8⌉ + ⌈n1n2/8⌉ + |salt|`）。

## 伪代码

来自规范图 1 和 §III-A / §III-C。`Truncate(·, ℓ)` 保留低 `n1n2` 位（`ℓ = n - n1n2`）。`H, G, J` 具有域分离；`I` 拆分 PKE 种子。

### PKE.KeyGen(seed_PKE) → (ek_PKE, dk_PKE)
```
1: (seed_dk, seed_ek) <- I(seed_PKE)
2: x <-$ R_{wx},  y <-$ R_{wy}          # from XOF(seed_dk)
3: h <-$ R                              # from XOF(seed_ek), uniform
4: s <- x + h*y
5: ek_PKE <- (seed_ek, s);   dk_PKE <- seed_dk
```

### PKE.Encrypt(ek_PKE, m, theta) → c_PKE
```
1: regenerate h from seed_ek; parse s
2: r2 <-$ A^{(wr)}_{Lbd,gamma},  e <-$ R_{we},  r1 <-$ A^{(wr)}_{Lbd,gamma}   # from XOF(theta)
3: u <- r1 + h*r2
4: v <- C.Encode(m) + Truncate(s*r2 + e, l)
5: c_PKE <- (u, v)
```

### PKE.Decrypt(dk_PKE, c_PKE) → m'
```
1: regenerate y from dk_PKE = seed_dk
2: m' <- C.Decode( v - Truncate(u*y, l) )
   # = C.Decode( C.Encode(m) + Truncate(x*r2 + r1*y + e, l) ), noise e' = x*r2 + r1*y + e
```

### 有界密度采样器（§III-B）
```
A^{(w)}_{L,g} = { v in R_w : max_{a in Z_n} wt( v restricted to I_L(a) ) <= g }
repeat up to N_max:  v <-$ R_w ;  accept if v in A^{(w)}_{L,g}
# rejection probability bounded by U_clump(n,w,L,g) of Lemma III.1 (Table 4)
```

### KEM.KeyGen / Encaps / Decaps（§III-C）
```
KeyGen:  seed_KEM <-$ {0,1}^k ;  (seed_PKE, sigma) <- XOF(seed_KEM)
         (ek_PKE, dk_PKE) <- PKE.KeyGen(seed_PKE)
         ek_KEM <- ek_PKE ;  dk_KEM <- (ek_KEM, dk_PKE, sigma, seed_KEM)

Encaps:  m <-$ {0,1}^k ;  salt <-$ {0,1}^{8|salt|}
         (K, theta) <- G( H(ek_KEM) || m || salt )
         c_PKE <- PKE.Encrypt(ek_KEM, m, theta)
         return c_KEM = (c_PKE, salt),  K

Decaps:  m' <- PKE.Decrypt(dk_PKE, c_PKE)
         (K', theta') <- G( H(ek_KEM) || m' || salt )
         c_KEM' <- ( PKE.Encrypt(ek_KEM, m', theta'), salt )
         Kbar <- J( H(ek_KEM) || sigma || c_KEM )
         return K' if c_KEM' == c_KEM else Kbar       # implicit rejection
```

### 级联码
```
C.Encode(m) = RM_encode( RS_encode(m) )     # RS over F256, then repeated RM
C.Decode(y) = RS_decode( RM_decode(y) )     # RM by fast Hadamard transform,
                                            # RS by Berlekamp-Massey
```

## 实现与规范的对照

已检查：`src/TriQ-KEM-*/src/common/{kem.c, code.c, symmetric.c}`、`src/ref/{triq_pke.c, vector.c, parsing.c, reed_muller.c, reed_solomon.c}`、`src/ref/triq-*/parameters.h`（全部四种实例），以及 RNG 接线对应的 `KEM_AlgorithmInstance.c`。

**一致之处。** 从全部四种实例的 `parameters.h` 读取上表每个参数，均精确符合规范表 2–4，包括 `PARAM_BD_L/GAMMA/N_MAX` 和 RS 生成多项式系数。所有随机性源于官方 `drng_algorithm`：`KEM_AlgorithmInstance.c:26-31` 从中抽取熵和个性化字符串，为内部 PRNG 播种，因此 `kem.c:52,117,118` 的 `prng_get_bytes` 派生自 DRNG。FO 变换逐项符合图 1，包括将盐加入 `G` 的输入和重加密比较，以及 `J` 绑定 `H(ek_KEM) || sigma || c_KEM`。确实实现域分离：`symmetric.h:28-33` 给出 `G/H/I/J` 的不同域字节 0/1/2/3，PRNG/XOF 的域为 0/1。`triq_pke.c:113-115` 仅对 `r2` 和 `r1` 进行有界密度采样，对 `e` 进行普通固定重量采样，符合 §III-A，顺序也符合规范 §III-A 的展示（`r2, e, r1`）。`UTILS_REJECTION_THRESHOLD
= 16773729 = ⌊2^24/16301⌋·16301` 是正确的无偏拒绝上限。`code.c:27-53` 恰为先 RS 后 RM 编码 / 先 RM 后 RS 译码。

解封装掩码逻辑（`kem.c:205-211`）正确：`vect_compare`（`vector.c:294-302`）无分支且严格返回 0 或 1，`triq_pke_decrypt` 恒返回 0，因此 `result` 总属于 {0,1}，`result -= 1` 恰得到 `0x00` 或 `0xFF`。（若其中任一函数能返回 ≥ 2，最后循环就会逐字节混合 `K'` 和 `K̄`；值得记录为一种脆弱但在此恰好安全的写法。）

密文解析（`parsing.c:63-67`）不掩蔽 `u` 末字节未使用的 3 个高位，但 FO 检查比较完整 `⌈n/8⌉` 字节与重新计算且填充为零的 `u'`，因此非规范密文被*拒绝*而非接受，没有可塑性。

**(a) 实际偏差：加密向量并非均匀采样，尽管规范声称均匀。** 随附两种不同的固定重量采样器：
- `vect_generate_random_support1`（`vector.c:61-92`）使用针对 `UTILS_REJECTION_THRESHOLD` 的 24 位拒绝采样，然后真正拒绝重复值。这是无偏的，用于 `x` 和 `y`（`triq_pke.c:47-48`），以及解密时重新生成 `y`（`parsing.c:22`）。
- `vect_generate_random_support2`（`vector.c:103-123`）使用 HQC 乘法移位构造 `support[i] = i + ((rand32 * (n-i)) >> 32)`，配合常数时间的“碰撞时替换为 `i`”修正。它用于 `r1`、`r2` 和 `e`（`triq_pke.c:113-115`）。这在 `R_w` 上*不均匀*：每次抽样含数量级为 `n/2^32` 的乘法移位模偏差，碰撞替换步骤也使支撑集分布倾斜。§III-B 称“采样器首先**从 R_w 均匀**抽取固定重量候选……在尝试上限前接受的条件下，其输出**在 A^{(w)}_{Lbd,γ} 上均匀**”，因此接受集合并非如主张那样均匀采样。这继承自 HQC 参考代码，偏差很小，但与明确规范句子实质不符；在此比在 HQC 更重要，因为有界密度论证和 §V-C ISD 估算中的熵损失修正 `λ_bd` 均针对均匀分布。长期秘密采用无偏采样器、加密随机性采用有偏采样器，是规范完全未提及的有意速度选择。

**(a) 轻微偏差：有界密度检查并非所声称的无分支。** §III-B 声称“有界密度检查本身是常数时间：它使用无分支算术计算所有支撑位置上的最大窗口计数……参考实现和优化实现均保留此性质”。`vector.c:216-218` 通过依赖数据的三元表达式计算循环距离：
```c
uint32_t dist = (support[j] >= start) ? (support[j] - start)
                                      : (PARAM_N - start + support[j]);
```
只有第 221-223 行的最大值跟踪写为无分支。循环*边界*固定为 `weight × weight`，因此总成本确实只依赖 `w`，符合规范；三元表达式是否变成 `cmov` 则由编译器决定。严重性低，但源码不符合所述性质。

**(c) 有意采用的等价实现：耗尽 `N_max` 时保留最后一个候选。** `vect_sample_fixed_weight_bd`（`vector.c:244-256`）接受时跳出，否则在 `N_max` 次尝试后继续执行，写入最后一个（已拒绝的）支撑集。规范只称循环“重复……直到达到尝试次数上限”，未规定后备行为。该事件实际不可达：§IV-B 将其界定为 `U_clump^256 ≤ 0.0416^256 ≈ 2^-1175`。代码注释说明意图是在给定 XOF 上下文时保持确定性行为。

**(c) 备注：公钥解析时未掩蔽 `s`。** `parsing.c:41` 复制 `s` 的 `⌈n/8⌉` 字节，不清除未使用高位。仅影响畸形封装密钥（密钥持有者自身的密钥）；CCA 对手无法到达该情形。

**未验证。** 未重新推导表 6 的 CDFR / 自然 DFR 和 §V-C 的 ISD、量子 Prange 估算。已确认 `reed_muller.c`（FHT）和 `reed_solomon.c`（Berlekamp–Massey）是源自 HQC 的标准例程，具有规范的 `PARAM_DELTA` 纠错能力，但未独立核对译码半径。仅逐行阅读 TriQ-KEM-128；其他三种在参数头文件层面核对，且共享相同源码文件。
