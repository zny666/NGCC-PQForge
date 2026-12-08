# kem-39 Weaver：算法概述

[English](pseudocode-en.md)

在 R_q = Z_q[X]/(X^n+1) 上的模 LWR（“MLWR 类型”，纯舍入，无显式错误向量 e、e′、e″）IND-CPA PKE，通过带隐式拒绝的 FO 变换提升为 IND-CCA KEM。相对 ML-KEM 有两项特色：(a) *随机提升* `Inv_q`，加密时将压缩公钥提升为压缩桶内**均匀随机**的原像，而非规范解压；提升随机性从 FO 随机量确定性派生，保持加密去随机化；(b) *双层消息编码*（高位用 BCH，低位用 BCH + 4 重重复和软判决译码），为非常激进的压缩（d_t、d_u、d_v）提供足够噪声容限。

规范：`kem-39-spec.pdf`（56 页），§2.1–2.5；算法 1–9；表 1–4。语言：英文。

## 参数

| 参数 | Weaver-640 | Weaver-1024 | Weaver-2048 | 含义 |
|---|---|---|---|---|
| 级别 | 1 | 3 | 5 | NGCC/NIST 类别 |
| n | 128 | 256 | 512 | 环次数 |
| k | 5 | 4 | 4 | 模秩 |
| q | 3329 | 7681 | 7681 | 模数 |
| ⌈log2 q⌉ | 12 | 13 | 13 | 私钥系数位宽 |
| η1, η2 | 3, 2 | 7, 7 | 9, 9 | s 和 r 的 CBD 位宽 |
| (d_t, d_u, d_v) | (9, 9, 6) | (10, 10, 8) | (11, 11, 9) | 压缩位宽 |
| \|µ\| = 8·len_ss | 128 | 256 | 512 | 消息 / 共享秘密位数 |
| 8·len_seed | 256 | 256 | 512 | 种子位数 |
| 8·len_H | 256 | 512 | 1024 | H 输出位数 |
| ℓ1（高层载荷） | 112 | 220 | 448 | 位，BCH(127,113,2) / (255,223,4) / (511,448,7) |
| ℓ2（低层载荷） | 16 | 36 | 64 | 位，BCH(31,21,2) / (63,59,4) / (127,78,7) |
| ℓ3（低层码字） | 26 | 60 | 113 | 比特 |
| stp | 32 | 64 | 128 | 重复步幅 |
| Core-SVP 经典 / 量子 | 153 / 137 | 264 / 237 | 527 / 473 | 位（规范表 4） |
| DFR log2 δ | −166.3 | −231.7 | −488.3 | 规范表 3 |

尺寸（字节）：规范与构建出的参考库对照：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| WeaverKEM-128 | 752 | 752 | **1760** | **1776** | 816 | 816 | 16 | 16 | 私钥 **否** |
| WeaverKEM-256 | 1312 | 1312 | 3072 | 3072 | 1536 | 1536 | 32 | 32 | 是 |
| WeaverKEM-512 | 2880 | 2880 | 6400 | 6400 | 3392 | 3392 | 64 | 64 | 是 |

规范私钥 = ⌈log2 q⌉·k·n/8 + |pk| + len_H + len_ss（算法 7；算法 7 头部印出的“12·k·n/8”是规范笔误，必须为 ⌈log2 q⌉，q = 7681 时为 13，这才能复现 3072 / 6400）。1776 的情况见偏差列表。

## 伪代码

### Weaver.CPAPKE.KeyGen（算法 1）
```
seed0  ←$ B^len_seed
(seedA, seed_sk) = XOF(seed0)                      # 2·len_seed bytes
for i,j in [0,k):  Â[i][j] = ParseUniform_q(XOF_pub(seedA, i, j))   # NTT domain
ctr = 0
for i in [0,k):  s[i] ← CBD_η1(PRF(seed_sk, ctr));  ctr++
ŝ = NTT(s)
t = NTT^-1(Â ∘ ŝ)                                  # pure MLWR, NO error e
sk = Encode_{⌈log2 q⌉}(ŝ)
pk = (Encode_{d_t}(Compress_q(t, d_t)), seedA)
```

