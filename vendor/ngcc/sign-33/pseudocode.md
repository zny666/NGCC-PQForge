# sign-33 VDOO (Vinegar–Diagonal–Oil–Oil)：算法概要

[English](pseudocode-en.md)

VDOO 是经典双极（UOV/Rainbow）结构 P = S ∘ F ∘ T 的哈希后签名多变量方案，创新在于三层中心映射 F：*对角*层（每个多项式以线性方式引入恰好一个新变量，因此无需高斯消元即可求逆），随后为两个 UOV 层。安全性依赖 MQ / 针对分层油结构的秩攻击和简单攻击；F 求逆仅需两次高斯消元（大小为 o1 和 o2）。

规范：`sign-33-spec.pdf`（29 页），§4（算法 1–5：VDOOCentPoly、VDOOCentPoly_Inversion、VDOOKeyGen、VDOOSign、VDOOVerif）、§4.7（密钥大小）、§6 表 1（参数）、§7（实现说明，描述的正是此参考代码）。

## 参数

| 参数 | VDOO-128 | VDOO-256 | VDOO-512 | 含义 |
|---|---|---|---|---|
| q | 16 | 256 | 256 | 域大小（塔式 F16 / F256，§7.1） |
| v | 67 | 205 | 260 | 醋变量 |
| d | 16 | 10 | 10 | 对角变量/方程 |
| o1 | 14 | 17 | 10 | 第一油层 |
| o2 | 40 | 68 | 175 | 第二油层 |
| n = v+d+o1+o2 | 137 | 300 | 455 | 变量总数 |
| m = d+o1+o2 | 70 | 95 | 195 | 方程总数 |
| 盐 | 16 B | 16 B | 16 B | `SALT_BYTES` |
| 声称的安全性 | 128 | 256 | 512 | 位；(SA, RA) = (166,162)/(278,281)/(526,642) |

大小（字节），规范表 1 与已构建参考库对比（表 1 使用 KB；此处按 1 KB = 1024 B 换算）：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| VDOO-128 | 323.1 KB ≈ 330 854 | 330 855 | 226.7 KB ≈ 232 141 | **342 790** | 85 | 85 | sk **+47.7 %** |
| VDOO-256 | 4188.7 KB ≈ 4 289 229 | 4 289 250 | 3529.0 KB ≈ 3 613 696 | **4 388 307** | 316 | 316 | sk **+21.4 %** |
| VDOO-512 | 19755.2 KB ≈ 20 229 325 | 20 229 300 | 15882.9 KB ≈ 16 264 090 | **20 474 382** | 471 | 471 | sk **+25.9 %** |

pk 和签名在舍入精度内一致；仅私钥不同（见下文）。

## 伪代码

### 中心映射及其求逆（规范算法 1–2）
```
DiagPoly(q,k)      f_{k-v}(x) = Σ_{i<k} α^{(k)}_{i,k} x_i x_k + Σ_{i≤j<k} β^{(k)}_{i,j} x_i x_j
OVPoly(q,v',o)     f(x) = Σ_{i,j≤v'} α_{ij} x_i x_j + Σ_{i≤v'} Σ_{j=v'+1}^{v'+o} β_{ij} x_i x_j
                   (no oil×oil terms)

VDOOCentPoly(params):                                    # Alg. 1
  for 1≤i≤d          : f_i <- DiagPoly(q, v+i)
  for d+1≤i≤d+o1     : f_i <- OVPoly(q, v+d, o1)
  for d+o1+1≤i≤m     : f_i <- OVPoly(q, v+d+o1, o2)

VDOOCentPoly_Inversion(F, y):                            # Alg. 2
  x_1..x_v <-$ F_q                                       # vinegar
  for 1≤i≤d: solve the single unknown x_{v+i} from y_i and x_1..x_{v+i-1}
  (f~) <- ST(f_{d+1}..f_{d+o1} with x_1..x_{v+d} fixed)
  (x_{v+d+1}..x_{v+d+o1}) <- GE(q,o1) on (f~_i = y_i)
  (f~) <- ST(f_{d+o1+1}..f_m with x_1..x_{n-o2} fixed)
  (x_{v+d+o1+1}..x_n) <- GE(q,o2)
  return x    (failure if any GE is rank-deficient -> resample vinegar)
```

