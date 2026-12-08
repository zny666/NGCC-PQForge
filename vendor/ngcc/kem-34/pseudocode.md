# kem-34 Rudraksh2：算法概述

[English](pseudocode-en.md)

轻量级模 LWE KEM。通过 FrodoKEM 风格、带隐式拒绝的 FO 变换，将 IND-CPA PKE（类似 Kyber：Â·ŝ+ê，公开矩阵在 NTT 域，密文压缩到模数 p 和 t）转为 IND-CCA2 KEM。其特色是消息编码器：*扩展 2 维 Minal 格码*（“B2-Minal”），将 4 个消息位打包到 2 个 Z_q 系数，因此消息空间 µ = 2n 位，n 可小至 64。

规范：`kem-34-spec.pdf`（33 页），第 1.1–1.4 节（算法 1–15、参数表 1、大小表 2）。

## 参数

仅实现“-I”变体（规范还定义 -II 参数组，未构建）。

| 参数 | lwekem128 | lwekem256 | lwekem512 | 含义 |
|---|---|---|---|---|
| ℓ | 9 | 9 | 8 | 模秩 |
| n | 64 | 128 | 256 | 环次数，R_q = Z_q[x]/(x^n+1) |
| q | 3329 | 3329 | 7681 | 素数模数 |
| ⌈log2 q⌉ | 12 | 12 | 13 | 每个未压缩系数的位数 |
| p | 2^12 | 2^11 | 2^13 | u = b′ 的压缩模数 |
| t | 2^6 | 2^9 | 2^7 | v = c_m 的压缩模数 |
| η | 2 | 1 | 2 | s、e、s′、e′、e″ 的 CBD 参数 |
| (B, β) | (2, 220) | (2, 220) | (2, 510) | Minal 维数、定制参数 |
| lenK | 128 | 256 | 512 | 种子/共享秘密大小，**位** |
| µ = 2n | 128 | 256 | 512 | 消息位数 |
| 失败概率（log2） | −100 | −161 | −160 | 规范声称的 DFR |
| 声称的安全性 | 128 | 256 | 512 | 经典位数（量子 80/128/256） |

大小（字节），规范（表 2）与构建的参考库比较：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| lwekem128 | 880 | 880 | 1776 | 1776 | 912 | 912 | 16 | 是 |
| lwekem256 | 1760 | 1760 | 3552 | 3552 | 1728 | 1728 | 32 | 是 |
| lwekem512 | 3392 | 3392 | 6848 | 6848 | 3552 | 3552 | 64 | 是 |

## 伪代码

对称原语（规范 §1.1）：同一个 XOF 的三种实例化，H(x) = XOF(x, lenK)，G(x) = XOF(x, 2·lenK)，PRF = XOF。实现中三者均为 ICCS 的 `pseudoXOF()`（基于 SM3），见 `symmetric.h:12-15`。

### KeyGen：规范算法 10（PKE）+ 算法 13（KEM）
```
(seedA, seedse) <- U({0,1}^lenK x {0,1}^lenK)        # Alg.10 l.1
Â  <- SampleMatrix(seedA)            in R_q,n^{lxl}  # Alg.5, samples NTT(A) directly
s  <- SampleCBDvec_eta(seedse, 0)    in R_q,n^l      # Alg.4/Alg.3
e  <- SampleCBDvec_eta(seedse, l)    in R_q,n^l
ŝ <- NTT(s);  ê <- NTT(e)
b̂ <- Â o ŝ + ê                                    # pointwise (NTT domain)
pk <- seedA || PolyToBytes_q(b̂)                     # Alg.1
sk_pke <- PolyToBytes_q(ŝ)
pkh <- H(pk);  z <- U({0,1}^lenK)                    # Alg.13 l.2-3
sk <- sk_pke || pk || pkh || z
return (pk, sk)
```

### Encaps：规范算法 14，调用算法 11（PKE.Encrypt）
```
m <- U({0,1}^lenK)
(K, seed_r) <- G(H(pk), m)                           # Alg.14 l.2
c <- PKE.Encrypt(pk, m; seed_r);   return (c, K)

PKE.Encrypt(pk, m; seed_r):                          # Alg.11
  (seedA || b̂) <- BytesToPoly_q(pk);  Â <- SampleMatrix(seedA)
  s'  <- SampleCBDvec_eta(seed_r, 0)
  e'  <- SampleCBDvec_eta(seed_r, l)
  e'' <- SampleCBDpoly_eta(seed_r, 2l)
  ŝ' <- NTT(s')
  b'  <- INTT(Â^T o ŝ') + e'
  c_m <- INTT(b̂^T o ŝ') + e'' + Rudraksh2.Encode(m)  # Alg.8 / MinalB2.Encode Alg.6
  u <- Compress_p(b');  v <- Compress_t(c_m)
  return PolyToBytes_p(u) || PolyToBytes_t(v)
```
编码（算法 6/8）：对 i = 0..µ/4−1，(c[i], c[i+n/2]) = G2·(m[4i..4i+3])，其中内部 2 位乘以 G2 = [[⌊q/4⌉, β],[β, ⌊q/4⌉]]，再加上 ⌊q/2⌉·(外部 2 位)。

