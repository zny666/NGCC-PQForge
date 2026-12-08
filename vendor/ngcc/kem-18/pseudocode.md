# kem-18 LoongKEM：算法概述

[English](pseudocode-en.md)

基于**半结构化 LWE（SLWE）**问题的格 KEM：公开矩阵 `A = [[A1,A2],[A3,A4]]` 的 `A1,A2,A3` 为分块**负循环**结构（即 `Rq = Zq[X]/(X^N+1)` 的元素），而 `A4` 是完全通用、非结构化的 `Zq` 矩阵，有意处于 Kyber（完全模结构）和 FrodoKEM（非结构化）之间。IND-CPA PKE（Loong.PKE）经带隐式拒绝的 Fujisaki–Okamoto 变换提升为 IND-CCA2 KEM。消息是 `N×N` 位*矩阵*，解密以 NTRU 式奇偶性（`(2·(V−W) mod± q) mod 2`）恢复消息，而非通常的 `q/4` 舍入。

规范：`kem-18-spec.pdf`（33 页），§2.2–§2.4（算法 19–24，表 2）。

## 参数

| 参数 | Loong128 | Loong256 | Loong384 | Loong512 | 含义 |
|---|---|---|---|---|---|
| λ | 128 | 256 | 384 | 512 | 声明的经典安全位数；亦为 \|ss\| = λ/8 |
| q | 8191 | 8191 | 8191 | 8191 | 梅森素数 2^13−1，`dq = 13` |
| N | 12 | 16 | 20 | 24 | `X^N+1` 的次数；明文为 `N×N` 位矩阵 |
| (k1, k2) | (48, 4) | (64, 6) | (72, 8) | (80, 10) | 结构化 / 非结构化块数 |
| η | 5 | 4 | 3 | 2 | 中心二项分布参数 ψ_η |
| (db, du, dv) | (10,10,4) | (10,10,10) | (11,11,6) | (11,11,4) | 公钥 / 密文压缩宽度 |
| dη | 4 | 4 | 4 | 4 | 每秘密系数位数（算法 17/18） |
| δ | 2^−141 | 2^−161 | 2^−190 | 2^−260 | 声明的解封装失败概率 |
| 声称的安全性 | 128 | 256 | 384 | 512 | 位数（规范表 2，§2.4） |

大小（字节），规范与实际构建参考库对比。规范给出公式而非大小表（§2.3）：`pksize = (λ + k1·N·db + k2·N²·db)/8 + 16`，`ctxsize = (k1·N·du + k2·N²·du + N²·dv)/8`，`sksize = (k1+k2)N/2 + pksize + |H(pk)| + λ/8 + 16`（其中 `|H(pk)| = 32`）。

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| Loong128 | 1472 | 1472 | 1848 | 1848 | 1512 | 1512 | 16 | 是 |
| Loong256 | 3248 | 3248 | 3888 | 3888 | 3520 | 3520 | 32 | 是 |
| Loong384 | 6444 | 6444 | 7340 | 7340 | 6680 | 6680 | 48 | 是 |
| Loong512 | 10640 | 10640 | 11832 | 11832 | 10848 | 10848 | 64 | 是 |

全部四个实例通过 KAT（RESULTS.md）。

## 伪代码

### PKE.KeyGen：规范算法 19
```
seed          <- RNG()                              # λ/8+16 bytes
(ρ, σ, γ)     <- XOF(seed)
A1<-SamplePolyMat(XOF(ρ), k1,k1);  A2<-SamplePolyMat(.., k1,k2)
A3<-SamplePolyMat(.., k2,k1);      A4<-SampleMat(.., k2N, k2N)   # unstructured
s1 <- SampleNoisePolyVec(XOF(σ), k1);  s2 <- SampleNoisePolyVec(.., k2)
S2 <- PolysToBlockMat(s2, k2, 1)
e1 <- SampleNoisePolyVec(XOF(γ), k1);  E2 <- SampleNoiseMat(.., k2N, N)
b1 <- A1 s1 + A2 s2 + e1                                     # in Rq^k1
B2 <- PolysToBlockMat(A3 s1, k2,1) + A4 S2 + E2              # in Zq^{k2N x N}
b  <- Compress(b1, 2^(dq-db));   B <- Compress(B2, 2^(dq-db))
pk <- ρ || EncodePolyVec(b,k1,db) || EncodeMat(B,k2N,N,db)
sk <- EncodeNoisePolyVec(s1,k1,dη) || EncodeNoisePolyVec(s2,k2,dη)
```

