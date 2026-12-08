# kem-24 MORNING-Scabbard：算法概述

[English](pseudocode-en.md)

Saber 系列的 Module-LWR（舍入，无显式误差）KEM：采用二的幂次模数 `t < p < q`、从种子展开的 ℓ×ℓ 均匀公开矩阵、CBD(η=2) 秘密，并通过扩展 **2D Minal 码**执行多位消息打包（“B2-2D-Minal”，每系数承载 2 位，B = 2）。IND-CPA PKE 经 Kyber 风格的 FO 变换转为 IND-CCA2 KEM，使用隐式拒绝，最终执行 `KDF(K ‖ H(c))`。

规范：`kem-24-spec.pdf`（31 页），§1“算法规范与描述”：算法 1–8（辅助函数）、9–11（PKE）、12–14（KEM）；参数表 1（第 12 页）、大小表 2（第 19 页）、安全性/δ 表 7（第 19 页）。

## 参数

| 参数 | Scabbard-128 | Scabbard-256 | Scabbard-512 | 含义 |
|---|---|---|---|---|
| ℓ | 9 | 9 | 8 | 模秩 |
| n | 64 | 128 | 256 | 环次数，`Z_m[x]/(x^n+1)` |
| q = 2^ε_q | 2^14 | 2^13 | 2^13 | 主模数 |
| p = 2^ε_p | 2^10 | 2^11 | 2^11 | 舍入模数 |
| t = 2^ε_t | 2^3 | 2^2 | 2^6 | 密文压缩模数 |
| κ | 16 | 32 | 64 | 种子 / 消息 / 共享秘密字节数 |
| B | 2 | 2 | 2 | 每系数承载位数 |
| β（Minal） | 1030 | 0 | 550 | 2D-Minal 非对角常量 |
| η | 2 | 2 | 2 | CBD 参数（每系数 4 位） |
| h | 2^(ε_q−ε_p−1) = 8 | 2 | 2 | 舍入常量 |
| CSS / QSS | 2^128 / 2^116 | 2^266 / 2^241 | 2^514 / 2^466 | Core-SVP（规范表 7） |
| δ（DFP） | 2^−99 | 2^−125 | 2^−125 | 规范表 7 |
| 声称的安全性 | 128 | 256 | 512 | 比特 |

大小（字节），规范表 2 与构建后的参考库（实测）对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| scabbard128 | 736 | 736 | 1056 | 1056 | 760 | 760 | 16 | 16 | 是 |
| scabbard256 | 1616 | 1616 | 2256 | 2256 | 1648 | 1648 | 32 | 32 | 是 |
| scabbard512 | 2880 | 2880 | 4032 | 4032 | 3072 | 3072 | 64 | 64 | 是 |

全部三个 KAT 均重现（通过 ×3）。

## 伪代码

### PKE.KeyGen（规范算法 9）
```
 1  d      <- $ B^kappa
 2  seedA  <- XOF(d, kappa)                     # so the RNG state is not published
 3  seed_s <- $ B^kappa
 4  A <- SampleMatrixUD(seedA)                  # A in R_q^{l x l}, PRF2(rho||i||j)
 5  s <- SampleSecretCBD(seed_s)                # s in R_q^l, CBD_2, PRF1(sigma||i)
 6  b <- ((A^T s + h) mod q) >> (eq - ep)       # h = 2^(eq-ep-1)  <-- round-to-nearest
 7  pk <- PolyToBytes_{ep}(b) || seedA
 8  sk <- PolyToBytes_4(s)                      # 4-bit two's complement per coeff
```

### PKE.Encrypt（算法 10）
```
 1-3 b <- BytesToPoly_{ep}(pk);  seedA <- pk[...];  A <- SampleMatrixUD(seedA)
 4   s' <- SampleSecretCBD(r)
 5   u  <- ((A s' + h) mod q) >> (eq - ep)      # <-- h again
 6   v' <- b^T s' mod p
 7   mu <- EncodeMessage(m)                     # Minal, mu in R_{2^2,n}
 8   v  <- (2^(eq-ep) v' - mu mod q) >> (eq - et - 2)
 9-11 c <- PolyToBytes_{ep}(u) || PolyToBytes_{et+2}(v)
```

### PKE.Decrypt（算法 11）
```
 3-5 u' <- BytesToPoly_{ep}(c1);  v' <- BytesToPoly_{et+2}(c2);  s' <- BytesToPoly_4(sk)
 6   s  <- (s' XOR 8) - 8 mod p                 # sign-extend the 4-bit nibbles
 7   w  <- u'^T s mod p
 8   m' <- (2^(eq-ep) w - 2^(eq-et-2) v') mod q
 9   m  <- DecodeMessage(m')
```

