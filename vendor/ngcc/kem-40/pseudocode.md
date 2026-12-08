# kem-40 YuanYang.KEM — 算法概要

[English](pseudocode-en.md)

R = Z[X]/(X^d+1) 上采用 NTRU 范式的格 KEM：其 IND-CPA PKE 公钥为
h = g/f mod q（判定 NTRU），密文使用 Ring-LWE 项 h·s + e 掩蔽消息，
通过带**隐式拒绝**的 FO 型变换获得 IND-CCA 安全。两个特色：
使用*小掩蔽模数* p = 1 + X^{d/2} 替代通常的 p = 3，
以及常数时间的单次溢出**纠错**步骤，将解密失败率降至 2^-130 以下。
它是 YuanYang.DSA 配套的 KEM，可以原样复用 DSA 密钥对。

规范：`kem-40-spec.pdf`（23 页，英文），§4.1–§4.4（算法 1–9）、
表 1（参数）、表 2（CDT 表）、表 4（尺寸）。

## 参数

| 参数 | yuanyang-512 | yuanyang-1024 | yuanyang-2048 | 含义 |
|---|---|---|---|---|
| d | 512 | 1024 | 2048 | 环次数，R = Z[X]/(X^d+1) |
| q | 2689 | 4481 | 7681 | 模数 |
| p | 1 + X^256 | 1 + X^512 | 1 + X^1024 | 掩蔽模数 |
| k | 3 | 4 | 4 | 舍入/压缩因子 |
| λ = d/4 | 128 | 256 | 512 | 消息与共享秘密位数 |
| σ_f | 1.69 | 1.60 | 1.49 | 密钥系数标准差 |
| σ_s | √3 | √2 | √2 | 加密随机性 s |
| σ_e | √2.5 | √1.6 | 1 | 加密随机性 e |
| 编码批量 B（ct） | 1 | 4 | 1 | 每字打包整数数 |
| DFR | 2^-130.5 | 2^-270.2 | 2^-531.5 | 规范表 1 |
| 声明安全性（密钥恢复 C/Q） | 129/117 | 267/243 | 546/496 | 位，表 3 |
| 声明安全性（消息恢复 C/Q） | 128/116 | 256/232 | 520/472 | 位，表 3 |

尺寸（字节），规范（表 4）与已构建参考库比较：

| 实例 | 规范 pk | 实现 pk | 规范 sk | 实现 sk | 规范 ct | 实现 ct | 实现 ss | 一致 |
|---|---|---|---|---|---|---|---|---|
| yuanyang-512 | 736 | 736 | — | 1536 | 656 | 656 | 16 | 是 |
| yuanyang-1024 | 1568 | 1568 | — | 3168 | 1344 | 1344 | 32 | 是 |
| yuanyang-2048 | 3328 | 3328 | — | 6528 | 2880 | 2880 | 64 | 是 |

pk、ct 精确复现 §6 公式 B⌈log2(q)·d/8⌉/B、
B⌈log2(q/k+2)·d/(8k)⌉/B + λ/8。
规范**未给私钥尺寸**；实现中
sk = f ‖ f2^-1 ‖ H_pk ‖ K' ‖ pk = 3d/2 + 2·(λ/8) + |pk|
与三组观测值全部一致。

## 伪代码

### Z-Sampler（算法 1）

```
v = 0 ; r <- Uniform[0..255] ; s = 1 - 2*(r mod 2) ; r >>= 1
for 0 <= i < len(T):  v += (T[i] <= r)
return v * s
```

T 是表 2 对每个 σ 给出的 CDT；符号使用一位，幅度使用七位。

### KeyGen（算法 2 + 7）

```
repeat:
    f, g <- D_{R, sigma_f}                       # Z-Sampler, coefficient-wise
    if f not invertible in R_2: continue
    if f not invertible in R_q: continue
h      = f^{-1} g mod q
f2^-1  = inverse of f in R_2                     # Newton iteration mod 2
K'     <- U({0,1}^lambda)                        # implicit-rejection fallback key
H_pk   = Hash_pk(pk)
pk = h ;  sk = (f, f2^-1, H_pk, K', pk)
```

### Encrypt（算法 3）与 Encapsulate（算法 8）

