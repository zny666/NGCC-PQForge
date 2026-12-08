# sign-17 OPS-SIG (OPS Digital Signature Algorithm)：算法概要

[English](pseudocode-en.md)

定义在 `R_q = Z_q[X]/(X^n+1)` 上的模格带中止 Fiat–Shamir 签名（ML-DSA / Dilithium 结构），不可伪造性归约至 MLWE + MSIS + SelfTargetMSIS。相较 ML-DSA 的特点：26 位模数 `q = 2^26 - 2^12 + 1`，使用基于 SM3 的哈希替代 SHAKE，融合“小多项式乘法与提前检查”的签名端，以及位置列表提示编码。

规范：`sign-17-spec.pdf`（28 页），§3.1（算法 1–3）、辅助算法 §3.2（算法 4–39）、参数表 1（§1.2）、安全声明 §5、估计表 2（§5.6）。

## 参数

| 参数 | OPSsig-128 (L1) | OPSsig-256 (L3) | OPSsig-512 (L5) | 含义 |
|---|---|---|---|---|
| n | 512 | 512 | 1024 | 环次数 |
| q | 67104769 | 67104769 | 67104769 | 模数，`2^26 - 2^12 + 1` |
| (k, ℓ) | (3,3) | (4,4) | (4,4) | 模秩 |
| (η1, η2) | (2,2) | (3,3) | (2,2) | 秘密噪声界 |
| γ1 | 2^21 | 2^20 | 2^22 | `y` 系数范围 |
| γ2 | (q−1)/32 | (q−1)/96 | (q−1)/48 | 低位舍入范围 |
| d | 13 | 13 | 13 | `Power2Round` 底数指数 |
| τ | 39 | 45 | 90 | 挑战汉明重量 |
| ω | 80 | 85 | 90 | 最大提示位数 |
| β1 = β2 = β | *（规范未定义）* | — | — | 实现：`BETA = TAU*ETA` = 78 / 135 / 180 |
| \|c̃\| | 32 B | 64 B | 128 B | 挑战种子（`2λ` 位） |
| \|ρ\| / \|tr\|, \|μ\| | 64 B / 128 B | 相同 | 相同 | 种子 512 位，CRH 1024 位 |
| 重复次数 | 1.12 | 1.93 | 2.02 | 预期拒绝迭代次数（规范表 1） |
| 声称的安全性 | 128/80 | 256/128 | 512/256 | 经典/量子位数（规范表 1） |
| LWE 估计（经典/量子） | 178/156 | 269/236 | 595/521 | 规范表 2 |

大小（字节），规范表 1 与已构建参考库对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| OPSsig-128 | 2560 | 2560 | 3840 | 3840 | 4349 | 4349 | 是 |
| OPSsig-256 | 3392 | 3392 | 5056 | 5056 | 5540 | 5540 | 是 |
| OPSsig-512 | 6720 | 6720 | 9920 | 9920 | 12021 | 12021 | 是 |

全部三个 KAT 通过（`security_findings.md`、RESULTS.md）。

## 伪代码

### KeyGen：规范算法 1（§3.1.1）
```
(ρ, ρ') ← {0,1}^512 × {0,1}^1024
A  ← ExpandA(ρ) ∈ R_q^{k×ℓ}                   # Alg 25/26: rejection-sample t & (2^26-1), t < q
s1 ← S_η1^ℓ using ρ' ; s2 ← S_η2^k using ρ'   # Alg 27 (SampleEta)
t  ← A·s1 + s2 ∈ R_q^k
(t1, t0) ← Power2Round(t)                     # Alg 29, base 2^d
pk ← PackPK(ρ, t1)                            # Alg 7
tr ← CRH(pk)                                  # 1024-bit
sk ← PackSK(ρ, tr, s1, s2, t0)                # Alg 9
return (pk, sk)
```

