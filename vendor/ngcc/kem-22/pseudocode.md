# kem-22 Mithril (ARCANE suite)：算法概述

[English](pseudocode-en.md)

基于*根式环*舍入学习（RR-LWR）的格 KEM，后者是在 `S_{q,n,k} = (Z_q[y]/(y^n+1))[x]/(x^k - y - 2)` 上采用迁移基的 Ring-LWR 实例。Saber 风格的 IND-CPA 舍入 PKE 经 Hofheinz–Hövelmanns–Kiltz 模块化 FO 变换转为 IND-CCA KEM，使用**隐式拒绝**变体 `U^{≠⊥}_m`（封装时的密钥派生*不以*密文为输入）。

规范：`kem-22-spec.pdf`（49 页），§4“算法描述”、算法 1；参数见表 2（第 17 页）；安全性见 §5.1。

## 参数

| 参数 | Mithril-128 | Mithril-256 | Mithril-512 | 含义 |
|---|---|---|---|---|
| n | 128 | 128 | 128 | 基环次数（`y^n+1`） |
| k | 5 | 9 | 17 | 根式扩张次数（类似模秩） |
| ℓ | 1 | 2 | 4 | 携带消息的最高次 x 系数数量（ℓn = λ） |
| ε_q（log q） | 13 | 13 | 13 | 环模数 q = 2^13 |
| ε_p（log p） | 11 | 11 | 11 | 舍入模数 p = 2^11 |
| ε_t（log t） | 3 | 3 | 8 | 密文压缩模数 t |
| D_A | U_{ε_q} | U_{ε_q} | U_{ε_q} | A 的分布（均匀 13 位） |
| D_s | U_2 | U_2 | U_2 | 秘密在 [−η, η−1] 上均匀分布，η = q/2p = 2（每系数 2 位） |
| 失败概率（log2） | −603 | −280 | −230 | 规范表 2 |
| Core-SVP 经典 / 量子 | 129 / 117 | 257 / 233 | 526 / 478 | 比特 |
| 声称的安全性 | 128 | 256 | 512 | 比特数（规范自身声明） |

大小（字节），规范（表 2）与构建后的参考库（实测）对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| Mithril-128 | 944 | 944 | 1136 | 1136 | 928 | 928 | 16 | 16 | 是 |
| Mithril-256 | 1648 | 1648 | 2000 | 2000 | 1680 | 1680 | 32 | 32 | 是 |
| Mithril-512 | 3056 | 3056 | 3728 | 3728 | 3504 | 3504 | 64 | 64 | 是 |

提交的 `Test_Vectors/KAT_KEM_Mithril-*.txt` 具有相同长度（`PK_Len = 944`、`SK_Len = 1136`、…），构建重现了这些长度（通过 ×3）。

## 伪代码

规范算法 1（第 18 页）。`[k−ℓ:k−1]` 选取环元素最高的 ℓ 个 x 系数，按 x 次数降序读取。

### PKE.KeyGen / KEM.KeyGen
```
PKE.KeyGen():
 1  seedA, seed_s  <- {0,1}^512                  # 64 bytes each
 2  A <- D_A(S_{q,n,k}; seedA)                   # uniform 13-bit
 3  s <- D_s(S_{q,n,k}; seed_s)                  # uniform in [-2,1]
 4  b = round(p/q * A*s) in S_{p,n,k}
 5  return (pk = (seedA, b), sk = s)

KEM.KeyGen():
 1  (pk_pke, sk_pke) <- PKE.KeyGen()
 2  z   <- {0,1}^{ell*n}                         # implicit-rejection fallback
 3  hpk <- F_{H_F}(pk_pke, lambda/8)
 4  return (pk = pk_pke, sk = (sk_pke, pk_pke, hpk, z))
```

### PKE.Enc / KEM.Encaps
```
PKE.Enc(pk=(seedA,b), m ; seed_s'):
 1  s' <- D_s(S_{q,n,k}; seed_s')
 2  A  <- D_A(S_{q,n,k}; seedA)
 3  b' = round(p/q * A*s')  in S_{p,n,k}
 4  v' = (b*s')[k-ell:k-1] + q/(2p)              in R_{p,n}^ell
 5  cm = floor( t/p * ((v' + (p/2)*m) mod p) )   in R_{t,n}^ell
 6  return c = (cm, b')

KEM.Encaps(pk):
 1  m   <- {0,1}^{ell*n}
 2  hpk <- F_{H_F}(pk, lambda/8)
 3  (ss, seed_s') <- G_{H_G}(hpk, m, lambda/8 + 64)
 4  c   <- PKE.Enc(pk, m; seed_s')               # deterministic
 5  return (c, ss)                               # note: c not hashed into ss
```

### PKE.Dec / KEM.Decaps
```
PKE.Dec(sk=s, c=(cm,b')):
 1  v  = (b'*s)[k-ell:k-1] in R_{p,n}^ell
 2  m' = round( 2/p * ((v - (p/t)*cm + (p/(2t) - q/(2p))) mod p) ) in R_{2,n}^ell
 3  return m'

KEM.Decaps(sk, c):
 1  m' <- PKE.Dec(sk_pke, c)
 2  (ss', seed'_s') <- G_{H_G}(hpk, m', lambda/8 + 64)
 3  c' <- PKE.Enc(pk, m'; seed'_s')
 4  ss_bar <- H_{H_H}(c, z, lambda/8)
 5  ss = (c == c') ? ss' : ss_bar                # constant time
```

