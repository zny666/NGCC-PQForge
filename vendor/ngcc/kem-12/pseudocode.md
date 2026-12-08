# kem-12 CTL ("Chase the Light")：算法概述

[English](pseudocode-en.md)

NTRU 格 KEM。公钥是 NTRU 商 h = f^-1 g mod q（困难性：判定 NTRU / DSPR）；加密为 **Ring-LWR**，即 c1 = round((h·s mod q)/k)，其中 s 是二进制秘密；解密利用 NTRU 陷门基 B_{f,g} 及预计算整数辅助向量 w 求解 2x2 线性系统（完全整数的 Babai/GGH 式解码器，不使用浮点数）。KEM 采用 FO 式构造：恢复 m，重新导出 s 与 c1 并比较。结构上属于 BAT KEM 家族，以 SM3/pseudoXOF 替代 BLAKE2。密钥生成的 NTRU 方程求解器需要 GMP（及 libquadmath）。

规范：`kem-12-spec.pdf`（58 页），§4（算法 1–6）及 §5（算法 7–9）；参数见 §3.4 表 1，安全性见表 2，大小见 §3.5.5 表 3。正文使用英语，部分公式使用中文排版。

## 参数

规范表 1（第 24 页）。R = Z[x]/(x^n+1)。

| 参数 | CTL_128 | CTL_256 | CTL_512 | 含义 |
|---|---|---|---|---|
| n | 512 | 1024 | 2048 | 环次数 |
| q | 257 | 769 | 3329 | 密文/公钥模数 |
| k | 2 | 4 | 8 | LWR 舍入除数，c1 = round(hs/k) |
| b | 128 | 192 | 416 | 列于表 1，正文从未定义 |
| sigma_f | 0.48 | 0.47 | 0.64 | 陷门采样器的标准差 |
| alpha | 1.17 | 1.23 | 1.40 | 陷门质量参数 |
| q' | 64513 | 64513 | 64513 | 辅助解码模数 |
| tau | 11.83 | 14.76 | 18.88 | 失败界参数 |
| DFR | 2^-196 | 2^-308 | 2^-426.1 | 解密失败概率 |
| 经典安全性（密钥恢复） | 2^137.6 | 2^256.3 | 2^512.5 | 规范表 2 |
| 量子安全性（密钥恢复） | 2^122.3 | 2^227.2 | 2^452.5 | 规范表 2 |
| 声明级别 | 128 | 256 | 512 | 比特 |

大小（字节），规范表 3 与实际构建参考库对比（使用 API 暴露的长格式 sk；全部编码均带 1 字节类型/级别头）：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| CTL-257-512 | 521 | 521 | 2953 | 2953 | 473 | 473 | 16 | 是 |
| CTL-769-1024 | 1230 | 1230 | 6030 | 6030 | 1006 | 1006 | 32 | 是 |
| CTL-3329-2048 | 3009 | 3009 | 15617 | 15617 | **2305** | **2353** | 48 | **否** |

规范还列出短格式私钥（417 / 801 / 3105 字节，仅含种子及 F，其余全部重新计算），实际构建的 API 未暴露此格式。

## 伪代码