### Inv_q：随机提升（算法 3）
```
ρ = PRF(seed)
for i in [0,k), j in [0,n):
    B = Preim±_q(t'^(i)[j], d_t)                   # error bucket of this coefficient
    ι = SampleIndex(ρ, i·n + j, |B|)               # rejection-sample ⌈log2|B|⌉-bit blocks
    t_lift^(i)[j] = Decompress_q(t'^(i)[j], d_t) + B[ι]
```
性质（规范 §2.1）：若 x ←$ Z_q^+ 且 y = Compress_q(x,d)，则 Inv_q(y,d) 在 Z_q^+ 上*精确*均匀；紧安全归约需要此性质，因此加密不能使用规范 Decompress。

### Weaver.CPAPKE.Enc(pk, µ; seed1)（算法 2）
```
t'    = Decode_{d_t}(pk[0 : d_t·k·n/8]);  seedA = pk[d_t·k·n/8 : ...]
ctr = 0
t_lift = Inv_q(t', d_t; PRF(seed1, ctr));  ctr++    # randomized lift, NOT Decompress
t̂ = NTT(t_lift)
for i,j:  Â^T[i][j] = ParseUniform_q(XOF_pub(seedA, j, i))
for i in [0,k):  r[i] ← CBD_η2(PRF(seed1, ctr));  ctr++
r̂ = NTT(r)
w  = MsgEncode(µ)                                   # w ∈ Z_q^n
u  = NTT^-1(Â^T ∘ r̂)                                # NO error e′
v0 = NTT^-1(t̂^T ∘ r̂)                                # NO error e″
c1 = Encode_{d_u}(Compress_q(u, d_u))
c2 = Encode_{d_v}(Compress_q(v0 + w, d_v))
return ct = c1 ‖ c2
```

### MsgEncode（算法 4）
```
µ̄ = µ[0 : ℓ1);  µ̇ = µ[ℓ1 : |µ|)
µ̃ = ECCEncode1(µ̄)                                   # high-layer BCH
µ̈ = ECCEncode2(µ̇)                                   # low-layer BCH
w = 0
for i in [0,n):      w_i += ((q−1)/2)·µ̃_i           # high layer
for i in [0,ℓ3):                                     # low layer, 4-way repetition
    w_{i}, w_{i+stp}, w_{i+2stp}, w_{i+3stp} += ⌊q/4⌋·µ̈_i
```

### Weaver.CPAPKE.Dec / MsgDecode（算法 5、6）
```
u = Decompress_q(Decode_{d_u}(c1), d_u)              # canonical (deterministic) here
v = Decompress_q(Decode_{d_v}(c2), d_v)
w' = v − NTT^-1(ŝ^T ∘ NTT(u))  mod+ q
# MsgDecode, successive interference cancellation:
for i in [0,ℓ3):                                     # 1. soft-decision on low layer
    ee = Σ_{r=0..3} | (w'_{i+r·stp} mod+ (q−1)/2) − ⌊q/4⌋ |
    µ'_i = (ee ≥ (q−1)/2) ? 0 : 1
µ̇ = ECCDecode2(µ');  µ̈ = ECCEncode2(µ̇)              # 2. BCH correct, 3. re-encode
w̄ = w' with ⌊q/4⌋·µ̈ subtracted at the 4·ℓ3 positions  # interference cancellation
for i in [0,n):  µ''_i = ⌈(2/q)·w̄_i⌋ mod 2          # 4. high layer
µ̄ = ECCDecode1(µ'')                                  # 5. BCH
return µ = µ̄ ‖ µ̇                                     # 6.
```

