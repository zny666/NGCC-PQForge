# kem-13 DKEM (Ding Key Encapsulation)：算法概述

[English](pseudocode-en.md)

基于 **MLWE** 的模格 KEM。不同于 ML-KEM 的 LPR 消息加密方法，CPA 核心（DKE）是 Ding 家族的*协调*密钥交换：双方计算近似相等的环元素，响应方发布每系数 l 位的**信号** w = Sig(k_B, b)，双方通过 Rec(k, w) = (k - wL mod q) mod 2 提取每系数一位。CCA 层采用**基于标签的 FO 变换**：封装方用 DKE 共享秘密掩蔽自身随机币，并将掩码作为密文标签发送；解封装去除掩码，以确定性方式重新封装并比较，使用隐式拒绝。DKEM-128/256 的运算（NTT、CBD 采样、q = 3329、n = 256）继承自 ML-KEM；DKEM-512 使用 q = 7681、n = 512。

规范：`kem-13-spec.pdf`（64 页），§2.3–2.4（算法 10–16），信号/协调见 §2.2.1（算法 2–3），参数见 §2.5 表 1，大小见 §4 表 2。

## 参数

规范表 1（第 21 页）。

| 参数 | DKEM-128 | DKEM-256 | DKEM-512 | 含义 |
|---|---|---|---|---|
| n | 256 | 256 | 512 | 环次数 |
| q | 3329 | 3329 | 7681 | 模数 |
| k | 2 | 4 | 4 | 模秩 |
| eta | 3 | 2 | 3 | 秘密及误差的 CBD 参数 |
| l | 4 | 5 | 4 | 每系数信号位数（2^l 个区间） |
| d | 10 | 11 | 11 | u_B 的压缩位数 d_B |
| 失败概率 | 2^-132.7 | 2^-181.2 | 2^-167.0 | 协调失败率 |
| NGCC 级别 | 1 | 2 | 3 | |
| 对应的 NIST 级别 | ML-KEM-512 | ML-KEM-1024 | — | |

大小（字节），规范表 2（第 30 页）与实际构建的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| DKEM-128 | 800 | 800 | 1600 | 1600 | 800 | 800 | 32 | 32 | 是 |
| DKEM-256 | 1568 | 1568 | 3136 | 3136 | 1600 | 1600 | 32 | 32 | 是 |
| DKEM-512 | 3392 | 3392 | 6784 | 6784 | 3136 | 3136 | 64 | 64 | 是 |

所有大小均匹配，且均可用规范自身公式复现：
pk = k·n·⌈log2 q⌉/8 + n/8，sk = k·n·⌈log2 q⌉/8 + pk + n/8，
ct = k·n·d/8 + n·l/8 + n/8。

## 伪代码

### Sig(f, b)（规范算法 2）与 Rec(f, w)（算法 3）
```
Sig:  for i in 0..n-1:  w[i] = the unique w in {0..2^l-1} with f[i]-b[i] mod q in I_w
Rec:  for i in 0..n-1: ss[i] = (f[i] - w[i]*L mod q) mod 2
      I_0 = (-L/2 .. L/2],  I_w = I_0 + wL,  L = (q-1)/2^l
```
b 为每系数一个新抽取的均匀比特；引理 2.1 证明即使给定 w，提取的比特仍无偏。

### DKE.Initiate(coins)（规范算法 10）
```
1. (r, rho) <- XOF(coins; 2n)
2. Abar <- GenMatrix(rho)                      // k x k in NTT domain
3. (sA, nonce) <- SampleSecret_eta(r, 0)
4. eA          <- SampleSecret_eta(r, nonce)
5-6. sAbar = NTT(sA);  eAbar = NTT(eA)
7. uAbar = Abar o sAbar + eAbar
8. pk = ByteEncode(uAbar) || rho
9. sk = ByteEncode(sAbar)
```
### DKE.Response(pk, coins)（规范算法 11）
```
 1. (uAbar, rho) <- pk;   2. (r, b) <- coins
 3. AbarT <- GenMatrix(rho, 1)
 4-5. sB, nonce <- SampleSecret_eta(r,0);  eB <- SampleSecret_eta(r,nonce)
 6-9. sBbar = NTT(sB); uB = NTT^-1(AbarT o sBbar) + eB
10. uB' = Compress(uB, dB)
11-12. kB = NTT^-1(uAbar o sBbar)
13-15. r <- XOF(r||nonce; 2*eta*n); eB <- SampleBinomialPoly(r); kB = kB + eB
16. kB = 2 * kB                               // randomized doubling
17. w  = Sig(kB, b)
18. c  = (uB' || w)
19. ss = Rec(kB, w)
```
### DKE.DeriveSecret(c, sk)（规范算法 12）
```
1-2. (uB', w) <- c;  uB'' = Decompress(uB', dB)
3-5. kA = 2 * NTT^-1(NTT(uB'') o sAbar)
6.   ss = Rec(kA, w)
```
DKE 层没有解码器或失败符号：Rec 始终返回 n 位。当且仅当 kA - kB 的每个系数均为偶数且处于引理 3.1 的容差内时正确；否则导出的 ss 不同，触发 CCA 层重新封装检查（失败概率见上方表 1）。