### Decaps：规范算法 15，调用算法 12（PKE.Decrypt）
```
(sk_pke || pk || pkh || z) <- sk
m' <- PKE.Decrypt(sk_pke, c):                        # Alg.12
       u' <- Decompress_p(u);  v' <- Decompress_t(v)
       m'' <- v' - INTT( NTT(u')^T o ŝ )
       m'  <- Rudraksh2.Decode(m'')                  # Alg.9 / MinalB2.Decode Alg.7
(K', seed_r') <- G(pkh, m')
c* <- PKE.Encrypt(pk, m'; seed_r')
K'' <- H(c, z)
return  K'  if c = c*  else  K''                     # implicit rejection
```
MinalB2.Decode（算法 7）：阶段 1 将 c 模 ⌊q/2⌉ 约简，并针对 4 个纯 Minal 码字进行最小距离译码，得到 (m2,m3)；阶段 2 从 ⌊|δ|/⌊q/4⌉⌋ 恢复 (m0,m1)，其中 δ = c − G1·(m2,m3) mod ± q。

## 实现与规范的对照

已检查：全部三种实例的 `src/<inst>/{params.h, indcpa.c, poly.c, polyvec.c, cbd.c, minal.c,
reduce.c, KEM_lwekem<NNN>.c}`（按 Makefile 注释，`api.c`、`kex.c` 不参与构建）。

一致之处：
- 表 1 的全部 11 个规范参数（ℓ、n、q、⌈log2 q⌉、p、t、η、lenK）均与三种实例的 `params.h` 一致，Minal 码的 β 也逐实例一致（`lwekem128/minal.c:11`、`lwekem256/minal.c:15`、`lwekem512/minal.c:15` = 220 / 220 / 510，符合规范 220 / 220 / 510）。
- 根据 `params.h` 公式得到的全部九个公钥/私钥/密文大小均精确复现表 2；共享秘密按规定为 lenK/8 字节。
- FO 变换完整：重加密（`KEM_lwekem128.c:124`）、常数时间比较 `verify()`（`:126`），以及通过常数时间 `cmov()` 选择拒绝密钥 H(c‖z)（`:131-132`）。确实实现了隐式拒绝。
- KeyGen 和 Encaps 的所有随机性来自官方 `drng_algorithm`（`indcpa.c:262`、`KEM_lwekem128.c:66,82`）；未链接其他熵源。

偏差与备注：
- **(a) API 契约：** `kem_keygen`/`kem_enc`/`kem_dec` 从不写入 `[out]` 长度参数 `*pk_len_bytes`、`*sk_len_bytes`、`*ss_len_bytes`、`*ct_len_bytes`（`KEM_lwekem128.c:51-141` 及 256/512 对应文件），尽管 `api/API_PKC/.../KEM_AlgorithmInstance.h:47-52` 将它们声明为输出。未预先初始化它们的调用方会读取未初始化内存。
- **(b)/(c) 种子派生：** 算法 10 第 1 行称 seedA 和 seedse 是两次独立均匀的 lenK 位抽样。实现从 DRNG 只抽取*一个* lenK 位值，再通过 G 扩展得到两者（`indcpa.c:262-264`），因此密钥生成消耗 lenK 而非 2·lenK 位熵。这是 Kyber 的标准做法，但并非规范所写。
- **(b) 哈希参数顺序：** 规范写 G(H(pk), m)（算法 14 第 2 行）和 G(pkh, m′)（算法 15 第 3 行）；代码计算 G(m ‖ H(pk))（`KEM_lwekem128.c:82-87`、`:113-121`）。封装与解封装一致，因此仅序列化顺序不同于规范文字。
- **(c) 矩阵采样字节序：** 算法 5 从 PRF 流按低位优先提取 ⌈log2 q⌉ 位整数。`gen_matrix()` 则先反转 XOF 输出*每个对齐的 8 字节块内部*的字节序，再进行拒绝采样（`indcpa.c:206-211`，以及 `:226-232`）。结果仍均匀，但编码不规范，不能仅凭规范文字复现。`rej_uniform()` 还使用硬编码的 12 位提取，适用于 ⌈log2 q⌉ = 12（`indcpa.c:149-150`）；512 实例有自己的 13 位副本。
- **(c) 无界失败：** 若 256 个 XOF 块仍未填满一个多项式，`gen_matrix()` 会调用 `abort()`（`indcpa.c:220`）。概率可忽略，但这是直接终止进程，而非返回错误。
- **(a，轻微) 译码前缺少约简：** `minal_b2_code_decode()` 说明前置条件为“0 ≤ target[i] < q”，但 128 和 256 实例未强制满足它（`lwekem128/minal.c:122-126`）；仅 lwekem512 先对两个坐标调用 `freeze()`（`lwekem512/minal.c:146-147`）。构建代码中 `poly_sub()` 调用 `barrett_reduce()`（`poly.c`，输出属于 {0,…,2q}），因此输入可能超过 q，译码器收到非规范代表元。KAT 仍通过，因此最坏只是正确性余量问题，但三种实例不一致。
- 解包无范围检查：`poly_frombytes`/`polyvec_frombytes` 接受任意 ⌈log2 q⌉ 位字，因此接受系数位于 [q, 2^⌈log2 q⌉) 的密文或公钥。对 KEM 无害（解封装会重加密并比较），但意味着公钥有很多非规范编码。

未验证：未重新计算 NTT 旋转因子表和 Montgomery/Barrett 常量；未审阅 AVX2 和 Cortex-M4 目录；-II 参数组未实现，也未检查。
