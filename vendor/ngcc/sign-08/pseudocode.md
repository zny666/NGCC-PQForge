# sign-08 DARTS：算法概要

[English](pseudocode-en.md)

采用 Fiat–Shamir **中止机制**的模格签名（非哈希后签名，无 GPV 陷门），在欧氏**超球体**（ℓ2 范数，“双球分布”）上使用**双峰**拒绝采样，而非离散高斯分布。安全性依赖 `R_q = Z_q[x]/(x^n+1)` 上的 MLWE（密钥恢复）与 MSIS（伪造）。来源：HAETAE/Cheon 等人的超球体采样及 BLISS 风格双峰技巧；密钥构造满足 `A·s ≡ ((q+1)/2)·α (mod q)`，从而使双峰 `(-1)^b` 分支能够验证。签名采用 rANS 熵编码。

规范：`sign-08-spec.pdf`（28 页），§1.1–§1.5（算法 1–8，表 1–2）。已构建参考代码将哈希/XOF 实例化为 **SM3-XOF**（规范表 4/5 同时给出 SM3 与 FIPS-202 基准）。

## 参数

规范表 2（第 13 页）。代码符号名不同时列于括号中。

| 参数 | DARTS128 | DARTS256 | DARTS512 | 含义 |
|---|---|---|---|---|
| n | 512 | 512 | 1024 | R、R_q 的次数 |
| q | 130817 | 130817 | 260609 | 模数（素数，n/2 \| q-1 → 不完全 NTT） |
| (k, ℓ) | (1, 2) | (2, 3) | (2, 3) | z2、z1 的维度 |
| ρ(λ) | 32 | 32 | 64 | 种子字节数（`SEEDBYTES`） |
| τ | 30 | 59 | 115 | 挑战 c 重量（系数均为 +1） |
| p | 0.15 | 0.3125 | 0.20 | 三元秘密参数，Pr[s_i=±1]=p |
| γ | 34.93 | 62.02 | 72.73 | 私钥拒绝参数（`GAMMA`） |
| ⌊log2\|C\|⌋ | 161 | 257 | 513 | 挑战空间熵 |
| B_sc | 191.30 | 476.40 | 780.01 | ‖sc‖ 的界 |
| d | 10 | 9 | 10 | 压缩参数（`D`） |
| B0 | 5858.47 | 18429.83 | 73426.13 | 内拒绝半径 |
| B′ | 6046.76 | 18900.22 | 74202.04 | 外拒绝半径（`B1`） |
| B | 6049.79 | 18906.23 | 74206.14 | y 采样半径（`B`） |
| B″ | 7500.00 | 23000.00 | 80000.00 | 验证半径（`B11`） |
| B_SIS | 10435.93 | 31240.06 | 91607.91 | 安全分析所用 SIS 半径 |
| M | 4.83 | 5.03 | 3.24 | 预期签名重复次数 |
| 声称的安全性 | 128 | 256 | 512 | 位（规范表 3：经典 core-SVP SIS 为 137/261/535，采用免费维度技巧时为 153/256/524） |

大小（字节）：规范（表 2，第 13 页）与已构建参考库的对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| DARTS128 | 1120 | 1120 | 1536 | 1536 | 1449 | 1449 | 是 |
| DARTS256 | 2208 | 2208 | 2880 | 2880 | 2489 | 2489 | 是 |
| DARTS512 | 4672 | 4672 | 6016 | 6016 | 5851 | 5851 | 是 |

## 伪代码

### KeyGen（规范算法 6，第 8 页）
```
 1  seed        <- {0,1}^rho(lambda)
 2  (seedA, seeds, K) <- Hgen(seed)
 3  A1          <- expandA(seedA)              in R_q^{k x (l-1)}      [Alg. 1]
 5  (s0,s1,e1)  <- expandS(seeds, counter_s)   ternary T_p             [Alg. 2,3]
 6  if s0 not invertible in R_q or N(s) > gamma^2 * n: goto 5
      // N(s) = tau * sum_{i=1..m} i-th max_j ||s(w_j)||_2^2
      //        + r * (m+1)-th max_j ||s(w_j)||_2^2 ,  m=floor(n/tau), r=n mod tau
      // guarantees ||c*s||_2 <= gamma*sqrt(tau) for every H2 output c
 7  A0 <- -s0^{-1} * ( A1*s1 + e1 - ((q+1)/2)*alpha )^T   in R_q^k
 8  A  <- (A0, A1, I_k)        // so that  A*s == ((q+1)/2)*alpha (mod q)   (Eq. 1)
 9  s  <- (s0, s1, e1)
10  return pk = (A0, seedA),  sk = (pk, s, K)
```

