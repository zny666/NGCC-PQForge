# kem-23 Mito：算法概述

[English](pseudocode-en.md)

HQC 系列的基于编码的 KEM：IND-CPA PKE 的安全性依赖 2^ℓ-adic 代数上的**准二进制综合译码（QDSD）**问题（`Adic(h)` 是向量序列的 2^ℓ-adic 矩阵；乘积是基环 `R_0 = F_2[x]/(x^n − 1)` 上以递归 Karatsuba 计算的多项式乘积）。消息通过级联的 **Reed–Solomon ∘ 重复 Reed–Muller RM(1,7)** 码保护；KEM 是带盐并使用**隐式拒绝**的 FO 变换。

规范：`kem-23-spec.pdf`（56 页），§3“算法规范”（算法 5–10，第 26–31 页）；参数表 3.5–3.8（第 32–33 页）；DFR 分析 §4.2；IND-CCA §4.3.2。

## 参数

代码中的 `PARAM_L` 为 `2^ℓ`，不是 ℓ。下列常量来自 `parameters.h`，已对全部三个系列的 λ = 128 与规范表格核对，并抽查 256/512。

| 参数 | Mito1-128 | Mito1-256 | Mito1-512 | Mito1-E-128 | Mito1-E-256 | Mito1-E-512 | Mito2-E-128 | Mito2-E-256 | Mito2-E-512 | 含义 |
|---|---|---|---|---|---|---|---|---|---|---|
| ℓ（2^ℓ = PARAM_L） | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | adic 数 |
| n | 15373 | 33827 | 106261 | 14621 | 32261 | 102437 | 10253 | 21523 | 65293 | 基环维度 |
| n′ = N_out·n_in | 15360 | 33792 | 106240 | 14592 | 32256 | 102400 | 10240 | 21504 | 65280 | 级联码长度 |
| n_in | 384 | 384 | 640 | 384 | 384 | 640 | 256 | 256 | 384 | 重复 RM(1,7) 长度 |
| N_out | 40 | 88 | 166 | 38 | 84 | 160 | 40 | 84 | 170 | RS 长度 |
| k = K_out（字节） | 16 | 32 | 64 | 16 | 32 | 64 | 16 | 32 | 64 | 消息长度 = λ/8 |
| (w_x, w_y) | 44,41,47,40 | 65,63,72,69 | 127,126,143,131 | 44,41,47,40 | 69,64,72,64 | 128,123,140,136 | (w1) 25,25,22,21 | 38,38,33,33 | 72,72,66,62 | 密钥重量 |
| (w_r, w_t) | 42,45,44,45 | 63,66,71,74 | 123,134,137,138 | 42,45,44,45 | 63,73,66,72 | 126,129,136,141 | (w2) 22,23,25,25 | 34,34,38,38 | 65,66,70,73 | 加密重量 |
| w_e | 85 | 133 | 262 | 86 | 132 | 261 | 39 | 68 | 135 | 错误重量 |
| E（擦除开关） | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 规范参数 |
| 声称的 DFR（log2） | −173.34 | −272.79 | −516.22 | −167.99 | −265.48 | −517.00 | −181.39 | −269.97 | −547.37 | 规范表 3.5–3.7 |
| 声称的安全性 λ / λ_Q | 128/80 | 256/128 | 512/256 | 128/80 | 256/128 | 512/256 | 128/80 | 256/128 | 512/256 | 比特 |

所有实例均为 λ_seed = 64 字节、λ_salt = 32 字节、共享秘密 = 64 字节。

大小（字节），规范表 3.8 与构建后的参考库（实测）对比：

