# kem-33 QUBE (Quasi-Cyclic with Unbalanced & multi-Block Errors)：算法概述

[English](pseudocode-en.md)

HQC 家族的基于编码 KEM。PKE 在 `R = F_2[X]/(X^r − 1)` 上工作，采用 **(3,1)-QCSD** 公钥和 **(4,2)-QCSD** 密文，二者均具有*不平衡*重量（`w_x ≠ w_y`、`w_f ≠ w_g ≠ w_e`）及多个错误块；这就是 QUBE 相对 HQC 的贡献。消息使用级联的**重复 Reed–Muller ∘ 缩短 Reed–Solomon** 码保护。KEM 采用带盐的 `FO^{≠⊥}_m` 变换，即隐式拒绝。

规范：`kem-33-spec.pdf`（27 页），§1.3（图 1–3，PKE）、§1.4（图 4–6，KEM）、§1.5（表 1–4，参数）、§1.6 和表 5（大小）、§2.2/表 6（安全性）、§2.3/表 7（DFR）。

## 参数

规范表 1 / 表 2。规范将 `*QUBE-192` 标为“用于参考以及更好地与 HQC 比较”，而非提交的安全等级。

| 参数 | QUBE-128 | *QUBE-192 | QUBE-256 | QUBE-384 | QUBE-512 | 含义 |
|---|---|---|---|---|---|---|
| λ | 128 | 192 | 256 | 384 | 512 | 安全参数（位） |
| r | 13109 | 25357 | 41651 | 82757 | 135851 | 环次数 `X^r − 1` |
| w_x | 74 | 110 | 146 | 219 | 291 | x1、x2 的重量 |
| w_y | 76 | 113 | 151 | 226 | 301 | y 的重量 |
| w_f | 29 | 43 | 57 | 85 | 113 | f1、f2 的重量 |
| w_g | 27 | 39 | 52 | 78 | 103 | g 的重量 |
| w_e | 83 | 121 | 162 | 244 | 324 | e 的权重 |
| RS `[n1,k1,d1]` | [34,16,19] | [66,24,43] | [108,32,77] | [128,48,81] | [150,64,87] | 缩短 Reed–Solomon |
| 重复 RM `[n2,k2,d2]` | 3, [384,8,192] | 3, [384,8,192] | 3, [384,8,192] | 5, [640,8,320] | 7, [896,8,448] | 重复 Reed–Muller |
| L = n1·n2 | 13056 | 25344 | 41472 | 81920 | 134400 | 级联码长度 |
| 公钥问题 (3,1)-QCSD，经典/量子 | 144.77 / 102.44 | 208.68 / 136.73 | 273.19 / 170.71 | 402.58 / 237.87 | 530.55 / 303.73 | 表 6 |
| 密文问题 (4,2)-QCSD，经典/量子 | 180.78 / 120.88 | 259.00 / 162.29 | 341.17 / 205.09 | 505.38 / 289.60 | 666.27 / 371.91 | 表 6 |
| 总体经典/量子 | 136.5 / 98.3 | 199.2 / 132.3 | 263.7 / 166.1 | 392.8 / 232.9 | 520.3 / 298.6 | 表 6 |
| **声称的 DFR**（log2 1/DFR） | **137.5** | **200.1** | **264.3** | **392.4** | **520.6** | 表 7 |
| 声称的安全性 | 128 | 192 | 256 | 384 | 512 | 比特 |

规范自身提出的 DFR 要求（§2.3）：FO 变换需要 `DFR < 2^{−λ}`；表 7 的每列均高于 λ，这构成全部正确性论证。

### 大小（字节）：三方比较

规范的大小公式（§1.6）为 `|pk| = λ/8 + 2⌈r/8⌉`、`|sk| = 3λ/8 + 2⌈r/8⌉`、`|c| = ⌈r/8⌉ + (L+λ)/8`、`|k| = λ/8`。

| 实例 | | 规范（表 5） | 参考实现（实测 = 目录内 KAT） | 提交的 `Test_Vectors/` |
|---|---|---|---|---|
| qube-128 | pk | 3,294 | 3,294 | **3,310** |
| | sk | 3,326 | 3,326 | **3,390** |
| | ct | 3,287 | 3,287 | 3,287 |
| | ss | 16 | 16 | **32** |
| qube-192 | pk | 6,364 | 6,364 | **—（无 KAT 文件）** |
| | sk | 6,412 | 6,412 | — |
| | ct | 6,362 | 6,362 | — |
| | ss | 24 | 24 | — |
| qube-256 | pk | 10,446 | 10,446 | 10,446 |
| | sk | 10,510 | 10,510 | **10,542** |
| | ct | 10,423 | 10,423 | **10,503** |
| | ss | 32 | 32 | 32 |
| qube-384 | pk | 20,738 | 20,738 | **20,722** |
| | sk | 20,834 | 20,834 | 20,834 |
| | ct | 20,633 | 20,633 | **21,113** |
| | ss | 48 | 48 | **64** |
| qube-512 | pk | 34,028 | 34,028 | **33,996** |
| | sk | 34,156 | 34,156 | **34,124** |
| | ct | 33,846 | 33,846 | **35,174** |
| | ss | 64 | 64 | 64 |

