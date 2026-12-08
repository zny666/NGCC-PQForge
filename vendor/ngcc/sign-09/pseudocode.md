# sign-09 DOVE：算法概要

[English](pseudocode-en.md)

DOVE（“双油醋”）是 `F_256` 上 UOV 家族的多变量哈希后签名方案。其特色技巧（规范 §3.1、§4.2）是不自由采样公钥的醋-醋块，而从仅 `l = ceil(sqrt(m))` 个基矩阵 `A_k` 分解构造 `P_{i,1} ~ A_{k1} A_{k2}`，从而缩小公钥。困难性：MQ / UOV 密钥恢复；声称 EU-CMA（§2，第 4 页）。有两个变体：`DOVE_pkc_skc`（种子压缩公钥、仅种子的私钥，§3.2 / 图 3）及 `DOVE_classic`（完全展开密钥，§3.3 / 图 4）。

规范：`sign-09-spec.pdf`（27 页），§3“规范描述”（图 2-4），参数见 §3.4（表 1-2），安全性估计见 §6（表 5-6）。

## 参数

域 `F_q = F_2[x]/(x^8+x^4+x^3+x+1)`，`q = 2^r = 256`，`r = 8`；输入哈希的多字节计数器采用小端序（§3.4）。

| 参数 | DOVE128 | DOVE256 | DOVE512 | 含义 |
|---|---|---|---|---|
| o = m | 44 | 96 | 216 | 油变量数 = 方程数 |
| n = v+o | 112 | 256 | 576 | 变量总数 |
| v | 68 | 160 | 360 | 醋变量数（n−o） |
| q = 2^r | 256 | 256 | 256 | 域大小 |
| l | 7 | 10 | 15 | 基矩阵 `A_k`，`l = ceil(sqrt(m))` |
| salt_bytes | 24 | 40 | 72 | 盐长度 |
| sk_seed_bytes | 24 | 40 | 72 | 秘密种子 |
| pk_seed_bytes | 16 | 16 | 16 | 公开种子 |
| 声称的经典安全性 | 128 | 263 | 522 | 位，表 5 最小值对比要求 128/256/512 |
| 声称的量子安全性 | 120 | 233 | 486 | 位，表 6 最小值对比要求 80/128/256 |

大小（字节）：规范（表 2，第 10 页）与已构建参考库的对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| dove_classic_128 | 191,646 | 191646 | 192,990 | 192990 | 136 | 136 | 是 |
| dove_classic_256 | 2,050,352 | 2050352 | 1,925,976 | 1925976 | 296 | 296 | 是 |
| dove_classic_512 | 22,833,052 | 22833052 | 20,181,508 | 20181508 | 648 | 648 | 是 |
| dove_pkc_skc_128 | 43,576 | 43576 | 24 | 24 | 136 | 136 | 是 |
| dove_pkc_skc_256 | 446,992 | 446992 | 40 | 40 | 296 | 296 | 是 |
| dove_pkc_skc_512 | 5,062,192 | 5062192 | 72 | 72 | 648 | 648 | 是 |

12 项大小均完全一致。§3.4 的公式 `pk = pk_seed_bytes + m*o(o+1)/2`、`sk = sk_seed_bytes`、`sig = n + salt_bytes` 复现 pkc_skc 各行。

## 伪代码

`SM3(x, L)` 是规范对整个提交共用的 KDF-SM3 XOF 的名称；`‖ctr` 是小端计数器后缀。`Upper(A)` 对应图 2（`j>i` 时将 `A[j,i]` 合并入 `A[i,j]`，下三角置零）。运算在 `F_256` 中进行，故 `−x = x`。

