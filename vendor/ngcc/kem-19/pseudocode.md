# kem-19 Lore：算法概述

[English](pseudocode-en.md)

LPR 框架下的 Module-LWR 式 KEM，定义在 `R_tq = Z_tq[x]/(x^n+1)` 上，声称具有两项创新：**可变模数**（`tq` 的固定基数 `q = 257`，各级别的二次幂 `t ∈ {2,4}`，可将 DFR 调至略低于 `2^-λ`）和 **CRT 压缩**（`Z_tq` 元素以剩余对 `(x_q, x_t)` 表示；舍入将一个剩余推入小集合 `S_R`，形成 LWR 式噪声）。IND-CPA `Lore.PKE` 经带隐式拒绝的 FO 变换提升为 IND-CCA2 `Lore.KEM`；明文由重复码（λ=128）或 BCH 码（λ≥256）保护，进一步降低 DFR。

规范：`kem-19-spec.pdf`（36 页），§3（算法 1–18），表 2（§5.1）。

## 参数

| 参数 | Lore-L1 | Lore-L2 | Lore-L3 | Lore-L4 | 含义 |
|---|---|---|---|---|---|
| n | 512 | 512 | 512 | 768 | 环次数 |
| κ | 128 | 256 | 384 | 512 | 消息位数 |
| k | 1 | 2 | 3 | 3 | 模秩 |
| q | 257 | 257 | 257 | 257 | 固定基模数（全部级别） |
| t | 2 | 2 | 4 | 4 | 可变模数因子；完整模数为 `tq` |
| \|S_R\| | 1 | 1 | 2 | 2 | `Z_t` 部分的舍入集合（存储位数 0/0/1/1） |
| l | 1 | 1 | 1 | 1 | `Cv` 的 `Z_q` 部分保留位数 |
| 秘密分布 | FW{1,50,·,50,1} | FW{12,140,·,140,12} | FW{60,270,·,270,60} | FW{60,420,·,420,60} | 全部 k 个多项式上 `{−2,−1,0,1,2}` 的固定权重计数 |
| ECC | REP，kvec=4 | BCH(512,256,28) | BCH(512,384,14) | BCH(768,512,25) | 加密前纠错 |
| DFR（log2） | −130.78 | −259.28 | −395.97 | −528.55 | 规范表 2 |
| 声称的安全性 | 128 | 256 | 384 | 512 | 经典位数（MATZOV 模型） |

大小（字节），规范（表 2/3）与实际构建的参考库对比。SHAKE 与 SM3 **两个**后端报告相同的四项大小。

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| Lore-L1 | 545 | 610 | 821 | 2108 | 641 | 706 | 32 | **否** |
| Lore-L2 | 1058 | 1186 | 1942 | 4518 | 1153 | 1282 | 32 | **否** |
| Lore-L3 | 1763 | 1954 | 3704 | 7736 | 1921 | 2114 | 32 | **否** |
| Lore-L4 | 2626 | 2914 | 5373 | 11432 | 2886 | 3170 | 32 | **否** |

全部 8 个实际构建实例（4 级别 × 2 后端）均通过各自 KAT 文件；两个后端附带独立且不同的 KAT 集。

## 伪代码

### CRT 压缩：规范算法 3–6
```
Compression(x_q, x_t):                   # for pk and Cu; shrinks the Z_t part
   x'_t  <- floor(x_t / 2)               # target set S_R subset of Z_t
   x''_t <- 2*x'_t mod t
   x'_q  <- x_q + (x''_t - x_t mod± t) mod q     # same epsilon added to both residues
   return (x'_q in Z_q, x'_t in Z_{t/2})

CompressionCv(x_q, x_t, l):              # for Cv; shrinks the Z_q part to l bits
   x'_q  <- floor(2^l * x_q / q + 1/2) mod 2^l
   x''_q <- floor(q/2^l * x'_q + 1/2) mod q
   x'_t  <- x_t + (x''_q - x_q mod± q) mod t
Decompression / DecompressionCv rebuild x' in Z_tq by CRT:
   x' = [ x_q * t * (t^-1 mod q) + x_t * q * (q^-1 mod t) ] mod tq
Lossless coding (Alg. 1/2): x <= 254 -> 8 bits; x in {255,256} -> 0xFF || 1 bit.
```

