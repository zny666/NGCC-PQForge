# kem-07 BRQC (Blockwise RQC)：算法概述

[English](pseudocode-en.md)

**秩度量**下基于编码的 KEM。BRQC.PKE 是 RQC 风格的准循环（理想码）
加密，其 IND-CPA 安全性紧归约至**理想分块秩伴随式
译码（IBRSD）**问题（分块即每块支撑构成直和的和秩错误，
定义 2.3）；带隐式拒绝的**加盐 Fujisaki–Okamoto** 变换得到
IND-CCA2 KEM。消息恢复使用公开的 **Gabidulin 码**，通过
类 Welch–Berlekamp（WBL）线性重构算法译码；DFR 声称为*零*
（确定性译码），而非概率型。

规范：`kem-07-spec.pdf`（34 页），§3“规范”（算法 1–9），§4
“参数”。规范为**英文**；`中文资料/` 目录仅包含基本信息和
知识产权声明表的中文版，不含算法规范。

## 参数

| 参数 | BRQC-128 | BRQC-256 | BRQC-512 | 含义 |
|---|---|---|---|---|
| q | 2 | 2 | 2 | 基域 |
| m | 127 | 163 | 229 | 扩张次数，F_{q^m} |
| n | 119 | 161 | 227 | 码长／环次数 |
| k | 3 | 3 | 3 | Gabidulin 维数（明文长度） |
| w_x, w_y | 5, 5 | 5, 6 | 6, 7 | 私钥块秩权重 |
| w_r1, w_r2, w_e | 5, 5, 8 | 6, 7, 8 | 8, 8, 8 | 加密块秩权重 |
| r | 58 | 79 | 112 | 译码秩权重 = w_x·w_r2 + w_y·w_r1 + w_e |
| ⌊(n−k)/2⌋ | 58 | 79 | 112 | Gabidulin 纠错界（r 必须 ≤ 此值） |
| P(X) | X^119+X^8+1 | X^161+X^18+1 | X^227+X^10+X^9+X^4+1 | 不可约，R = F_{q^m}[X]/⟨P⟩ |
| 盐长度 | 512 | 512 | 512 | 比特 |
| 声称的安全性 | 经典 2^181 / 量子 2^90 | 2^295 / 2^147 | 2^566 / 2^283 | 规范表 3（MM 攻击） |

尺寸（字节）：规范（表 3）与构建出的参考库对照：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| BRQC-128 | 1954 | 1954 | 112 | **2066** | 3844 | 3844 | 64 | sk 不一致 |
| BRQC-256 | 3345 | 3345 | 126 | **3471** | 6626 | 6626 | 64 | sk 不一致 |
| BRQC-512 | 6562 | 6562 | 150 | **6712** | 13060 | 13060 | 64 | sk 不一致 |

规范公式适用于 pk（⌈mn/8⌉+64）和 ct（2⌈mn/8⌉+64，其中 64 为盐）。
sk 差值恰好为 +pk 字节（见下文）。

## 伪代码

### KeyGen：算法 7（KEM）基于算法 3（PKE）
```
BRQC.PKE.KGen(par):                       # Algorithm 3
  1  g  <- F_{q^m}^n  from seed θ1, with ||g||_R = n (full weight m)
  2  h  <- F_{q^m}^n  from seed θ1
  3  (x, y) <- S^{(n,n)}_{(w_x,w_y)}  from seed θ2     # blockwise: Supp(x) ⊕ Supp(y)
  4  s  = x + h·y                                       # in R = F_{q^m}[X]/<P(X)>
     return pk' = (g, h, s), sk' = (x, y)

BRQC.KEM.KGen(par):                       # Algorithm 7
  1  (pk', sk') <- BRQC.PKE.KGen(par)
  2  σ <-$ F_{q^m}^k                                    # implicit-rejection secret
  3  return pk = pk', sk = (sk', σ)
```

### Encaps：算法 8 基于算法 4
```
BRQC.KEM.Encaps(pk):                      # Algorithm 8
  1  m <-$ F_{q^m}^k ;  salt <-$ {0,1}^512
  2  θ = G(pk, m, salt)                                 # 64-byte output, used as a seed
  3  ct' = BRQC.PKE.Enc(pk, m; θ):                      # Algorithm 4
       3a  G <- generator matrix of the [n,k]_{q^m} Gabidulin code defined by g
       3b  (r1, e, r2) <- S^{(n,n,n)}_{(w_r1,w_e,w_r2)} from θ   # direct-sum supports
       3c  u = r1 + h·r2 ;  v = m·G + s·r2 + e
  4  ct = (ct', salt) = (u, v, salt)
  5  K  = H(pk, m, ct', salt)                           # 64-byte shared secret
```

### Decaps：算法 9 基于算法 5，秩译码使用算法 1
```
BRQC.KEM.Decaps(sk, ct):                  # Algorithm 9
  1  parse sk = (sk'=(x,y), σ) ;  ct = (u, v, salt)
  2  m  <- BRQC.PKE.Dec(sk', (u,v)):                    # Algorithm 5
       2a  z = v - u·y = m·G + (x·r2 + e - r1·y)        # §3.3 correctness
           rank of the residual error is bounded by
             ||x·r2 + e - r1·y||_R <= w_x·w_r2 + w_y·w_r1 + w_e = r
           and parameters are chosen so r <= floor((n-k)/2)  => DFR is null
       2b  m = Gab.Decode(z)                            # Algorithm 1, WBL decoder:
             i.   solve LR(g, z): find q-polynomials (v(x), u(x)),
                  deg_q v <= r, deg_q u <= k+r-1, with v(z_i) = u(g_i)
                  init: u0 = annihilator of g1..gk, u1 = interpolator of z1..zk
                        on g1..gk, v0 = 0, v1 = x ; then iterate the
                        interpolation recurrence over i = k+1..n
             ii.  f(x) = v(x) \ u(x)      (symbolic left division)
             iii. if deg_q f <= k-1 and ||z - f(g)||_R <= r:
                    return m = coefficients of f, e = z - f(g)
                  else return ⊥
  3  θ = G(pk, m, salt)
  4  (u', v') = BRQC.PKE.Enc(pk, m; θ)                  # re-encryption check
  5  if (u', v') != (u, v)  or  m = ⊥ : K = H(pk, σ, ct, salt)
     else                              : K = H(pk, m, ct, salt)
```

