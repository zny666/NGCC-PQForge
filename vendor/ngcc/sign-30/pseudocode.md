# sign-30 TRINE：算法概要

[English](pseudocode-en.md)

TRINE 是基于三线性形式上的群作用的 Fiat–Shamir 签名：困难性假设为（承诺搜索）三线性形式等价问题 psTFE / ℓ-psTFE，与 MEDS（矩阵码等价）和 ALTEQ（交替 TFE）同属张量同构类。GMW 身份识别协议通过 Fiat–Shamir 实现非交互性；相较 MEDS/ALTEQ 的创新是响应为*余秩为一的射影点*（n 维向量），而非完整 GL(n,q) 矩阵，承诺为受挑战公开形式的余秩一**规范形** CF(φ, û)。

规范：`sign-30-spec.pdf`（23 页），§2.4（规范形，算法 1–4）、§3（方案，算法 5–8）、§3.5（大小公式）、§4.1（参数表）。

## 参数

| 参数 | 128-Bal | 256-Bal | 512-Bal | 128-SS | 256-SS | 512-SS | 含义 |
|---|---|---|---|---|---|---|---|
| n | 22 | 40 | 81 | 22 | 40 | 81 | 全部 3 种模式的张量维度 |
| q | 4093 | 4093 | 4093 | 4093 | 4093 | 4093 | 素域阶（⌈log2 q⌉ = 12） |
| r | 138 | 271 | 534 | 61 | 116 | 232 | 并行 FS 轮数 |
| K | 52 | 104 | 211 | 36 | 76 | 149 | 非基础挑战数 |
| X | 1 | 1 | 1 | 4 | 4 | 4 | 非基础公开形式数（共 X+1 个形式） |
| λ | 128 | 256 | 512 | 128 | 256 | 512 | 声称的经典安全性（位） |

规范 §3.5：PubKey = X·n³·⌈log q⌉ + 2λ 位，PriKey = 2λ 位，Sig = (r−K+2)·λ + K·n·⌈log q⌉ 位。

大小（字节），规范（表 1–2）与已构建参考库对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| TRINE-128-Balanced | 16004 | 16004 | 32 | 32 | 3124 | 3156 | sig **+32** |
| TRINE-256-Balanced | 96064 | 96064 | 64 | 64 | 11648 | 11712 | sig **+64** |
| TRINE-512-Balanced | 797290 | 797290 | 128 | 128 | 46437 | 46565 | sig **+128** |
| TRINE-128-ShortSig | 63920 | 63920 | 32 | 32 | 1620 | 1652 | sig **+32** |
| TRINE-256-ShortSig | 384064 | 384064 | 64 | 64 | 5904 | 5968 | sig **+64** |
| TRINE-512-ShortSig | 3188774 | 3188776 | 128 | 128 | 23544 | 23672 | pk **+2**，sig **+128** |

## 伪代码

### 规范形（规范算法 1–4）
```
Corank1Cal(φ):                                   # Alg. 1
  repeat  u <-$ F_q^n  until rank(Φ_U(u)) = n-1;  return u

BuildUVW(M, u1):                                 # Alg. 2
  if rank(Φ_U(u1)) != n-1: return ⊥
  L_U <- (u1); L_V, L_W <- ()
  for i = 1..n:
     v_i <- LKer(Φ_U(u_i));  if v_i in span(L_V): return ⊥;  append
     if rank(Φ_V(v_i)) != n-1: return ⊥
     w_i <- RKer(Φ_V(v_i));  if w_i in span(L_W): return ⊥;  append
     if i = n: break
     if rank(M(w_i)) != n-1: return ⊥
     u_{i+1} <- LKer(M(w_i))
     if rank(Φ_U(u_{i+1})) != n-1 or u_{i+1} in span(L_U): return ⊥;  append
  return (U,V,W) = (cols u_i | v_i | w_i)   if det U·det V·det W != 0

DiagonalNormalize(M,U,V,W):                      # Alg. 3
  M~_k <- U^T M(w_k) V,  k = 1..n
  a_i = (M~_1)_{i,2}, b_j = (M~_1)_{1,j}, c_k = (M~_k)_{1,2}   (3<=i,j,k<=n)
  d1=(M~_1)_{1,2}, d2=(M~_5)_{2,3}, d3=(M~_2)_{1,3}, d4=(M~_2)_{2,1}
  if any of a,b,c,d is 0: return ⊥
  f1=1, g2=1, h1=d1^-1; f_i=d1/a_i; g_j=d1/b_j; h_k=h1·d1/c_k
  f2=(g3 h5 d2)^-1, h2=(f1 g3 d3)^-1, g1=(f2 h2 d4)^-1
  return M̄_k = h_k · F · M~_k · G      (F=diag f, G=diag g, H=diag h)

CF(M, u) = DiagonalNormalize(M, BuildUVW(M,u))   # Alg. 4, ⊥-propagating
```

