# kem-09 CheetahKEM：算法概述

[English](pseudocode-en.md)

CheetahKEM 是一种格 KEM，在 `R_q = Z_q[X]/(X^N+1)` 上依赖 RLWE（Cheetah128，k=1）
和 MLWE（Cheetah256/384/512，k=2/3/4）。CPA 安全的
“Cheetah PKE”（类似 Kyber，但使用 NTRU 风格的 `mod 2` 译码，并通过
`Truncate` 步骤只传输 v 的 N 个系数中的 λ 个）经由带隐式拒绝的
Fujisaki–Okamoto 变换提升为 IND-CCA2 KEM。

规范：`kem-09-spec.pdf`（28 页），§2.2（PKE，算法 15–17）、§2.3（KEM，
算法 18–20）、§2.4（表 2）。正式规范为**英文**；另行交付中文
译本 `中文资料/cheetah_KEM_cn.pdf`，此次无需使用。

## 参数

表 2，§2.4。`d_q = ceil(log2 q) = 13`；`Δ = (q+1)/2 = 3841`。

| 参数 | Cheetah128 | Cheetah256 | Cheetah384 | Cheetah512 | 含义 |
|---|---|---|---|---|---|
| N | 640 | 640 | 640 | 640 | 环次数，`X^N+1` |
| k | 1 | 2 | 3 | 4 | 模秩（k=1 ⇒ RLWE） |
| q | 7681 | 7681 | 7681 | 7681 | 适合 NTT 的素数 |
| λ | 128 | 256 | 384 | 512 | 消息／共享秘密比特数 |
| η | 5 | 4 | 3 | 2 | 中心二项分布 ψ_η |
| d_b | 10 | 10 | 11 | 11 | pk 压缩 |
| d_u | 10 | 10 | 11 | 11 | ct (u) 压缩 |
| d_v | 4 | 4 | 4 | 8 | ct (v) 压缩 |
| δ（DFR） | 2^-129 | 2^-176 | 2^-189 | 2^-243 | 解封装失败 |
| 声称的安全性 | 128 | 256 | 384 | 512 | 经典比特数（规范声明） |

尺寸（字节）。规范列 = §2.3 公式 `eksize = λ/8 + kN·d_b/8 + 16`、
`dksize = kN·d_q/8 + eksize + |H(ek)| + λ/8 + 16`（|H| = 32，SM3）、
`|c| = (kN·d_u + λ·d_v)/8`、`|K| = λ/8`；实现列 = 观测到的库数值。

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| Cheetah128 | 832 | 832 | 1936 | 1936 | 864 | 864 | 16 | 是 |
| Cheetah256 | 1648 | 1648 | 3808 | 3808 | 1728 | 1728 | 32 | 是 |
| Cheetah384 | 2704 | 2704 | 5920 | 5920 | 2832 | 2832 | 48 | 是 |
| Cheetah512 | 3600 | 3600 | 7872 | 7872 | 4032 | 4032 | 64 | 是 |

## 伪代码

### KEM.KeyGen：算法 18（调用 PKE.KeyGen，算法 15）
```
PKE.KeyGen():                                        # Alg 15
  seed <- RNG();  (rho, sigma, gamma) <- XOF(seed)    # each in B^{lambda/8+16}
  Ahat <- SamplePolyMat(XOF(rho), k, k)               # already in NTT domain
  s    <- SampleNoisePolyVec(XOF(sigma), k)           # psi_eta
  e    <- SampleNoisePolyVec(XOF(gamma), k)           # psi_eta
  shat <- NTT_640(s, FORWARD)
  b    <- Compress(Ahat o shat + e, 2^{d_q - d_b})
  ek_PKE <- rho || EncodePolyVec(b, k, d_b)
  dk_PKE <- EncodePolyVec(shat, k, d_q)               # secret kept in NTT domain

KEM.KeyGen():                                        # Alg 18
  salt <- B^{lambda/8+16};  (ek_PKE, dk_PKE) <- PKE.KeyGen()
  return ek = ek_PKE,  dk = dk_PKE || ek || H(ek) || salt
```

### KEM.Encaps：算法 19（调用 PKE.Encrypt，算法 16）
```
KEM.Encaps(ek):                                      # Alg 19
  m       <- B^{lambda/8}
  (K, gamma) <- G(m || H(ek))                        # gamma = (g1,g2,g3)
  c       <- PKE.Encrypt(ek, m, gamma)
  return (K, c)

PKE.Encrypt(ek, m, gamma):                           # Alg 16
  rho <- ek[0 : lambda/8+16-1];  Ahat <- SamplePolyMat(XOF(rho), k, k)
  b   <- Decompress(DecodePolyVec(ek[lambda/8+16 : ...], k, d_b), 2^{d_q-d_b})
  r   <- SampleNoisePolyVec(XOF(g1), k)
  e1  <- SampleNoisePolyVec(XOF(g2), k)
  e2  <- SampleNoisePolyVec(XOF(g3), 1)
  rhat <- NTT_640(r, FORWARD)
  u   <- Compress(rhat o Ahat + e1, 2^{d_q - d_u})
  vt  <- Truncate(rhat o NTT(b) + e2, lambda) + Delta * m    # keep lambda coeffs
  v   <- Compress(vt, 2^{d_q - d_v})
  return c = ( EncodePolyVec(u,k,d_u) , IntegersToBytes(v,lambda,d_v) )
```

