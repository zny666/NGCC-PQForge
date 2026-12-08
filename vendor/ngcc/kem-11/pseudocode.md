# kem-11 COMPASS-KEM：算法概述

[English](pseudocode-en.md)

基于**模舍入学习问题**（MLWR）的模格 KEM，另采用作者为修复 SABER 证明而引入的非标准“有偏 MLWR”变体。其 IND-CPA PKE（COMPASS-PKE）**没有显式误差多项式**，全部噪声来自舍入/压缩算子 Comp_d；通过带隐式拒绝的 FO 变换构造 IND-CCA KEM。代码采用 ML-KEM（Kyber）参考源码树，但将误差加法注释掉。

规范：`kem-11-spec.pdf`（31 页），§2.4（PKE，算法 1–3）与 §2.5（KEM，算法 4–6）；参数见 §3.2 表 1，大小见表 2，DFR 见表 3。

## 参数

规范表 1（印刷页码第 15 页，PDF 第 18 页）。p = (q-1)/2^d，eta_s = eta_2。

| 参数 | 级别 1（128） | 级别 2（256） | 级别 3（384） | 级别 4（512） | 含义 |
|---|---|---|---|---|---|
| n | 256 | 256 | 512 | 512 | 环次数，R_q = Z_q[X]/(X^n+1) |
| q | 3329 | 3329 | 7681 | 7681 | 模数 |
| p | 832 | 832 | 1920 | 1920 | 舍入后的模数 (q-1)/2^d |
| k x l | 2x2 | 4x4 | 3x3 | 4x4 | 模秩 |
| eta_s = eta_2 | 3 | 2 | 3 | 4 | s 与 r 的 CBD 参数 |
| (d, d1, d2) | (2,2,8) | (2,2,6) | (2,2,8) | (2,2,6) | t、c1、c2 的压缩位数 |
| DFR（表 3） | 2^-189.27 | 2^-181.13 | 2^-404.51 | 2^-250.31 | 解密失败率 |
| 声称的安全性 | 128 | 256 | 384 | 512 | 位数（规范的“所需安全性”） |

大小（字节），规范表 2 与实际构建的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| COMPASS-KEM-128 | 672 | 672 | 1504 | 1504 | 768 | 768 | 32 (n/8) | 32 | 是 |
| COMPASS-KEM-256 | 1312 | 1312 | 2912 | 2912 | 1472 | 1472 | 32 (n/8) | 32 | 是 |
| COMPASS-KEM-384 | 2144 | 2144 | 4704 | 4704 | 2432 | 2432 | **64 (n/8)** | **32** | **否** |
| COMPASS-KEM-512 | 2848 | 2848 | 6240 | 6240 | 3264 | 3264 | **64 (n/8)** | **32** | **否** |

pk/sk/ct 精确到字节均一致。规范没有显式的共享秘密列；n/8 来自 §2.3.1（“H 和 J ... 产生一个 n 位（n/8 字节）输出”）及算法 6 的 `Output: K in B^{n/8}`。

## 伪代码

### COMPASS-PKE.KeyGen（规范算法 1）
```
1. iota <-$ B^{n/8}
2. (rho, sigma) <- G(iota)
3. Ahat <- ExpandA(rho)  in R_q^{k x l}      // sampled directly in NTT domain
4. s    <- Sample(beta_{eta_s}, sigma) in R^l
5. shat <- NTT(s)
6. t'   <- INTT(Ahat (*) shat)               // no error term: LWR
7. t    <- Comp_d(t')
8. pk = (rho, t);   sk = (iota, shat)
```
### COMPASS-PKE.Encrypt(pk, m, r)（规范算法 2）
```
1. Ahat <- ExpandA(rho)
2. t'   <- Decomp_d(t)
3. r    <- Sample(beta_{eta_2}, r)  in R^k
4. rhat <- NTT(r)
5. c1'  <- INTT(Ahat^T (*) rhat)
6. c2'  <- INTT(NTT(t')^T (*) rhat)
7. c2'  <- c2' + m * floor(q/2)   (mod q)    // one message bit per coefficient
8. c1 <- Comp_{d1}(c1');  c2 <- Comp_{d2}(c2');  ct = (c1, c2)
```
### COMPASS-PKE.Decrypt(sk, ct)（规范算法 3）
```
1. c1' <- Decomp_{d1}(c1);  c2' <- Decomp_{d2}(c2)
2. u <- c2' - INTT(NTT(c1')^T (*) shat)  (mod q)
3. for i in 0..n-1: m[i] <- 1 if floor(q/4) <= u[i] < floor(3q/4) else 0
```
没有解码器或失败符号：解密总返回 n 位字符串；错误明文仅由 FO 重新加密检查发现。