### KeyGen（规范算法 5，§3.2）
```
1  φ_X  <-$ TF(n,q)                        # base form, the (X+1)-th form
2  (A_i, B_i, C_i) <-$ GL(n,q)^3,  i = 0..X-1
3  φ_i  <- φ_X^{A_i,B_i,C_i}   for i = 0..X-1
4  pk = (φ_0, ..., φ_X),  sk = {(A_i,B_i,C_i)}
   §3.5: in practice sk is a 2λ-bit seed generating the 3X matrices, and
   φ_X in pk is a 2λ-bit seed; pk transmits only φ_0..φ_{X-1} explicitly.
```

### Sign（规范算法 6 + §3.4 非平衡挑战）
```
1  for i = 0..r-1:  repeat  a_i <- Corank1Cal(φ_X);  ψ_i <- CF(φ_X, a_i)
                    until  ψ_i != ⊥
2  cha  <- H(M || ψ_0 || ... || ψ_{r-1})  in {0,1}^{2λ}
3  (b_0,...,b_{r-1}) <- ParseHash(cha)     # exactly K indices have b_i != X
4  d_i <- A_{b_i}^{-1} a_i                 # A_X = B_X = C_X = I
5  S = (cha, d_0, ..., d_{r-1})
   §3.4: for the r-K rounds with b_i = X, d_i = a_i is independent of sk,
   so a λ-bit seed generating a_i is transmitted instead of an n-vector.
```

### Verify（规范算法 7）
```
1  for i = 0..r-1:  ψ'_i <- CF(φ_{b_i}, d_i)     (b from ParseHash(cha))
2  cha' <- H(M || ψ'_0 || ... || ψ'_{r-1})
3  (b'_0,...,b'_{r-1}) <- ParseHash(cha')
4  accept iff b'_i = b_i for all i         # spec compares challenges, not digests
```

### ParseHash（规范算法 8）
```
x_0,x_1,... <- XOF(digest)
b_i <- 0 for all i
repeat K times:
   sample α from BitLen(r) bits; reject if α >= r or b_α already set
   sample b_α from BitLen(X+1) bits; reject if b_α = 0 or b_α >= X+1
output (X - b_0, ..., X - b_{r-1})
```

哈希：规范仅假定 `H : {0,1}* -> {0,1}^{2λ}` 和一个 XOF，未指定具体原语。ICCS 构建（`-DUSE_ICCS`、`hashkdf.c`）在 2λ=256 时使用 `sm3hash(256,…)`，2λ=512/1024 时使用 `pseudohash(512/1024,…)`，XOF 使用 `pseudoXOF`；`-DUSE_SHA3` 构建则使用 SHAKE256。

## 实现与规范对照

已检查（参考源码树 `Implementations/Reference_Implementation/TRINE-*`，在 `TRINE-128-balanced` 实例阅读；六个实例目录除默认 `PARAMS` 外相同）：`trine.c`（`crypto_sign_keypair`/`crypto_sign`/`crypto_sign_verify`）、`corank1.c`（算法 1）、`canonical.c`（算法 2–4）、`triform.c`（群作用）、`util.c:178 trine_parse_hash`（算法 8）、`trine_codec.c`（编码）、`hashkdf.c`（H/XOF）、`params.h`（常量）。**未运行**（按要求，每条记录签名需数分钟至数小时）。