### KEM（算法 7–9）
```
KeyGen:  z ←$ B^len_ss; (pk, sk_PKE) = CPAPKE.KeyGen
         sk_KEM = sk_PKE ‖ pk ‖ H(pk) ‖ z
Encaps:  m ←$ B^len_ss;  (K, r) = G(m ‖ H(pk));  ct = CPAPKE.Enc(pk, m; r);  return (ct, K)
Decaps:  m' = CPAPKE.Dec(sk_PKE, ct);  (K, r') = G(m' ‖ h_pk)
         ct' = CPAPKE.Enc(pk, m'; r');  if ct ≠ ct' then K = J(z, ct);  return K
```
哈希（规范 §2.4）：XOF: B^len_seed → B^{2·len_seed}；G: B^{len_ss+len_H} → B^{len_ss+len_seed}；H: {0,1}* → B^len_H；J: B^len_ss × {0,1}* → B^len_ss；XOF_pub 与等级无关（仅要求伪随机性），其输出由固定拒绝采样解析器 ParseUniform_q 解析，读取不重叠的 ⌈log2 q⌉ 位小端候选并保留小于 q 的值。

## 实现与规范的对照

已检查（参考目录 `Implementations/Reference_Implementation/WeaverKEM-*`，Makefile 构建的文件）：`params.h`（全部常量）、`kem_cca.c`（FO）、`indcpa.c`（算法 1/2/5）、`poly_invq.c` + `invq_table_d9.h`（算法 3）、`msgenc.c`（算法 4/6）、`symmetric-iccs.c` + `../api/auxfunc.c`（H/G/J/XOF/PRF）、`bch_high.c`/`bch_low.c`。

一致之处：
- 表 2 的每个常量（n、k、q、η1、η2、d_t、d_u、d_v）均逐字出现在三种模式的 `params.h` 中，注释也引用规范原表。
- `kem_cca.c` 的 FO 变换恰为算法 7–9：在私钥存储 `hash_h(pk)`，`hash_g(m ‖ H(pk))` 给出 `K ‖ r`，重加密，常数时间 `verify` + `cmov`，以及 `rkprf(z, ct)` 后备密钥。`WEAVER_GBYTES = SSBYTES + SYMBYTES` = len_ss + len_seed，正确。
- 随机提升*已启用*：除非定义 `NO_INV_Q_LIFTING`（`params.h:11` 已将其注释掉），`indcpa.c:14-15` 定义 `INV_Q_LIFTING`，因此 `indcpa_enc` 走 `polyvec_fromcompressed_pk` + `polyvec_invq` 路径，而非 `unpack_pk`。解密使用规范 `Decompress`（`unpack_ciphertext`），符合规范的非对称设计。
- 随机性来自播种 DRNG：`kem_cca.c:20-23` 在 `drng_algorithm` 上定义 `randombytes()`（仅在 `WEAVER_USE_SHAKE` 下可达 OpenSSL AES-CTR-DRBG `rng.c`，构建未定义它）。
- `indcpa_keypair_derand` / `indcpa_enc` 任何位置均不采样显式错误多项式，符合规定的 MLWR。

