# kem-35 Scloud+：算法概述

[English](pseudocode-en.md)

在 q = 2^10 的 Z_q 上使用无结构（普通、非代数）LWE，采用 FrodoKEM 形式：矩形矩阵，无环或模结构。IND-CPA PKE（Scloud+.PKE）将消息编码到 **Barnes-Wall 格码**（BW_32、BW_128 或旋转 RBW_128），而非每个系数单个位的阈值；IND-CCA2 KEM 则采用带隐式拒绝的 Fujisaki-Okamoto 变换。秘密矩阵和错误矩阵为三元矩阵，从参数 rho = 1/p 的 Bernoulli-Difference（BD）分布抽样。

规范：`kem-35-spec.pdf`（33 页），第 1.3-1.6 节（算法和参数）及 2.1-2.2 节（对称实例化与字节级采样）。

## 参数

构建的 15 个实例是 5 个安全等级 x 3 个对称算法家族（AES、SHAKE、SM3）。家族只改变用于实例化 XOF/PRF/H/G/KDF 的原语；同一等级的全部结构参数及密钥/密文大小均相同，因此表格每个等级一列。

| 参数 | 128 | 192 | 256 | 384 | 512 | 含义 |
|---|---|---|---|---|---|---|
| l_m = l_ss | 128 | 192 | 256 | 384 | 512 | 消息／共享秘密比特数 |
| q = 2^t | 2^10 | 2^10 | 2^10 | 2^10 | 2^10 | 模数（t 始终为 10） |
| (m, n) | (608,608) | (832,832) | (1184,1184) | (1664,1664) | (2400,2400) | 大 LWE 矩阵 A 为 m x n |
| (mbar, nbar) | (8,8) | (12,11) | (12,11) | (16,16) | (16,16) | 小维数 |
| rho_s | 1/4 | 1/2 | 1/6 | 1/6 | 1/12 | S、S' 的 BD 参数 |
| rho_e | 1/2 | 1/2 | 1/6 | 1/6 | 1/12 | E、E1、E2 的 BD 参数 |
| 编码格 | BW_32 | BW_128 | RBW_128 | BW_128 | RBW_128 | Barnes-Wall（RBW 为旋转版本） |
| g = 2^tau | 2^3 | 2^3 | 2^4 | 2^3 | 2^4 | 标签模数 |
| sigma | 2 | 1 | 1 | 2 | 2 | 重复次数 / 码块数 |
| h | 512 | 512 | 512 | 768 | 1024 | 哈希材料位数 |
| 声称的安全性 | 128 | 192 | 256 | 384 | 512 | 位（规范表 2；DFR < 2^-lambda） |

实现常量（`Scloudplus-<L>/kem/parameters.h`）：`scloudplus_m/n`、`scloudplus_mbar/nbar`、`scloudplus_tau`、`scloudplus_secret_bd`（= rho_s 对应的 p）、`scloudplus_error_bd`、`scloudplus_code_rep`（= sigma）、`scloudplus_bw_k`（d = 2^k：5 -> BW_32，7 -> BW/RBW_128）、`scloudplus_hash_bytes`（= h/8）。**全部五个等级均已与规范表 2 和表 3 核对，每个值都一致。**

大小（字节），规范（表 4）与构建的参考库（实测）比较：

| 实例（全部 3 个家族） | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| Scloudplus-128 | 6096 | 6096 | （公式）7440 | 7440 | 6160 | 6160 | 16 | 是 |
| Scloudplus-192 | 11456 | 11456 | 13872 | 13872 | 12645 | 12645 | 24 | 是 |
| Scloudplus-256 | 16296 | 16296 | 19680 | 19680 | 17925 | 17925 | 32 | 是 |
| Scloudplus-384 | 33296 | 33296 | 40144 | 40144 | 33600 | 33600 | 48 | 是 |
| Scloudplus-512 | 48016 | 48016 | 57872 | 57872 | 48320 | 48320 | 64 | 是 |