哈希（§3.1）：`G` 和 `H` 是基于 **SM3 / HMAC-SM3** 的 NGCC `pseudohash`
构造，输出 64 字节；种子扩展器是以 64 字节播种的 NGCC 扩展器；DRBG 为
基于 SM3 的 NGCC DRNG（55 字节状态）。没有用于区分 G 和 H 的域分离标签，
仅由不同输入长度／结构提供分离。

## 实现与规范的对照

对照 `src/BRQC-128/` 检查（按 `Makefile`，即 `Implementations/Reference_Implementation/BRQC-128`；
256/512 实例仅在 `parameters.h` 和 `rbc-m` 子目录不同，
m = 127/163/229）。映射：`src/kem.c` = 算法 7/8/9，`src/brqc.c` = 算法 3/4/5，
`src/gabidulin.c` = 算法 1（秩译码），`src/qpoly.c` = q 多项式运算，
`src/parsing.c` = 序列化，`src/rbc-*/rbc_vspace.c` = 分块支撑采样。

**参数抽查**（全部三个实例的 `src/parameters.h`：q、m、n、k、全部五个权重、盐长度及
派生译码界）：`BRQC_PARAM_Q/M/N/K`
和 `BRQC_PARAM_W_x/W_y/W_r1/W_r2/W_e` 在三个参数集中均与规范表 2 精确一致。
`BRQC_SALT_BYTES 64` 对应 512 比特盐。`gabidulin.c:100` 设置 `t = (n-k)/2`，
即 58 / 79 / 112，与规范 r 列完全一致，确认 r = ⌊(n−k)/2⌋ 在
每个实例都紧贴界限（无余量，秩为 r+1 的错误不可纠正）。

一致之处：确实实现了分块（直和）结构；`brqc.c:70-81`
和 `:179-189` 抽取**一个**维数为 w_x+w_y（或
w_r1+w_r2+w_e）的满秩 F_q 子空间并切分，因此各块支撑按定义 2.3
构成直和。加盐 FO 存在，公钥、密文和盐绑定至 G 与 H
（`kem.c:98-141`、`:262-268`），拒绝路径无分支：遍历全部
2·VEC_N_BYTES 密文字节的 OR 累加器产生掩码，通过 XOR 选择 m/σ（`kem.c:233-259`），
符合 §5 的常数时间声明。

差异／说明：

- **(a) 私钥尺寸。** 规范表 3 声称 sks = ⌈mk/8⌉+64 = 112/126/150 字节，但
  实现存储 `sk = sk_seed(64) || σ(VEC_K_BYTES) || pk`（`kem.c:33`、`:65`），
  即 2066/3471/6712 = 规范值 + pk。这与观测值精确一致。需要公钥副本是
  因为 Decaps 哈希公钥（`kem.c:212`）并执行重加密；规范的尺寸表
  没有计入它。这是报告层面的偏离，不是安全漏洞。
- **(b) 算法 9 的规范歧义。** 第 3 行重新绑定 `ct ← Enc(...)`，因此第 4 行的
  `K := H(pk, σ, ct, salt)` 按字面指向*重加密*密文，而其在
  拒绝分支上不同于收到的密文。实现在两个分支都哈希**收到的**
  (u, v)（`kem.c:265-267`），这是标准且正确的 FO 解读。
- **(c) 解码器不返回 ⊥。** 算法 1 第 8 行返回 ⊥；`rbc_gabidulin_decode` 为 `void`，
  总会产生某个 m（`gabidulin.c:94`），完全依赖 FO 重加密
  检查拒绝。效果等价，但缺少规范显式的失败符号。
- **(c) 译码内部的随机性。** `gabidulin.c:120-126` 抽取随机向量，并在
  `rbc_elt_set_mask1/2`（`:196-201`）中用它实现无分支主元搜索。规范中没有这一点；
  它是 RQC 参考实现的常数时间机制，意味着 Decaps 消耗 PRNG
  输出。输出不受影响（按 `security_findings.md`，KAT 通过：3/3 PASS）。
- **（说明）** `Makefile` 链接 XKCP Keccak 源码，但没有 `src/*.c` 文件引用
  SHAKE/Keccak；所有哈希均按 §3.1 通过 `pseudohash`（SM3/HMAC-SM3）。
  Keccak 对象在本构建中是死代码。同样，`parameters.h` 的 `SHA512_BYTES`
  以 SHA2/SHA3 命名，但仅用于确定 64 字节 `pseudohash` 输出的尺寸。
- **未验证：** 未逐行阅读 `rbc-*` 域／多项式层（`rbc_elt.c`、`rbc_qre.c`），
  因此未确认底层 F_{q^m} 运算的常数时间性质，以及
  种子扩展器的精确字节消耗。对 `gabidulin.c:130-310` 的 WBL 插值递推
  仅作结构性阅读，未逐项对照 [8] 验证。
- `security_findings.md` 中追加／截断长度元数据的观察是固定尺寸缓冲区的 ABI
  现象，而非方案级密文可塑性。
