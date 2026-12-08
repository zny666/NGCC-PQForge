# sign-32 UVW signature：算法概要

[English](pseudocode-en.md)

UVW 是 Wave 族中定义在 F3 上的基于编码的哈希后签名方案：陷门为广义 (U+V, U+W) 码，签名是公开系统形校验矩阵的*大重量*综合译码解（重量恰为 w）。困难性依赖 F3 上的（大重量）综合译码问题，以及置换后的广义 (U+V,U+W) 校验矩阵与随机矩阵的不可区分性。签名在 Z 域采用 Prange 信息集步骤，在 XY 域采用拒绝循环，使输出重量恰为 w，且分布独立于陷门。

规范：`sign-32-spec.pdf`（38 页），§1.3（算法 1–5：InfSet、PrangeStep、Prange、Dec_Z、Dec_XY）、§1.4（概述，图 1）、§1.5（算法 6–8：KeyGen/Sign/Verify）、§1.6 表 1（参数）。文档采用中英文混合排版；算法框和表 1 为英文。

## 参数

| 参数 | UVW128 (L1) | UVW256 (L2) | UVW512 (L3) | 含义 |
|---|---|---|---|---|
| q | 3 | 3 | 3 | 域（全部定义在 F3 上） |
| n | 9700 | 19200 | 39000 | 码长 |
| k | 4850 | 9600 | 19500 | 维度，k = k1 + k2 |
| k1 | 3250 | 6433 | 13066 | XY 域维度 |
| k2 | 1600 | 3167 | 6434 | Z 域维度 |
| w | 8633 | 17088 | 34710 | 目标签名重量（大重量） |
| λ | 128 | 256 | 512 | 盐长度，r ∈ {0,1}^λ |
| l（种子） | 256 | 256 | 512 | 主种子位数（§1.5） |
| 声称的安全性 | 160 经典 / 80 量子 | 256 / 128 | 512 / 256 | 位（规范 §1.6） |

大小（字节），规范表 1 与已构建参考库对比。表 1 声明公钥和签名列为*信息熵下界*，而非提交编码：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| UVW-128 | 4.44 MiB ≈ 4 660 278 | 5 897 612 | (40) | 40 | 977 | 1244 | **不一致**（+26.5 % / +267 B） |
| UVW-256 | 17.41 MiB ≈ 18 258 700 | 23 040 012 | (40) | 40 | 1934 | 2444 | **不一致** |
| UVW-512 | 71.85 MiB ≈ 75 336 000 | 95 160 012 | (72) | 72 | 3928 | 4956 | **不一致** |

规范未列表给出私钥大小，但 §1.5 定义为 (seed, nonce_x, nonce_y, nonce_z, nonce_d) = l/8 + 4·2 字节 = 40 / 40 / 72，与库完全一致。

## 伪代码

### 辅助算法（规范算法 1–5）
```
InfSet(H):            return an information set I, |I| = k, whose complement
                      indexes n−k linearly independent columns of H

PrangeStep(H, s, I, x):                                   # Alg. 2
   pick permutation P moving I to the last k coordinates
   (A || B) <- H P ;  (0 || e'') <- x P
   e <- [ (s − e'' Bᵀ)(Aᵀ)^{-1} || e'' ] Pᵀ
   return e                                               # satisfies e Hᵀ = s

Prange(H, s, w):                                          # Alg. 3
   t <- min(k, max(0, w − ((q−1)/q)(n−k)))
   I <- InfSet(H);  x <-$ {x ∈ F_q^n : |x| = |x_I| = t}
   return PrangeStep(H, s, I, x)

Dec_Z(H_Z, s2):                                           # Alg. 4
   t <- D2                        # distribution over [0,k2]
   I <- InfSet(H_Z);  x <-$ {x ∈ F_3^{n/2} : |x| = |x_I| = t}
   return e2 = PrangeStep(H_Z, s2, I, x)

Dec_XY(H_XY, s1', e2):                                    # Alg. 5
   I <- InfSet(H_XY)
   repeat
      x <-$ {x ∈ F_3^{n/2} : |x| = |x_I| = |(x+e2)_I| = k1}
      e1 <- PrangeStep(H_XY, s1', I, x)
   until |(e1 || e1+e2)| = w                              # exact-weight rejection
   return e1
```