### PKE.KeyGen：规范算法 7
```
seed <- {0,1}^rho0 ;  (seedA, seedsk) <- Hgen(seed)
A  <- expandA(seedA)              in R_tq^{k x k}
s  <- expandS(chi, seedsk)        in R_tq^k     # fixed-weight
b_q <- A s mod q ;  b_t <- A s mod t
(b'_q, b'_t) <- Compression(b_q, b_t)
pk <- (seedA, EncodeToByte(b'_q), b'_t) ;  sk <- s
```

### PKE.Encrypt(pk, µ, seed_r)：规范算法 11（Encode 另见 8/9/10）
```
A  <- expandA(seedA)
s' <- expandS(chi, seed_r) in R_tq^k ;  e'' <- expandS(U(-t/2, t/2], seed_r) in R_tq
Cu_q <- A^T s' mod q ;  Cu_t <- A^T s' mod t
(C'u_q, C'u_t) <- Compression(Cu_q, Cu_t)
M  <- Encode(µ, n, κ, λ)          # REP (λ=128) or BCH, coefficients µ_i * tq/2
Cv_q <- b'_q^T s' + M + e'' mod q ;  Cv_t <- (2 b'_t)^T s' + M + e'' mod t
(C'v_q, C'v_t) <- CompressionCv(Cv_q, Cv_t, l)
C <- (EncodeToByte(C'u_q), C'u_t, C'v_q, C'v_t)
```

### PKE.Decrypt(sk, C)：规范算法 15（Decode 另见 12/13/14）
```
C'u_q <- DecodeFromByte(C''u_q)
res_q <- floor(q/2^l * C'v_q + 1/2) - C'u_q^T s   mod q
res_t <- C'v_t - (2 C'u_t)^T s                    mod t
res   <- [ res_q*t*(t^-1 mod q) + res_t*q*(q^-1 mod t) ] mod tq
µ'    <- Decode(res, n, κ, λ)     # REP majority vote, or BCH hard decision
```

### KEM.KeyGen / Encaps / Decaps：规范算法 16、17、18
```
KeyGen:  z <- {0,1}^256 ; (sk',pk) <- PKE.KeyGen() ; sk <- (sk', pk, H(pk), z)
Encaps:  m <- {0,1}^λ
         (Kbar, r) <- G( H(m) || H(pk) )
         c <- PKE.Encrypt(pk, m, r)
         K <- KDF( Kbar || H(c) )
Decaps:  m'         <- PKE.Decrypt(sk, c)
         (Kbar',r') <- G( H(m') || H(pk) )
         c'         <- PKE.Encrypt(pk, m', r')
         if c' == c:  K <- KDF(Kbar' || H(c'))
         else:        K <- KDF(z || H(c))          # implicit rejection
```

散列结构：规范（§3.5）列出 `Hgen`、`expandA`、`expandS`、`H`、`G`、`KDF`，各自“使用 SHAKE256/SM3 实例化”，并明确说明 SHAKE 与 SM3 都不能提供超过 256 位安全性，因此 λ = 384 和 512 时将 256 位变体用作“临时参考”。

## 两个散列后端

提交材料附带两个完整、独立的参考源码树：`.../Reference_Implementation/Lore-SHAKE/Lore-L<n>` 与 `.../Lore-SM3/Lore-L<n>`，此处构建为八个实例。仅对称层不同：

| 角色 | Lore-SHAKE | Lore-SM3 |
|---|---|---|
| `expandA` / `prf` 的 XOF（`symmetric.h`） | SHAKE128 流（`fips202.c`），速率 168 | `sm3_xof128`，速率 `SM3_XOF128_RATE`（`sm3_xof.c`） |
| `H` (`hash_h`, `kem.c:32`) | **SHA3-256** | `sm3()` |
| `G` (`hash_g`, `kem.c:46`) | SHAKE256，64 字节输出 | `sm3_kdf()`，64 字节输出 |
| `KDF` (`kem.c:138,216,230`) | SHAKE256 | `sm3_kdf()` |
| `rkprf` | `lore_shake256_rkprf` | `lore_sm3_rkprf` |

SM3 XOF 不是海绵：`sm3_xof.c` 缓存完整输入，前置单字节域标签（XOF128 为 `0x11`，XOF256 为 `0x12`），并调用计数器模式 `sm3_kdf()`。每次挤出都从头重新派生输出流（`state_squeeze`、`sm3_xof.c:57-85`），因此成本随总输出长度呈二次增长；`malloc` 失败或吸收量超过固定输入缓冲区（`state->overflow`）时，**静默输出零**而非失败。两个后端产生相同密钥/密文长度，但 KAT 值不同；两棵源码树的 `ntt.c/poly.c/polyvec.c/indcpa.c` 文本也不同。