### Sign：规范算法 2（§3.1.2）
```
(ρ, tr, s1, s2, t0) ← UnpackSK(sk)
Ts1 ← PrepareTable(s1, η1, ℓ) ; Ts2 ← PrepareTable(s2, η2, k)    # Alg 37
pre ← 0x00 ‖ len(ctx) ‖ ctx                                      # ctx ≤ 255 bytes
μ   ← CRH(tr ‖ pre ‖ M)                                          # 1024-bit
ρ'' ← {0,1}^1024 ;  A ← ExpandA(ρ) ;  κ ← 0
loop:
    y  ← S~_γ1^ℓ using (ρ'', κ) ; κ ← κ+1                        # Alg 28 SampleGamma1
    w  ← A·y
    (w1, w0) ← (HighBits_q(w, 2γ2), LowBits_q(w, 2γ2))           # Alg 30 Decompose
    c~ ← H_2λ(μ ‖ W1Encode(w1))                                  # Alg 22
    c  ← SampleInBall(c~) ∈ B_τ                                  # Alg 6
    if SmallPolywithEarlycheck(z, w0', c, Ts1, Ts2, w0, y,
                               γ1-β1, γ2-β2): continue           # Alg 36: z = y+c·s1, w0' = w0-c·s2
    h' ← SmallPoly(c, t0, 2^{d-1}, k)                            # Alg 35 (see discrepancy D5)
    if ‖h'‖∞ ≥ γ2: continue
    w0'' ← w0' + h'
    h  ← MakeHint(w0'', w1)                                      # Alg 31
    if ‖h‖_1 > ω: continue
    return σ ← PackSig(c~, z, h)                                 # Alg 11
```

### Verify：规范算法 3（§3.1.3）
```
(ρ, t1) ← UnpackPK(pk) ; (c~, z, h) ← UnpackSig(σ)   # Alg 12/24: reject non-canonical h
if ‖z‖∞ ≥ γ1 - β1: reject
pre ← 0x00 ‖ len(ctx) ‖ ctx
μ   ← CRH(CRH(pk) ‖ pre ‖ M)
A   ← ExpandA(ρ) ; c ← SampleInBall(c~)
w   ← A·z - c·t1·2^d
w1  ← UseHint(w, h)                                  # Alg 32
accept iff H_2λ(μ ‖ W1Encode(w1)) = c~
```

### 哈希（规范 §2.3）
```
H_λ(x) = λ bytes ; CRH(x) := H_128(x) (1024-bit) ; Sample(x, outlen) = XOF
Instantiation (reference code, auxfunc.c): SM3 core.
  pseudohash_{512,768,1024} = SM3 + HMAC-SM3 cascade with fixed keys derived from π, e
  sm3hash(256)              = plain SM3
  xof_bytes                 = KDF-SM3
Spec §2.3 states verbatim that these are "for correctness testing; a production
instantiation must use cryptographically secure primitives."
```

## 实现与规范对照

已检查 `src/OPSsig-{128,256,512}` → `Implementations/Reference_Implementation/*`：`sign.c`（算法 1/2/3）、`packing.c`（算法 7–24）、`poly.c`（算法 6、27、28）、`rounding.c`（算法 29–32）、`mult.c`（算法 35–37）、`ntt.c`/`reduce.c`（算法 33/34/38/39）、`auxfunc.c`（H、CRH、XOF）。

抽查常量（全部三个实例的 `params.h`）并与规范表 1 对比：`N`、`Q`、`D`、`K`、`L`、`ETA`、`TAU`、`GAMMA1`、`GAMMA2`、`OMEGA` **全部一致**（例如 L5：`N 1024`、`Q 67104769`、`K/L 4`、`ETA 2`、`TAU 90`、`GAMMA1 (1<<22)`、`GAMMA2 ((Q-1)/48)`、`OMEGA 90`）。`SEEDBYTES 64` = 512 位、`CRHBYTES 128` = 1024 位，与 §2.5 一致。规范的全部九个大小数值均可由 `params.h` 公式精确复现，且与库实测值一致。

一致项：签名端（`sign.c:104-111`）和验证端（`sign.c:224-231`）的 `μ = CRH(tr ‖ 0x00 ‖ len(ctx) ‖ ctx ‖ M)` 逐字节一致，包括 `ctxlen > 255` 时拒绝；验证重新推导 `tr = CRH(pk)`；`unpack_h`（`packing.c:47-88`）按算法 24 强制完整的提示规范性（位置 `< N`、通道内严格递增、通道边界单调、尾部槽位为零、L3/L5 未使用的高位需掩码）；验证拒绝 `siglen != CRYPTO_BYTES`。

**偏差**