**规范与参考实现的全部二十个数值完全一致。** 提交的 `Test_Vectors/` 并不一致，且缺少 `KAT_KEM_qube_192.txt` 意味着五组规定参数中有一组完全没有随附向量。

提交数值的来源：它们恰好对应 `Implementations/Optimized_Implementation/src/x86/qube-{1,3,4,5}`：

```
Optimized api.h:   CRYPTO_PUBLICKEYBYTES  = VEC_N_SIZE_BYTES + SEED_BYTES + VEC_N_SIZE_BYTES
                   CRYPTO_SECRETKEYBYTES  = pk + SEED_BYTES + PARAM_SECURITY_BYTES + SEED_BYTES
                   CRYPTO_CIPHERTEXTBYTES = VEC_N_SIZE_BYTES + VEC_N1N2_SIZE_BYTES + SALT_BYTES
                   CRYPTO_BYTES           = 32  (qube-1, qube-3)  /  64  (qube-4, qube-5)
Optimized parameters.h:  SEED_BYTES = 32, SALT_BYTES = 16   (ALL levels)
Reference parameters.h:  SEED_BYTES = SALT_BYTES = SHARED_SECRET_BYTES = PARAM_SECURITY_BYTES = lambda/8
```
代入计算会逐位复现提交向量：

| | VEC_N | VEC_N1N2 | pk | sk | ct | ss |
|---|---|---|---|---|---|---|
| qube-1 (128) | 1639 | 1632 (L=13056) | 1639+32+1639 = **3310** | +32+16+32 = **3390** | 1639+1632+16 = **3287** | **32** |
| qube-3 (256) | 5207 | 5280 (L=**42240**) | 5207+32+5207 = **10446** | +32+32+32 = **10542** | 5207+5280+16 = **10503** | **32** |
| qube-4 (384) | 10345 | 10752 (L=**86016**) | 10345+32+10345 = **20722** | +32+48+32 = **20834** | 10345+10752+16 = **21113** | **64** |
| qube-5 (512) | 16982 | 18176 (L=**145408**) | 16982+32+16982 = **33996** | +32+64+32 = **34124** | 16982+18176+16 = **35174** | **64** |

可以看出三种不同偏差，只有一种是表面差异：

1. 优化目录中 **`SEED_BYTES` 固定为 32**，而非 λ/8。这在 QUBE-128 扩大公钥/私钥，在 QUBE-384/512 缩小它们。同一常量还决定密钥生成种子、存储的 PKE 解密种子和加密随机性 θ 的大小（`src/common/kem.c:49,57,152`、`src/x86/qube-5/qube.c:57,78,117,165`），因此 QUBE-384/512 的这些值为 32 字节，而规范要求 ρ、ρ0、ρ1、ρc ∈ B^{λ/8}（kem-33-6）。
2. **两个等级的共享秘密长度错误。** 优化实现的 `api.h` 为 qube-1 硬编码 `CRYPTO_BYTES 32`，为 qube-4 硬编码 `64`，因此提交向量确定 **QUBE-128 的秘密为 32 字节**（规范：16），**QUBE-384 的秘密为 64 字节**（规范：48）。
3. **优化目录在 256/384/512 使用不同的码。** 其 `PARAM_N1N2` 为 42240 / 86016 / 145408，而规范表 2 和参考实现给出 `L = n1·n2 =` 41472 / 81920 / 134400。这是不同的级联码，而非不同的序列化：表 7 的 DFR 和密文长度均依赖 `L`。这使提交密文比规定长度多出 80 / 480 / 1328 字节。

## 伪代码

规范图 1–6。`Pack`/`Unpack` 是位↔字节打包，`trunc(·, L)` 保留前 L 位，`C.Encode`/`C.Decode` 是 RM∘RS 级联码。

### PKE.KeyGen（图 1）
```
 1  (rho_0, rho_1) = PRG(rho)                                  # rho in B^{lambda/8}
 2  H = (h1, h2) = GenUniformVector(rho_0, (r, r))  in R^2
 3  (y, x1, x2) = GenShortVector(rho_1, r, (w_y, w_x, w_x))    # fixed weights
 4  S = (s1, s2) = (x1 + y*h1,  x2 + y*h2)
 5  pk_PKE = rho_0 || Pack(S)                                  # lambda/8 + 2*ceil(r/8) bytes
 6  sk_PKE = rho_1                                             # lambda/8 bytes
```