### KEM（算法 12–14），XOF = pseudoXOF（ICCS，基于 SM3）
```
KeyGen:   (pk,sk_pke) <- PKE.KeyGen();  z <- $ B^kappa
          sk <- sk_pke || pk || XOF(pk,kappa) || z

Encaps:   m <- $ B^kappa ;  m <- XOF(m, kappa)
          (K, r) <- XOF( m || XOF(pk,kappa), 2*kappa )
          c <- PKE.Encrypt(pk, m, r)
          K <- XOF( K || XOF(c,kappa), kappa )

Decaps:   m'      <- PKE.Decrypt(sk, c)
          (K',r') <- XOF( m' || pkh, 2*kappa )       # pkh read from sk
          c'      <- PKE.Encrypt(pk, m', r')
          K <- (c == c') ? XOF(K'||XOF(c,kappa), kappa)
                         : XOF(z ||XOF(c,kappa), kappa)
```

### 消息编码（算法 5–8）— 正确性边界
```
G1 = [[q/4, beta],[beta, q/4]]        G2 = [[q/2, 0, q/4, beta],[0, q/2, beta, q/4]]

MinalB2.Encode(m0,m1,m2,m3):  c = G2 * (m0,m1,m2,m3)^T  in Z_q^2
MinalB2.Decode(c):
  Phase 1 (bits m2,m3):  c' = c mod floor(q/2)
                         pick v in {00,01,10,11} minimising ||c' - G1 v mod± q/2||^2
  Phase 2 (bits m0,m1):  cbest = G1 (m2,m3)^T ;  (dx,dy) = c - cbest mod± q
                         m0 = floor(|dx| / floor(q/4)) ;  m1 = floor(|dy| / floor(q/4))
EncodeMessage / DecodeMessage apply this to coefficient pairs (i, i + n/2),
i = 0 .. 2n/4, giving mu = 2n payload bits = 8*kappa bits.
```

## 实现与规范的对照

构建目录：`Implementations/Reference_Implementation/scabbard{128,256,512}`，源码 `auxfunc.c cbd.c drng.c indcpa.c KEM_scabbard<n>.c packing.c poly.c
polyvec.c verify.c minal.c`。API 头文件为 `KEM_scabbard<n>.h`。三个目录各有独立且不同的 `indcpa.c`、`poly.c`、`minal.c` 副本（*不是*单一参数化源码），下述分歧即来自这里。`cbd.c`、`polyvec.c` 和 `verify.c` 在三档间一致；`packing.c` 在 scabbard128 与 scabbard512 中一致，scabbard256 仅多一空行。

一致之处：

- 三组 `params.h` 均与规范表 1 一致：`SCABBARD_L` 9/9/8、`SCABBARD_N` 64/128/256、`SCABBARD_EQ` 14/13/13、`SCABBARD_EP` 10/11/11、`SCABBARD_ET` 3/2/6、`SCABBARD_SYMBYTES`（= κ）16/32/64、`SCABBARD_B` 2，以及各 `minal.c:13` 的 `MINAL_BETA` 1030/0/550（规范 β 列）。`h1 = 1 << (SCABBARD_EQ - SCABBARD_EP - 1)`（`indcpa.h:7`）正是规范的常量向量 h。
- 大小由公式推导（`params.h:30-38`），求值与表 2 完全一致；没有硬编码。
- FO 变换存在且条件方向正确（`KEM_scabbard128.c:101-131`）：解密 → `pseudoXOF(m'‖pkh)` → 重加密 → `verify(ct, cmp, len)` → `cmov(kr, z, κ, fail)` → 最终 `pseudoXOF(K‖H(ct))`。条件未反转，选择使用常量时间 `cmov` 而非分支。
- CBD 采样（`cbd.c:19-38`）实现 η = 2 的算法 3（每系数 4 位，`a - b`，其中 `a,b ∈ {0,1,2}`）；`gen_a`/`gen_s`（`polyvec.c`）使用 `pseudoXOF(seed ‖ i ‖ j)` / `pseudoXOF(seed ‖ i)`，符合式 (1.1)–(1.2) 的 PRF2/PRF1 及输出长度 `nε_q/8`、`n/2`。
- 私钥打包采用规范的 `PolyToBytes_4` / `(s'⊕8)−8`（`poly.c:53-74`），即 4 位二进制补码半字节，每多项式 N/2 字节。
- 随机性仅来自官方 DRNG（`indcpa.c:24,26` 和 `KEM_scabbard128.c:63,80` 中的 `get_random_number(&drng_algorithm, …)`）；两个公开种子都先经过 `pseudoXOF`，符合规范算法 9 第 2 行 / 算法 13 第 2 行。
- Minal 解码器阶段 1 确实执行*最小*距离解码（`minal.c:128-134` 对 `(dist²<<8)|idx` 使用 `secure_min64`），符合算法 6 第 5 行（`if d < min dist`）。阶段 2 的 `|δ| > ⌊q/4⌉−1` 与规范的 `⌊|δ|/⌊q/4⌉⌋` 等价。