### PKE.Encrypt(pk, M, γ=(γ1,γ2,γ3))：规范算法 20
```
regenerate A1..A4 from ρ = pk[0:λ/8+16];  b1,B2 <- Decompress(decode(pk))
(r1,r2) <- SampleNoisePolyVec(XOF(γ1));  R2 <- PolysToBlockMat(r2^T, 1, k2)
(e3,E4) <- SampleNoisePolyVec/Mat(XOF(γ2));   E5 <- SampleNoiseMat(XOF(γ3), N,N)
u' <- r1^T A1 + r2^T A3 + e3
U' <- PolysToBlockMat(r1^T A2, 1,k2) + R2 A4 + E4
V' <- PolyToMat(r1^T b1) + R2 B2 + E5 + ((q+1)/2)·M           # Δ = 2^-1 mod q
c  <- EncodePolyVec(Compress(u',2^(dq-du)),k1,du)
   || EncodeMat(Compress(U',2^(dq-du)),N,k2N,du)
   || EncodeMat(Compress(V',2^(dq-dv)),N,N,dv)
```

### PKE.Decrypt(sk, c)：规范算法 21
```
u',U',V' <- Decompress(decode(c));   (s1,s2) <- DecodeNoisePolyVec(sk)
W <- PolyToMat(u'^T s1) + U' S2
M <- (2·(V' - W) mod± q) mod 2            # NTRU-style parity recovery
```

### KEM.KeyGen / Encaps / Decaps：规范算法 22、23、24
```
KeyGen:  salt <- RNG();  (pk,sk') <- PKE.KeyGen();  sk <- sk' || pk || H(pk) || salt

Encaps:  M <- RNG()                       # N*N random bits
         (K, γ) <- G(M || H(pk))
         c <- PKE.Encrypt(pk, M, γ);  return (K, c)

Decaps:  (sk', pk, h, salt) <- sk
         M'      <- PKE.Decrypt(sk', c)
         (K',γ') <- G(M' || h)
         Kbar    <- H(salt || c)
         c'      <- PKE.Encrypt(pk, M', γ')
         if c != c':  K' <- Kbar            # implicit rejection
         return K'
```

散列/XOF 结构：规范仅声明 LoongKEM“需要伪随机函数 RNG、散列函数 H 和 G、可扩展输出函数 XOF”（§2.1，第 14 页），**从未指定具体原语**。实现实例化 `H = sm3hash`（32 字节输出），`G` 与 `XOF` 均为 `auxfunc.c` 中 ICCS 的 `pseudoXOF()`。

## 实现与规范的对照

已检查：`src/Loong128..512/params.h`（常量）、`KEM_Loong.c`（FO 封装层及 `indcpa_keypair/encrypt/decrypt`）、`poly.c`（采样、压缩、编码）。四个级别均抽查常量 `N, K1, K2, Q, ETA, DB, DU, DV, DELTA` 及派生长度宏，全部匹配表 2（`src/Loong128/params.h:5-35` 等；`DELTA 4096 = (Q+1)/2 = 2^-1 mod 8191`）。规范全部大小公式精确复现实测字节长度（上表）。Compress/Decompress（`poly.c:474-485`）采用规范的移位形式，包括 `min(·, q−1)` 截断；`Encode/DecodeNoisePolyVec` 按规定使用 `dη = 4`。

**差异 1（实质偏差，与安全相关）。** `src/Loong*/KEM_Loong.c:297-305` 的隐式拒绝选择器不是布尔掩码：