### KeyGen（规范算法 1）
```
1. gamma = sqrt((k^2-1)/3)                       // distribution balancing
2. (f, g) <- Sampler_fg(R, q, alpha, xi)         // Algorithm 7, Fourier-domain
                                                 //   annulus sampling
3. if f or g not invertible mod q: goto 2
4. if || q*gamma * ( -gamma*fbar/(gamma^2 f fbar + g gbar),
                      gbar/(gamma^2 f fbar + g gbar) ) ||
        > q*gamma*sqrt(I(gamma,r,R)): goto 2     // trapdoor quality check
5. h = f^-1 g mod q
6. solve gF - fG = q for (F, G) in R             // NTRU equation
7. B_{f,g} = [[g, G], [f, F]]
8. w = ComputeVec(B_{f,g}, q', gamma)            // Algorithm 8
9. return (h, (B_{f,g}, w))
```
### Encrypt_base(h, q, k, s)（规范算法 2）
```
1. c1 = round((h*s mod q) / k)
2. e  = (h*s mod q) - k*c1
3. gamma = sqrt((k^2-1)/3)
4. if ||(gamma*s, e)|| > 1.08*sqrt(n(k^2-1)/6): return _|_
5. return c1
```
### Encrypt(h, q, k, m, seed)（规范算法 3）
```
1. s  <- Sample(U(R mod 2); seed)                // binary ring element
2. c1 <- Encrypt_base(h, q, k, s);  if c1 = _|_ return _|_
3. c2 = Hash_m(s) XOR m
4. return (c1, c2)
```
### Decrypt((c1,c2), h, (B_{f,g}, w), q, k, q')（规范算法 4）
```
1. c' = c1 * k
2. (e, s) <- Decode(B_{f,g}, w, q, q', 2, c')    // Algorithm 9
3. gamma = sqrt((k^2-1)/3)
4. if ||(gamma*s, e)|| > 1.08*sqrt(n(k^2-1)/6): return _|_
5. if c1 == round((h*s mod q)/k): m = Hash_m(s) XOR c2  else return _|_
6. return m
```
### Decode（规范算法 9）：陷门解码器
```
1. (Gd, Fd) = (q'G - g*w,  q'F - f*w)
2. c'  = (Q f c - f(Q mu_e 1) - g(Q mu_s 1))            mod qQ
3. c'' = (q'Q F c - F(q'Q mu_e 1) - G(q'Q mu_s 1) - c'w) mod q q' Q
4. solve [[f, g],[Fd, Gd]] (e'; s') = (1/Q)(c'; c'')
5. return e = e' + mu_e*1,  s = s' + mu_s*1
```
全部步骤均为模 q、q' = 64513 和 Q 的整数运算，不使用浮点数。没有独立的“解码失败”分支，错误结果由 Decrypt 的范数测试（步骤 4）及重新加密测试（步骤 5）发现。

### Encapsulate（规范算法 5）
```
1. m <- Sample(U(M))
2. (c1, c2) <- Encrypt(h, q, k, m, Hash_s(m))
3. if (c1,c2) = _|_ : restart from 1
4. K = Hash_k(m)
5. return ((c1,c2), K)
```
### Decapsulate（规范算法 6）
```
1. m' <- Decrypt((c1,c2), h, (B_{f,g}, w), q, k, q')
2. if m' != _|_ and (c1,c2) == Encrypt(h, q, k, m', Hash_s(m')):
       return K = Hash_k(m')
   else: return _|_                      // spec: EXPLICIT rejection
```
散列（实现实例化，`api.c`）：32 字节输出的 `HASH`/`hash_m` = `sm3hash(256)`，其他情况使用 `pseudoXOF`；`EXPAND(seed, label)` 前置一个由 `q | logn<<16 | tag<<24` 构成的 8 字节小端标签及 8 个零字节（`api.c:63-64`），从而在 rr 派生（0x72）、Hash_s/Sample_s（0x73）、无效 KDF 种子（0x62）及最终 KDF（拒绝/接受分别为 0x66 / 0x67）之间实现域分离。

## 实现与规范的对照

已检查：`Implementations/CTL-*/` 中的 `api.c`（完整 KEM 层，由 `api_<q>_<n>.c` 包含）、`ctl.h`（结构及编码）、`kem257.c` / `kem3329.c`（加密/解密核心）、`prng.c`（随机性）、`keygen.c` + `ng_*.c` + `ntru_solver.c`（陷门生成）。

一致之处：
- 三组 (q, n) 及 LVLBYTES 设置于 `api_257_512.c`、`api_769_1024.c`、`api_3329_2048.c`，匹配表 1 的 (n, q)：(512,257)、(1024,769)、(2048,3329)。k 融入舍入常量（`kem257.c:90` 使用 `(x+129)>>1`，即 k = 2；`kem3329.c:472` 使用 `((y+1668)>>3)-208`，即 k = 8）。q' = 64513 是 `inner.h:1152` 多项式层的模数，匹配表 1。
- 已实现 Encrypt_base 范数界：`kem257.c:92-101` 论证 q = 257 时不可能越界（因此此处封装从不循环，与规范表 1 的 gamma = 1 相符）；`kem3329.c:461-499` 计算平方和并与 `(21 << logn) + e2norm` 比较，即算法 2/4 的 1.08*sqrt(n(k^2-1)/6) 界。
- 密文为 `(c1, c2)`，其中 `c2 = Hash_m(s) XOR m`（`api.c` 封装），精确对应算法 3 步骤 3；解封装通过与 `hash_m(sbuf)` 再次 XOR 恢复 m，精确对应算法 4 步骤 5。
- 随机性来自 NGCC 带种子 DRNG：`ctl_get_seed`（`prng.c:14`）调用 `get_random_number(&drng_algorithm, ...)`，尽管 `api.c` 中继承自 BAT 的注释称“从操作系统获取随机消息 m”。封装时，`kem_enc` 自行用 `get_random_number` 抽取种子（CTL-257-512 的 `KEM_AlgorithmInstance.c:95`，其他两者为 `:84`；64/32/48 字节，其中前 LVLBYTES 用作 m），并将其传给 `encapsulate_explicit_seed`。
- 三个实例的 pk/sk 大小均精确到字节匹配表 3，包括长格式及由 `get_privkey_length` 公式确定的短格式。