### KeyGen（规范算法 3）
```
1  m <- d+o1+o2 ; n <- m+v
2  seed <- PRNG(1^λ)
3  while det(S) != 0 && det(T) != 0:          # (spec's loop, as printed)
4      S <- randomMatrix(q, m, seed)          # S ∈_U F_q^{m×m}
5      T <- randomMatrix(q, n, seed)          # T ∈_U F_q^{n×n}
7  a ∈_U F_q^m ,  b ∈_U F_q^n
8  invS <- invMat(q,m,S) ;  invT <- invMat(q,n,T)
9  S <- Affine(S,a) ;  T <- Affine(T,b)
10 F <- VDOOCentPoly(params)
11 P <- S ∘ F ∘ T
12 pk = P ;  sk = (invS, a, invT, b, F)
```

### Sign（规范算法 4）
```
1  salt <- PRNG
2  d <- H( H(msg) || salt ) ∈ F_q^m
3  t <- invS × (d − a)                        # t = S^{-1}(d)
4  y <- F^{-1}(t)   via Algorithm 2           # on GE failure: new salt, restart
5  s <- invT × (y − b)                        # s = T^{-1}(y)
6  σ = (s, salt)
```

### Verify（规范算法 5）
```
1  d  <- H( H(msg) || salt )
2  d' <- P(s)
3  accept iff d = d'
```

### 哈希 / PRNG（规范 §7.2）
全部对称原语采用 ICCS 参考原语：SM3 及其 HMAC、`pseudohash` 和 `pseudoXOF`；确定性字节生成使用 ICCS DRNG，“从种子初始化，随后用于生成密钥生成所需的伪随机值”。

## 实现与规范对照

已检查，位于 `Implementation/Reference_Implementation/vdoo_{128,256,512}`：`vdoo_config.h`（参数、大小）、`api.c`/`SIG_AlgorithmInstance.c`（NGCC API）、`vdoo_keypair.c`（算法 1 + 3）、`vdoo_sign.c`（算法 2 + 4）、`vdoo_verif.c`（算法 5）、`rng.c`、`utils.c`（`hash_msg`）。未执行。

一致项：
- `vdoo_config.h` 准确包含表 1 元组：(16,67,16,14,40)、(256,205,10,17,68)、(256,260,10,10,175)，n 和 m 按规范定义推导。`CRYPTO_BYTES = ⌈n/elems_per_byte⌉ + 16` 得到 85/316/471，与表 1 签名列完全一致。
- `PK_BYTES = m·n(n+1)/2 / elems_per_byte` 复现表 1 公钥大小。
- `vdoo_sign.c` 逐层实现算法 2（`solve_diagonal_eq`、两次 `substitute_fixed_vars` + `gauss_elimination`）。层求解失败时，`vdoo_inverse_F` 对同一盐重新采样醋变量，最多 100 次（`vdoo_sign.c:177-224`）；仅全部失败后 `vdoo_sign` 才获取新盐，同样限制为 100 次尝试（`vdoo_sign.c:274-300`），与 §7.4 一致。
- `vdoo_verify` 用实际比较实现算法 5（`diff |= computed[i] ^ correct[i]; return diff == 0 ? 0 : -1`），以及双重哈希 `H(H(msg) || salt)`；`hash_msg` = `pseudoXOF`（ICCS）。`sig_verify` 传播结果。没有跳过或反向检查。