```c
unsigned char fail = 0;
for (i = 0; i < CIPHERTEXT_BYTES; i++) fail |= ct[i] ^ salt_ct[i+SEED_BYTES];
fail = (unsigned char)(-fail);                       /* line 302 */
for (i = 0; i < SHARED_KEY_BYTES; i++) ss[i] ^= fail & (kbar[i]^ss[i]);
```

`fail` 是密文字节差异的 OR，因此不匹配时为任意非零字节，`-fail` 为 `256-fail`，**仅在 `fail == 1` 时**等于 `0xFF`。其他所有值的掩码均含零位，在这些位位置，返回的共享秘密保留 `K'`，即从受攻击者影响的解密 `M'` 派生的候选密钥，而非 `Kbar`。规范算法 24 第 7 行要求将*整个* `K'` 替换为 `K̄`。这与 `kem-18/security_findings.md` 中已记录的 IND-CCA 区分器一致（“非布尔拒绝掩码 ... 保留已知候选密钥位位置”）。惯用修复为 `fail = -(unsigned char)(fail != 0)` 或通常的 `verify`/`cmov` 组合。四个实例中完全相同。

**差异 2（实质偏差，密码学中性）。** `sample_vector`（`poly.c:114-126`）以大端序组装拒绝采样字：`x = buf[i+1] | (buf[i] << 8)`；规范算法 7 第 3 行则规定 `x = bytes[i] + 2^8·bytes[i+1]`（小端序）。输入为 XOF 输出，因此分布不变，但 KAT 不再对应书面规范。

**差异 3（实质偏差，潜在内存缺陷）。** 同一循环将 `i` 界定为 `4*len`，所有调用者却只传入 `3*len` 字节缓冲区（`KEM_Loong.c:70,121`），因此拒绝足够多的 XOF 块会导致越界读取。规范算法 7 将循环限制为 `3t`。实际不可达（每次抽取拒绝概率为 2^−13），但保护条件错误。

**差异 4（有意的等价优化）。** 规范算法 19 从 `RNG()` 抽取一个 `seed`，通过 `XOF` 展开为 `(ρ,σ,γ)`；实现从 `drng_algorithm` 直接抽取全部 `3·SEED_BYTES`（`KEM_Loong.c:64`），跳过展开。分布等价。

**差异 5（实质偏差）。** 规范算法 24 第 4 行对收到的密文计算 `K̄ = H(salt‖c)`。`kem_dec` 将重新加密的 `c′` 写入 `salt_ct+SEED_BYTES`（`KEM_Loong.c:289`），从该缓冲区派生 `kbar`（`:295`），因此拒绝密钥是对 `salt‖c′` 计算的；收到的 `ct` 仅进入 `:298-300` 的比较。归为 `kem-18-4`。

**规范歧义。** 文档从未实例化 `H`、`G`、`XOF`（§2.1 第 14 页），因此无法按规范检查 `H(pk)` 使用 SM3、`G` 及 `K̄ = H(salt‖c)` 使用 `pseudoXOF` 的选择。注意算法 24 同写为 `H` 的两个角色，实现采用*不同*原语。

## 可约环安全性检查

§5.3 的估计称“暂时忽略”LoongKEM 的代数结构，对三个参数集而言这并不保守。在整数上，`X^12+1`、`X^20+1`、`X^24+1` 分裂为次数分别为 `(4,8)`、`(4,16)`、`(8,16)` 的因子。因子结式分别为 81、625、6561，因此模 8191 下为单位。将纯环公开方程 `b1=A1*s1+A2*s2+e1` 模任一因子约减，得到更小的公开 SLWE 实例；两个商秘密通过 CRT 唯一确定原秘密。

弱商折叠 3、5、3 个独立 CBD 系数。当前 MATZOV BDD 估计为 73.06、103.34、203.74 位。互补商中每个边缘分布折叠两个系数，但成对坐标共享一个源系数，相关性幅度为 `1/2`。忽略相关性得到 128.59、365.51、399.31 位。因此代数关系及投影成本的大幅下降已确认，而完整恢复仍为线索，等待考虑协方差的攻击检查。参见 `reproduce_reducible_ring.py` 及发现 `kem-18-2`。

**未验证。** 未重新计算解密失败率推导（§2.2.3）。
