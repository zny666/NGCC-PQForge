# sign-16 ARCANE-Octarine：算法概要

[English](pseudocode-en.md)

在*单个*根式环 `S_{q,n,k} =
(Z_q[y]/(y^n+1))[x]/(x^k − y − 2)` 上的带中止 Fiat–Shamir 签名，安全性依赖根式环 LWR（RR-LWR）和同一环上的 Module-SIS 类假设。公钥为*舍入值* `b = round(p/q · A·s1)`（舍入学习，无显式误差）；舍入残差 `s2 = A·s1 − (q/p)b` 在 KeyGen 中计算一次并存入私钥。`q = 2^24`，且 `p, γ1, γ2, 2η, 2^d` 均为二的幂，因此 HighBits/LowBits/Power2Round 仅需位移，没有 Dilithium 式的边界异常，各采样器均无需拒绝采样。

规范：`sign-16-spec.pdf`（53 页，英文；中文译本位于 `中文资料/Octarine_中文.pdf`，无需使用）。第 4 节“算法描述”（第 14–24 页）：表 2（参数，第 15 页）、算法 1（辅助例程，第 19 页）、算法 2（SampleInBall，第 22 页）、算法 3（KeyGen/Sign/Verify，第 24 页）。

## 参数

表 2，第 15 页。`q = 2^{εq}`、`p = 2^{εp}`、`η = q/(2p)`、`β = τ·η`。

| 参数 | Octarine-128 | Octarine-256 | Octarine-512 | 含义 |
|---|---|---|---|---|
| n | 1024 | 1024 | 1024 | 基础分圆环次数 |
| k | 1 | 2 | 5 | 根式扩张次数（格维度 nk） |
| εq = log2 q | 24 | 24 | 24 | 主模数（二的幂） |
| εp = log2 p | 21 | 22 | 22 | LWR 舍入模数 |
| η | 4 | 2 | 2 | s1、s2 的系数位于 [−η, η−1] |
| d | 11 | 13 | 14 | Power2Round 从 b 丢弃的位数 |
| τ | 16 | 36 | 87 | 挑战汉明重量 |
| λ | 128 | 256 | 512 | 安全等级；\|c̃\| = λ/4 字节 |
| γ1 | 2^18 | 2^19 | 2^21 | 掩码范围 |
| γ2 | 2^17 | 2^18 | 2^20 | HighBits 粒度 |
| β = τη | 64 | 72 | 174 | 拒绝界 |
| ω | 79 | 210 | 399 | 最大提示重量（ω+k ≡ 0 mod 4） |
| 挑战熵 | 131 | 257 | 512 | 位 = log2 C(n,τ) + τ |
| 预期重复次数 | 2.1 | 2.3 | 3.6 | 签名循环 |
| 声称的安全性 | 128 | 256 | 512 | 经典位数（量子 ≥ 80/128/256） |

大小（字节）。规范公式，第 20 页：`pk = 64 + (log2 p − d)kn/8`；`sk = 64+64+128 + (2 log2(2η) + d)kn/8`；`sig = λ/4 + log2(2γ1)kn/8 + 10(ω+k)/8`。“规范”列为此处计算的公式值（与表 2 自身印出的大小一致）。

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| Octarine-128 | 1344 | 1344 | 2432 | 2432 | 2564 | 2564 | 是 |
| Octarine-256 | 2368 | 2368 | 4608 | 4608 | 5449 | 5449 | 是 |
| Octarine-512 | 5184 | 5184 | 11776 | 11776 | 14713 | 14713 | 是 |

## 伪代码

哈希（第 4 节“哈希”，第 16 页）：前缀 `P = "ARCANE-Octarine-v1"`；`Head(L,o,t) = P ‖ |L| ‖ L ‖ λ(2B) ‖ k(1B) ‖ o(4B) ‖ t(1B)`、`Field(X) = |X|(8B LE) ‖ X`、`H_L(X1..Xt; o) = H(Head(L,o,t) ‖ Field(X1)‖…‖Field(Xt), o)`；标签 `H_KDF, H_TR, H_MU,
H_RHOPP, H_CH`。种子扩展 XOF 使用紧凑头部 `"AOX1" ‖ id ‖ λ ‖ k ‖ o ‖ |s| ‖
s ‖ i ‖ ℓ`，id=1 对应 `XOF_A`，id=2 对应 `XOF_S`，挑战扩展使用标签 `XOF_C`。H 是参考实现族中基于 SM3 的 pseudoXOF。`|ξ|=|ρ|=|K|=|rnd|=64`、`|ρ'|=|ρ''|=|tr|=|µ|=128` 字节，`|c̃| = λ/4`。