### PKE.Enc（图 2）
```
 1-3 parse rho_0 || s = pk;  H = GenUniformVector(rho_0,(r,r));  S = Unpack(s,(r,r))
 4   (f1, f2, e, g) = GenShortVector(rho_c, r, (w_f, w_f, w_e, w_g))
 5   u = h1*f1 + h2*f2 + g
 7   v = trunc(s1*f1 + s2*f2 + e, L)  +  C.Encode(Unpack(m, lambda))
 8   c_PKE = Pack(u) || Pack(v)                                # ceil(r/8) + L/8 bytes
```

### PKE.Dec（图 3）：译码步骤
```
 2  y = GenShortVector(rho_1, r, w_y)                          # regenerate y from sk
 3-4 parse u || v = c_PKE ; unpack
 5  m = C.Decode( v - trunc(y*u, L) )
```
`C.Decode` = 重复 RM 译码，然后缩短 RS 译码：
```
reed_muller_decode: for each of the n1 blocks, expand-and-sum the `mult` copies,
    Hadamard transform, take the coefficient of LARGEST absolute value
    (find_peaks: peak_abs_value = max), sign bit -> the 8th message bit
reed_solomon_decode: syndromes -> Berlekamp-Massey error locator -> additive-FFT
    root search -> Forney error values -> correct; corrects up to
    delta = (n1 - k1)/2 symbol errors
```
§2.3 的 DFR 界将内层 RM 块错误概率 `p_in` 与命题 5 的尾部概率 `sum_{j>delta} C(n1,j) p_in^j (1-p_in)^{n1-j}` 组合。

### KEM（图 4–6）
```
KeyGen((rho, rho_k)):
    (pk_PKE, sk_PKE) = PKE.KeyGen(rho)
    pk = pk_PKE ;  sk = sk_PKE || pk || rho_k

Encaps(pk, m, sigma):                 # m in B^{lambda/8}, salt sigma in B^{lambda/8}
    (k, rho_c) = G( m || sigma || H(pk) )
    c_PKE      = PKE.Enc(pk, m, rho_c)
    c          = c_PKE || sigma
    return (k, c)

Decaps(sk, c):
    parse sk_PKE || pk || rho_k = sk ;   parse c_PKE || sigma = c
    m'      = PKE.Dec(sk_PKE, c_PKE)
    (k',c') = Encaps(pk, m', sigma)                 # deterministic re-encapsulation
    k*      = J( rho_k || c || H(pk) )
    return  c' == c  ?  k'  :  k*                   # implicit rejection
```
`PRG, H, G, J, XOF` 全部通过在输入**末尾追加不同的标签字节**实现域分离（§1.5）。规范表 3 为每个等级给出两种实例化；构建的参考实现采用 **SM3**，规范用 `[⋆]` 标注所选原语明确达不到规定安全等级的单元格（QUBE-384/512 的 SM3-512/768/1024 和 SM3-XOF，QUBE-192/256 的 SM3-512）。

## 实现与规范的对照

构建目录：`Implementations/Reference_Implementation/qube-{128,192,256,384,512}`，源码 `src/common/{code,crypto_memset,fft,kem,kem_qube,symmetric}.c`、`src/ref/{gf,gf2x,parsing,qube,reed_muller,reed_solomon,vector}.c`、`lib/api_pkc/{auxfunc,drng}.c`。API 头文件为 `src/common/kem_qube.h`（`ALGORITHM_INSTANCE "qube"`，`KAT_KEM.c` 在其后追加 `_<PARAM_SECURITY>`）。

一致之处（仅参考目录）：

