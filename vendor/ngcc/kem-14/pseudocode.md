# kem-14 DTRU：算法概述

[English](pseudocode-en.md)

NTRU 式 KEM（“双重”指安全性*同时*依赖 h = g/f 的 NTRU 假设及密文的 Ring-LWE 假设）。消息先映射到**缩放双 E8 格码**（E8 Reed–Muller [8,4] 码的两个交织副本，环的每半部分各一个），因此解密采用最小距离解码，而非逐系数舍入；密文随后从模数 q 压缩至 q2。IND-CCA 来自 [DHK+21] 的 `FO^{not-perp}_{ID(pk),m}` 变换，即带公钥散列绑定的隐式拒绝。

规范：`kem-14-spec.pdf`（23 页），§1.1（算法 1–2，Encode / Decode）、§1.2 图 1（PKE）、§1.3 图 2（KEM）、§1.4 表 1–2。

## 参数

规范表 1（第 6 页）。B_k = 参数为 k 的中心二项分布。

| 参数 | 648 | 768 | 1024 | 1536 | 2048 | Light | Prime |
|---|---|---|---|---|---|---|---|
| n | 648 | 768 | 1024 | 1536 | 2048 | 512 | 1087 |
| q | 3457 | 3457 | 3457 | 3457 | 3457 | 769 | 2017 |
| q2 | 2^9 | 2^10 | 2^10 | 2^10 | 2^10 | 2^8 | 2^10 |
| (kg, kf) | (B9,B2) | (B4,B3) | (B5,B2) | (B3,B2) | (B5,B1) | (B2,B1) | (B2,B1) |
| (kr, ke) | (B2,B2) | (B4,B2) | (B3,B2) | (B2,B1) | (B2,B1) | (B1,B2) | (B2,B1) |
| LWE (C,Q) | 164,144 | 198,174 | 271,238 | 411,361 | 567,498 | 136,120 | 288,253 |
| NTRU (C,Q) | 164,144 | 195,171 | 270,237 | 416,365 | 571,501 | 132,116 | 280,246 |
| delta（DFR） | 2^-146.79 | 2^-185.56 | 2^-190.48 | 2^-195.50 | 2^-204.10 | 2^-143.92 | 2^-180.72 |
| 声明级别 | 128 | 192 | 256 | 384 | 512 | 128 | 256 |

