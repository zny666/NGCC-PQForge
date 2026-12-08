# sign-31 TSUOV：算法概要

[English](pseudocode-en.md)

TSUOV（“张量结构 UOV”）是 Unbalanced Oil-and-Vinegar 族的哈希后签名多变量方案；安全性依赖 MQ 问题及 Oil–Vinegar（密钥恢复）问题。它统一 QR-UOV（通过特征多项式不可约的对称 Φ 在 F_{q^ℓ} 上形成分组结构）、MAYO（搅拌，此处写作含矩阵 E^{sa} 的张量）和 SNOVA：通过两次张量积将油空间从维度 o 扩展为 oℓk，并将密钥生成使用的方程数（m1）与签名使用的方程数（m2）解耦。Petzoldt 风格压缩使除 P̄_{i,3} 外的全部内容由种子表示。

规范：`sign-31-spec.pdf`（41 页），§4“算法规范”（§4.1 描述、§4.2 密钥/签名表示、§4.3 PRG/Hash、算法 1–3、§4.4 表 1）。

## 参数

| 参数 | TSUOV 128 | TSUOV 256 | TSUOV 512 | 含义 |
|---|---|---|---|---|
| λ | 128 | 256 | 512 | ICCS 安全等级（位）；种子/盐 = λ 位 |
| q | 31 | 31 | 31 | 素域阶，⌈log2 q⌉ = 5 |
| ℓ | 2 | 2 | 2 | 扩张次数，Φ = [[1,8],[8,−1]], f(x)=x²−3 |
| n | 64 | 119 | 230 | 变量（v = n − o） |
| o | 4 | 5 | 12 | 每个分组的油变量数 |
| m1 | 61 | 114 | 218 | KeyGen 使用的方程数 |
| m2 | 88 | 160 | 240 | Sign/Verify 使用的方程数 |
| k | 11 | 16 | 10 | 张量/搅拌因子（油维度 = oℓk） |
| g(z) | z⁸⁸−z²−3z−4 | z¹⁶⁰−z²−4z−6 | z²⁴⁰−z²−12z−15 | 不可约，定义 E^{sa} |

大小（字节），规范表 1 与已构建参考库对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| TSUOV_128 | 778 | 779 | 32 | 32 | 896 | 896 | pk **+1** |
| TSUOV_256 | 2170 | 2170 | 64 | 64 | 2412 | 2412 | 是 |
| TSUOV_512 | 21319 | 21319 | 128 | 128 | 2939 | 2939 | 是 |

§4.2 公式：pk = ⌈log q⌉·m1·ℓ·o(o+1)/2 + λ 位，sk = 2λ 位，sig = ⌈log q⌉·nℓk + λ 位。

## 伪代码

### Setup（§4.1）
```
Φ ∈ Mat_{ℓ×ℓ}(F_q) symmetric with irreducible char. poly; F_q[Φ] ≅ F_{q^ℓ}, image λ
v = n − o;  E^{sa} ∈ Mat_{k×k}(F_q) (s∈[m2], a∈[m1]) from z^{j+i(k-1)} mod g(z)
F*_s = Σ_a E^{sa} ⊗ F_a ,  P*_s = Σ_a E^{sa} ⊗ P_a ,  P*_s = (I_k⊗S^T) F*_s (I_k⊗S)
```

### KeyGen（规范算法 1，CompactKeyGen）
```
1  seed_sk <-$ {0,1}^λ
2  S' := PRG(seed_sk) ∈ F_{q^ℓ}^{v×o}          # S = [[I_v, S'],[0, I_o]]
3  seed_pk <-$ {0,1}^λ
4  for i = 0 .. m1-1:
5      P_{i,1} := PRG(seed_pk || 2i)            # symmetric, v×v over F_{q^ℓ}
6      P_{i,2} := PRG(seed_pk || 2i+1)          # v×o
7      P_{i,3} := (−S'^T P_{i,1} + P_{i,2}^T) S' + S'^T P_{i,2}    # o×o, symmetric
8  cpk = seed_pk || Pack_{⌈log q⌉}({P_{i,3}})   # upper triangle only
9  csk = seed_sk || seed_pk
```