- `src/ref/parameters.h` 对五组参数均**精确**复现规范表 1 和表 2：`PARAM_N` = r，`PARAM_N1`/`PARAM_N2`/`PARAM_N1N2` = RS 长度 / RM 长度 / L，`PARAM_OMEGA_X1/X2/Y1/R11/R21/R22/E` = `w_x, w_x, w_y, w_g, w_f, w_f, w_e`。五组均已检查。
- 大小宏逐字对应规范公式：`PUBLIC_KEY_BYTES = SEED_BYTES + 2*VEC_N_SIZE_BYTES`、`SECRET_KEY_BYTES = SEED_BYTES + PUBLIC_KEY_BYTES + SEED_BYTES`、`CIPHERTEXT_BYTES = VEC_N_SIZE_BYTES + VEC_N1N2_SIZE_BYTES + SALT_BYTES`，其中 `SEED_BYTES = SALT_BYTES = SHARED_SECRET_BYTES = PARAM_SECURITY_BYTES = λ/8`。
- `src/common/kem.c` 逐行实现图 4–6，包括使用*收到的*盐重新封装（`c_kem.salt`、`kem.c:160`），以及**常数时间**选择 `vect_select(ss, ss_prime, ss_fallback, …, mismatch)`（`kem.c:174-175`）；条件没有反转，不匹配时也不提前返回。`qube_pke_decrypt` 从不报告译码失败，因此隐式拒绝路径总是通过密文比较到达。
- 域分离按规范实现：`symmetric.c:15-19` 定义 `QUBE_DOMAIN_{PRG,H,G,J,XOF} = 0x01..0x05`，`append_domain` 将标签字节放在消息**之后**（`buf[msg_len] = domain`）。
- 所有随机性来自官方 DRNG：`kem.c:25-27` 的 `get_random_number(&drng_algorithm, out, 8*out_len)`；只有 `rho`、`rho_k`、`m` 和盐会读取随机数。
- RM 译码器选择 |Hadamard 系数| 的**最大值**（`find_peaks`、`reed_muller.c:147-162`），方向正确；RS 译码器采用标准 BM + 加性 FFT 寻根 + Forney 纠正，纠错容量 `δ = (n1 − k1)/2`。
- `kem.c` 和 `qube.c` 的每条退出路径均将秘密清零（`memset_zero`）。

差异：

- **(a) 提交的 `Test_Vectors/` 并非由指定参考实现生成。** 参考目录逐字节复现自己的目录内 `qube-*/KAT/KAT_KEM_qube_*.txt`（已验证），且它们符合规范表 5 和构建的库。包级 `Test_Vectors/` 在五个等级中的四个不同（SHA-256 不匹配，由 `make -C kem-33 test` 记录），并采用 `Optimized_Implementation/src/x86/qube-{1,3,4,5}` 的大小，如上文算术推导。用提交自身的参考代码核对提交自身的向量，会得到四个不匹配。
- **(a) QUBE-192 没有测试向量。** 规范规定此参数组（表 1、2、5、6、7 均有 `*QUBE-192` 列），参考目录也构建并自测它，但缺少 `Test_Vectors/KAT_KEM_qube_192.txt`。原因是优化目录完全没有 192 目录（有 `qube-1,3,4,5,6,7,8`，没有 `qube-2`）。
- **(a) 提交向量的共享秘密长度错误。** 按 §1.6，`|k| = λ/8`，即 QUBE-128 为 16 字节，QUBE-384 为 48 字节。提交向量给出 `SS_Len = 32` 和 `SS_Len = 64`，因为优化实现的 `api.h` 硬编码 `CRYPTO_BYTES 32`/`64`，而非从 `PARAM_SECURITY_BYTES` 推导。参考实现正确（16/24/32/48/64）。
- **(a) 优化目录在 256/384/512 使用不同级联码。** `PARAM_N1N2` = 42240 / 86016 / 145408，而规范表 2 为 `L = 41472 / 81920 / 134400`。`L` 是 §2.3 的 DFR 计算和密文问题维数的输入，因此优化构建使用不同参数组，表 7 的 DFR 不适用于它。它还包含规范中完全没有的三组参数（`qube-6/7/8`，r = 42283 / 86027 / 145451，重量也不同，例如 256 等级的 `w_x1 = w_x2 = 161, w_y = 128`）。
- **(c) 自行声明的占位原语。** 规范表 3 用 `[⋆]` 标记 `SM3-512`、`SM3-768`、`SM3-1024` 和 `SM3-XOF` 在 QUBE-192/256/384/512“技术上不满足相应安全等级要求”。参考实现 `symmetric.c:44-56` 正是这些原语（32 字节输出用 `sm3hash(256,…)`，其他输出用 `pseudohash(512|768|1024, …)`，XOF 用 `pseudoXOF`）。规范对此坦诚披露，并非隐藏缺陷，但意味着按当前对称原语实例化，QUBE-384 和 QUBE-512 无法达到名义等级。
- **(c)** 五个参考实例目录是相同源码的独立副本，仅 `src/ref/parameters.h` 不同；`qube-128` 的 `parameters.h` 还包含 `typedef char qube_ss_len_check[(SHARED_SECRET_BYTES == 16) ? 1 : -1];`，这是按等级设置的编译期断言。若优化目录也有此保护，就能发现其 `CRYPTO_BYTES 32`。

未验证：表 6 的 ISD/组合差距估算、表 7 的 DFR 计算、KAT 复现之外的 GF(2^8) / 加性 FFT 算术，以及优化实现自身的正确性（未构建）。