### KeyGen：算法 3，第 24 页
```
 1: ξ ← U(B^64)
 2: (ρ, ρ', K) ∈ B^64 × B^128 × B^64 ← H_kdf(ξ; 256)
 3: A ← D_A(S; ρ)                # k polys, 24-bit coeffs, XOF_A, 4 lanes × 256 coeffs
 4: s1 ← D_s(S; ρ')              # coeffs uniform in [−η, η−1], log2(2η) bits each
 5: t = A·s1 ∈ S_{q,n,k}
 6: b = round(p/q · t) ∈ S_p     # u = (⟨t⟩_q + q/2p) mod q; v = u >> (εq−εp); b = ctr_p(v)
 7: s2 = t − (q/p)·b             # derived rounding error, bounded in [−η, η−1]
 8: (b1, b0) ← Power2Round_p(b, 2^d)
 9: pk ← pkEncode(ρ, b1) = ρ ‖ Pack(b1, log2 p − d)
10: tr ← H_tr(pk; 128)
11: sk ← ρ ‖ K ‖ tr ‖ Pack(s1, log2 2η) ‖ Pack(s2, log2 2η) ‖ Pack(b0, d)
12: return (pk, sk)
```

### Sign：算法 3，第 24 页（对冲模式：`rnd` 随机 ⇒ 随机化，常量 ⇒ 确定性）
```
 1: (ρ, K, tr, s1, s2, b0) ← skDecode(sk);  A ← D_A(S; ρ)
 3: µ ← H_mu(tr, M; 128);  ρ'' ← H_rhopp(K, rnd, µ; 128);  κ ← 0;  (z,h) ← ⊥
 7: while (z,h) = ⊥ do
 8:   y ← D_y(S; ρ'', κ)          # coeffs uniform [−γ1, γ1−1], seed ρ''‖κ(4B LE), XOF_S
 9:   w = A·y;   w1 = HighBits_q(w, 2γ2)
11:   c̃ = H_ch(µ, w1; λ/4);   c = SampleInBall(c̃)   # τ coeffs ±1, embedded as c(y)·x^0
13:   z = y + c·s1;   r0 = LowBits_q(w + c·s2, 2γ2)
15:   if ||r0||∞ ≥ γ2 − β or ||z||∞ ≥ γ1 − β then (z,h) ← ⊥
16:   else
17:     h = MakeHint_q(−c·(q/p)·b0,  w + c·s2 + c·(q/p)·b0,  2γ2)
18:     if ||c·(q/p)·b0||∞ ≥ γ2 or HW(h) > ω then (z,h) ← ⊥
21:   κ = κ + k
23: return σ = c̃ ‖ Pack(z, log2 2γ1) ‖ hintEncode(h)
```

### Verify：算法 3，第 24 页
```
 1: (ρ, b1) ← pkDecode(pk);  (c̃, z, h) ← sigDecode(σ)   # rejects non-canonical hints
 3: A ← D_A(S; ρ);  tr ← H_tr(pk; 128);  µ ← H_mu(tr, M; 128);  c ← SampleInBall(c̃)
 7: wApprox' ← A·z − c·(q/p)·b1·2^d        # = w + c·s2 + c·(q/p)·b0
 8: w1' ← UseHint_q(h, wApprox', 2γ2);   c̃' ← H_ch(µ, w1'; λ/4)
10: return [||z||∞ < γ1 − β] and [c̃ = c̃'] and [HW(h) ≤ ω]
```

### 辅助例程：算法 1（第 19 页）、算法 2（第 22 页）、编码（第 19-20 页）
```
HighBits_Q(r,m)    : r0 ← r mod m ; return ((r−r0)/m) mod Q/m
LowBits_Q(r,m)     : return r mod m                    # centered in [−m/2, m/2−1]
Power2Round_Q(r,m) : return (HighBits_Q(r,m), LowBits_Q(r,m))
MakeHint_Q(z,r,m)  : return [[ HighBits_Q(r,m) ≠ HighBits_Q(r+z,m) ]]
UseHint_Q(h,r,m)   : (r1,r0) ← Power2Round_Q(r,m); if h=1 return (r1 ± 1) mod Q/m
                     (+1 if r0>0, −1 if r0≤0); else return r1
SampleInBall(c̃)    : signs ← XOF_C(c̃,0,0; ⌈τ/8⌉); inside-out Fisher–Yates over n=1024
                     coefficients using 10-bit indices from 80-byte XOF_C(c̃,1,idx_ctr;80)
                     blocks, index redrawn unless ≤ i; exactly τ coefficients in {−1,+1}
Pack(w,b)          : Enc_b(a) = (2^{b−1} − 1 − a) mod 2^b, little-endian bit packing
hintEncode(h)      : ω 10-bit indices + k 10-bit per-poly delimiters; strictly increasing
                     within a polynomial, unused slots zero (canonical, checked on decode)
```