| 实例 | ek 规范值 | pk 实现值 | dk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| Mito1-128 | 3908 | 3908 | 4052 | 4052 | 5796 | 5796 | 64 | 是 |
| Mito1-256 | 8522 | 8522 | 8682 | 8682 | 12714 | 12714 | 64 | 是 |
| Mito1-512 | 26630 | 26630 | 26822 | 26822 | 39878 | 39878 | 64 | 是 |
| Mito1-E-128 | 3720 | 3720 | 3864 | 3864 | 5512 | 5512 | 64 | 是 |
| Mito1-E-256 | 8130 | 8130 | 8290 | 8290 | 12130 | 12130 | 64 | 是 |
| Mito1-E-512 | 25674 | 25674 | 25866 | 25866 | 38442 | 38442 | 64 | 是 |
| Mito2-E-128 | 5192 | 5192 | 5336 | 5336 | 6440 | 6440 | 64 | 是 |
| Mito2-E-256 | 10828 | 10828 | 10988 | 10988 | 13484 | 13484 | 64 | 是 |
| Mito2-E-512 | 32712 | 32712 | 32904 | 32904 | 40840 | 40840 | 64 | 是 |

全部九个 KAT 均重现（通过 ×9）。

## 伪代码

### PKE.KeyGen（规范算法 5）/ KEM.KeyGen（算法 8）
```
PKE.KeyGen(seed_PKE):
 1  (seed_sk, seed_pk) <- H_seed(seed_PKE)                 # 2*lambda_seed bytes
 2  state_sk <- XOFInit(seed_sk)
 3-7  for i in 0..2^l-1: y_i <- SampleDisWt(state_sk, w_y[i])
 8-12 for i in 0..2^l-1: x_i <- SampleDisWt(state_sk, w_x[i])
13    state_pk <- XOFInit(seed_pk)
14-16 for i in 0..2^l-1: h_i <- SampleUnif(state_pk)
17    s <- x + y * Adic(h)
18-19 sk <- seed_sk ;  pk <- (seed_pk, s)

KEM.KeyGen():
 2  seed_KEM <- $ B^{lambda_seed}
 3-5 state <- XOFInit(seed_KEM); seed_PKE <- XOFBytes(state); sigma <- XOFBytes(state)
 6  (pk, sk) <- PKE.KeyGen(seed_PKE)
 7-8 ek <- pk ;  dk <- (ek, sk, sigma)
```

### PKE.Encrypt（算法 6）/ KEM.Encaps（算法 9）
```
PKE.Encrypt(pk=(seed_pk,s), m, theta):
 2-5  h_i <- SampleUnif(XOFInit(seed_pk))          # regenerate h
 6    state_theta <- XOFInit(theta)
 7-11 r_i <- SampleDisWt(state_theta, w_r[i])
12-16 t_i <- SampleDisWt(state_theta, w_t[i])
17-18 e   <- SampleDisWt(state_theta, w_e)
19    u <- r + t * Adic(h)
20    v <- Encode(m) + Trun( e + Pr(s * Adic(t)) )
21    c <- (u, v)

KEM.Encaps(ek):
 1-2 m <- $ B^k ;  salt <- $ B^{lambda_salt}
 3   (K, theta) <- H_gen( H_comp(ek) || m || salt )
 4   c  <- PKE.Encrypt(ek, m, theta)
 5   ct <- (c, salt);  return (K, ct)
```

### PKE.Decrypt（算法 7）/ KEM.Decaps（算法 10）
```
PKE.Decrypt(sk=seed_sk, c=(u,v)):
 3-8  regenerate y from XOFInit(seed_sk) with weights w_y
 9    m <- Decode( E,  v - Trun( Pr(u * Adic(y)) ) )

KEM.Decaps(dk=(ek,sk,sigma), ct=(c,salt)):
 3  m'       <- PKE.Decrypt(sk, c)                       # may be _|_
 4  (K',th') <- H_gen( H_comp(ek) || m' || salt )
 5  c'       <- PKE.Encrypt(ek, m', th')
 6  Kbar     <- H_gen( H_comp(ek) || sigma || ct )
 7-8 if m' = _|_ or c' != c:  K' <- Kbar                 # constant time
 9  return K'
```