一致项：
- `params.h` 对全部六组参数准确包含规范表 1–2 的 (n,q,r,K,X,λ)，`TRINE_q_bits 12`；已抽查全部六组，均一致。
- `crypto_sign_keypair`（trine.c:178）是算法 5 的种子形式：一个秘密种子 -> 公开种子 -> 基础形式 φ_X，再由从秘密种子扩展的 (A_i,B_i,C_i) 执行 X 次拉回。sk = 2λ 位种子，与 §3.5 一致。
- `trine_parse_hash`（util.c:178–238）对应算法 8，包括最终 `X − b_i` 反转和两个拒绝循环。
- `crypto_sign_verify`（trine.c:493）对应算法 7：重新计算全部 ψ'_i、重新哈希、重新解析，仅在解析挑战向量相等时接受（`trine_challenges_equal`），另有重量检查 `trine_challenges_valid`（恰好 K 个非基础挑战）和精确 `siglen == TRINE_SIG_BYTES` 检查。未发现反向或跳过的检查；所有失败均归入 `result = -1`。

差异：
- **(a) 签名比规范自身公式大 2λ 位。** `params.h` 将签名布局设为 `responses || base_seeds || digest(2λ) ||
  salt(2λ)`（`TRINE_digest_bytes`/`TRINE_salt_bytes` 均为 `2*TRINE_lambda_bytes`，`TRINE_SIG_BYTES = TRINE_SALT_OFFSET + TRINE_salt_bytes`，params.h:170–188）。§3.5 的 `SigSize = (r−K+2)·λ + K·n·⌈log q⌉` 计入摘要但未计盐，因此每个等级恰好增加 +2λ 位（+32/+64/+128 B），与已构建库一致。这是有意增强（每签名盐输入轮次承诺 XOF，`trine.c:44 trine_init_round_xof`），规范从未提及，因此规范表 1–2 的大小对提交代码而言有误。
- **(b) 512-ShortSig 公钥为规范的 3188774 与实现的 3188776，相差 +2 字节。** 这是规范算术处理的产物，而非代码缺陷：一个三线性形式为 n³·12 = 6377292 位 = 797161.5 字节，代码*逐形式*向上取整（`TRINE_EXPECTED_TRIFORM_BYTES 797162`），§3.5 则对 X 倍总量取整一次。其他 pk 大小均完全一致。
- **(c) 盐未绑定到 Fiat–Shamir 记录。** `crypto_sign` /`crypto_sign_verify` 仅吸收 `M || ψ_0 || … || ψ_{r-1}`。签名端将盐输入全部 r 轮承诺推导（`trine.c:373-379`），验证端却仅在 r−K 个基础轮次使用它（`trine.c:613-619`），从响应重算 K 个非基础 ψ 时不用盐（`trine.c:599-603`）。因此仅通过 r−K 个基础 ψ 间接承诺盐，K 个非基础轮次完全不绑定。并非规范偏差（规范没有盐），但盐未达到通常的多目标绑定。
- **(d) 无界记录缓存（资源，ICCS 构建）。** `-DUSE_ICCS` 下没有流式哈希：`trine_hash_absorb`（hashkdf.c:266）追加至 `realloc` 缓冲区，最终才求哈希。记录为 M 加 r 个大小为 `TRINE_TRIFORM_BYTES` 的编码形式：TRINE-512-Balanced 约 534 × 797162 B ≈ 425 MB，512-ShortSig 约 185 MB，每次签名和验证均如此。正确性不受影响；内存特征未写入规范。

另已检查且一致：`canonical.c:83 compute_normalization_diagonals` 以免求逆形式复现算法 3，设置 `f1=1, g2=1, h1=d1^-1`、`f_i=d1/a_i`、`g_j=d1/b_j`，计算 `f2 = b3·c5/(d1·d2)`、`h2 = b3/(d1·d3)`、`g1 = (f2·h2·d4)^-1`，展开后与规范 `f2=(g3h5d2)^-1, h2=(f1g3d3)^-1, g1=(f2h2d4)^-1` 完全相同；锚点读取位置与规范索引一致（从 0 开始的 `M1[1]`、`M5[…]`、`M2[…]`）。

未验证：未对全部 n 执行 `canonical.c`/`matrixelim.c` 或与算法 2–3 进行差分测试；按要求未运行方案。未审计 §5 安全归约声明。
