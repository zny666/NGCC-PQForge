# kem-15 FLIT：算法概述

[English](pseudocode-en.md)

在 R_q = Z_q[X]/(X^N+1) 上的 NTRU 形态 KEM，q 是适合 NTT 的素数：公钥为 h = g·f^-1，密文为 c = Compress_d(h·r + e + ((q+1)/2)·Encode(m))，因此密钥恢复基于 NTRU，消息恢复基于 RLWE。秘密为三元分布。消息通过**重复码**（D2 / D4 格码，每位 N/n 个副本）展开，该编码在 Z_2[X]/(X^n+1) 上具有*同态*性质：解密恢复 f·m mod (X^n+1, 2)，再乘以预计算的 f 在该环中的逆 f'。IND-CCA 来自带隐式拒绝的 Kyber 式 FO 变换。

规范：`kem-15-spec.pdf`（24 页），§1.2（算法 6–7，Encode/Decode）、§1.3.1（算法 8–10，CPAPKE）、§1.3.2（算法 11–13，CCAKEM），参数见 §1.5 表 2，大小见 §4.2.4 表 11。

## 参数

规范表 2（第 12 页）。T_sigma = 三元分布，Pr[±1] = sigma。

| 参数 | Flit128 | Flit256 | Flit512 | 含义 |
|---|---|---|---|---|
| N | 512 | 1024 | 2048 | 环次数 |
| n | 256 | 256 | 512 | 消息位数（每位 N/n 个副本） |
| q | 769 | 769 | 3329 | 模数 |
| Tf | 1/8 | 5/32 | 7/16 | f 的三元分布参数 |
| Tg | 5/16 | 1/4 | 7/16 | g 的三元分布参数 |
| Tr | 1/8 | 5/32 | 7/16 | r 的三元分布参数 |
| Te | 5/16 | 1/4 | 7/16 | e 的三元分布参数 |
| d | 8 | 8 | 9 | 密文压缩位数 |
| delta（DFR） | 2^-187.5 | 2^-176.1 | 2^-195.5 | 解密失败概率 |
| 声明级别 | 128 | 256 | 512 | 比特 |

大小（字节），规范表 11（第 21 页）与实际构建的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| FLIT128 | 615 | 615 | **839** | **1351** | 512 | 512 | 32 | **否（sk）** |
| FLIT256 | 1229 | 1229 | **1581** | **2605** | 1024 | 1024 | 32 | **否（sk）** |
| FLIT512 | 3072 | 3072 | **3776** | **6336** | 2304 | 2304 | 64 | **否（sk）** |

## 伪代码

### Encode / Decode（规范算法 6–7）：重复码
```
Encode(m in {0,1}^n) -> M in R_q:          // M = m(X) * (1 + X^n + ... + X^{N-n})
  for i in 0..n-1:  M[i+jn] := m[i]  for j = 0 .. N/n - 1

Decode(c = ((q+1)/2)Encode(m) + e) -> m:
  for i in 0..n-1:
     if sum_{j=0}^{N/n-1} | c[i+jn] - (q+1)/2 |  <  (N/n)*(q-1)/4   : m[i] = 1
     else                                                            : m[i] = 0
  // spec writes the bound as (q-1)/2 for N/n = 2 and (q-1) for N/n = 4
```
引理 1：对*任意* f，f·Encode(m) = Encode(f·m mod (X^n+1,2)) mod (X^N+1,2)，因此解密后可以消去 f。引理 2 给出解码条件 sum_j |e_{i+jn} mod±q| < (N/n)·(q-1)/4。