- **D1（实际偏差）：SampleInBall。** 规范算法 6 规定*基于乘法*的范围约减（`m = x·(i+1)`、`j = m >> 16`、当且仅当 `m mod 2^16 < 2^16 mod (i+1)` 时拒绝），且相关正文明确强调这一点。代码（全部三个实例的 `poly.c:238-268`）却采用经典 ML-DSA 掩码加拒绝方法（`b = x & 0x01FF` / `0x03FF`；`while (b > i)`）。同一种子产生不同挑战；KAT 遵循代码，因此此处规范文本有误。此外，算法 6 解析“τ 个符号位”，而代码固定消耗 64（L1/L3）或 128（L5）个符号位。
- **D2（实际偏差，仅 L1）：w1 位宽。** 算法 21 给出 `b = ⌈log2(⌊(q−1)/2γ2⌋ + 1)⌉`。L1 中 `⌊(q−1)/2γ2⌋ = 16` 恰为整数，因此规范公式得到 5 位，但 `OPSsig-128/params.h:31` 使用 `POLYW1_PACKEDBYTES (N*4/8)` = 4 位。当商为二的幂时规范公式差一（L3 → 6 和 L5 → 5 均一致）。不可利用（w1 只参与哈希，从不传输），但规范编码无法复现实现。
- **D3（规范缺口）：β1、β2 从未定义。** 它们出现在算法 2 第 15 行、算法 3 第 3 行及整个 §5 中，却不在表 1 和 §2 中。实现采用 `BETA = TAU*ETA`（`params.h:18`），即 β1 = β2 = τη。在此问题上，仅凭规范自身文本无法实现。
- **D4（实际偏差 / 域分隔）：H_2λ 并非单一函数。** 规范 §2.3 定义单一函数族 `H`，`CRH := H_128`。OPSsig-128 用 `sm3hash`（普通 SM3-256，`sign.c:141-142`）计算 `c~`，而 OPSsig-256/512 用 `pseudohash`，即*与 CRH 相同的函数*（`sign.c:126` / `sign.c:127`）。OPSsig-512 的挑战哈希和消息哈希使用完全相同的 1024 位原语，无域标签：`μ = F(tr‖pre‖M)`、`c~ = F(μ‖W1Encode(w1))`。另需注意，`sm3hash()` 仅接受 `digest_len_bits == 256`（`auxfunc.c:446-458`），因此只能服务于 L1 路径。此处未声称具体攻击；这对应 `security_findings.md` 中仍标为 `not_tested` 的记录/域分隔项。
- **D5（规范内部不一致）。** 算法 2 第 18 行写作 `SmallPoly(c, t0, 2^{d-1}, k)`；下方两行正文写作 `h' := SmallPoly(c, t0, 2^d, k)`。第三个参数是 `t0` 的系数界，即 `2^{d-1}`，因此正文有误。
- **D6（编辑问题）。** 算法 10 UnpackSK 返回 `(ρ, key, tr, s1, s2, t0)`，其中 `key` 字段既未由 PackSK（算法 9）写入，也未计入 sk 大小（ML-DSA 遗留）。`params.h` 中 sk = `SEEDBYTES + CRHBYTES + (L+K)·POLYETA + K·POLYT0`，没有 `key`。
- **D7（过时文本）。** §1.1 声称“参考实现目前实现 Level-1 实例”，§6.2 对单个目录 `Reference_Implementation/AlgorithmInstance` 使用 `test_speed_yuandunsig.c` 进行基准测试；实际提交了三个完整实例（全部 KAT 通过），文件名为 `test_speed_OPSsig.c`，显然提交在文档完成后改过名。
- **首要注意事项（并非偏差）：** §2.3 自身说明提交的基于 SM3 的 `H`/`Sample` 仅用于正确性测试，生产环境需使用“密码学安全原语”，但 §5.4/§5.5 将其建模为（量子）随机预言机。产生 512/768/1024 位输出的 HMAC-SM3 级联不是标准化 XOF。

**未验证（受时间限制）：** NTT/Montgomery 常量（算法 33/34/38/39）；`PrepareTable`/`SmallPolywithEarlycheck` 打包通道算术（算法 36/37）是否确实计算 `c·s1`、`c·s2`、`c·t0`，仅对照算法 2 核对了调用结构和界参数；`SampleEta`/`SampleGamma1` nonce 推导；表 2 的格安全估计。