差异：

- **(a) 偏差 — scabbard128 和 scabbard256 的加密缺少舍入常量 `h`。** 规范算法 10 第 5 行为 `u ← ((A s' + h) mod q) ≫ (ε_q − ε_p)`。代码如下：
  - `scabbard128/indcpa.c:68` — `u.vec[i].coeffs[j] = (u.vec[i].coeffs[j]) & SCABBARD_Q;`（**没有 `+ h1`**）
  - `scabbard256/indcpa.c:66` — 相同，**没有 `+ h1`**
  - `scabbard512/indcpa.c:68` — `… = (u.vec[i].coeffs[j] + h1) & SCABBARD_Q;`（**正确**）

  三档在密钥生成中*都*加 `h1`（`indcpa.c:36`/`:34`/`:36`），因此这不是一致的重新解释：同一提交在不同安全级别以两种方式实现同一规范行。省略 `h` 将 `u` 的最近舍入变为截断，舍入误差 `e_u = A s' − 2^{ε_q−ε_p}u` 均匀分布于 `[0, 2^{ε_q−ε_p})`，而非以 `[−2^{ε_q−ε_p−1}, 2^{ε_q−ε_p−1})` 为中心。解密噪声项 `e_u^T s` 因此多出 `2^{ε_q−ε_p−1}·Σ s_i` 分量；标准差约翻倍（scabbard128：ℓn = 576 个 CBD(2) 系数，在 σ ≈ 111 的截断噪声上增加 σ ≈ 8·√576 = 192 项）。表 7 声称的 δ = 2^−99（Scabbard-128）和 2^−125（Scabbard-256）按规范的中心化舍入计算，不描述随附代码；真实 DFP 明显更大。这直接影响安全性：规范本身指出（第 28 页），δ = 2^−99 时，使用 2^64 个密文的解密失败攻击已达到 2^−35，且 §3 的 IND-CCA2 证明以 δ 可忽略为条件。（上述数值 DFR 推导是数量级估计，并非计算出的失败概率，但代码/规范不一致本身明确无疑。）
- **(a) 偏差 — Minal 解码器用 `q−2` 而非 `q−1` 作掩码。** 三个实例的 `minal.c:144-145` 均为 `target[0] = target[0] & (SCABBARD_Q - 1);`。`SCABBARD_Q` 本身已是掩码 `q−1`（见 `indcpa.c:36,68,77,100,102` 中 `& SCABBARD_Q` 的用法），因此 `SCABBARD_Q - 1` 为 `q−2`，会**清除每坐标的第 0 位**，而非模 q 约简。输入已由 `indcpa.c:102` 模 q 约简，所以净效果是每个解码器输入确定性减少 −0/−1。幅度无害（占 2^13/2^14 的 1 份），但这不是规范规定的操作，也是读者不会预期为有意设计的差一错误。
- **(c) Minal 常量差一。** `minal.c:9-12` 推导 `B2_MINAL_HALF_Q = (q−1)/2` 和 `MINAL_ALPHA = (q−1)/4`，即 q = 2^14 时为 8191/4095，q = 2^13 时为 4095/2047；规范 G1/G2 使用 `⌊q/2⌉ = 8192` 与 `⌊q/4⌉ = 4096`（另一档为 4096/2048）。编码器和解码器使用相同常量，因此代码自洽、KAT 通过；每系数引入偏差 ≤ 1。归类为误差不超过 1 的等价实现选择，而非攻破，但编码格并非式 (1.7) 的字面定义。
- **(c) 外观问题。** `params.h:14` 注释为 `SCABBARD_ETA 4 /* CBD: sample from
  2 * \eta bits */`；常量为 2η = 4（每系数位数），而注释看起来将其当作 η。

未验证：表 7 的 Core-SVP / 门数数值、δ 值本身，以及 Toom-Cook/Karatsuba `matrix_vector_mul` 恒等式除可重现 KAT 外的正确性。