### KEM.Decaps：算法 20（调用 PKE.Decrypt，算法 17）
```
PKE.Decrypt(dk_PKE, c1, c2):                         # Alg 17
  u' <- Decompress(DecodePolyVec(c1,k,d_u), 2^{d_q-d_u})
  v' <- Decompress(BytesToIntegers(c2,lambda,d_v), 2^{d_q-d_v})
  shat <- DecodePolyVec(dk_PKE, k, d_q)
  m' <- ( 2 * ( v' - Truncate(NTT(u') o shat, lambda) )  mod^{+-} q )  mod 2
  return IntegersToBytes(m', lambda, 1)

KEM.Decaps(dk, c):                                   # Alg 20
  (dk_PKE, ek_PKE, h, salt) <- dk
  m'          <- PKE.Decrypt(dk_PKE, c)
  (K', gamma')<- G(m' || h)
  Kbar        <- H(salt || c)                        # implicit-rejection key
  c'          <- PKE.Encrypt(ek_PKE, m', gamma')     # re-encryption
  if c != c' then K' <- Kbar
  return K'
```

对称原语（§2.1，“辅助密码函数”）：规范仅
命名 PRF、H、G 和一个 XOF，未固定其具体实现。对**每个**参数集，实现实例化
H = SM3-256（`sm3hash`），G = XOF = `pseudoXOF`，即 KDF-SM3 计数器模式
展开（`auxfunc.c:482`）。

## 实现与规范的对照

已检查：`src/Cheetah128..512/{params.h,KEM_Cheetah.c,auxfunc.c}`（Makefile
构建的文件）。行号对应 Cheetah128；其他三个目录
结构相同（Cheetah256 偏移相同，Cheetah384/512 最多偏移
三行）。

一致之处：
- `kem_keygen`/`kem_enc`/`kem_dec`（`KEM_Cheetah.c:208`、`:227`、`:252`）遵循
  算法 18/19/20 的结构（偏离见下文），包括 `dk = shat || ek || SM3(ek) || salt`
  以及 `:239` 的 `(K,gamma) <- G(m || H(ek))`。
- 参数抽查（全部四个 `params.h` 中的 N、k、q、η、d_b/d_u/d_v 和由 λ 派生的
  长度）：各处均为 `N 640`、`Q 7681`、`DELTA 3841`、`QBITS 13`；
  `CHEETAH_K` 1/2/3/4 和 `ETA` 5/4/3/2 逐行对应表 2；
  `DB/DU/DV` = 10/10/4、10/10/4、11/11/4、11/11/8 对应表 2；`SEED_BYTES`
  = λ/8+16（32/48/64/80）对应规范的 `B^{λ/8+16}`。
- 全部四个 pk/sk/ct/ss 尺寸与 §2.3 公式精确一致，**未发现尺寸
  不一致**。

差异：
- **(a) 实际偏离：隐式拒绝掩码损坏。** `KEM_Cheetah.c:285-293`
  将全部密文字节差异 OR 累积至 `unsigned char fail`，随后直接以
  `fail = (unsigned char)(-fail)`（`:290`）作为
  `ss[i] ^= fail & (kbar[i]^ss[i])`（`:292`）中的选择掩码。二进制补码取负
  仅将 `fail==1` 映射至 `0xff`；例如 `fail==0x80` 得到掩码 `0x80`，因此
  *候选*密钥 K' 的七个比特保留在返回的秘密中。这是
  `security_findings.md` 中已经记录的发现 LH-KEM-09-001..004
  （已确认的 IND-CCA 区分器，全部四个实例）。
- **此处不存在 FO 顺序问题（kem-01 的缺陷）。** 候选密钥在
  `:279-281` 写入输出缓冲区，但选择发生在重加密比较循环（`:285-288`）*之后*，
  通过 `:291-293` 的无分支 cmov 写入输出 `ss`。
  因此拒绝分支可达且无分支；错误仅在掩码值，而非控制流。
- **(a) 实际偏离：回退值未绑定收到的密文。**
  算法 20 第 4 行规定 `Kbar <- H(salt || c)`。实现从*重加密*
  得到的 `c'` 构造 `salt_ct = salt || c'`（`:277`、`:283`），从未
  哈希收到的 `ct`。当 `c == c'` 时无害，但拒绝时
  回退值从 `c'` 而非 `c` 派生，不属于已证明的
  变换。已在 `report.md` 登记为 kem-09-4。
- **(a/c) `Kbar` 使用 G，而非 H。** `:283` 调用 `pseudoXOF`（XOF/G），
  而非 `sm3hash`（H），且没有域分离符将其与
  `:271` 的 `(K,gamma)` 调用区分。两者均基于 SM3，但没有遵循规范
  算法 20 的 H/G 分离。
- **(a) 实际偏离：KeyGen 种子展开。** 算法 15 第 1–2 行抽取一个
  `seed` 并设置 `(rho, sigma, gamma) <- XOF(seed)`；`indcpa_keypair` 直接从 RNG
  抽取全部 `3*SEED_BYTES`（`:65`）。
- **(b) 对称安全强度差距。** 全部四个 `params.h` 的 `HASH_BYTES` 均为 32，
  因此即使 Cheetah384/512 声明的经典级别为 384/512 比特，
  `h = H(ek)` 也只有 256 比特。规范抽象地写作 `|H(ek)|`，这是
  实现以较低值解决的歧义。
- **(b) 规范不一致。** 算法 19 将 `m` 作为*输入*，但又在
  第 1 行重新采样 `m <- B^{λ/8}`。实现在内部采样 `m`
  （`:237`），与第 1 行一致。

此处未验证：未逐系数追踪 `poly.c`/`ntt.c`/`mod.c` 内部的
NTT/`Compress`/`Truncate`/`SamplePolyMat` 并对照
算法 1–14，也未进行 DFR 测量或独立格估计。