表 4 没有私钥列；“规范私钥”数值来自手工计算规范自身的公式 `sk = m*nbar*t/8 + n*nbar*2/8 + 16 + 2*h/8`（算法 10），在五个等级均精确复现实测大小。

## 伪代码

### 子程序（规范 §1.3）

```
gen(seedA) -> A in Z_q^{m x n}          # §1.3.2, packed10, row-at-a-time
  for row i:  raw <- XOF_family(seedA, i, L_A),  L_A = 10n/8
     AES  : AES-128-CTR under key seedA over blocks LE32(i*N_A + j) || 0^96
     SHAKE: SHAKE128(seedA || LE32(i), L_A)
     SM3  : SM3-pseudoXOF(seedA || LE32(i), L_A), output counter from 1
  parse raw as little-endian 10-bit coefficients, 4 per 5 bytes, row-major

BD(r, m, n, rho = 1/p) -> E in {-1,0,1}^{m x n}      # Algorithm 1
  b0,b1,... <- XOF_BD(r);  t <- ceil(log2 p)
  for each entry: repeat { a <- next t bits } until a < p ; x <- (a == 0)
                  repeat { b <- next t bits } until b < p ; y <- (b == 0)
                  e <- x - y
  (p = 2,4 are powers of two: rejection loop is vacuous; p = 6,12 reject)

Pack(C) = || Bit(c_ij, 10) row-major      # §1.3.4, byte aligned by construction
Packsk(S): ternary -> 2 bits (-1 -> 11, 0 -> 00, 1 -> 01), 4 per byte
```

### MsgEnc / MsgDec（规范 §1.3.5，算法 2-6，RBW 见附录 A）

```
MsgEnc(m):                                              # Algorithm 2
  split m into sigma blocks m_1..m_sigma, |m_j| = l_m/sigma
  for each j: w_j <- Label(BW_d, g = 2^tau, m_j) in Z[i]^{d/2}
  x <- (u_1,v_1,u_2,v_2,...) interleaving Re/Im per component
  x' <- x padded with zeros to length mbar*nbar
  M  <- (q/g) * x', laid out row-major into Z_q^{mbar x nbar}

Label(BW_d, g, m):                                      # Algorithm 3
  pad m to tau*d - (d/4)(k-1) bits; split into u_0..u_{d/2-1}, |u_j| = 2tau - wH(j)
  v_j <- f_{2tau - wH(j)}(u_j) in Z[i]
  for l = 1..k-1:  v <- (w_1, w_1 + phi*w_2, w_3, w_3 + phi*w_4, ...), phi = 1+i
  return [v] mod 2^tau
  (RBW_128: same, then multiply by phi — Appendix A)

MsgDec(D): invert the row-major layout, scale by g/q, run BDD, Delabel.
BDD(t, BW_d):                                           # Algorithm 6
  if d = 2: return round(t)
  split t = (t1,t2);  y1 <- BDD(t1), y2 <- BDD(t2)
  z1 <- BDD(phi^{-1}(t2 - y1)),  z2 <- BDD(phi^{-1}(t1 - y2))
  x <- (y1, y1 + phi*z1);  x' <- (y2 + phi*z2, y2)
  return whichever of x, x' is closer to t
  (Appendix B gives the exact integer versions; all arithmetic lives in 2^-t Z)
```

### KeyGen（算法 7 和 10）

```
PKE.KeyGen():
  alpha <- {0,1}^h
  (seedA, r1, r2) <- PRF(alpha)            # |seedA| = 128, |r1| = |r2| = h
  A <- gen(seedA) in Z_q^{m x n}
  S <- BD(r1, n, nbar, rho_s);  E <- BD(r2, m, nbar, rho_e)
  B <- A*S + E  mod q
  return pk = Pack(B) || seedA,  sk' = Packsk(S)

KEM.KeyGen():
  (pk, sk') <- PKE.KeyGen();  hpk <- H(pk);  z <- U({0,1}^h)
  return pk, sk = sk' || pk || hpk || z
```