### Flit.CPAPKE.KeyGen（规范算法 8）
```
1. z <- {0,1}^lambda ;  kappa := 0
3. repeat: f := Ternary_{Tf}(PRF(z, kappa));  kappa++
6. until f invertible in R_2 and in R_q
7. g  := Ternary_{Tg}(PRF(z, kappa))
8. f' := Inversion(f)                  // inverse of f in Z_2[X]/(X^n+1)
9-11. fhat := NTT(f); ghat := NTT(g); hhat := ghat o fhat^-1
12-13. sk := (fhat, f');  pk := hhat   // public key kept in NTT domain
```
### Flit.CPAPKE.Enc(pk = hhat, m, rho)（规范算法 9）
```
1. r := Ternary_{Tr}(PRF(rho, 0));   2. e := Ternary_{Te}(PRF(rho, 1))
3. rhat := NTT(r)
4. c1 := NTT^-1(hhat o rhat) + e + ((q+1)/2) * Encode(m)
5. c  := Compress_q(c1, d)
```
### Flit.CPAPKE.Dec(sk = (fhat, f'), c)（规范算法 10）
```
1-2. c1 := Decompress_q(c, d);  c1hat := NTT(c1)
3.   c2 := NTT^-1(fhat o c1hat)         // = gr + fe + ((q+1)/2) f*Encode(m)
4.   m' := Decode(c2)                   // = f*m mod (X^n+1, 2)
5.   m  := m' * f'  mod (X^n+1, 2)
```
PKE 层无失败符号：Decode 总返回 n 位。若对每个 i，sum_j |u_{i+jn} mod± q| < (N/n)(q-1)/4，其中 u = gr + f(e+e') + floor(fM/2)，e' 为压缩误差，则正确性成立（定理 1）；残余概率为表中的 delta。

### Flit.CCAKEM（规范算法 11–13）
```
KeyGen: rho <- {0,1}^lambda; (sk', pk) <- CPAPKE.KeyGen()
        sk := sk' || pk || H(pk) || rho

Enc(pk): m <- {0,1}^lambda;  m := H(m)        // do not send raw RNG output
         (Kbar, r) := G(m || H(pk))
         c := CPAPKE.Enc(pk, m, r)
         K := KDF(Kbar || H(c))

Dec(sk, c): m' := CPAPKE.Dec(sk, c)
            (Kbar', r') := G(m' || H(pk))
            c' := CPAPKE.Enc(pk, m', r')
            if c = c': K := KDF(Kbar' || H(c))  else  K := KDF(rho || H(c))
```
散列（实现，`symmetric.h`）：FLIT128/256 的 H = `sm3hash(256)`，G = `pseudohash(512)`；FLIT512 的 H = `pseudohash(512)`，G = `pseudohash(1024)`；PRF 与 KDF 使用 `pseudoXOF`。

## 实现与规范的对照

已检查：`src/FLIT{128,256,512}_REF/params.h` 中的常量，以及 `kem.c`、`indcpa.c`、`poly.c`、`symmetric.h` 中的流程。

一致之处：
- 三个实例的 N、q、d 及全部四个三元分布参数均匹配表 2。P* 宏为 sigma 的十进制数字：FLIT128 的 `PF 125, PG 3125, PR 125, PE 3125` = (1/8, 5/16, 1/8, 5/16)；FLIT256 的 `15625, 25, 15625, 25` = (5/32, 1/4, 5/32, 1/4)；FLIT512 全部为 `4375` = 7/16。相应采样器（`ternary_15625`、`ternary_3125`、`ternary_4375` 等）精确使用 §1.1 算法 2 及表 1 的每系数位数与阈值（5/32 使用 5 位及 5/10 阈值，5/16 使用 4 位及 5/10 阈值等），且没有分支，符合规范“不使用拒绝采样”的理由。
- n 为 `KEM_CPAPKE_MSGBYTES = SEEDBYTES` = 32/32/64 字节 = 256/256/512 位，匹配表 2 的 n 列。
- FO 变换逐行对应算法 11–13（`kem.c`），包括对原始 DRNG 输出执行 `m := H(m)`（`hash_h(buf, buf, SEEDBYTES)`）、`H(pk)` 多目标绑定、两分支均执行 `K = KDF(pre-k || H(c))`，及失败时换入 rho 的常数时间 `verify` + `cmov`。
- 密钥生成实现算法 8 第 6 行的两个可逆性测试（R_2^x 使用 `poly_inv_in_F2`，R_q^x 使用 `poly_baseinv`），采用相同的重采样及推进 nonce 结构；g 用接受的 f 之后的 nonce 采样。
- 全部随机性（`indcpa_keypair` 种子、z 值、封装种子）来自 `get_random_number(&drng_algorithm, ...)`。
- pk 与 ct 大小精确匹配表 11：`KEM_POLYBYTES` 为硬编码的紧凑 NTT 域编码（615 / 1229，利用 q = 769 与 1024 之间的间隙），或 q = 3329 时全宽的 3072；`KEM_POLYCOMPRESSEDBYTES = N*d/8` 得到 512 / 1024 / 2304。

差异：
- **(a) 规范表 11 的全部私钥大小错误，且不可能满足描述。** 实现的 `KEM_SECRETKEYBYTES = (N*Q_BITS/8 + SEEDBYTES) + KEM_POLYBYTES + 2*SEEDBYTES`（`params.h`）= 1351 / 2605 / 6336，库也报告这些值，且与规范自身对 sk 的描述一致（NTT 域未压缩 fhat、n 位 f'、pk 副本、H(pk) 及 FO 种子，算法 11 第 3 行）。按此描述，表 11 的 839 / 1581 / 3776 不可能正确：FLIT128 的公钥副本单独占 615 字节，未压缩 NTT 形式 fhat 至少需要 N*ceil(log2 q)/8 = 640，在加入 f'、H(pk) 及 rho 之前已达 1255 字节。其他两个级别同理（1229 + 1280 = 2509 > 1581；3072 + 3072 = 6144 > 3776）。规范 sk 列似乎按较早的仅种子密钥格式计算。这是该候选最有价值的发现；pk 和 ct 正确。
- **(b) 未规定共享秘密长度。** 算法 12 第 5 行仅写 K := KDF(...)。实现的 `kdf` 输出 `SEEDBYTES` 字节，即 32 / 32 / 64，与实测 ss 一致。合理但未记录。
- **(c) 等价。** `hash_h`/`hash_g` 按级别不同实例化（128/256 为 SM3-256 + pseudohash-512；512 为 pseudohash-512 + pseudohash-1024），使 H、G 输出随 lambda 缩放；§1.1 未固定实例化方式，§4.2.3 提供独立 FIPS-202 变体（SHA-256 / SHA-512 / SHAKE-256），不是此处构建的源码树；该变体代码将 H 与 G 定义为 `sha3_256` 和 `sha3_512`（`FLIT_FIPS202_REF128/symmetric.h:21-22`）。
- **(c)** 公钥在 NTT 域存储及传输（算法 8 第 13 行明确规定），因此 `indcpa_enc` 跳过前向变换；密文在标准域序列化，因为压缩截去低位，均符合 §4.2.4 的解释。

未验证：未按 §1.1 检查 `Inversion` / `NewtonInv` / `Translate` 调用链（算法 3–5），未检查 `KaratsubaMul`/NTT 层（算法 1），以及表 2 的失败概率（未运行规范自身的 `FLIT.py` 脚本）。