### KeyGen：DOVE_pkc_skc（图 3，第 1-10 行）
```
1  seed_sk <- {0,1}^sk_seed_bytes
2  (seed_pk, T) := SM3(seed_sk, pk_seed_bytes + v*o)        # T in F_q^{v x o}
3  for k = 0 .. l-1:
4      A_k := SM3(seed_pk ‖ k, v(v+1)/2)                    # upper-triangular v x v
5      B_k = T^t A_k  (o x v),   C_k = A_k T  (v x o)
6  for i = 0 .. m-1:
7      P_{i,2} := SM3(seed_pk ‖ (l+i), v*o)                 # v x o
8      k1 = floor(i/l),  k2 = i - k1*l
9      P_{i,3} = Upper( -B_{k1} C_{k2} - T^t P_{i,2} )      # o x o
10 return pk = (seed_pk, {P_{i,3}}), sk = seed_sk
```
`DOVE_classic` KeyGen（图 4）计算相同，但返回展开后的 `pk = (seed_pk, {A_k}, {P_{i,2}}, {P_{i,3}})` 与 `sk = (seed_sk, seed_pk, T, {A_k}, {B_k}, {C_k}, {P_{i,2}})`。

### Sign（图 3 第 1-19 行 = pkc_skc；图 4 第 1-16 行 = classic）
```
1  (seed_pk, T) := SM3(seed_sk, pk_seed_bytes + v*o)        # classic: read from sk
2  t := SM3(msg ‖ seed_pk, m)                               # target in F_q^m
3  salt := SM3(seed_sk ‖ t, salt_bytes)
4  for ctr = 0 .. 255:
5      v := SM3(t ‖ seed_sk ‖ ctr, v)                       # vinegar vector
6      for k = 0 .. l-1:
7          A_k := SM3(seed_pk ‖ k, v(v+1)/2)                # classic: from sk
8          x_k = v^t A_k,   y_k = A_k v
9          B_k = T^t A_k,   C_k = A_k T                     # classic: from sk
10     for i = 0 .. m-1:
11         P_{i,2} := SM3(seed_pk ‖ (l+i), v*o)             # classic: from sk
12         k1 = floor(i/l),  k2 = i - k1*l
13         w[i]   := <x_{k1}, y_{k2}>
14         L[i,:] = v^t P_{i,2} + x_{k1} C_{k2} + y_{k2}^t B_{k1}^t
15     if L (m x o) invertible:
16         z = L^{-1} (t - w)
17         s = (v + T z) ‖ z                                # s in F_q^n
18         return sigma := (s, salt)
19 return 0                                                 # fail after 256 tries
```

### Verify（图 3 第 1-11 行 = pkc_skc；图 4 第 1-10 行 = classic）
```
1  t := SM3(msg ‖ seed_pk, m)
2  v = s[0 : v-1],  z = s[v : n-1]
3  for k = 0 .. l-1:
4      A_k := SM3(seed_pk ‖ k, v(v+1)/2)                    # classic: read from pk
5      x_k = v^t A_k,  y_k = A_k v
6  for i = 0 .. m-1:
7      P_{i,2} := SM3(seed_pk ‖ (l+i), v*o)                 # classic: read from pk
8      k1 = floor(i/l),  k2 = i - k1*l
9      w[i] := <x_{k1}, y_{k2}> + v^t P_{i,2} z + z^t P_{i,3} z
10 return (t == w)
```
盐不是 Verify 中任何哈希的输入，也不是 Sign 中 `t` 的输入。

### 哈希 / XOF
```
SM3(x, L)       = KDF-SM3 counter mode (auxfunc.c:482 pseudoXOF):
                  sm3_bit(x ‖ BE32(1)) ‖ sm3_bit(x ‖ BE32(2)) ‖ ... trunc to L
SM3(x ‖ ctr, L) = pseudoXOF(x ‖ LE16(ctr), L)   (auxfunc.c:26)
```
XOF 内部分组计数器为 32 位大端，而 DOVE 层索引（`k`、`l+i`、`ctr`）按 §3.4 为 2 字节小端。五个调用点之间没有域分离标签；分离仅依赖输入形状及 `k` 与 `l+i` 的索引范围。

## 实现与规范对照

**已检查。** 按 `sign-09/Makefile` 构建的源码（`gf256.c`、`matrix.c`、`uov/blas_matrix_ref.c`、`auxfunc.c`、`drng.c`、`SIG_AlgorithmInstance.c`），位于 `Implementations/.../Reference_Implementation/DOVE_{pkc_skc,classic}_ref/`；六个标签全部通过 `-DDOVE_PARAM_SET` 从这两个目录构建。逐行阅读了 `DOVE_pkc_skc_ref/SIG_AlgorithmInstance.c` 的 KeyGen / Sign / Verify；经典变体检查了长度函数与密钥布局宏。未构建或运行；大小取自实测表。KAT：6/6 通过（`sign-09/security_findings.md`）。