### COMPASS-KEM.KeyGen（规范算法 4）
```
1. (ek_PKE, dk_PKE) <- PKE.KeyGen()
2. z <-$ B^{n/8}
3. ek = ek_PKE;  dk = dk_PKE || ek || H(ek) || z
```
### COMPASS-KEM.Encaps（规范算法 5）
```
1. m <-$ B^{n/8}
2. (K, r) <- G(m || H(ek))
3. c <- PKE.Encrypt(ek, m, r)
4. return (K, c)
```
### COMPASS-KEM.Decaps（规范算法 6）
```
1. parse dk = (dk_PKE, ek_PKE, h, z)
2. m'      <- PKE.Decrypt(dk_PKE, c)
3. (K',r') <- G(m' || h)
4. Kbar    <- J(z || c)
5. c'      <- PKE.Encrypt(ek_PKE, m', r')
6. if c != c': K' <- Kbar        // implicit rejection; flag must be destroyed
7. return K'
```
散列（规范 §2.3.1）：H, J : B* -> B^{n/8}；G : B* -> B^{n/8} x B^{n/8}。实现：`H = sm3hash(256)`、`G = pseudohash(512)`（32+32 字节）、`J = rkprf`（`symmetric.h:39-55`）；ExpandA、Sample 与 `rkprf` 均调用 ICCS 的 `pseudoXOF`（`symmetric-shake.c:30,81,112`），而非 SHAKE。

## 实现与规范的对照

已检查：`src/COMPASS-KEM-{128,256,384,512}/params.h` 中的常量，以及 128 与 384 实例的 `kem.c`、`indcpa.c`、`poly.c`、`symmetric.h` 中的算法流程。

一致之处：
- 四个实例的 n、q、k、l、eta_s、eta_2、d、d1、d2 均与表 1 一致（逐个实例检查 `params.h` 中全部九个常量）。
- p 为隐含值，但一致：p = 832（10 位）时 `POLYCOMPRESSEDBYTES_D1` = 320 = 256*10/8，p = 1920（11 位）时为 704 = 512*11/8。
- 每项 pk/sk/ct 大小均精确匹配表 2（公式见 `params.h`）。
- FO 变换完整且标准：`crypto_kem_dec`（`kem.c:142`）解密，使用存储的 `h = H(ek)` 重新导出 `(K', r') = G(m' || h)`，重新加密，使用 `verify()` 比较，计算 `rkprf(z, ct)`，并通过 `cmov` 选择，符合 §2.5.3 要求的常数时间且不按拒绝标志分支。
- 消息编码使用 `(q-1)/2`，对 3329 与 7681 均等于规范的 `floor(q/2)`；解码窗口 `[(q-1)/4, (q-1)/4 + (q-1)/2)` 即规范的 `[floor(q/4), floor(3q/4))`。
- 确实没有误差多项式（`indcpa.c:265-266, 338-340, 353-354` 被注释掉），即该方案确实是 LWR 而非 LWE，与算法 1–2 一致。

差异：
- **(a) 实质偏差：512 位次数的实例只封装 256 位。** 全部四个级别的 `COMPASS_KEM_SYMBYTES`/`COMPASS_KEM_SSBYTES` 均硬编码为 32（`params.h` 末尾附近），且 `COMPASS_KEM_INDCPA_MSGBYTES = SYMBYTES`。`poly_frommsg`（`src/COMPASS-KEM-384/poly.c:332-352`）仅在前 256 个系数存入消息位，系数 256..511 显式置零（“MLWR 异构保护”）；`poly_tomsg`（`poly.c:381`）同样仅解码 256 位。规范规定 m、K、H、J 及每个 G 输出均为 n/8 字节，n = 512 时即 64 字节。因此级别 3、4 的实现使用 32 字节明文与 32 字节共享秘密，却声明 384 和 512 位安全目标。四个实例实测均为 `ss=32`，在 ABI 层面证实这一点。32 字节密钥下规范自身的 384/512 位声明是否有意义，是规范未讨论的设计问题；但代码确实未实现 §2.3.1/算法 5–6 的规定。
- **(b)/(a) sk 不含 iota。** 算法 1 步骤 9 设置 `sk = (iota, shat)`，算法 3 解析 `sk = (z, shat)`，但仅有 `COMPASS_KEM_INDCPA_SECRETKEYBYTES = POLYVECBYTES`（`params.h`），且 `pack_sk`（`indcpa.c:285`）只存储 `shat`。种子从未保留。这不影响解密（仅 shat 即已足够），表 2 的大小也已采用此假设，因此不一致来自规范正文。
- **(c) 等价/额外域分离。** `indcpa_keypair_derand`（`indcpa.c:257-259`）计算 `(rho, sigma) = G(coins || k)`，如 ML-KEM 一样，在散列前附加模秩字节。算法 1 步骤 2 只规定 `G(iota)`。不影响输出性质，但意味着独立实现若按规范编写，将无法复现 KAT。
- **(c)** `pack_pk`/`unpack_pk` 在序列化例程内应用 Comp_d / Decomp_d，而非作为独立步骤；`indcpa_enc` 中 `polyvec_ntt(&pkpv)` 后公钥保留在 NTT 域。两者均只是对规范自身计算重新排序。

随机性：`crypto_kem_keypair` 与 `crypto_kem_enc`（`kem.c:55, 120`）通过 `get_random_number(&drng_algorithm, ...)` 获取随机币，即 NGCC 的带种子 DRNG。随附的 `randombytes.c`（/dev/urandom）未链接。

未验证：未按 §2.3.2 (2.18)–(2.22) 检查 NTT 常量及 `gen_a`/`gen_at` 拒绝采样器，未重新计算表 3 的 DFR 值。