差异：
- **(a) 严重：全部随机性均非来自有种子 DRNG。** `SIG_AlgorithmInstance.c:8` 声明 `extern DRNG_ctx drng_algorithm`，却从不读取它。KeyGen 和 Sign 的每个随机字节都通过 `get_randombytes`（`rng.c`）获取，后者使用*第二个*文件局部全局 `DRNG_ctx drng`（`rng.c:4`）。仅独立工具 `vdoo-keygen.c:30` 和 `test/test_{sizes,memory}.c` 调用 `init_randombytes`，它们均不属于库构建。因此 DRNG 状态是零初始化 BSS 对象，仅由内部计数器推进。后果：(i) KAT 驱动提供的每条记录 `Seed` 完全不影响输出；(ii) 每个新进程产生*相同*的首个密钥对及相同盐。规范明确要求不同：算法 3 第 2 行（`seed ← PRNG(1^λ)`）和第 4–5 行（`randomMatrix(q,·,seed)`）从种子推导 S 和 T，§7.2 说明“全部确定性伪随机字节生成使用从种子初始化的 ICCS DRNG”。KAT 仍复现，因为生成方式相同。
- **(a) 私钥中存储的秘密种子从未使用。** `crypto_sign_keypair`（api.c）通过 `get_randombytes` 获取 `sk_seed`，`generate_private_key`（vdoo_keypair.c:267）仅用 `memcpy` 复制到 `sk->sk_seed`；S、T、F 随后由进一步 `get_randombytes` 调用填充，而非从种子生成。32 字节字段无效，规范种子扩展设计（§4.7：“这些映射可通过随机种子生成”）未实现。
- **(a/大小) 私钥比规范表 1 大 21–48 %。** `sk_t`（vdoo_keypair.h）= `sk_seed[32]` + 稠密 `invS[m_byte·m]` + 稠密 `invT[n_byte·n]` + **与公钥大小完全相同的稠密 `F[m_byte·SUM_K(n)]`**，即 128 等级为 32 + 2450 + 9453 + 330855 = 342790（另外两组为 4 388 307 / 20 474 382）。中心映射保存为完整稠密二次形式，仅将禁用单项式置零（`generate_central_map` → `set_zero_forbidden_terms`），而 §4.7 仅按*结构上非零*的系数计 F 大小（对角层 Σ(v_i(v_i+1)/2 + v_i) 加两个 UOV 层，128 等级约 290 326 个域元素 ≈ 145 163 B）。注意规范表 1 与自身 §4.7 公式也不一致，因此规范侧内部矛盾；具体事实是库报告 342 790 / 4 388 307 / 20 474 382，而规范为 226.7 / 3529.0 / 15882.9 KB。
- **(a) 算法 3 的仿射偏移 a 和 b 缺失：S 和 T 为线性，公映射纯齐次。** `vdoo_keypair.c`/`vdoo_sign.c` 中没有任何向量 `a` 或 `b`；`apply_invS`/`apply_invT` 是普通矩阵向量乘积，`pk` 每个多项式仅保存 n(n+1)/2 个齐次二次系数，而非 §4.7 的 (n+1)(n+2)/2。表 1 的 pk 列与齐次计数一致，因此表 1 与代码一致，§4.7/算法 3 第 7 和 9 行是异常项；但实现确实不同于算法 3 原文。
- **(c，已记录) S 和 T 在 GL(q,·) 上并不均匀。** 它们构建为对角线非零的 L·U（`generate_M_invM`，vdoo_keypair.c:110），因此仅产生全部顺序主子式非零的矩阵，占 GL(n,q) 的比例为 (1−1/q)^n / ∏_{i≤n}(1−q^{−i})，128 等级约 1.6·10⁻⁴。§7.3 正是如此描述，因此这是对算法 3“randomMatrix … ∈_U F_q^{n×n}”及 det ≠ 0 拒绝循环的已记录偏差，并非未记录偏差；规范未讨论其对 §5 秩/最小秩分析的影响。
- **(b，规范) 算法 3 的循环条件印作 `while (det(S) ≠ 0 && det(T) ≠ 0)`**，即*矩阵可逆时*循环，显然应为 `while (det(S) = 0 || det(T) = 0)`。实现采用 LU 构造绕开此问题。
- **（轻微）未使用代码：** `utils.c` 保留了被注释的 `hash_msg`，曾采用逐字节异或折叠；`LEN_PKSEED` 已定义但未使用；`vdoo_naive_evaluation` 按原始字节将 `y` 清零，`vdoo_optimized_evaluation` 写入打包半字节（API 路径不调用朴素例程）。

未验证：已阅读 `solve_diagonal_eq` / `substitute_fixed_vars` 单项式索引算术与 §4.3 精确项范围，但未穷尽重新推导；未逐项对照三层公式检查 `is_allowed_diag/oil1/oil2`。未审计 §5 安全分析及 §4.9 优化密钥生成（算法 6，此构建未使用）。