```
Encapsulate(pk):
  msg   <- U({0,1}^lambda)
  (K, rho) = Hash_msg(msg, Hash_pk(pk))
  c      = Encrypt(pk, rho, msg)
  K      = Hash_K(K, c)
  return (c, K)

Encrypt(h, rho, msg):
  msg' <-$ (U({0,1}^lambda); rho)                # ACWC: encrypt a fresh string
  m     = (msg', 0, ..., 0)  in Z_2[X]/(X^{d/2}+1)
  s <-$ (D_{R,sigma_s}; rho) ,  e <-$ (D_{R,sigma_e}; rho)
  cbar  = (h*s + e + m*p^{-1}) mod q             # p^{-1} = (q+1)(1 - X^{d/2})/2
  c     = Compress(cbar),  Compress(x) = floor((x - 1 + k mod 2)/k)
  u     = F(msg') XOR msg
  return (c, u)
```

### Decrypt（算法 4）、ErrCorrection（算法 6）、Decapsulate（算法 9）

```
Decrypt((c,u), (f, f2^-1)):
  cbar  = k*c mod q                              # = h*s + e + e_cmp + p^{-1} m
  cbar' = cbar * f * p mod q
  cbar' = cbar' - q*round( (cbar' - (1/2) f ((1-k%2) sum_{d/2..d-1} 2X^i + sum_{0..d/4-1} X^i)) / q )
  a     = ErrCorrection(cbar', sk)               # a in {0} u {+-X^i}
  C     = cbar' - q*a
  m     = C * f2^-1 mod p
  msg'  = Low(m)
  return F(msg') XOR u

ErrCorrection(t, sk):                            # Algorithm 6, constant time
  tbar  = t mod (p, 2)                           # = f*m + a  mod (p,2)
  tbar' = tbar * f2^-1 mod (p, 2)                # = m + a*f2^-1 mod (p,2)
  u     = tbar' - Low(tbar')
  v     = u * (f2^-1 mod (p,2))  mod (X^{d/2} - 1)
  a' = sum_{0<=i<d/2} X^i * [ v[i] == Hamming(u) ]
  return a' * [ Hamming(u) > 0 ]

Decapsulate(c, sk = (K', sk', pk, H_pk)):
  msg       = Decrypt(c, sk')
  (K, rho)  = Hash_msg(msg, H_pk)
  ok        = (c == Encrypt(pk, rho, msg))       # full-length, constant-time compare
  return Hash_K( ok ? K : K' , c)
```

哈希采用官方 ICCS SM3 型 `pseudohash`。域分离使用末尾字节：
Hash_msg 为 42，Hash_K 为 43，F 为 44，加密种子扩展为 45；
规范注 4.1 仅称由“不同前缀”分离各预言机。

## 实现与规范比较

已检查：`Implementations/Reference_Implementation/yuanyang-*/` —
`kem.c`（`ring_samp`、`yy_encrypt`、`yy_encapsulate_API`、
`yy_decrypt_ciphertext`、`yy_decapsulate_API`），
`kem-keygen.c`（`ring_sampler`、`inverse_mod_2`、`yy_kem_keygen`），
`codec.c`（`yuanyang_{en,de}code_uniform`），`prng.c`/`prng.h`、`params.h`。
`KEM_AlgorithmInstance.c` 是转发到 `yy_*` 的薄层。

**一致项。** 三组 `params.h` 的 d、q 均与表 1 相符
（512/2689、1024/4481、2048/7681）；`SCALETAB = {3,4,4}` 与表 1 的 k 一致；
`ENCODETAB = {1,4,1}` 与 §6 的“256 位版本批量大小 B 为 4”一致。
表 2 的**全部九个 CDT 表**均精确复现
（σ_f 位于 `kem-keygen.c:75-81`，σ_s、σ_e 在 `kem.c:71-78`），
每表末尾填充一个永远不会被 7 位样本触发的 128，属于无害长度统一。
密钥生成（`kem-keygen.c:145`）和封装（`kem.c:158`）均通过
`drng_randombytes` 回调从 `drng_algorithm` 获取 KEM 随机性；
`prng.c` 的系统随机性路径需主动启用 `YUANYANG_FORCE_SYSTEM_RANDOMNESS`，
会被 `NGCC_KATS` 覆盖，NGCC 构建从不定义它。
隐式拒绝精确实现算法 9：重加密比较覆盖完整密文长度，通过 `ok &= …`
累积而非 `memcmp`，密钥选择使用无分支 `ok*Kbar + (1-ok)*Kp`
（`kem.c:261-269`）。R_2 中 `f` 可逆性测试替换为
`eval_at_one_is_even_mod2`（`kem-keygen.c:56,157`）：
d 为二的幂，R_2 = F_2[X]/((X+1)^d)，f 可逆当且仅当 f(1) ≠ 0，
所以这是精确且有意的等价优化，没有削弱检查。