### 解码步骤（正确性 / DFR 边界）
```
Decode(E, w):                       # w = noisy concatenated codeword, n' bits
  for each of the N_out inner blocks:
      expand_and_sum the MULTIPLICITY = n_in/128 copies
      Hadamard transform of the RM(1,7) block; find the two best peaks
      byte_i <- peak[0]
      if E = 1: if dist(peak[1]) - dist(peak[0]) <= alpha, mark block i as ERASED
  RS decode the N_out bytes over GF(2^8), g(x) of degree PARAM_G-1 = 2*delta:
      syndromes -> Berlekamp-Massey ELP -> roots (additive FFT) -> Forney values
  E = 0 : succeeds while  sigma <= delta = floor((N_out - K_out)/2)
  E = 1 : spec Thm 4.2.2 -- succeeds while  2*sigma + t <= N_out - K_out
```
哈希采用官方 ICCS `pseudohash`（基于 SM3）：H_seed = `hash_i`（1024 位）、H_comp = `hash_h`（512 位）、H_gen = `hash_g`（1024 位）、H_mask = `hash_j`（512 位）。XOF 为官方 DRNG 的“展开种子”模式（`init_random_number` / `get_random_number`）。

## 实现与规范的对照

构建目录：`Implementations/Reference_Implementation/Mito-*`，全部九个目录。每个实例的 `parameters.h` 不同。其他 `.c`/`.h` 文件在九个实例中逐字节一致，仅三个文件中 Mito-1-128 与其他八个不同：`KAT_KEM.c` 和 `KEM_AlgorithmInstance.c` 末尾多一个换行，`symmetric.h` 多一条 `#include "parameters.h"`（通过 `md5sum` 验证）。这三处差异均不改变代码，因此一次代码审查覆盖全部九个。`Optimized_Implementation/` 在全部九个实例中与 `Reference_Implementation/` 逐字节一致（`diff -rq`）。

一致之处：

- 所有抽查参数常量均与规范表完全一致：Mito1-128/256/512、Mito1-E-128 和 Mito2-E-128/256 的 `PARAM_N`、`PARAM_N1`（= N_out）、`PARAM_N2`（= n_in）、`PARAM_OMEGA`、`PARAM_OMEGA_R`、`PARAM_OMEGA_E`、`PARAM_L = 2^ℓ`。`PARAM_K_BYTES = lambda/8` 与 k ∈ {16,32,64} 一致。
- 大小由参数推导，而非硬编码（`parameters.h:199-201`），求值与表 3.8 完全一致。
- FO 结构存在且条件方向正确（`mito_kem.c:111-157`）：`mito_pke_decrypt` → `hash_g` → 重加密 → 对 `u`、`v`、`salt` 执行 `vect_compare` → `result -= 1` 产生 0xFF（相等）/ 0x00（不同）掩码，再执行 `ss[i] = (ss[i] & result) ^ (Kbar[i] & ~result)`。`vect_compare`（`vector.c:185-193`）严格返回 0 或 1，因此按位或累积的 `result` 始终为 0 或 1，`-1` 掩码技巧安全。条件方向正确，未反转。
- `Kbar = hash_j(H_comp(ek), sigma, ct)` 绑定包括盐在内的整个密文（`symmetric.c:117-130`），符合算法 10 第 6 行。
- `seed_kem`、`m` 和 `salt` 的随机性仅来自官方 DRNG，经 `prng_get_bytes` → `get_random_number(&drng_algorithm, …)` 获取（`symmetric.c:39-41`）。
- 加密/解密算术直接遵循算法 6/7，包括在 `Trun` *之前*加 `e`（`mito_pke.c:110-112`），以及重量数组的分割：x 使用 `&PARAM_OMEGA[0]`，y 使用 `&PARAM_OMEGA[4-PARAM_L]`（r/t 同理），重现规范的 `(w_x, w_y)` 与 `(w_r, w_t)` 顺序，并在 2^ℓ = 4 时正确退化为 `w_x = w_y = w1`。

差异：

