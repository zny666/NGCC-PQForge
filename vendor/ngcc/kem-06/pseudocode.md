# kem-06 BRA：算法概述

[English](pseudocode-en.md)

BRA（“使用增广 Gabidulin 码的分块 RQC”）是一种**基于秩度量编码**的
KEM：在理想分块秩伴随式译码（IBRSD）问题上构建 RQC／理想码风格的
IND-CPA PKE，并通过**加盐 Fujisaki–Okamoto
变换**（隐式拒绝）提升至 IND-CCA2。加密使用**增广
Gabidulin（AG）`[n,k]_{q^m}` 码**编码消息；解密去除理想码掩码，并运行
**类 Welch–Berlekamp（WBL）q 多项式重构解码器**。

规范：`kem-06-spec.pdf`（35 页，**英文**；`中文资料/` 仅含
中文基本信息和知识产权声明，不含算法规范）。§3.2 算法 1
（解码器）、§3.3 算法 2–5（PKE）、§3.4 算法 6–9（KEM）；参数 §4，表 2–3。

## 参数

| 参数 | BRA-128 | BRA-256 | BRA-512 | 含义 |
|---|---|---|---|---|
| q | 2 | 2 | 2 | 基域 |
| m | 67 | 83 | 127 | 扩张次数，`F_{q^m}` |
| n | 121 | 161 | 221 | 码长／环次数 |
| k | 4 | 4 | 5 | AG 码维数 |
| t | 67 | 83 | 127 | 生成元 `g` 的秩权重（= m） |
| w_x, w_y | 4, 5 | 5, 5 | 6, 6 | 私钥秩权重 |
| w_r1, w_r2, w_e | 5, 5, 8 | 6, 6, 8 | 7, 8, 8 | 加密随机量权重 |
| r | 53 | 68 | 98 | 待译码错误秩，`r = w_x·w_r2 + w_y·w_r1 + w_e` |
| 译码界 | 58 | 78 | 108 | `min((n−k)/2, t−k)` ≥ r（定义 3.4） |
| P(X) | X^121+X^18+1 | X^161+X^18+1 | X^221+X^8+X^6+X^2+1 | 环模多项式 |
| DFR | 2^−130 | 2^−262 | 2^−523 | 定理 3.1 |
| 声称的安全性 | 128（2^189 MM） | 256 (2^304) | 512 (2^556) | 比特数，规范表 3 |

尺寸（字节），规范表 3 与构建的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| BRA-128 | 1078 | 1078 | 98 | **1176** | 2092 | 2092 | 64 | pk/ct/ss 一致，**sk 不一致** |
| BRA-256 | 1735 | 1735 | 106 | **1841** | 3406 | 3406 | 64 | pk/ct/ss 一致，**sk 不一致** |
| BRA-512 | 3573 | 3573 | 144 | **3717** | 7082 | 7082 | 64 | pk/ct/ss 一致，**sk 不一致** |

规范公式 `pks = ceil(mn/8)+64`、`cts = 2·ceil(mn/8)+64`、`sks = ceil(mk/8)+64`
精确复现实现的 pk/ct。sk 差值恰好为 `+pks`：实现
存储 `sk = sk_seed(64) ‖ sigma(ceil(mk/8)) ‖ pk`，即规范的 `sks` **加上
缓存的公钥副本**（`src/parsing.c:33-37`）。这是有意设计，但规范表 3 的
sk 列未描述交付格式。

## 伪代码

### KeyGen（规范算法 3 + 算法 7）
```
g ←θ1 S_t^n ;  h ←θ1 F_{q^m}^n          # g = rank-t generator of the AG code
(x,y) ←θ2 S_{(w_x,w_y)}^{(n,n)}         # supports of x,y form a direct sum
s = x + h·y                             # in R = F_{q^m}[X]/<P(X)>
σ ←$ F_{q^m}^k
return pk = (g,h,s),  sk = ((x,y), σ)
```