## 实现与规范的对照

已检查：`params.h`（常量）、`kem.c`（FO 封装层）、`indcpa.c`/`pke.c`（算法 7/11/15）、`poly.c`+`polyvec.c`（Compression/CompressionCv、无损编码）、`sampler.c`（固定权重 `expandS`）、`verify.c` 及两个 `symmetric-*.c`。抽查全部四个级别的 `LORE_Q`、`LORE_N`、`LORE_KAPPA`、`LORE_K`、`LORE_T`、`LORE_L`、`LORE_R_BITS`、四个固定权重计数及 BCH `(m, τ)` 对。

- **一致项。** 全部级别的 `LORE_Q 257`、`LORE_N/KAPPA/K/T/L` 精确匹配表 2（`params.h:17-70`）。`LORE_R_BITS` 为 0,0,1,1，即规范 `S_R` 的“0、0、1、1 位”（§3.2）。固定权重常量按*每多项式*存储，缩放后得到规范总数：L1 `{1,50,50,1}×k=1`，L2 `{6,70,70,6}×2 =
  {12,140,140,12}`，L3 `{20,90,90,20}×3 = {60,270,270,60}`，L4 `{20,140,140,20}×3 = {60,420,420,60}`；全部四组匹配注释 [1]–[4]。BCH：`(M,T) = (9,28),(9,14),(10,25)` 匹配 `(512,256,28)`、`(512,384,14)`、`(768,512,25)`。FO 变换、基于 `z` 的隐式拒绝及 KDF 的 `H(c)` 绑定均按规范存在；`verify()`（`verify.c:27-36`）返回正确的 0/1，因此 `cmov` 以常数时间选择。

- **差异 1：全部大小均不同（规范歧义，非缺陷）。** 规范表 2/3 大小采用可变长度编码的*平均*成本，每 `Z_q` 系数 8.008 位（§5.1）。固定长度 API 无法做到，因此实现预留最坏情况 9 位（一字节加溢出位图）及 2 字节长度字段：`LORE_PUBLICKEYBYTES = 32 + k·n + ceil(k·n/8) + k·ceil(n·R_BITS/8) + 2`（`params.h:108`），`LORE_INDCPA_BYTES`（`params.h:116`）类似。这些精确复现全部四个级别的实测数值（例如 L1 `32+512+64+0+2 = 610`；ct `512+64+0+64+64+2 = 706`）。规范从未声明最坏大小，因此发布的带宽数字无法作为固定 API 长度达到；pk 和 ct 差距为 65–288 字节。

- **差异 2：私钥为规范数值的 2.2–2.6×（实质偏差）。** 规范 §5.1 按 `k×(2+512) + TotalHWT×2` 字节存储秘密。实现采用 `LORE_SECRETKEYBYTES = k·2 + k·HWT_TOTAL·4 + k·(2n)`（`params.h:96-99`）：每稀疏项 4 字节而非 2，`q` 部分为 `n` 个 *int16*（每系数 2 字节），而非约 `n` 字节的无损编码。KEM 密钥随后按算法 16 附加 `pk || H(pk) || z`，规范带宽统计完全遗漏这些。L1：`1434 + 610 + 32 + 32 = 2108`。此外，规范表 2 自身的私钥值（821、1942、3704、5373）也不遵循规范自身公式（L1/L2 应为 718、1636），因此文档在此内部不一致。

- **差异 3：`H` 为 SHA3-256，而非 SHAKE256（实质但轻微）。** §3.5 称 `H`、`G`、`KDF` 全部为 SHAKE256；`kem.c:32` 使用 `sha3_256`。`G` 与 `KDF` 按正文使用 SHAKE256。无安全影响，但文档未描述实际使用的函数。

- **差异 4：全部级别共享秘密均为 256 位。** `LORE_SYMBYTES` 固定为 32（`params.h:18`），因此 Lore-L3 和 Lore-L4 声明 384、512 位经典安全性，却输出经 256 位散列派生的 256 位共享秘密。规范公开承认此事（§3.5，“临时参考”），因此这是已记录的限制而非实现错误，但确实限制了这两个参数集可达到的安全性。

- 已知事项（RESULTS.md）：此候选附带经过不改变输出的修改的 `drng.c`/`auxfunc.c`。此处未重新检查。

- **未验证。** DFR 推导（定理 4.1，§4.1）、CRT-LWR → LWR 归约（§2.7）、lattice-estimator 困难性数字，以及固定权重采样器和 BCH 解码器的常数时间声明。