大小（字节），规范表 2 与实际构建的参考库对比。表 2 无私钥列；下方“规范 sk”由图 2 的 sk = (sk', pk, s) 及代码自身的打包宽度推导。

| 实例 | pk 规范值 | pk 实现值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|
| DTRU-648 | 972（打包后 954） | 972 / 954 | 1328 / 1310 | 729 | 729 | 32 | 是 |
| DTRU-768 | 1152 (1130) | 1152 / 1130 | 1568 / 1546 | 960 | 960 | 32 | 是 |
| DTRU-1024 | 1536 (1506) | 1536 / 1506 | 2080 / 2050 | 1280 | 1280 | 32 | 是 |
| DTRU-1536 | 2304 (2259) | 2304 / 2259 | 3136 / 3091 | 1920 | 1920 | 64 | 是 |
| DTRU-2048 | 3072 (3012) | 3072 / 3012 | 3904 / 3844 | 2560 | 2560 | 64 | 是 |
| DTRU-Light | 640 (615) | 640 | 864 | 512 | 512 | 32 | 是* |
| DTRU-Prime | 1495 | 1495 | 1935 | 1359 | 1359 | 32 | 是 |

每对数值的第二个是 `-DPK_PACK_OPT=1` 构建（公钥无损压缩，第二组 KAT）。*DTRU-Light 压缩后的 615 字节值列于表 2，尽管正文称 Light 没有压缩版本；代码中 Light 没有 `PK_PACK_OPT` 分支，因此只能得到 640。

## 伪代码

### Encode（规范算法 1）：双 E8，消息位数 l <= n/4
```
for i = 0 .. n/16-1:
    (w_{8i}, ..., w_{8i+7}) <- (m_{4i}, ..., m_{4i+3}) * H  (mod 2)   // [8,4] RM code
w <- (w_0 + w_1 x + ... + w_{n/2-1} x^{n/2-1}) * (1 + x^{n/2})   in R_q
```
### Decode（规范算法 2）
```
for i = 0 .. n/16-1:
    v <- (t_{8i..8i+7}, t_{8i+n/2 .. 8i+7+n/2})  in Z_q^16      // pair the two halves
    for j = 0..7:
        dis[j][0] = ||v_j||^2_{q,2} + ||v_{j+8}||^2_{q,2}
        dis[j][1] = ||v_j - (q+1)/2||^2 + ||v_{j+8} - (q+1)/2||^2
    for j = 0..15:
        (u_0..u_7) <- (j_0,j_1,j_2,j_3) * H
        cost[j] = sum_k dis[k][u_k]
    k <- argmin cost;   (m_{4i}..m_{4i+3}) <- (k_0,k_1,k_2,k_3)
```
只要 ||v - ((q+1)/2)(u,u)||_{q,2} < (q-1)/sqrt(2)，解码即正确（缩放双 E8 码的最小距离为 sqrt(2)(q-1)）。没有失败符号：Decode 总返回最近码字，错误结果仅由 KEM 重新加密检查发现。残余概率为表 1 的 delta 行。

### DTRU.PKE（规范图 1）
```
KeyGen:                              Enc(pk = h, m):
 1. f', g <- (Psi_f, Psi_g)           1. r, e <- (Psi_r, Psi_e)
 2. f <- p*f' + 1                     2. w <- Encode(m)
 3. if f not invertible in R_q:       3. c <- round( (q2/q) * (h r + e + ((q+1)/2) w) ) mod q2
 4.    resample (goto 1)              4. return c
 6. h <- g f^-1 in R_q
 7. return (pk, sk) = (h, f)         Dec(sk = f, c):
                                      1. c' <- round( (q/q2) * c ) mod q
p = 2 for tricyclotomic rings and     2. m' <- Decode(c' * f)
LPPNF; p = 1 - x^{n/2} for            3. return m'
power-of-two cyclotomic rings.
```
### DTRU.KEM（规范图 2）：FO^{not-perp}_{ID(pk),m}
```
KeyGen:  (pk, sk') <- PKE.KeyGen(1^kappa);  s <-$ {0,1}^kappa
         sk = (sk', pk, s)

Encaps:  m <-$ M
         (K, rho) <- H(ID(pk), m)
         c <- PKE.Enc(pk, m; rho)
         return (c, K)

Decaps:  m'      <- PKE.Dec(sk', c)
         (K',rho') <- H(ID(pk), m')
         Ktilde  <- H1(ID(pk), s, c)
         if PKE.Enc(pk, m'; rho') != c: return Ktilde   else: return K'
```
ID : PK -> {0,1}^gamma，其中 gamma >= 256，“将公钥映射为固定长度前缀”；H : {0,1}* -> {0,1}^kappa x {0,1}^coins。

## 实现与规范的对照

已检查：`src/DTRU-*/params.h`（全部七个实例），以及 DTRU-1024 的 `KEM_AlgorithmInstance.c`、`dtru.c`、`poly.c`、`coding.c`，并抽查 DTRU-1536/2048/Light/Prime。

一致之处：
- **全部七个**实例的 n、q、q2 及两对噪声参数均匹配表 1。噪声参数对编码于随机币缓冲区分割，例如 DTRU-648 的 `COINBYTES_KEYGEN = CBD2 + CBD9` 与 `COINBYTES_ENC = CBD2 + CBD2`（(kg,kf) = (B9,B2)，(kr,ke) = (B2,B2)）；DTRU-768 为 `CBD3 + CBD4` / `CBD4 + CBD2`；DTRU-1024 为 `CBD2 + CBD5` / `CBD3 + CBD2`；DTRU-1536 为 `CBD2 + CBD3` / `CBD2 + CBD1`；DTRU-2048 为 `CBD1 + CBD5` / `CBD2 + CBD1`；Light 和 Prime 为 `CBD1 + CBD2` / 与各自 (B2,B1),(B1,B2) 及 (B2,B1),(B2,B1) 行匹配的值。
- 表 2 的全部 pk 与 ct 大小均可由 `DTRU_PKE_PUBLICKEYBYTES = n*log2(q)/8` 和 `DTRU_PKE_CIPHERTEXTBYTES = n*log2(q2)/8` 复现；各压缩 pk 值（954 / 1130 / 1506 / 2259 / 3012）在 `#if PK_PACK_OPT` 下硬编码。
- `pke_keygen`（`dtru.c:5`）逐行对应图 1，包括 `f = p*f' + 1`（先 `poly_multi_p`，再 `f.coeffs[0] += 1`），以及 f 不可逆时由 `kem_keygen` 的 `do { coins } while (pke_keygen(...))` 驱动的重采样循环。DTRU-Prime 是例外：其 `pke_keygen`（`dtru.c:7`）返回 `void`，`kem_keygen` 只调用一次，没有可逆性检查或重采样循环。
- `poly_encode_compress`（`poly.c:102`）精确实现算法 1：消息每四位经 `encode_e8` 编码，结果同时写入 `mh[2i]` 和 `mh[2i + n/16]`（即 `*(1 + x^{n/2})` 因子），随后 `c = ((sigma + mask & (q+1)/2) << log q2 + q/2) / q` mod q2，即 round((q2/q)(hr + e + ((q+1)/2)w))。DTRU-648 与 DTRU-Prime 不使用 n/2 偏移：DTRU-648 在 `mh[2i + 40]` 重复，并解码 40 个在系数偏移 320 处配对的块（`poly.c:124,154-159`）；DTRU-Prime 在 `mh[2i + 64]` 重复，并解码 64 个在偏移 512 处配对的块（`poly.c:66,99-104`）。
- FO 检查及密钥选择为常数时间：以 OR 累积字节差异，`fail = (-fail) >> 31`，再以掩码 XOR 选择 K 或 Ktilde。
- 全部随机性（密钥生成随机币、s 和 m）来自 `get_random_number(&drng_algorithm, ...)`；被注释的 `randombytes` 调用未使用。

差异：
- **(a) 拒绝密钥遗漏 ID(pk)。** 图 2 的 Decaps 第 3 行为 `Ktilde = H1(ID(pk), s, c)`。实现计算 `pseudohash(512, c || z)`（DTRU-1024 的 `KEM_AlgorithmInstance.c:144`，DTRU-1536/2048 的 `:153`）：未输入公钥前缀，操作数顺序反转，也没有独立的 H1；复用承担 H 角色的同一个 `pseudohash(512, ...)`，未加域标签。两个预言机仅由不同输入长度分离。影响有限（拒绝密钥仍绑定 c 及每密钥秘密 s），但选择 `FO_{ID(pk),m}` 变体所追求的多目标性质在拒绝路径上丢失。
- **(a) 向调用者返回拒绝标志。** **全部七个**实例的 `kem_dec` 均以 `return fail;` 结束。图 2 中非 ⊥ / 隐式拒绝变体的核心在于解封装总返回密钥，且不揭示执行哪个分支；此处 NGCC API 恰在重新加密失败时返回 1。任何检查返回码的调用者都直接获得一个解密失败预言机。共享秘密缓冲区本身仍以常数时间选择，因此这是 API 层面泄漏，而非计时泄漏。
- **(b)/(a) ID(pk) 是直接截断，而非散列。** 代码复制公钥前 `DTRU_PREFIXHASHBYTES` = 33 字节（64 字节密钥级别为 65）：`for (i = 0; i < DTRU_PREFIXHASHBYTES && i < pk_len_bytes; ++i) buf2[i] = pk[i];`。gamma = 264 位满足规范 gamma >= 256，规范也确实称“固定长度前缀”，但前 33 字节一致的两个公钥对 H 不可区分，而 DHK+21 变换假设的是抗碰撞散列。值得向作者确认“前缀”是否确实指直接截取。
- **(c) 等价且依赖级别的 H。** 32 字节密钥实例的 H 为一次 `pseudohash(512, ID(pk)||m)`，拆分为 `K = buf[0..31]` 和 `rho = pseudoXOF(buf[32..63])`。DTRU-1536/2048（64 字节密钥）附加域分离字节（K 为 `0`，rho 种子为 `1`），并进行两次 512 位散列。两者均实现 `(K, rho) <- H(ID(pk), m)`，规范未固定实例化方式。
- **健壮性说明。** `kem_dec` 中组装 `ct2 = c || z` 的循环使用调用者提供的 `ct_len_bytes`，而非 `DTRU_PKE_CIPHERTEXTBYTES`；随后在偏移 `ct_len_bytes` 写入 `z`，缓冲区仅有 `DTRU_PREFIXHASHBYTES`（33 或 65）字节余量。声明过大的密文长度会导致栈缓冲区溢出。KAT 流程无法到达此情况，已记录的测试框架长度元数据测试也未超出余量。

未验证：未按算法 2 的 `dis_matrix` 检查 E8 `decode_e8` / `poly_decode` 代价表，未检查 NTT/求逆代码、`PK_PACK_OPT` 打包例程，以及表 1 的 DFR 与安全性数字。