差异：
1. **(a) 实际偏差：Weaver-640 的私钥大小。** 规范算法 7 设置 z ∈ B^len_ss（等级 1 为 16 字节）。`params.h:104` 的 `#define WEAVER_SECRETKEYBYTES (WEAVER_SK_Z_OFFSET + WEAVER_SYMBYTES)` 改用 `WEAVER_SYMBYTES`（= 32），`kem_cca.c:56` 也复制 32 字节 z。结果：私钥为 1776 字节，规范为 1760。等级 3 和 5 不受影响仅因为 len_ss = len_seed。没有削弱安全性（z 更长），但所述大小错误，且符合规范的实现在私钥解析上无法互操作。
2. **(a) 实际偏差：Enc 中复用 PRF 计数器。** 规范算法 2 为提升恰用一个计数器值（`ctr = 0`，然后 `ctr++`），使 r[i] 使用计数器 1..k。`indcpa.c:351` 调用 `polyvec_invq(&pkpv, coins, nonce++)`；被调用函数（`poly_invq.c:88-104`）每个模分量递增一次*自己的 nonce 副本*（每次拒绝重启还会递增），消耗 nonce 0..k−1（或更多），而调用方的 `nonce` 仅变为 1。随后 `indcpa.c:365` 的 CBD 循环从 PRF(coins, 1..k) 采样 r[0..k−1]。因此 PRF 子流 1..k−1 使用**两次**：一次用于 t_lift 分量 1..k−1 的提升随机性，一次用于 CBD 噪声 r[0..k−2]。诚实执行中两者均保密，因此并非立即攻破，但破坏了规范计数器纪律所提供的域分离，使 §2.1 的“Inv_q 输出精确均匀且独立于 r”论证对该代码不成立。这也造成与严格按规范重新实现的版本在 KAT 上可见的不兼容。
3. **(c) 等价但不规范：SampleIndex 块宽。** 规范 §2.1 称 SampleIndex 读取 ⌈log2 m⌉ 位块，m = |B|。`poly_invq.c:52-84` 始终读取 3 位块，值 < `BUCKET_SZ[y]` 时接受。全部三组参数的桶大小均 ≤ 8（d_t = 9 时为 6/7，d_t = 10 时为 7/8，d_t = 11 时为 3/4），因此结果分布仍精确均匀；但 d_t = 11 时规范应使用 2 位块，所以消耗的字节流，因而每个密文，都不同于对规范的字面实现。
4. **(b) 规范歧义 / 笔误：高层缩放。** 算法 4 第 7 行使用 (q−1)/2；`msgenc.c:110` 使用 `WEAVER_HALFQ = (q+1)/2`（q = 3329 时为 1665，而非 1664），MsgDecode 在 `poly_tomsg` 中的阈值也与 (q+1)/2 比较，而非规范的 (q−1)/2。对奇数 q，(q+1)/2 是自然中心；几乎可以确定规范文字是笔误，但二者不是同一映射。
5. **(b) 规范表似乎错误 / (a) 大小偏差：第 2 层码。** 表 3 给出低层码字长度 ℓ3 为 26 / 60 / 113 位。`msgenc.h` 使用字节或半字节对齐码字：等级 1 的 `LOW_CODEWORD_BYTES` 为 4（32 位），等级 3 的 `LOW_CODEWORD_NIBBLES` 为 15（60 位），正确；等级 5 的 `LOW_CODEWORD_BYTES` 为 15（120 位）。因此规范写 26 和 113 时，ℓ3 实际为 32 和 120。相关地，表 3 的 Weaver-1024 第 2 层条目“BCH(63,59,4)”不是可纠正 4 个错误的 BCH 码（4 个校验位不能纠正 4 个错误）；实际随附码为 (63,39,4)（`msgenc.h:19`，6 个校验半字节 = 24 位），这才自洽。同样，等级 5 随附 56 个校验位，而非 BCH(127,78,7) 暗示的 49 位。
6. **（非密码问题，稳健性）无界挤出截断。** `symmetric-iccs.c:27-31` 以 `outlen = ICCS_XOF_MAX_BYTES - state->pos;` 将挤出限制为 `ICCS_XOF_MAX_BYTES` = 8192；若 `state->pos` 曾超过 8192，此减法下溢为巨大 `size_t`，随后 `memcpy` 越界。到达此情形需要拒绝采样为一个矩阵元素消耗 > 8 KiB（概率远低于 2^-100），实际不可达，但仍是未检查的减法。另外每次挤出都会对整个前缀重新运行 `pseudoXOF`，即矩阵生成复杂度为 O(len²)；正确性仍成立，因为 `pseudoXOF` 是计数器模式 SM3，具有前缀稳定性（`api/auxfunc.c:482`）。

未验证：未将 `bch31_21_2.h` / `bch127_112_2.h` 的 BCH 编码器/译码器表与生成多项式核对，未重算表 3 的 DFR。仅抽查 Weaver-256/512 实例源码（`params.h`、`msgenc.h`）；上述详细逐行阅读针对 Weaver-128 目录，除 `params.h`/`msgenc.h` 和 `invq` 表外，与其他目录逐字节相同。