**(a) 偏差 — yuanyang-2048 的加密种子 ρ 被静默截断。**
`kem.c:111`：`init_random_number(&drng, seed, 1+YY_SEC/8 < SEEDLEN ? 1+YY_SEC/8 : SEEDLEN)`，
其中 `SEEDLEN = 55`（`drng.h:15`）、`YY_SEC = d/4`。
d = 512、d = 1024 时种子为 17、33 字节，低于上限。
d = **2048** 时为 1 + 64 = 65 字节，DRNG 只用 ρ 的前
**55 字节 = 440 位**播种；位于种子偏移 64 的域分离字节 45
被**完全丢弃**。msg′、s、e 均从该 DRNG 扩展，且 u = F(msg′) ⊕ msg，
因此穷举 440 位截断种子并用 c 验证，约以 2^440 次经典 /
2^220 次 Grover 步骤恢复 msg，而表 3 声明 yuanyang-2048 的消息恢复
经典安全为 520 位、量子为 472 位。封装、解封装截断相同，因此 KAT
仍可复现。这是硬编码常量（`SEEDLEN`）与规范预期随 λ 扩展的参数相互作用。

**(a) 偏差 — s 的符号位相对于算法 1 反转。**
`kem.c:82-85` 用 `int sign = random & 1; … s[u] = sign ? value : -value;`
采样 s，而算法 1 第 3 行规定 `s ← 1 − 2(r mod 2)`，
即位为 0 时取 `+value`。e 采样器（`kem.c:90-93`）和密钥采样器
（`kem-keygen.c:83`）均使用规范的 `1-2*(random&1)` 形式。
离散高斯对称、该位均匀，所以*分布*不受影响；但严格按规范重实现
无法复现这些 KAT，一个函数中相邻两循环的不一致看来不是有意设计。

**(a) 偏差 — 封装吞掉 DRNG 失败。**
`prng_get_u8`（`prng.h`）在 `prng_refill` 失败时返回字面量 `0`，
`prng_get_bytes` 不修改目标。`yy_encrypt` 忽略 `ring_samp` 返回值
（`kem.c:120`），`yy_encode_message` 忽略 `yy_encrypt`，
`yy_encapsulate_API` 忽略 `yy_encode_message` 与 `kem.c:158` 的
`drng_randombytes(&drng_algorithm, msg, YY_SEC/8)`，
`yy_decapsulate_API` 忽略 `yy_decrypt_ciphertext`。
DRNG 失败时，`kem_enc` 因此返回成功，`msg` 为未初始化栈数据，
s = e = 0，形成全零随机性密文。`yy_kem_keygen` 确实检查
`ring_sampler` 状态，但随后用裸调用 `prng_get_u8(&rng)`
（`kem-keygen.c:178`）填充回退密钥 K'，所以 DRNG 失败得到 K' = 0，
没有报错。规范未讨论 RNG 失败，但同一提交内密钥生成检查而封装不检查，
表明这是遗漏。

**(b) 规范歧义 — 系数打包不是单射。**
`yuanyang_decode_uniform`（`codec.c:89`）通过 `word % b` 恢复系数，
所以每个 ⌈log2(b^k)⌉ 位块有 2^⌈log2(b^k)⌉ − b^k 个多余值，
映射到合法系数元组。对*密文*，FO 逐字节重加密比较消除了问题。
对**公钥**没有同类检查，因此一个 pk 可有多种字节编码，解码为
同一 h，却给出不同 `Hash_pk(pk)`；这仅影响贡献行为/密钥确认边界情形，
不影响 KEM 声明的安全性。规范 §6 尺寸公式定义了打包，未规定规范编码要求。

**表述问题。** `kem.c` 文件头描述“Falcon3-512 签名”，`codec.c` 头描述
带盐和压缩 s1 的签名密钥布局；均从配套签名代码库直接复制，
描述的代码不在这些文件中。`kem-keygen.c:31` 定义
`SIGMAKEYTAB = {1.7, 1.6, 1.5}`，表 1 的 σ_f 则为 1.69、1.60、1.49；
数组未使用，采样器使用精确 CDT，所以舍入无影响。
固定栈缓冲 `uint8_t tmphash[3000]`（`kem.c:159`）与 `[4096]`
（`kem.c:250`）按手算注释定尺寸，没有静态断言；三个已发布参数组均可容纳
（最坏 2945 字节），但更大 d 会静默溢出。

**未验证。** 未编译或执行任何内容。已阅读 NTT/求逆层
（`ntt.c`、`poly_inv_ntt.c`、`ntttable.h`），以及
`yy_decrypt_ciphertext` 偏置/中心提升算术相对算法 4 第 3 行的逐位正确性，
但未证明等价；`RESULTS.md` 记录的 KAT 通过是它们的唯一证据。