### Encaps（规范算法 8，调用算法 4）
```
m ←$ F_{q^m}^k ;  salt ←$ {0,1}^512 ;  θ = G(pk, m, salt)
                                        # PKE.Enc(pk, m; θ):
  G_AG = k×n generator matrix of AG_{k,t}^g  (rows g, g^q, ..., g^{q^{k-1}})
  (r1, e, r2) ←θ S_{(w_r1,w_e,w_r2)}^{(n,n,n)}
  u = r1 + h·r2 ;  v = m·G_AG + s·r2 + e
ct = (u, v, salt) ;  K = H(pk, m, u, v, salt)      # 64 bytes
```

### Decaps（规范算法 9，调用算法 5 和秩度量解码器算法 1）
```
parse sk = ((x,y), σ, pk);  parse ct = (u, v, salt)
z = v − u·y = m·G_AG + (x·r2 + e − r1·y)    # Alg. 5 step 1; residual error rank
                                            #  ||x·r2+e−r1·y||_R ≤ r = w_x w_r2+w_y w_r1+w_e
--- RANK-METRIC DECODING: AG.Decode(g, z), spec §3.2 Alg. 1 (WBL) -----------
 # radius min((n−k)/2, t−k);  DFR ≤ γ_q·q^{a(t+r−a−n)}, a = t−k−r+1 (Thm. 3.1)
 1. Solve LR(g, z) (Def. 3.7) by the Welch–Berlekamp-like algorithm on q-polys:
      init:  A = annihilator q-poly of g_1..g_k ;  I = interpolator of z_1..z_k
             V0 = 0, V1 = X ;  discrepancies u0[i]=A(g_i)−V0(z_i), u1[i]=I(g_i)−V1(z_i)
      for i = k..n−1: pick next non-zero discrepancy; e1 = −u1[i]^q/u1[i],
             e2 = −u0[i]/u1[i];  (N0,V0) ← (N1^q−e1·N1, V1^q−e1·V1);
                                 (N1,V1) ← (N0−e2·N1,  V0−e2·V1)
      giving deg_q V ≤ (n−k)/2 and deg_q N ≤ k+(n−k)/2−1
 2. f(X) = V \ (N ◦ A) + I                 # symbolic left division (Loidreau's trick)
 3. Alg. 1 lines 5-8: if deg_q f ≤ k−1 and ||z − f(g)||_R ≤ r → (f, e := z−f(g))
                      else → ⊥
 4. m = first k coefficients of f
----------------------------------------------------------------------------
(u',v') = PKE.Enc(pk, m; G(pk, m, salt))          # re-encryption
if m = ⊥ or (u',v') ≠ (u,v) :  K = H(pk, σ, u, v, salt)   # implicit rejection
else                        :  K = H(pk, m, u, v, salt)
```
哈希：`G` 和 `H` 是 NGCC `pseudohash`（SM3 / HMAC-SM3），输出 512 比特（§3.1）；
`G` 为加密采样器提供种子，`H` 输出共享秘密。随机性来自 NGCC
SM3-DRBG（55 字节状态），使用以 64 字节播种的种子扩展器。

## 实现与规范的对照

已检查：`src/BRA-*/src/{kem.c,bra.c,augmented_gabidulin.c,qpoly.c,parsing.c,parameters.h}`
及 `src/rbc-{67,83,127}/`，按 `kem-06/Makefile` 配置。仅静态阅读，
未构建或执行任何内容。

**参数抽查**（全部三个实例抽查 q,m,n,k,w_x,w_y,w_r1,w_r2,w_e 及四个尺寸
宏）：`parameters.h` 与规范表 2 精确一致，
`r = w_x·w_r2 + w_y·w_r1 + w_e` 在全部三种情况下复现表 2 的 r（53/68/98），
均在 `min((n−k)/2, t−k)` 内。`BRA_SALT_BYTES 64` 与 §3.1 的 512 比特盐一致；
`BRA_SHARED_SECRET_BYTES 64` 与 `|K|` 一致。