### Sign（规范算法 7，第 9 页）
```
 1  reconstruct A = (A0, A1, I_k) from pk
 2  mu      <- H1(pk, M)
 3  seedbuf <- H1(K, mu)                    // deterministic-ish per (key,msg)
 4  counter_y <- 0
 5  (y, b, b') <- expandY(seedbuf, counter_y)   // y=(y1,y2) uniform on hyperball B
 6  counter_y++
 7  w  <- A * round(y)   (mod q)
 8  c  <- H2( Comp_d(w), mu )               // exactly tau coefficients = 1
 9  if Comp_d(w) != Comp_d( w + (1-b)*c*alpha ):  goto 5     // hint-safety abort
11  z = (z1, z2) <- y + (-1)^b * s*c        // bimodal branch
12  if ||z||_2 > B' or ( ||2z - y||_2 < B and ||z||_2 > B0 and b' = 0 ): goto 5
14  h  <- Comp_d(w) - Comp_d( w - round(z2) + (1-b)*c*alpha )  (mod 2^d)
15  x  <- rANS.Encode( Comp_d(round(z1)) )                      [Alg. 4]
16  ez <- round(z1) - Decomp_d( Comp_d(round(z1)) )             // "low bits"
17  return sigma = ( c, ez, x, rANS.Encode(h) )
```

### Verify（规范算法 8，第 9 页）
```
 1  z1~ <- Decomp_d( rANS.Decode(x) ) + ez
 2  h~  <- rANS.Decode( Encode(h) )
 3  A1  <- expandA(seedA);   Abar <- (A0, A1) mod q
 5  w1~ <- h~ + Comp_d( Abar*z1~ + ((q+1)/2)*c*alpha )  (mod q)
 6  mu~ <- H1(pk, M)
 7  if c != H2(w1~, mu~): return 0
10  z2~ <- Decomp_d(w1~) - ( Abar*z1~ + ((q+1)/2)*c*alpha )  (mod q)
12  return [ ||(z1~, z2~)||_2 < B'' ]        // B'' = B' + sqrt(n(k+l))/2 + sqrt(nk)*ceil(q/2^{d+1})  (Thm. 1)
```

### 哈希 / 压缩
```
Hgen, H1, H2 = SM3-XOF (absorb-once / absorb-twice, squeeze)   [symmetric.c]
  absorb  : derived_seed = pseudohash(512, input)              [symmetric.c:10,28,83]
  squeeze : pseudoXOF(derived_seed || 4-byte block counter)    [symmetric.c:47,66]
  mu      = XOF(pk || M)              , CRHBYTES = 64
  seedbuf = XOF(K || mu)
  c       = poly_challenge( pack_compressed(w1) , mu )   -> weight-tau {0,1} poly
Comp_d(r)  = round( (2^d/q) * r ) mod 2^d ;  Decomp_d(r') = round( (q/2^d) * r' ) mod q
NTT: (log2 n - 2)-level incomplete NTT, x^n+1 = prod (x^4 - zeta^{2 br(i)+1}),
     base case multiplied with Karatsuba (16 -> 9 mults).
```

### 签名字节布局（实现，`packing.c:145` /
`packing.c:217`）
```
sig = c[N/8 bits, 1 bit per coeff]           (POLY_C_PACKEDBYTES = 64/64/128)
   || LowBits(z1)  = ez, L polys, "BAT" packing (POLY_LOWBITS_PACKEDBYTES * L)
   || len_hb_z1 - BASE_ENC_HB_Z1   (1 byte offset)
   || len_h     - BASE_ENC_H       (1 byte offset)
   || rANS Encode(HighBits(z1))    (len_hb_z1 bytes)
   || rANS Encode(h)               (len_h bytes)
   || zero padding to CRYPTO_SIGNATUREBYTES
```

## 实现与规范对照

**检查范围。** 按 `sign-08/Makefile` 构建的源码（`sign.c packing.c polyvec.c poly.c ntt.c reduce.c sampler.c encoding.c polyfix.c polymat.c fft.c fixpoint.c symmetric.c drng.c auxfunc.c`），位于 `Implementations/Reference_Implementation/DARTS{128,256,512}`（同一目录树的三个副本，参数集由 `config.h` 的 `DARTS_MODE` 固定）。对应关系：算法 6 → `sign.c:crypto_sign_keypair`，算法 7 → `sign.c:crypto_sign_signature`，算法 8 → `sign.c:crypto_sign_verify`（约第 285+ 行），算法 1–3 → `polymat.c` /
`poly.c` /
`sampler.c`，算法 4–5 → `encoding.c`，打包 → `packing.c` +
`poly.c:626/746`。三种模式均在 `params.h` 抽查 `N`、`Q`、`K`、`L`、`TAU`、`D`、`GAMMA`、`P`、`B/B0/B1/B11`。

