# kem-10 C-Multi-UR-AG：算法概述

[English](pseudocode-en.md)

**秩度量**下基于编码的 KEM。IND-CPA PKE 由增广
Gabidulin（AG）码构成，并用两个随机 F_{q^m} 线性码掩盖；安全性归约
（按规范为紧归约）至 **RSL**（秩支撑学习）问题，即
RSD 的多实例变体。通过带隐式拒绝的**加盐
Fujisaki–Okamoto 变换**得到 IND-CCA2 KEM。

规范：`kem-10-spec.pdf`（33 页），§3“规范”（算法
2–5 = PKE，算法 6–9 = KEM），§4“参数”（表 2 和 3）。

## 参数

规范表 2（p. 13）。全部实例 q = 2。

| 参数 | Level-128 | Level-256 | Level-512 | 含义 |
|---|---|---|---|---|
| m | 79 | 127 | 181 | F_{q^m} 的扩张次数 |
| n | 35 | 45 | 67 | 随机 [2n,n] 码的维数／H 为 n×n |
| t | 79 | 127 | 181 | AG 支撑向量 g 的秩权重 |
| k | 3 | 3 | 4 | AG 码维数 = F_{q^m} 上的明文长度 |
| N1 | 11 | 15 | 19 | 折叠矩阵的行数 |
| N2 | 16 | 16 | 21 | 折叠矩阵的列数 |
| w1 | 8 | 10 | 12 | 秘密 (X,Y) 的秩权重 |
| w2 | 9 | 11 | 14 | 加密随机量的秩权重 |
| r = w1·w2 | 72 | 110 | 168 | AG 解码器必须纠正的错误权重 |
| DFR（规范表 3） | 2^-148 | 2^-268 | 2^-598 | 解封装失败率 |
| 经典安全性 | 2^170 | 2^276 | 2^530 | 比特数（规范自身声明，MM 攻击） |
| 量子安全性 | 2^85 | 2^138 | 2^265 | 经典成本的平方根（规范模型） |
| 声明级别 | 128 | 256 | 512 | 比特 |

尺寸（字节），规范（表 1/3）与构建的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| CMultiURAG-128 | 3866 | 3866 | 94 | 3960 | 7332 | 7332 | 64 | sk 不同 |
| CMultiURAG-256 | 10780 | 10780 | 112 | 10892 | 15304 | 15304 | 64 | sk 不同 |
| CMultiURAG-512 | 28866 | 28866 | 155 | 29021 | 40926 | 40926 | 64 | sk 不同 |

sk 差值恰好为公钥：实现 sk = 64（种子）+ ceil(mk/8)（sigma）+
pk，规范 sks = ceil(mk/8) + 64。分类见下文。

## 伪代码

### PKE.KGen（规范算法 3）
```
1. g  <- S_t^{N1 N2}            (rank-t support vector) from seed theta1
2. H  <- F_{q^m}^{n x n}                                 from seed theta1
3. (X;Y) <- S_{w1,1}^{2n x N1}  (rank w1, 1 in Supp(X))  from seed theta2
4. S = X + H·Y  in F_{q^m}^{n x N1}
   pk = (g, H, S)  [in practice: theta1 || S], sk = (X, Y) [in practice: theta2]
```
### PKE.Enc(pk, m; theta)（规范算法 4）
```
1. G <- k x (N1 N2) generator matrix of the AG code defined by g
2. (R1; E; R2) <- S_{w2}^{(2n+N1) x N2}   sampled from seed theta
3. U = R1 + H^T R2                     in F_{q^m}^{n x N2}
   V = Fold(m·G) + E + S^T R2          in F_{q^m}^{N1 x N2}
   ct' = (U, V)
```
### PKE.Dec(sk, ct')（规范算法 5）
```
1. W = V - Y^T U = Fold(m·G) + (X^T R2 - Y^T R1 + E)     // error rank <= w1 w2 = r
2. m = AG.Decode(UnFold(W))                              // Algorithm 1, WBL decoder
```
### AG.Decode（规范算法 1，WBL 重构）
```
1. run the WBL linearized-polynomial reconstruction [7, Alg. 5] -> (N1, W1)
2. u(x) = N1, v(x) = W1;  f(x) = v(x) \ u(x)              // left division
3. if deg_q f <= k-1 and ||y - f(g)||_R <= r:  return f, e = y - f(g)
   else: return  _|_                                      // failure symbol
```
### KEM.KGen（规范算法 7）
```
1. (pk', sk') <- PKE.KGen(par)
2. sigma <-$ F_{q^m}^k
3. pk = pk';  sk = (sk', sigma)
```
### KEM.Encaps（规范算法 8）
```
1. m <-$ F_{q^m}^k ;  salt <-$ {0,1}^512
2. theta = G(pk, m, salt)
3. ct' <- PKE.Enc(pk, m; theta);  ct = (ct', salt)
4. K = H(pk, m, ct', salt)
```
### KEM.Decaps（规范算法 9）
```
1. parse sk = (sk', sigma), ct = (ct', salt)
2. m <- PKE.Dec(sk', ct');  theta = G(pk, m, salt)
3. ct'' <- PKE.Enc(pk, m; theta)
4. if ct'' != ct':  K = H(pk, sigma, ct', salt)   // implicit rejection
   else:            K = H(pk, m,     ct', salt)
```
哈希（规范 §3.1）：G 和 H 是 NGCC `pseudohash` 构造（SM3 +
HMAC-SM3），输出 64 字节；种子扩展器采用 NGCC 版本，种子为 64 字节；
盐为 512 比特。