### Encaps（算法 8 和 11）

```
KEM.Encaps(pk):
  m  <- U({0,1}^{l_ss})
  (r, k) <- G(m || H(pk))                  # |r| = |k| = h
  ct <- PKE.Enc(pk, m, r)
  ss <- KDF(k || ct)

PKE.Enc(pk, m, r):
  (B, seedA) <- pk;  A <- gen(seedA)
  (r1', r2') <- PRF(r)
  S'  <- BD(r1', mbar, m, rho_s)
  (E1, E2) <- BD(r2', mbar, n + nbar, rho_e)     # one continuous stream, E1 first
  M   <- MsgEnc(m)
  C1 <- S'*A + E1 mod q ;  C2 <- S'*B + E2 + M mod q
  return Pack(C1) || Pack(C2)
```

### Decaps（算法 9 和 12）

```
KEM.Decaps(sk, ct):
  (sk', pk, hpk, z) <- sk
  m'  <- PKE.Dec(sk', ct)                  # D = C2 - C1*S mod q ; m' = MsgDec(D)
  (r', k') <- G(m' || hpk)
  ct' <- PKE.Enc(pk, m', r')
  if ct = ct': ss <- KDF(k' || ct)  else  ss <- KDF(z || ct)      # implicit rejection
```

### 对称实例化（规范 §2.1，表 5-6）

```
domain separation: one fixed label byte prepended,  F:0x46  G:0x47  H:0x48  K:0x4b
AES / SHAKE family : F, G, KDF = labeled SHAKE-256
                     H = labeled SHA3-512 when h = 512, else labeled SHAKE-256
SM3 family         : F, G, KDF = labeled SM3 pseudo-XOF, H = labeled SM3 pseudo-hash
A generation       : AES-128-CTR / SHAKE-128 / SM3 pseudo-XOF
BD sampling XOF    : SHAKE-128 for levels 128, 192 ; SHAKE-256 for 256, 384, 512
                     (SM3 family: bounded SM3 pseudo-XOF at every level)
```

## 实现与规范的对照

检查范围。15 个叶目录 `Scloudplus-<L>/kem/` 仅有 `parameters.h` 和转发 API 文件；代码共享，位于 `Implementations and Test_Vectors/Implementations/_shared/`：`scloudplus_core/common/kem.c`（FO 变换）、`common/pke.c`（算法 7-9）、`common/sample.c`（算法 1 / §2.2 BD 解析）、`common/encode.c`（MsgEnc/MsgDec、Label/Delabel、BDD）、`ref/matrix_reference.c`（生成和四种矩阵乘积）、`ref/pack_reference.c`（Pack/Unpack/Packsk）、`common/hash_aes_shake.c` 和 `common/hash_sm3_portable.c` + `ref/sm3_reference.c`（F/G/H/K）、`api_pkc/KEM_AlgorithmInstance.c` 和 `api_pkc/kat_random.c`（ICCS API）。

值得说明的一致之处：