### Sign（规范算法 2）
```
 1  µ = Expand_µ(seed_pk || M)                       # pseudohash(512, ·)
 2  S' = PRG(seed_sk)
 3  seed_v <-$ {0,1}^λ ;  v_0||…||v_{k-1} = PRG(seed_v),  v_i ∈ F_{q^ℓ}^v
 4  for r = 0..m1-1:
 5      P_{r,1}, P_{r,2} := PRG(seed_pk||2r), PRG(seed_pk||2r+1)
 6      for i = 0..k-1:
 7          M_i[r,:] = π_ℓ(−v_i^T P_{r,1} S' + v_i^T P_{r,2})       # M_i ∈ F_q^{m1×ℓo}
 8          for j = i..k-1: U_ij[r] = π_1(v_i^T P_{r,1} v_j)        # U_ij ∈ F_q^{m1}
 9  ctr = 0; u = 0^{m2}; A_i = 0^{m2×ℓo}
10  for i = 0..k-1: for j = k-1 down to i:
11      u += E^{ctr} U_ij ;  A_i += E^{ctr} M_j ;  A_j += E^{ctr} M_i ;  ctr++
12  L := [A_0, …, A_{k-1}] ∈ F_q^{m2 × kℓo}
13  loop:
14      salt <-$ {0,1}^λ
15      t = Hash(µ || salt) ∈ F_q^{m2}
16      if L x = t − u is solvable:
17          solve for x ∈ F_q^{kℓo}
18          o_i = π_ℓ^{-1}(x[iℓo : (i+1)ℓo]) ;  s_i = (v_i − S' o_i , o_i)
19          return sig = salt || Pack_{⌈log q⌉}(s_0,…,s_{k-1})
```

### Verify（规范算法 3）
```
1  parse sig = salt || s ;  parse cpk = seed_pk || {P_{i,3}}
2  µ = Expand_µ(seed_pk || M) ;  t = Hash(µ || salt) ∈ F_q^{m2}
3  for r = 1..m1:
4      P_{r,1}, P_{r,2} := PRG(seed_pk||2r), PRG(seed_pk||2r+1)   # P_r = [[P_{r,1},P_{r,2}],[P_{r,2}^T,P_{r,3}]]
5      for i = 0..k-1:  c = π_ℓ(s_i^T P_r)
6          for j = i..k-1:  U_ij[r] = c · π_ℓ(s_j)
7  y = 0 ; ctr = 0
8  for i = 0..k-1: for j = k-1 down to i:  y += E^{ctr} π_1(U_ij) ; ctr++
9  return (y == t)
```

### 哈希 / PRG（规范 §4.3）
```
PRG(seed||t)   = RejSamp(L, τ_L, pseudoXOF(τ, seed || be16(t)))        # → F_q elements
Expand_µ(x)    = pseudohash(512, seed_pk || M) ∈ {0,1}^512
Hash(µ||salt)  = RejSamp(m2, τ_{m2}, pseudoXOF(τ_{m2}, µ || salt)) ∈ F_q^{m2}
π_ℓ(x̄) = Φ_x̄[0,:] ,  π_1(x̄) = Φ_x̄[0,0]
```
（提交代码中 PRG 的底层原语为基于 SM3 的 MGF：`mgf.c:12 sm3hash(256, …)`，并使用 ICCS `auxfunc` 提供的 `pseudoXOF`/`pseudohash`。）

## 实现与规范对照

已检查，位于 `Implementations/Digital_Signature-TSUOV-x86-Reference_Implementation/API_PKC/Implementations/Reference_Implementation/TSUOV_128`（256/512 目录仅 `TSUOV_VARIANT` 和拒绝采样长度不同）：`tsuov_params.h`（常量）、`SIG_AlgorithmInstance.c`（ICCS API）、`tsuov_core.c`（`TSUOV_KeyGen`、`TSUOV_Sign`、`TSUOV_Verify`、E 乘法表、`Expand_µ`、`Hash`）、`Fql.h`（位打包）、`mgf.c`。未执行方案。