## 实现与规范的对照

已检查：`src/CMultiURAG-<n>/src/{kem.c, cmultiurag.c, augmented_gabidulin.c,
qpoly.c, parameters.h}` 和 `lib/random_source/random_source.c`；全部三个
实例检查常数，128 级别深入检查算法流程。

一致之处：
- 全部三个实例 `src/parameters.h` 的 m、n、k、t、N1、N2、w1、w2、r
  均与表 2 精确一致（每个实例抽查全部 9 个常数，
  而不只是 3–6 个）。
- `CMULTIURAG_SALT_BYTES 64` = 规范的 512 比特盐；G 和 H 均为
  输出 64 字节的 `pseudohash(512, ...)`，符合 §3.1。
- FO 变换存在且完整：`cmultiurag_decaps`
  （`src/kem.c`）执行重加密和比较，并在常数时间内选择 sigma 或 m
  （OR 累加器 + XOR 选择，不根据比较结果分支）。
- 哈希输入逐字节符合算法 8/9：`G_in = pk || m || salt`、
  `H_in = pk || m || U || V || salt`，拒绝路径使用相同缓冲区
  （仅将 `m` 替换为 sigma），因此按证明要求绑定公钥和密文。

差异：
- **(b) 规范表低报 sk 尺寸。** 实现 sk = `sk_seed(64) || pk ||
  sigma(ceil(mk/8))`（`src/kem.c` 密钥生成、布局注释；`parameters.h:9`），
  即 3960 / 10892 / 29021 字节。规范表 1/3 的公式
  `ceil(mk/8) + 64` 给出 94 / 112 / 155，省略了规范自身
  算法 9 需要的公钥副本（Decaps 计算 G(pk,...) 并用公钥重新运行 PKE.Enc）。
  每个实例的差值都恰好为公钥尺寸，因此这是
  规范尺寸公式不完整，而非代码缺陷，但
  公布的 sk 数值低估了 40–190x。
- **(a) 解码器没有失败路径。** 规范算法 1 第 5–8 行验证
  `deg_q f <= k-1` 和 `||y - f(g)||_R <= r`，否则返回 `_|_`。
  `rbc_augmented_gabidulin_decode()`
  （`src/CMultiURAG-128/src/augmented_gabidulin.c:94`）返回 `void`，
  无条件将重构 f 的前 k 个系数写入
  m（约第 ~283 行，`rbc_vec_set(m, qtmp1->values, gc.k)`）；次数
  检查和权重检查均未执行，且 `qpoly.c` 在次数溢出时返回的 `INVALID_PARAMETERS`
  代码（例如 `qpoly.c:81, 111, 409, 450`）
  被所有调用方丢弃。诚实密文的正确性仍成立，
  CCA 安全性仍依赖 FO 重加密检查，但这最可能解释已经记录的畸形
  密文崩溃（`security_findings.md`：CMultiURAG-128
  零密文触发栈破坏，CMultiURAG-256/512 触发 SIGSEGV）：超出权重的错误
  向量使 q 多项式次数超过 `max_degree_N` 分配范围，
  而不是被拒绝。此处未重新测试（构造输入不在范围内）。
- **(a) Decaps 消耗随机性。** 规范算法 9 是确定性的。
  实现的解码器每次调用从 `RANDOM_SOURCE_PRNG` 抽取 `n` 个随机 F_{q^m} 元素
  （`augmented_gabidulin.c:120–126`，在第
  196–201 行用作常数时间掩码），该来源就是全局 `drng_algorithm`
  （`lib/random_source/random_source.c:50`）。因此解封装推进
  共享 DRNG 流。掩码使用看起来不改变输出，KAT 也通过，
  但“Decaps 从 KAT DRNG 抽取随机数”偏离规范文本，
  并使任何共享 DRNG 部署中的解封装依赖调用顺序。
- **(c) 等价优化。** 密文比较在序列化
  字节串上完成，而不是矩阵；sk 存储密钥生成种子
  而非 (X,Y)，并重新展开它。两者均为标准做法，不改变输出。

未验证：未逐行对照 [7, Algorithm 5] 检查 WBL 重构循环本身，
也未重新计算声明的 DFR 数值。