- **五个等级的每个结构参数均符合规范表 2 和表 3**（并非抽样，而是比较了全部 m、n、mbar、nbar、rho_s、rho_e、tau、sigma、d、h）。`scloudplus_secret_bd`/`error_bd` 直接保存 p = 1/rho。
- 全部 15 个实例的公钥/私钥/密文/共享秘密大小均符合规范，包括算法 10 隐含的私钥布局 `sk' || pk || H(pk) || z`。
- 随机性仅通过 `randombytes()` 获取，测试框架构建中为 `api_pkc/kat_random.c` -> `get_random_number(&drng_algorithm, ...)`，即官方播种 DRNG。只有 `alpha`（密钥生成随机量）、`z` 和 FO 消息 `m` 这三次调用，符合算法 7、10 和 11。目录中有 `common/random.c`（getrandom/urandom），但 KAT 构建未链接它。
- `common/kem.c` 的 FO 变换完整正确：G 哈希 `m || H(pk)`（包含公钥绑定），解封装用*存储的*公钥重加密，密文比较采用无分支的 `scloudplus_verify`/`scloudplus_cmov` 组合，共享秘密为 `KDF(k'||ct)` 或 `KDF(z||ct)`，其中 `ct` 始终是*收到的*密文。
- 四个域分离标签字节 0x46/0x47/0x48/0x4b 完全按规范 §2.1 存在（`common/hash_aes_shake.c:750-753`）；H 恰在 `h > 512` 时从带标签 SHA3-512 切换为带标签 SHAKE-256（`hash_aes_shake.c:802-816`），符合规范对 384 和 512 等级的要求。
- BD 采样器根据 BD 参数而非等级名选择 XOF（`common/sample.c:43-50`：当且仅当 p 属于 {6,12} 时用 SHAKE-256）；对这五组参数，恰好得到规范的“128/192 用 SHAKE-128，256/384/512 用 SHAKE-256”。这等价于规范，且重新调整等级参数后仍正确，但属于间接编码规范规则。
- BD 字节解析逐位符合规范 §2.2：p = 2 从每个位对取 `b1 - b0`（`sample.c:186-191`），p = 4 依次测试半字节的低两位和高两位（`sample.c:236-242`），p = 6/12 使用小端 3-/4 位候选，在 6,7 / 12..15 拒绝。`pke_enc` 从同一连续流依次抽取 E1 和 E2，先取完 E1（`common/pke.c:112`、`sample_e12`），符合 §2.2。
- `gen` 符合 §2.2：AES 路径以补零块使用计数器 `row * N_A + j`，并丢弃 L_A 之后的填充；SHAKE 路径为 `SHAKE128(seedA || LE32(row), L_A)`；`unpack10_x4`（`ref/matrix_reference.c:73-79`）的 10 位小端解包恰为规范 a0..a3 的公式。
- Pack10 写入时掩蔽低 10 位，解析时读取 10 位（`ref/pack_reference.c:38-41, 62-65`），因此密文和公钥编码规范：每个长度正确的字节串恰解码为一个矩阵，没有可滥用的未使用高位。

未发现偏差。两点观察均无害，也均不是偏差：

- (c，有意采用的等价实现) `pke.c:26-27` 禁用打包前的 `reduce_c1`/`reduce_c2` 处理（`SCLOUDPLUS_PKE_KEEP_REDUCE_BEFORE_PACK 0`），因为 `mat_add`/`mat_sub` 已约简，Pack10 也掩蔽低 10 位。由于 q = 2^10，uint16 算术本就精确符合模 q 运算；序列化字节不变。
- (b，规范歧义，在此无安全影响) `unpack_sk_coeff`（`ref/pack_reference.c:146-153`）对高位置位的任意 2 位值作符号扩展，因此规范 §1.3.4 从不产生的码字 10（二进制）会解码为 -2，而非被拒绝。在 KEM API 中，私钥并非攻击者提供（`kem_dec` 只检查长度），因此这是不可达的非规范接受，不是可利用问题。值得提及仅因为规范将 Unpacksk 描述为三符号字母表的精确逆。

覆盖范围。通过阅读验证：参数、FO 变换、PKE 控制流、矩阵生成、BD 采样、打包和对称实例化表。对 `common/encode.c` 的 Label/Delabel/BDD 代码进行了结构阅读（phi 和 phi^{-1} 辅助函数、`apply_bw_layers`/`undo_bw_layers` 的 k-1 层蝶形、`encode.c:481-486` 和 `503-508` 的 RBW 额外 phi 乘法、`bddbwn` 的双候选距离比较），结构符合算法 3-6 和附录 A，但**未**逐项核对附录 B 的整数舍入约定；这是本候选唯一未完整验证的步骤。全部 15 个实例复现提交 KAT（RESULTS.md：15/15 通过），强有力地证明编码器与向量自洽，但不能证明它符合附录 B。