一致之处：加盐 FO 变换完整；`kem.c:222` 绑定
`G = pseudohash(pk ‖ m ‖ salt)`，`kem.c:268` 绑定 `H = pseudohash(pk ‖ m|σ ‖ u ‖ v ‖ salt)`
（如算法 8/9 所述绑定公钥和密文）；重加密比较（`kem.c:249-252`）
使用不短路的 OR 累加器，m/σ 选择（`kem.c:257-259`）采用
无分支 XOR 掩码，符合 §5 的“常数时间”声明。

差异：

- **(a) 偏离：解码器从不报告失败。**
  `rbc_augmented_gabidulin_decode()` 返回 `void`
  （`src/BRA-128/src/augmented_gabidulin.h:29`，函数体 `augmented_gabidulin.c:94-312`）。
  规范算法 1 第 5–8 行要求检查 `deg_q f ≤ k−1` **和** `‖y − f(g)‖_R ≤ r`
  并返回 `⊥`；代码没有任何一项检查。`m` 无条件取自
  `qpoly->values[0..k-1]`（`augmented_gabidulin.c:283`）。因此 Decaps 完全依赖
  FO 重加密比较，这对 KEM 是可靠的，但不是算法 1。
- **(a/c) 偏离：译码半径。** 代码使用 `t = (n−k)/2`
  （`augmented_gabidulin.c:100`）作为重构半径，从未显式表示
  规范的 `r` 或 `min((n−k)/2, t−k)` 中的 `t−k` 分支。`parameters.h`
  中没有任何 `BRA_PARAM_R` 或 `BRA_PARAM_T` 宏。全部三个参数集均满足
  `(n−k)/2 ≤ t−k`，因此半径数值正确，但仅凭常数
  无法验证 AG 特有的界。
- **(a) 已知崩溃：解码器 q 多项式层中的未检查路径。**
  `security_findings.md` 记录 BRA-128 在比特翻转、全零及错误密钥密文上出现
  `*** stack smashing detected ***`（退出码 −6），BRA-256 在全零及
  错误密钥密文上也出现该错误。静态可见的未检查路径位于 WBL 后端：
  `rbc_qpoly_left_div2()`（`src/BRA-128/src/qpoly.c:556-609`）设置 `int i = k-1;`，
  并在 `while(rtmp->degree >= b->degree)` 每轮执行一次 `i--`，**没有下界**，
  随后将 `i` 传给 `rbc_qpoly_mul2(t, b, s, capacity, i)`，其参数为
  **`uint32_t p2_degree`**（`qpoly.c:449`）。畸形密文使残余错误
  秩 ≫ r，余式次数远超诚实情况，循环执行超过
  `k` 次，`i` 回绕至约 ~2^32，而 `mul2` 的 `for(j = 0; j <= p2_degree; ++j)` 通过
  `o->values[(i+j) % RBC_<m>_FIELD_M]`（`qpoly.c:457-465`）索引远超
  分配的系数数组。`mul2` 的唯一保护（`qpoly.c:450`）使用*实际*次数检查
  `o->max_degree < p1->degree + p2->degree`，但循环由*传入*的次数参数
  驱动，因此没有限制写入；单独的
  `% FIELD_M` 约简仍允许最大为 `m−1`（66/82/126）的索引，而数组的
  `max_degree+1` 可能小至 `t+1`。**尚未**动态确认：按任务
  安全规则，未运行任何 BRA 二进制或库，也未生成构造输入。
- **(b) 命名问题。** `parameters.h` 将 64 字节哈希输出命名为 `SHA512_BYTES`，并附有
  “SHA2_512 and SHA3_512”注释，构建还链接 XKCP Keccak，而 §3.1 指定
  SM3/HMAC-SM3 `pseudohash`。调用点确实使用 `pseudohash()`（`kem.c:126,141,222,268`），
  因此这是遗留 RQC 命名，不是功能偏离。

未验证：仅略读 rbc 域／理想环运算；未独立检查定理 3.1 的 DFR、
解码器本身的常数时间性质（WBL 循环有掩码，但
未审计 `rbc_elt_inv`/`rbc_elt_nth_root`）以及 §7 的安全估计。