一致项：
- `tsuov_params.h` 对全部三组参数与规范表 1 一致：q=31, ℓ=2, k=11/16/10, m1=61/114/218, m2=88/160/240, O=4/5/12，V=60/114/218，因此 n=V+O=64/119/230，种子/盐长度 λ/8 = 16/32/64。`TSUOV_ceil_log_2_q 5`。`F_COEF` 注释给出 g(z) = z^{m2}+30z²+28z+27 等，即 F31 上规范的 z⁸⁸−z²−3z−4 / z¹⁶⁰−z²−4z−6 / z²⁴⁰−z²−12z−15。
- `TSUOV_Verify` 确实计算规范方程并返回比较结果（`verify &= (acc[i] == msg[i])`，tsuov_core.c 约 :1040），`SIG_AlgorithmInstance.c:100 sig_verify` 传播该结果（仅 `TSUOV_Verify` 为真时 `return 0`）。没有反向或遗漏检查。
- 全部随机性来自共用的有种子 DRNG：`sig_random_seed` 调用 `get_random_number(&drng_algorithm, …)`（SIG_AlgorithmInstance.c:19），为 KeyGen 提供 seed_sk、seed_pk，为 Sign 提供 seed_v、seed_r、seed_sol。未编译 OS 熵路径。
- 公钥布局为 `seed_pk || upper-triangle P3`，私钥为 `seed_sk || seed_pk`，准确对应 §4.2；`SIG_AlgorithmInstance.h:25-26` 的 `CRYPTO_PUBLICKEYBYTES` / `CRYPTO_BYTES` 为规范公式。

差异：
- **(b，规范算术) TSUOV 128 公钥：规范为 778 B，库报告 779 B。** ⌈log q⌉·m1·ℓ·o(o+1)/2 = 5·61·2·10 = 6100 位 = 762.5 B，代码逐密钥向上取整（`CEIL_DIV(L·m1·O·(O+1)·5, 16) + SEED_LEN` = 763+16 = 779），表 1 却截断为 762+16 = 778。256 和 512 行在表中向上取整，因此表 1 内部不一致，实现是自洽的。不是代码缺陷。
- **(a) 接受非规范签名/公钥编码。** `Fql.h:91 restore_Fq` 返回 [0,31] 范围的原始 5 位值，但 F31 元素为 0..30；没有拒绝值 31。E 乘法表（`tsuov_core.c:182-226`）宽度为 32 项，`T1[31]` 保存 31 ≡ 0 (mod 31) 对应值，因此不会越界读取，但编码为 31 的系数表现为 0。后果：每个有效签名还有其他不同字节串同样通过验证（强不可伪造性 / 可塑性），公钥也有多种编码。规范 `Pack_{⌈log q⌉}`（§4.3）同样未规定范围检查，因此至少是实现继承的规范缺口。
- **(a，轻微) `sig_verify` 忽略 `sn_len_bytes` 和 `pk_len_bytes`**（SIG_AlgorithmInstance.c:104-105 将其转为 void），因此截断签名会被越界读取而非拒绝。TRINE（sign-30）检查此项。
- **(b/c) 候选盐来自单个种子。** 算法 2 第 26 行每次循环迭代采样新鲜 `salt`。`TSUOV_Sign`（`tsuov_core.c:978-985`）却从以单次 DRNG 获取的 `seed_r` 为键的 `mgf.c` 流（`PRG2_init(seed_r)`、`PRG2_yield`）依次取 `TSUOV_SALT_LEN` 字节分组，因此一次签名的全部候选盐由 `seed_r` 决定。
- **（轻微，非规范问题）`static TSUOV_P3 P3`** 位于 `sig_keygen` 和 `sig_verify`，是库中数 MB 的共享可变缓冲区；API 不可重入。
- KAT 打包（已记录于 RESULTS.md）：顶层 `Test_Vectors/KAT_SIG_TSUOV-<n>.txt` 使用 ICCS 驱动无法产生的私有格式；可复现的是源码树中的 `API_PKC/Test_Vector/KAT_SIG_TSUOV_<n>.txt` 向量。

未验证：从 g(z) 构造 E 矩阵仅与源码注释核对，未重新计算；未重新推导张量恒等式 P*_s = (I_k⊗S^T)F*_s(I_k⊗S) 及 `TSUOV_Sign` 的线性化索引管理（`ctr1/ctr2` 遍历）。未审计 §6 安全分析。