**参数抽查**（抽样：DOVE128 全部 8 个常量，加 DOVE256、DOVE512 的 `o,n,v,l`，即 24 个中的 16 个）：`DOVE_pkc_skc_ref/SIG_AlgorithmInstance.h:39-64` 的全部数值符合表 1，`DOVE_R 8`、`DOVE_Q 256`、`UPPER_SIZE(n) = n(n+1)/2` 也一致。索引运算 `k1 = i/DOVE_L`、`k2 = i % DOVE_L` 符合图 3 第 12 行；`matrix_add`（XOR）正确实现特征 2 下规范的减号；三个哈希输入及 256 轮重试循环精确符合图 3 第 2-5 行。

**差异 1：私钥越界读取（真实偏离，内存安全）。** `DOVE_pkc_skc_ref/SIG_AlgorithmInstance.c:166-168`：`sig_sign` 执行 `T_data = sk + DOVE_SK_SEED_BYTES; matrix_fill(T, T_data);`，越过同文件声明为 24/40/72 字节的私钥（`sig_get_sk_len_bytes`，第 44 行）读取 `v*o` 字节（2,992 / 15,360 / 77,760）。`sig_keygen` 仅写入种子，配套的 `matrix_dump(T, sk_ptr)` 在第 141 行被注释掉。垃圾值 `T` 在下一行被 `derive_seedpk_T` 覆盖（第 171 行），因此方案仍正确，KAT 通过；但调用者若恰好分配 `sig_get_sk_len_bytes()` 字节，每次签名均发生堆越界读取。符合 `security_findings.md` 中“原始后备缓冲区仍可读”的说明。

**差异 2：无效盐；§6.1.1.1 与 §3.2/§3.3 矛盾（规范内部不一致，实现忠实遵循）。** 图 3、4 设置无盐的 `t = SM3(msg ‖ seed_pk)`，Verify 从不读取盐。但 §6.1.1.1（第 18 页）安全分析讨论 `P(s) = Hash(µ ‖ salt)`，并通过*搜索 Y 个盐*推导 `q^m/(q-1)` 碰撞界；该论证不适用于所规定算法。实现遵循算法框（`DOVE_pkc_skc_ref/SIG_AlgorithmInstance.c:174-180` 及 `:318-325`），故尾部 `salt_bytes` 字段未经认证，任意设置签名仍可验证。这是已确认 `signature-encoding-malleability` 问题的机制。它不是 EUF-CMA 破坏（仅声称 EU-CMA），但使加盐碰撞论证失效。

**差异 3：图 4 的 Sign 参数列表遗漏 `seed_pk`（规范歧义，无害）。** 该框第 1 行使用 `seed_pk`；图 4 KeyGen 第 11 行确实将它放入 `sk`，`DOVE_classic_ref/SIG_AlgorithmInstance.c:75-76` 也将 `DOVE_PK_SEED_BYTES` 计入私钥。仅为编辑遗漏。

**差异 4：从未明确 `l` 的数值定义（规范歧义）。** §3.1 称 `l = sqrt(m)`，但 `m = 44, 96, 216` 均非平方数；表 1 给出 `7, 10, 15 = ceil(sqrt(m))`，代码遵循此值。所需条件 `l^2 >= m`（从而 `k1 = floor(i/l) <= l-1`）在三个参数集均成立（49/100/225 >= 44/96/216），但规范从未陈述。

**安全余量观察（不是实现问题）。** 规范表 5 自己给出的 DOVE128 最低经典估计为 `2^128`，要求也为 `2^128`，余量为零；DOVE256/DOVE512 分别有 7、10 位余量。此处未重跑估算器（`security_findings.md` 的 `parameter-selection` 为 `not_tested`）。

**未验证。** `L^{-1}` 求解背后的 `uov/blas_matrix_ref.c` 高斯消元路径（图 3 第 16 行）；`DOVE_classic_ref` 中低于密钥布局与哈希调用层面的 Sign/Verify 函数体；`auxfunc.c` 的 SM3 核心（与共用 `api/` 副本逐字节相同）。未尝试常数时间或侧信道评估。