差异：
- **(a) 实质偏差：显式与隐式拒绝。** 规范算法 6 步骤 2 在重新加密不一致时返回失败符号 ⊥。实现从不失败：`Zn(decapsulate)`（`api.c`）计算 `make_kdf_seed_bad(m_alt, sk->rr, ct)` = F(rr, c1, c2)，以常数时间按条件将 m 替换为 m_alt，并使用*不同*的 KDF 标签（`good + 0x66`）导出共享秘密，所有情况均返回 0。`ctl.h:175` 对此说明：“无效密文值导致恢复的共享秘密由密文及私钥确定性生成 ... 此函数报告成功 (0)”。隐式拒绝是更强且更标准的选择（规范自身 §6 的 IND-CCA 声明更易据此支撑），但规范正文与代码不同；私钥还额外含有规范算法均未提及的 `rr` 字段（32 字节，由 `make_rr` 从 `seed` 派生）。
- **(a) 规范表 3 的 CTL-512 密文大小错误。** 实现 ct = 1（标签）+ `ctl_encode_ciphertext_3329(c)` + `sizeof c2` = 1 + 2304 + 48 = 2353，也是库报告的值。规范的 2305 = 1 + 2304 完全遗漏了 48 字节 `c2` 字段，尽管表 3 明确标为“带 FO 变换的实际部署形式”。另两个级别（473 = 1+456+16、1006 = 1+973+32）计入 c2 且匹配，因此这是一个表格单元的算术疏漏，而非代码缺陷。另外，§3.5.3（印刷页码第 28 页）将 CTL-512 的 `c2` 固定为 64 字节，此时大小为 2369；实现的 48 字节 `c2` 在 `report.md` 中归为 kem-12-2。
- **(b) 规范歧义：参数 b。** 表 1 第二列的元组为 (b, k, q)，其中 b = 128/192/416；§3.4 将 b 列为待确定参数，但全文从未定义 b，实现中也没有对应项。它不是共享秘密长度（16/32/48 字节 = 128/256/384 位），也不是表 2 隐含的 BKZ 块大小。
- **(b) 未规定共享秘密长度。** 规范写作 K = Hash_k(m)，并称其“输出空间 K”，但从未固定 |K|。实现使用 LVLBYTES = 16 / 32 / 48（`ctl.h:247-249`），实测 ss 大小予以确认。“128 位安全”参数集使用 16 字节共享秘密是有意选择，并非偏差，但未记录在规范中。
- **(c) 等价优化。** 密钥生成在内部循环（`Zn(keygen)` 在 fg 采样失败、NTRU 方程求解失败或 w 计算失败时执行 `continue`），而非规范中显式的“返回步骤 2”；算法 1 步骤 4 的陷门质量测试位于 `ctl_keygen_make_fg` 内。在极少见的 Encrypt_base 失败时，`encapsulate_explicit_seed` 重新散列 m 而非抽取新 m，这是便于确定性执行的处理，规范算法 5 步骤 3（“重启整个过程”）未描述它；`kem_enc` 使用此路径。

未验证：未按规范公式逐行检查 `Sampler_fg`（算法 7）与 `ComputeVec`（算法 8），未审查源于 ntrugen 的 `ng_*.c` / `ntru_solver.c` NTRU 方程求解器，未重新计算 DFR 及安全性数字。由于源码树未消除编译警告，测试框架以 `-w` 编译整个源码树。