**一致项。**
- 规范九项大小（表 2）均由 `params.h` 公式精确复现，并逐字节符合实测：`pk = SEEDBYTES + K*POLY_Q_PACKEDBYTES`、`sk = pk + SEEDBYTES + (K+L)*POLY_S_PACKEDBYTES`、`sig = POLY_C_PACKEDBYTES + L*POLY_LOWBITS_PACKEDBYTES + 2 + ENCODE_MAXSIZE`。
- 三个参数集的 `n, q, (k,ℓ), τ, d, B″` 均符合表 2。
- 双峰结构存在且正确：密钥生成实际求逆 `s0`，并构造 `A0 = -s0^{-1}(A1 s1 + e1 - ((q+1)/2)α)`；已实现秘密拒绝测试 `N(s) > γ²n`（`sign.c`，通过 `fft.c` 的 FFT 计算 `squared_singular_value >= GAMMA*GAMMA*N`）。
- Sign 的三个拒绝谓词与算法 7 步骤 12 按 1:1 对应，`b` 的第 0 位携带双峰符号，第 1 位携带 `b'`，符合 `expandY` 输出 `(y, b, b')`。该字节由 `seed ‖ ni` 派生，其中 nonce `ni` 被下一次调用用于首个掩码多项式（`polyfix.c:256,288-299`，重试位于 `sign.c:169`），故拒绝后其位就是下一个 `y1[0]` 的系数 0–7 的符号位（sign-08-5）。提示安全中止（步骤 9）存在。
- 签名与验证的转录绑定一致：双方均为 `mu` 吸收 `pk ‖ M`（签名者传入 `sk`，其前 `CRYPTO_PUBLICKEYBYTES` 字节为 `pk`），随后计算 `c = poly_challenge(pack(w1), mu)`。验证者逐系数比较重算 `c1` 与传入 `c`，故无需单独检查传入挑战的重量 τ 结构。
- `unpack_sig` **确实**拒绝非零尾随填充（`packing.c:252-256`），并重新推导两个长度字段、显式检查总长度上界；即*外层*签名封装具规范唯一性，不同于 sign-01 / sign-07 已记录的同族问题。`crypto_sign_verify` 还拒绝 `siglen != CRYPTO_SIGNATUREBYTES`。rANS 解码器验证初始状态、符号范围、最终状态及消耗长度（`encoding.c:159-190`、`encoding.c:260-288`）。

**差异 (a)：真实偏离，`ez` / LowBits 编码不具规范唯一性（DARTS128、DARTS256；SUF/可塑性）。** `poly_pack_lowbits`（`poly.c:626`）将每组 8 个系数打包为 24（或 32）位 `x2` 加一个 **17 进制数字串** `base17_val = Σ x1[j]·17^(7-j)`，后者写入 **33 位**字段。有效值 `< 17^8 = 6 975 757 441`，字段却容纳 `< 2^33 = 8 589 934 592`，每块留下 `1 614 177 151` 个未使用码点。`poly_unpack_lowbits`（`poly.c:768` 读取 33 位，`poly.c:784` 用 `% 17` /
`/= 17` 提取数字）**没有范围检查**，丢弃的最终商使 `v` 与 `v + 17^8` 解码为*相同*的 `x1[0..7]`，从而系数相同。因此，对任何有效签名，满足 `base17_val < 2^33 - 17^8` 的任意 57 位（或 65 位）块都可替换为 `base17_val + 17^8`，得到**不同字节串，却解码出相同 `z1`**，复现相同 `w1~`、`c`，并被 `crypto_sign_verify` 接受。每个签名包含 `L·n/8` = 128（128 位参数集）、192（256 位参数集）个此类块，约四分之一满足条件，故几乎所有签名均可塑。这破坏规范 §3.3.3 明确新增的 SUF-CMA 属性。DARTS512 **不受**影响：其 LowBits 打包是普通字节映射 `r[i] = coeff + 128`（`poly.c:726-731`），为双射。已记录为 sign-08-6；`sign-08/security_findings.md` 将 `signature-encoding-malleability` 列为 `not_found`，但该框架仅尝试随机位变异、截断与扩展，无法命中这种结构化转换。没有 `sign-08/review-o48.md`。

**差异 (b)：表 2 与 `params.h` 的数值不一致（从表面到轻微影响）。** DARTS256：`GAMMA 62.08` 对规范 `62.02`；`B0 18429.40` 对规范 `18429.83`；`B 18906.24` 对规范 `18906.23`。DARTS512：`B0 73426.15` 对规范 `73426.13`。256 位参数集的 `B0` 差距（0.43）大于舍入误差，略微改变拒绝区域，从而使输出分布偏离所分析的 `M_reject`；其余是末位舍入。归类为规范/实现转录不一致，本身不构成安全性破坏。

**未验证（限定时间内）。** 未对照参考文献 [21]、[8] 的均匀性/精度要求检查 `expandY` 超球体采样器（`sampler.c`/`polyfix.c`/`fixpoint.c`）；未对照声称的符号分布检查 `precomputations_rANS` 中的 rANS 频率表；未独立重算不完全 NTT 常量（`ROOT_OF_UNITY 667 / 1092`）及 `N(s)` FFT 计算。未为表 3 重跑估算器。