### 哈希 / 域分离（规范 §4，“哈希”，第 19-20 页）
```
encode(label, outlen, X_1..X_nf) =
      "ARCANE-Mithril-v1"          (17 bytes)
   || len(label) (1 byte) || label
   || lambda  (u16 LE) || k (1 byte) || outlen (u32 LE) || nf (1 byte)
   || len(X_1) (u64 LE) || X_1 || ... || len(X_nf) (u64 LE) || X_nf
F = XOF(encode("H_F", ...)),  G = XOF(encode("H_G", ...)),  H = XOF(encode("H_H", ...))
XOF = pseudoXOF (the official ICCS SM3-based extendable output function)
```

## 实现与规范的对照

构建目录：`Implementations/Reference_Implementation/Mithril-{128,256,512}`，源码 `kem.c pke.c arith/{poly,ring,packing,uniform}.c utils/{auxfunc,drng}.c`（API 头文件为 `kem.h`；没有 `KEM_AlgorithmInstance.h`）。三个实例目录除 `parameters.h` 外逐字节一致。

- **参数常量一致。** `parameters.h` 为 128/256/512 定义 `RRLWR_N=128`、`RRLWR_K=5/9/17`、`RRLWR_PKE_ELL=1/2/4`、`LOGQ=13`、`LOGP=11`、`LOGT=3/3/8`、`LOG_ETA=1`；抽查的全部六项均与规范表 2 相符，包括 512 级别 ε_t 跃升为 8。
- **大小一致**，由公式推导而非硬编码：`PK = 64 + k·(11n/8)`、`CT = ℓ·(ε_t·n/8) + k·(11n/8)`、`SK = k·(2n/8) + PK + λ/8 + λ/8`。求值与表 2 对应列完全一致。
- **FO 变换存在且正确**（`kem.c:73-159`）。`kem_enc` 派生 `(ss ‖ seed_s') = G(hpk, m)`，`outlen = λ/8 + 64`，从不将 `ct` 哈希进 `ss`；这正是规范声称的 `U^{≠⊥}_m` 变体。`kem_dec` 重加密后以常量时间掩码选择：`ct_cmp`（`pke.c:24-31`）对字节差异按位或，返回 `0xFF`/`0x00`；`ss[i] = K[i] ^ ((K[i]^Kb[i]) & compare)`（`kem.c:150-153`），没有提前返回。条件未反转。
- **舍入偏移与算法 1 一致。** `poly_add_msg`（`pke.c:11-22`）先加 `q/(2p)`，再加 `p/2·m`，模 p 约简（Enc 第 4-5 行）；`poly_subp`（`pke.c:3-9`）恰加 `h2 = p/(2t) − q/(2p)`（Dec 第 2 行）。两处约简均为 `& (p−1)`，因 p = 2^11 而有效。参考目录不调用这两个函数（优化与附加目录在 `pke.c:106,147` 调用）。参考路径在 `arith/packing.c`：`poly_pack_ciphertext_t_from_acc_msg`（`:146`）先向累加器加 `q/(2p) = 2` 再截断；`poly_pack_message_from_acc_cm`（`:200-255`）加相同的 `h2`，ε_t = 3 时为 `+126`，ε_t = 8 时为 `+2`。
- **随机性**仅来自官方 DRNG：`kem_keygen` 中的 `seedA`、`seed_s`、`z` 和 `kem_enc` 中的 `m` 都通过 `get_random_number(&drng_algorithm, …)` 获取（`kem.c:53,54,64,91`）。没有 `/dev/urandom`，没有 `rand()`。
- **采样。** `A` 为无拒绝的 13 位均匀采样（`arith/uniform.c:9-42`）；因 q 恰为 2^13 而合法，与 `D_A = U_{ε_q}` 一致。`s`/`s'` 为 2 位均匀采样，与 `D_s = U_2`、η = q/2p = 2 一致。
- **观察 (c) — 第二种域编码。** 对 `A` 和 `s` 的展开，实现使用比 F/G/H *更短且不同*的编码（`hash_domain.h:rrlwr_domain_encode_xof`）：前缀 `"AMX1"`（4 字节）、数值标签 id（1 = 公开/A，2 = 秘密/s），而非头文件定义但从未使用的字符串标签 `XOF_A`/`XOF_S`，然后依次为 `λ`（u16 小端）、`k`、`outlen`（u16 小端）、1 字节种子长度、种子、系数索引和通道字节。规范第 20 页给出这一紧凑 `AMX1` 编码，字段及顺序相同（id 1 对应 XOF_A，id 2 对应 XOF_S）。其不同前缀与 F/G/H 实现域分离，随附 KAT 也是使用此编码生成的。
- **观察 (c) — 实例命名。** `kem.h:27` 默认 `ALGORITHM_INSTANCE "KEM_RRLWR"`，候选 Makefile 传入 `KEM_RRLWR<level>`，而提交的 KAT 文件名为 `KAT_KEM_Mithril-<level>.txt`。因此候选自己的构建输出文件名与自己提交的向量不匹配。仅属外观问题。
- **未验证：** 声称的失败概率和 Core-SVP 估计（规范 §5.1.4 附带 lattice-estimator 脚本，未重新运行），以及 `ring_mul_Awin_*` 延迟累加器算术除可重现 KAT 外的正确性。

未发现规范算法 1 与参考代码之间的偏差。