### KeyGen（规范算法 6）
```
 1  params = (n,k,k1,k2,w,l);  k = k1 + k2
 2  seed <-$ {0,1}^l
 3  repeat nonce_x <-$ {0,1}^16 ; H_X = PRNG(seed || nonce_x) ∈ F_3^{(n/2−k1)×n/2}
    until H_X full rank
 4  likewise H_Y (nonce_y, same shape), H_Z (nonce_z, (n/2−k2)×n/2)
 5  repeat
 6     nonce_d <-$ {0,1}^16 ;  D = PRNG(seed || nonce_d) ∈ DP(n)   # monomial
 7     H_sk = [[H_X, H_Y], [−H_Z, H_Z]] · D
 8     split H_sk = (H_1 || H_2), H_1 square (n−k)×(n−k)
    until H_1 invertible
 9  row-reduce (H_1||H_2) to systematic form (I_{n−k} || R)
10  pk = R ;  sk = (seed, nonce_x, nonce_y, nonce_z, nonce_d)
```

### Sign（规范算法 7）
```
1  r <-$ {0,1}^λ
2  s <- H(m, r) ∈ F_3^{n−k}
3  rebuild H_X, H_Y, H_Z, D from (seed, nonces); H_sk = [[H_X,H_Y],[−H_Z,H_Z]]·D;
   take its first n−k columns as H_1
4  (s1 || s2) <- s H_1ᵀ ,  s1 ∈ F_3^{n/2−k1}, s2 ∈ F_3^{n/2−k2}
5  e2 <- Dec_Z(H_Z, s2)
6  e1 <- Dec_XY(H_X + H_Y, s1 − e2 H_Yᵀ, e2)
7  (e' || e) <- (e1 || e1+e2)(Dᵀ)^{-1},  e' ∈ F_3^{n−k}, e ∈ F_3^k
8  σ = (e, r)
```