- **(a) 偏差 — 未实现利用距离信息的擦除解码器（E = 1）。** `code.c:34-41` 为：`t = reed_muller_decode(tmp, pos, em); reed_solomon_decode(m, tmp);`。擦除数量 `t` 与擦除位置 `pos` 已被计算（`reed_muller.c:242-248`，使用 `PARAM_ALPHA` 的 `#else` 分支），然后被**丢弃**。`reed_solomon_decode`（`reed_solomon.c`）是普通 HQC 仅错误 Berlekamp–Massey 解码器，只有两个参数，签名为 `void reed_solomon_decode(uint64_t *msg, uint64_t *cdw)`，完全没有擦除输入。因此规范参数 `E = 1` 的六个实例（Mito1-E-128/256/512、Mito2-E-128/256/512）执行仅错误解码（`2σ ≤ N_out − K_out`），而其参数与声称的 DFR（2^−167.99 … 2^−547.37）在规范 §4.2.2 / 定理 4.2.2 中依据擦除界 `2σ + t ≤ N_out − K_out` 推导。因此全部六个 E 实例声称的 DFR 均不是随附代码的 DFR，而 DFR 正是 FO 变换 IND-CCA 证明所依赖的假设（规范 §4.3.2）。`Optimized_Implementation/` 同样如此。规范的 `Decode(E, ·)` 接口和参数 `E` 在源码任何位置均无对应实现。
- **(a) 偏差 — σ 为 k 字节，而非 λ_seed 字节。** 规范算法 8 第 5 行和表 3.3 均要求 `σ ∈ B^{λ_seed}` = 64 字节；`mito_kem.c:31,43` 采样 `sigma[PARAM_K_BYTES]`，在 λ = 128 时为 16 字节（256 时为 32，512 时为 64）。规范自己的大小公式 `|dk| = |ek| + 2λ_seed + k`（§3.4.2）隐含 k 字节版本，因此规范内部不一致，代码遵循大小公式。影响：隐式拒绝秘密仅有 λ 位熵，足够达到声称级别，但与算法 8 描述不符。
- **(b/c) 算法 10 第 7 行的 `m' = ⊥` 分支不可达。** `mito_pke_decrypt`（`mito_pke.c:128-151`）无条件 `return 0;`，RS 解码器从不报告失败。`crypto_kem_dec` 用该返回值初始化 `result`（`mito_kem.c:134`），因此这一项始终为 0，仅由重加密比较驱动拒绝。行为等价（解码失败产生错误的 `m'`，故 `c' ≠ c`），但没有独立的解码失败检测。
- **(c) 潜在偏移错误，目前无害。** `crypto_kem_enc` 取 `theta = K_theta + SEED_BYTES`（`mito_kem.c:90`），而 `crypto_kem_dec` 取 `theta_prime = K_theta_prime + SHARED_SECRET_BYTES`（`mito_kem.c:140`）。两者一致仅因每个实例均满足 `SEED_BYTES == SHARED_SECRET_BYTES == 64`。
- **(c) `prng_init()` 是未使用代码。** `symmetric.c:23-30` 本会通过 `init_random_number()` 重新为共用 `drng_algorithm` 设种子，`crypto_kem_keypair`/`crypto_kem_enc` 的文档注释将其声明为前置条件（`mito_kem.c:22,69`），但提交内容没有任何代码调用它；仅上述注释与 `symmetric.h:15` 的原型引用它。因此 KEM 完全依赖测试框架/调用者已为 `drng_algorithm` 设种子。在 NGCC KAT 框架下无害（框架会设种子），但遵循 doxygen 的调用者需调用未使用函数，且其指向的 `main_mito.c`（`syscall(SYS_getrandom, …)`）不在提交目录内。
- **(c) 域分离仅基于长度。** §3.1.2 声称四种哈希角色“通过域分离严格实例化”。`symmetric.c` 没有域标签：H_seed 和 H_gen 均为 `pseudohash(1024, …)`，H_comp 和 H_mask 均为 `pseudohash(512, …)`；仅通过固定而不同的输入长度区分。（512/1024 的分离*确实*在 `pseudohash` 内部实现，分别添加 `0x0200` 和 `0x0400` 前缀。）固定长度不导致实际碰撞，但声明强于代码。
- **(c)** 重加密检查将 `salt` 与其自身副本比较（`mito_kem.c:143,150`），因此该比较项不做有效检查。无害：盐已通过 `hash_g` 和 `hash_j` 绑定。

未验证：ISD 工作因子、DFR 数值本身，以及 Karatsuba `vect_mul` adic 乘积恒等式除可重现 KAT 外的正确性。