## 实现与规范对照

已对照 Makefile 构建的内容检查（`src/Octarine-{128,256,512}` → `Implementations/Reference_Implementation/…`，通过 `-DRRLWR_SECURITY_LEVEL` 选择共用源码树）：`sign.c`（`sig_keygen` 第 49–115 行、`sig_sign` 第 136–298 行、`sig_verify` 第 300–396 行）、`parameters.h`、`hash_domain.h`、`arith/packing.c` 和 `sign_ring.c`（`power2round`、`poly_sampleInBall`）。

一致项：

- **参数**：完整抽查 `sign-16/src/Octarine-128/parameters.h:24-58` 中全部三个 `#if` 块：`RRLWR_N`=1024、`RRLWR_K`=1/2/5、`LOGQ`=24、`LOGP`=21/22/22、`D`=11/13/14、`TAU`=16/36/87、`LOG_GAMMA1`=18/19/21、`LOG_GAMMA2`=17/18/20、`OMEGA`=79/210/399、`LAMBDA`=128/256/512，均与表 2 一致。`LOG_ETA`=2/1/1 得到 `ETA = 1<<LOG_ETA` = 4/2/2（= η）和 `BETA = TAU*ETA` = 64/72/174。
- **大小**：`parameters.h:109-116` 直接编码规范公式（`PK_LEN = 64 + K*N*(LOGP−D)/8`、`SK_LEN = 64+64+128 + 2*S_LEN + B0_LEN`、`SIG_LEN = LAMBDA/4 + K*N*(LOG_GAMMA1+1)/8 + 10*(OMEGA+K)/8`），计算结果与实测大小完全相同。**任何等级均无大小偏差。**
- **域分隔**：`hash_domain.h:21-36` 与规范逐项一致：`"ARCANE-Octarine-v1"`、`"AOX1"`、标签 `H_KDF/H_TR/H_MU/H_RHOPP/H_CH/XOF_C/XOF_A/XOF_S`、XOF id 1/2、8 字节字段长度前缀。
- **编码**：特殊翻转 `Enc_b(a) = 2^{b−1}−1−a mod 2^b` 实现在 `arith/packing.c:7,11,55-62`；sk 字段顺序 ρ‖K‖tr‖s1‖s2‖b0 与 `skDecode` 一致。签名时递增 `kappa += RRLWR_K`（`sign.c:200`），对应 `κ = κ + k`。Verify 执行规范的三项检查；`HW(h) ≤ ω` 由规范解码器 `ring_unpack_hint` 强制执行，规范自身（第 23 页）称其与 Verify 的检查冗余。

偏差：

- **(c) 等价优化：拒绝顺序。** 先检查 `||r0||∞` 再检查 `||z||∞`（`sign.c:230` 然后 `:245`），与算法 3 第 15 行顺序相反；规范第 21 页明确建议这样做。接受集合是合取条件，因此行为不变。
- **(c) 等价优化：提示。** 签名端将 `w` 约减为 `r0 = LowBits_q(w+c·s2, 2γ2)`，调用 `poly_make_hint(r0, r0 + c(q/p)b0)`（`sign.c:271-273`），而不使用全精度参数；由于 `2γ2 | q`，进位恰好对应超出 `[−γ2, γ2−1]`，因此等价。
- **(b) 规范缺口：有界 SampleInBall。** 算法 2 用无界 `idx_ctr` 重新填充 80 字节索引缓冲区；实现将 `hash_counter` 限制为 255，随后返回 −1（`sign_ring.c:113-114`），签名端将其作为额外中止（`sign.c:215-216`），验证端则拒绝（`sign.c:352-354`）。概率可忽略，且签名/验证端一致，但规范未描述该边界。
- **KAT 来源**（已记录于 `security_findings.md`、`kat-metadata-provenance`、`confirmed`）：全部三个 KAT 载荷均复现（PASS=3），但提交的 `Test_Vectors` 在 `OUTPUT_BLANK_TEST_VECTORS 1` 下生成（`src/Octarine-128/sign.h:25` 仍设置此值），导致 `PK_Len/SK_Len/Sn_Len` 为空。仅影响元数据；声明的大小与规范公式及十六进制长度一致。

时间限制内未验证：算术层（`crt.c`、`poly.c`/`ring.c` 中的双素数 NTT、式 (6) 的 `(y+2)` 根式环乘法）仅在接口层阅读，未逐系数跟踪 `D_A`/`D_y`/`D_s` 通道索引与规范字节流定义的逐位一致性（KAT 复现提供间接证据）。未重新计算表 2 的安全估计。