### DKEM.KeyGen / Internal / Encaps / Decaps（规范算法 13–16）
```
KeyGen:   coins <-$ {0,1}^n;  (pk, sk) <- DKE.Initiate(coins)
          rej <-$ {0,1}^n;  dk = (sk || pk || rej);  ek = pk

Internal(ek, coins):
  1. rho <- last n bits of ek
  2. r   <- XOF(coins || rho; 2n)
  3. (c1, ss) <- DKE.Response(ek, r)
  4. c2 = coins XOR ss                         // tag: OTP-mask the coins
  5. ct = (c1 || c2)
  6. K  = KDF(ss; n)                           // KDF of the RAW ss, before the OTP
Encaps(pk): coins <-$ {0,1}^n; return DKEM.Internal(ek, coins)

Decaps(dk, ct):
  1-2. (sk, ek, rej) <- dk;  (c1, c2) <- ct
  3.   ss    <- DKE.DeriveSecret(c1, sk)
  4.   coins  = c2 XOR ss
  5.   (ct', K) <- DKEM.Internal(ek, coins)
  6.   Kbar   = KDF(rej || c2; n)
  7-9. if ct != ct': return Kbar   else: return K      // implicit rejection
```
散列（实现，`dke_hash.c` 中 `DKE_HASH=0`）：XOF = `pseudoXOF`；|ss| = 32 时 KDF = `sm3hash(256)`，|ss| = 64 时为 `pseudohash(512)`；GenMatrix 通过同一抽象接口采用 SHAKE128 式拒绝采样。

## 实现与规范的对照

已检查：`src/DKEM-{128,256,512}/parameters.h` 中的常量，以及 `dkecca.c`、`dkecpa.c`、`dke_utils.c`、`packing.c`、`random_sampling.c`、`KEM_AlgorithmInstance.c` 中的流程（三个实例目录附带相同源码，通过 `-DDKE_MODE=<n>` 选择）。

一致之处：
- 三种模式的 n、q、k、l（`DKE_L`）、d（`DKE_DB`）均匹配表 1（`parameters.h:75-128`）；有效 CBD 参数 `DKE_CBD_ETA`（`parameters.h:165-171`）在 DKEM-256 为 2，其他为 3，精确对应规范的 eta 列。
- 大小宏精确复现表 2：
  `DKE_PKBYTES = DKE_PACOMPRESSEDBYTES + DKE_SEEDBYTES`，
  `DKE_CTBYTES = DKE_K*DKE_N*DKE_DB/8 + DKE_L*DKE_N/8 + DKE_SSBYTES`，
  `DKE_SKBYTES = DKE_CPA_SKABYTES + DKE_PKBYTES + DKE_SSBYTES`。
- 基于标签的 FO 精确对应算法 14/16，包括“先 KDF 后一次一密”的顺序（`dkecca.c`，`DKE_CCA_enc_derand`：K = KDF(cpa_ss) 在 `cpa_ss ^= coins` *之前*计算）、拒绝密钥 `Kbar = KDF(z || tag)`、全密文 `DKE_verify` 及无分支的 `DKE_cmov` 选择。
- 随机性：`KEM_AlgorithmInstance.c` 从 `get_random_number(&drng_algorithm, ...)` 获取密钥生成随机币（SEEDBYTES + SSBYTES）及封装随机币（SEEDBYTES），即使用带种子的 NGCC DRNG。`randombytes.c` / `randombytes_sys.c`（getrandom(2)）由 `-DDKE_RANDOM=0` 排除编译且未链接。
- `DKE_poly_scale2` 实现算法 11 第 16 行的随机化加倍，`DKE_derive_ss` 先应用 apply_signal（减 wL、中心化），再模 2，即算法 3。
- Sig 遵循算法 2 第 3 行：`DKE_rand_to_poly`（`dke_utils.c:72-81`）将 b 的每一位编码为 0 或 -1，因此 `DKE_signal`（`dke_utils.c:97-105`）计算 `f[i] - b[i]` 的信号。

差异：
- **(b) 具有误导性的未使用常量。** `DKE_NOISE_A` 与 `DKE_NOISE_B`（`parameters.h:81-82, 100-101, 119-120`）在**全部三种模式均为 3**，与表 1 中 DKEM-256 的 eta = 2 相矛盾。所有 `.c` 文件均未引用它们，采样器使用正确的 `DKE_CBD_ETA`，因此这是遗留文字，而非行为偏差。值得删除，因为按规范审计 eta 的读者可能找到错误的宏。
- **(c) Initiate 中的种子顺序。** 算法 10 第 1 行写作 `(r, rho) <- XOF(coins; 2n)`。`DKE_CPA_keygen_derand`（`dkecpa.c:26-28, 36`）从 XOF 输出前半部分取 rho（矩阵种子），后半部分取 r，因此严格按算法 10 编写的实现不能复现 KAT。
- **(c)** 算法 11 第 13–14 行由 `XOF(r || nonce)` 为 `kB` 派生额外误差 `eB`；实现调用 `DKE_geterrorA(&e, coins, nonce++)`（`dkecpa.c`），通过公共 nonce 计数器到达同样的 `XOF(seed || nonce)` 构造。两者等价。
- **构建说明（已记录于 RESULTS.md）：** `KEM_AlgorithmInstance.c:19` 自行定义 `DRNG_ctx drng_algorithm;`；官方 KAT 驱动依赖 `-fcommon` 合并两个暂定定义，因此测试框架使用 `-DNGCC_NO_DRNG`。

未验证：未按 §2.2.2 算法 4–7 检查 NTT 常量（`DKE_NTT_ZETAS_LEN`、`DKE_MONT`、`DKE_QINV`、`DKE_INVNTT_F`），未按 I_w 定义检查 `DKE_getsignal`/`DKE_poly_fromsignal` 区间边界，未重新计算表 1 的失败概率。这些文件中的 AVX2 / AArch64 / Cortex-M4 路径由 `-DDKE_FORCE_SCALAR` 排除编译，未审查。