### Verify（规范算法 8）
```
1  b <- [ |e| + |H(m,r) − e Rᵀ| == w ]      # single equation, exact weight w
2  return b
```
正确性（规范式 (1)–(4)）：(I_{n−k}||R)(e'||e)ᵀ = H_1^{-1}H_sk D D^{-1}(e1||e1+e2)ᵀ = H_1^{-1}(s1ᵀ,s2ᵀ)ᵀ = sᵀ，因此 e' = H(m,r) − e Rᵀ 且 |e'|+|e| = w。

### 哈希 / PRNG（规范 §1.5、§1.6）
```
H and PRNG are both instantiated with SM3. PRNG = SM3-DRNG(seed || nonce16);
64-bit output words are reduced mod 3^32 and expanded to 32 F3 elements
(bias ≈ 2^64/3^32 ≈ 9955:1, negligible); elements fill matrices row-major.
D: diagonal entries uniform in {1,2}, permutation by deterministic Fisher–Yates.
```

## 实现与规范对照

已检查，位于 `Implementations/Reference_Implementation/UVW-{128,256,512}`（使用 `-DUSE_API_PKC` 构建）：`SIG_AlgorithmInstance.c`（ICCS API、密钥/签名序列化、密钥生成重试循环）、`uvw.c`（`uvw_sign`、`uvw_verify`、`dec_z`、`dec_xy`、`hash_to_vf3`、`USE_API_PKC` 哈希/RNG 适配）、`fq_arithmetic/{vf3,mf3,dp}.c`、`gauss.c`。未执行（仅 UVW-512 密钥生成就超过 30 分钟）。

一致项：
- `uvw_param_from_level`（uvw.c）准确包含规范表 1 元组：L1 (128, 9700, 4850, 3250, 1600, 8633)、L2 (256, 19200, 9600, 6433, 3167, 17088)、L3 (512, 39000, 19500, 13066, 6434, 34710)。各实例目录调用自身等级（1/2/3），未写死等级。
- 种子长度遵循规范：UVW-128/256 的 `SEED_LEN_BYTES 32`，UVW-512 为 `64`（`SIG_AlgorithmInstance.h:20`），因此 sk = 40/40/72 字节，与 §1.5 一致。
- KeyGen 忠实实现算法 6：各矩阵 nonce 重试循环与满秩测试（`mf3_is_row_full_rank`）、以 H_1 可逆性为条件的 D 重试循环（`try_build_keypair` → `row_reduce_to_identity`），以及系统形修正 R ← T·R。
- Sign 实现算法 7：通过存储的转置 `sk.sti` 计算 s H_1ᵀ，再执行 `dec_z`，然后执行 `dec_xy`，按 `param.w` 进行精确重量拒绝循环，最后执行单项式矩阵乘积并划分为 (e', e)。`dec_z` 和 `dec_xy` 重试循环为 `while (true)`（`uvw.c:152,251,291`）；`counter`（`uvw.c:150,245`）递增但从不检查，因此未实现规范 §2.3.2 的硬截断阈值 N（Level 1 为 N = 6000，Level 2 为 12000）。
- 在 `-DUSE_API_PKC` 下，全部随机性来自共用有种子 DRNG（`uvw_drng = &drng_algorithm`，SIG_AlgorithmInstance.c:19；`vf3.c:37`、`dp.c:13`、`uvw.c:10` 将 `csprng_read` 路由至 `get_random_number`）。没有该宏时同一代码调用 `getrandom()`（csprng.h）；KAT 构建设置了该宏。

差异：
- **(a) 严重：验证结果被丢弃，接受所有签名。** `sig_verify` 计算 `int result = uvw_verify(pk_obj, &ctx, sn_obj) ? 0 : -1;`，然后无条件 `return 0;`：`UVW-128/SIG_AlgorithmInstance.c:619,623`、`UVW-256/…:577,581`、`UVW-512/…:554,558`。`result` 从未读取（项目编译标志下甚至不产生警告）。规范算法 8 为单行检查 `|e| + |H(m,r) − e Rᵀ| = w`；`uvw.c` 的 `uvw_verify` *确实*准确计算该式（`bool result = param.w == ew + ertw;`）并正确返回，缺陷纯粹是 ICCS API 包装层丢弃返回值。通过提交 API 的效果：EUF-CMA 失效（翻转消息位仍验证通过）。测试框架报告密码学失败；改为 `return result;` 后 KAT 文本匹配。
- **(a) 公钥和签名包含规范未定义的 12 字节自描述参数头。** `serialize_param` 将 (λ, n, k, k1, k2, w) 编码为六个小端 `uint16`，放在 pk 和 σ 头部（`SIG_AlgorithmInstance.c:21-41`）；`deserialize_pk`/`deserialize_sn` 从传入缓冲区而非编译期常量获取工作参数，包括验证重量 w。`uvw_verify` 先执行 `memcmp(&pk.param, &sign.param, …)`，所以仅修改 σ 的攻击失败，但编码相较 §1.4/§1.5（pk : R、σ = (e, r)）不规范，也是下述大小与规范不一致的原因。
- **(a/大小) 全部 pk 和 σ 比规范表 1 大约 26.5 %。** 代码将 F3 向量按两个 64 位字平面（r0、r1）位切片存储，即每个三元符号 2 位，逐行填充到 64 位：`pk = 12 + (n−k)·(1+⌈(k−1)/64⌉)·8·2`、`σ = 12 + λ/8 + (1+⌈(k−1)/64⌉)·8·2`（`pk_serialized_size`、`sn_serialized_size`，SIG_AlgorithmInstance.c:43-53）。表 1 引用熵界 k·(n−k)·log₂3 位。两者可以同时成立，但提交产物为 5.90 MB / 23.04 MB / 95.16 MB，而非 4.44 / 17.41 / 71.85 MiB，σ 为 1244 / 2444 / 4956 B，而非 977 / 1934 / 3928 B。密钥和签名未采用每字节 5 个三元符号打包（`hash_to_vf3` 内部采用该方法）。
- **(a，轻微) `sig_verify` 忽略 `pk_len_bytes` 和 `sn_len_bytes`**，`deserialize_*` 根据刚解析的头部读取固定数据量，因此短缓冲区会被越界读取。`sig_sign` 检查 `sk_len_bytes`。
- **(a，性能/代码整洁性) 签名路径遗留调试插桩。** `uvw_sign`（uvw.c）每次签名向 stderr 打印 `DBG_SIGN:` 行，`uvw_verify` 每次验证打印 `DBG_VFY:`，泄露内部汉明重量。更严重的是，诊断块对单项式置换执行 O(n²) 重复扫描（`for i … for j>i … if (sk.d->p[i] == sk.d->p[j])`），即 L1 每次签名约 4.7·10⁷ 次迭代，L3 约 7.6·10⁸ 次，仅用于打印 `p_dups`。
- **(c，等价) 记录缓存：** 在 `-DUSE_API_PKC` 下，`uvw_hash_update` 将整个消息累积到 `realloc` 缓冲区，`uvw_hash_read` 在消耗首字节前至少生成 64 KiB 的 `pseudoXOF` 输出（uvw.c:58-79）。输出与流式 XOF 等价，但内存消耗大。

未验证：算法 4 的 D2 分布（规范未固定；uvw.c 的 `dec_z` 获取 `t = csprng_get_size_t() % (h_z->n_col −
h_z->n_row + 1)`，即 [0, k2] 上均匀分布，似乎符合规范“[0,k2] 上的分布 D2”，但未重新推导 §2.3 的分布匹配分析，而此步骤是“签名与随机重量 w 向量不可区分”声明的基础）。未重新推导步骤 7 中 (Dᵀ)^{-1} 与 D 的约定。未审计 §3 安全分析。
