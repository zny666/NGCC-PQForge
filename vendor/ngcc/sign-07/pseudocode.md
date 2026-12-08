# sign-07 CS ("Compact-Simple")：算法概要

[English](pseudocode-en.md)

R_q = Z_q[x]/(x^n+1) 上采用 Fiat–Shamir 中止机制的**双峰**格签名，在模 2q 下运算并使用符号翻转 `qj`（类似 BLISS/HAETAE），安全性依赖判定 MLWE（密钥恢复）与 MSIS / BimodalSelfTargetMSIS（伪造）。两项压缩技巧使其有别于其他方案：公钥仅携带 `b1 = HighBits(b, β)`，响应多项式 `z0, z1` 与提示 `h` 均采用 **rANS 熵编码**。掩码来自中心化*多项*分布 D_{a,b}，拒绝概率仅以整数运算近似（无需浮点）。

规范：`sign-07-spec.pdf`（40 个物理页；文档页码 = 物理页码 − 1）。完整方案见 §3.3 算法 10/11/12（文档第 17–20 页）；简化方案见 §3.2 算法 7–9；提示高/低位见 §2.5 定义 2.1/2.2；rANS 见 §2.6 定义 2.3 及算法 2/3；拒绝采样见 §2.7 + §3.1 算法 4–6；参数见 §3.5 表 3（文档第 23 页）；大小见 §5.1（文档第 33 页）。

## 参数

| 参数 | CS-128 | CS-256 | CS-512 | 含义 |
|---|---|---|---|---|
| λ | 128 | 256 | 512 | 安全参数 |
| n | 256 | 512 | 512 | 环次数 |
| q | 32257 | 64513 | 64513 | 素数模数，2n \| (q−1)；模 2q 运算 |
| (k, ℓ) | (3, 3) | (3, 3) | (6, 5) | A′ ∈ R_q^{k×ℓ} 的行数/列数 |
| η | 1 | 1 | 1 | 私钥系数界，s1∈S^ℓ、s2∈S^k |
| (a0, b0, B0) | (5, 5, 116) | (6, 6, 278) | (6, 6, 261) | 掩码 y0 ∈ R、D_{a0,b0}；范数界 |
| (a1, b1, B1) | (10, 9, 2779) | (9, 10, 5385) | (12, 11, 12793) | 掩码 y1 ∈ R^ℓ |
| (a2, b2, B2) | (6, 9, 1962) | (9, 9, 2569) | (8, 11, 9771) | 掩码 y2 ∈ R^k |
| (τ, τ′) | (23, 4) | (44, 3) | (118, 6) | 挑战重量；迭代双峰步长 |
| N = ⌈τ/τ′⌉ | 6 | 15 | 20 | RejectSample 迭代次数 |
| β | 32 = 2^5 | 128 = 2^7 | 32 = 2^5 | 公钥压缩基数 |
| α | 2016 | 8064 | 4032 | 提示 / HighBits 步长，α \| 2(q−1) |
| (d0, d1) | (0, 6) | (2, 6) | (2, 7) | z0 / z1 中保留的未压缩低位 |
| c 的熵 | 131.08 | 256.4 | 512.18 | 位，规范表 3 |
| 重复次数 M | 1.75 | 1.96 | 2.00 | 规范表 3 |
| 声称的安全性（经典/量子） | 131.4/115.3 MLWE 原始攻击；128.8/113.1 MSIS ∞ | 285.6/250.7; 267.5/234.8 | 518.9/455.5; 548.7/481.6 | 规范表 4，位 |

大小（字节）：规范（§5.1，文档第 33 页）与已构建参考库（实测 `sign-07.txt`）的对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| CS-128 | 976 | 976 | 1888 | 1888 | 1548 | 1548 | 是 |
| CS-256 | 1760 | 1760 | 3968 | 3968 | 3164 | 3164 | 是 |
| CS-512 | 4288 | 4288 | 7808 | 7808 | 5975 | 5975 | 是 |

尽管 rANS 载荷长度可变，签名仍是**定长**缓冲区；空余部分填零（见下文）。

## 伪代码

### KeyGen（规范算法 10，§3.3）
```
ρ  <-$ {0,1}^{2λ}
(ρ0, ρ1, K) := H(ρ, k, ℓ)  in {0,1}^λ × {0,1}^{2λ} × {0,1}^λ
A' := ExpandA(ρ0)   in R_q^{k×ℓ}
(s1, s2) := ExpandS(ρ1)   in S^ℓ × S^k
b  := A' s1 + s2    in R_q^k
b1 := HighBits(b, β),  b0 := LowBits(b, β)      # so A s = q j + 2 b0  mod 2q
A  := ( q·j − 2β·b1 | 2A' | 2 I_k )  in R_{2q}^{k×(1+ℓ+k)}
s  := (1, s1^T, s2^T)^T
pk := (ρ0, b1) ;  tr := H(pk) in {0,1}^{2λ}
sk := (s1, s2, K, tr, ρ0, b0)
```

### Sign（规范算法 11，§3.3）
```
A' := ExpandA(ρ0) ;  A := (q j − 2β b1 | 2A' | 2 I_k)
µ  := H(tr, M)  in {0,1}^{2λ} ;   κ := 0
ρ' := H(K, µ)                     # randomized variant: ρ' <-$ {0,1}^{2λ}
repeat
    y0 := ExpandMask(ρ', κ, a0, b0)   ~ D_{a0,b0}      in R
    y1 := ExpandMask(ρ', κ, a1, b1)   ~ D_{a1,b1}      in R^ℓ
    y2 := ExpandMask(ρ', κ, a2, b2)   ~ D_{a2,b2}      in R^k
    y  := (y0, y1^T, y2^T)^T
    w  := A y   mod 2q
    c~ := H( µ, HighBits_h(w, α), LSB(y0) )   in {0,1}^{2λ}
    c  := SampleInBall(c~, τ)                 # Alg. 1, coefficients in {0,±1}, weight τ
    (z, c_r) := RejectSample(s, y, c, τ')     # Alg. 6: N = ceil(τ/τ') bimodal steps,
                                              # integer-only acceptance test (Alg. 4/5)
    if z = ⊥ : κ++                            # expected M ≈ 1.75 / 1.96 / 2.00 iterations
until z ≠ ⊥
h  := HighBits_h(w, α) − HighBits_h(w − 2 z2 + 2 c_r b0, α)   mod± 2(q−1)/α
σ0 := rANS.Encode(z0) ;  σ1 := rANS.Encode(z1)
return σ = (σ0, σ1, h, c~)
```

### Verify（规范算法 12，§3.3；B2' = B2 − τ + α/4 + 1 + τβ/2）
```
A' := ExpandA(ρ0) ;  A0 := q j − 2β b1 ;  A1 := 2A'
µ' := H( H(pk), M )
z0' := rANS.Decode(σ0) ;  z1' := rANS.Decode(σ1)
c'  := SampleInBall(c~, τ)
v   := A0 z0' + A1 z1' − q c' j              mod 2q
w'  := HighBits_h(v, α) + h                  mod 2(q−1)/α
w'' := LSB(z0' − c')
z2' := ( α·w' + w''·j − v  mod 2q ) / 2      mod± q
accept iff  ‖z0'‖∞ ≤ B0 − ⌈τ/τ'⌉  and  ‖z1'‖∞ ≤ B1 − τ
        and ‖z2'‖∞ ≤ B2'  and  c~ = H(µ', w', w'')
```

### 签名编码（实现 `encodings.c`；规范未规定字节布局）
固定长度 `SIGNATUREBYTES = HBYTES + POLYZ0L + POLYZ0H + ℓ·POLYZ1L + POLYZ1H + POLYZ2`：
```
[0                     : HBYTES)          c~                       (λ/4 bytes)
[HBYTES                : +POLYZ0L)        LowBits_{d0}(z0), BitPack (absent when d0 = 0)
[..                    : +POLYZ0H)        cnt0 (2-byte LE) || rANS(z0 or HighBits z0) || 0-pad
[..                    : +ℓ·POLYZ1L)      LowBits_{d1}(z1[i]) for i < ℓ, BitPack
[..                    : +POLYZ1H)        cnt1 (2-byte LE) || rANS(HighBits_{d1} z1) || 0-pad
[..                    : +POLYZ2)         cnt2 (2-byte LE) || rANS(h) || 0-pad
```
`POLYZ0H/POLYZ1H/POLYZ2` 为硬编码的最坏情况预算（240/545/155、405/1250/165、404/2135/940）。编码器先将每个字段填零，若 `cnt > FIELD − 2` 则中止签名尝试；**解码器读取 `cnt`，却不验证它，也不验证填充**。已记录缺陷就在这里。

### 哈希
`H(OUT, OUTLEN, IN, INLEN) = pseudoXOF(IN, OUTLEN)`（`symmetric.h:10`），即 `auxfunc.c` 中基于 ICCS SM3/HMAC-SM3 的竞赛 XOF。`ExpandMask`、`tr`、`µ`、`ρ'`、密钥生成种子扩展与挑战哈希均调用它。`ExpandA`、`ExpandS`、`SampleInBall` 及 `SampleSign` 抛币则使用 ICCS DRBG（`H_Init`/`H_Squeeze`/`G_Init`/`G_Squeeze` = `init_random_number`/`get_random_number`，`symmetric.h:13-16`）。

## 实现与规范对照

已对照构建源码检查（Makefile：`Implementations/Reference_Implementation/CS-{128,256,512}` 内除 `KAT_SIG.c` 外所有 `.c`，使用 `-fcommon` 与 `patches/common/NTT.h` 替代文件，见 `RESULTS.md`）：`cs.c`（KeyGen/Sign/Verify = 算法 10–12）、`encodings.c`（pk/sk/签名打包、rANS）、`sampling.c`（ExpandA/ExpandS/ExpandMask/SampleInBall/RejectSample）、`bits-hints.c`（定义 2.1/2.2 HighBits/LowBits/提示）、`conversion.c`、`ntt.c`、`params.h`。

一致项：三个实例 `params.h` 的**所有**常量均与规范表 3 一致：`q` 32257/64513/64513、`n` 256/512/512、`(k,l)` (3,3)/(3,3)/(6,5)、`eta` 1、`(a0,b0,B0)`、`(a1,b1,B1)`、`(a2,b2,B2)`、`(tau,taup)` (23,4)/(44,3)/(118,6)、`alpha` 2016/8064/4032 及 `d0/d1`。规范 β = 32/128/32 存储为其**对数**：`#define beta 5/7/5`，用作移位（`ShiftLeftVector(t1, beta)`，`cs.c:83`），以及验证界中的 `1 << (beta-1)`；这是相符的，并非不匹配。`N = ((tau + taup - 1)/taup)`（`conversion.h:6`）精确等于规范 ⌈τ/τ'⌉。三个实例的 `PUBLICKEYBYTES`/`SECRETKEYBYTES`/`SIGNATUREBYTES` 表达式均等于实测及 §5.1 值。转录（`tr = H(pk)`、`µ = H(tr‖M)`、`ρ' = H(K‖rnd‖µ)`、`c~ = H(µ ‖ w1Encode(HighBits_h w) ‖ LSB(z0))`，`cs.c:79-95,113-118`）符合算法 11 第 3–11 行，例外是 `ρ'` 还吸收随机 `rnd`（算法 11 第 5 行给出 `H(K, µ)` 或均匀 `ρ'`），且 `ExpandMask` 仅复制 `HBYTES` = λ/4 字节 `ρ'` 的前 `SEEDBYTES` = λ/8 字节（`sampling.c:673`；sign-07-6）；验证者重构相同吸收序列（`cs.c:171-199`）。验证者的三项范数检查（`cs.c:165`、`cs.c:206`）精确对应算法 12 第 12 行，其中 `B2' = B2 − tau + alpha/4 + 1 + tau·2^{beta−1}`。

差异：

1. **(a) 非规范唯一签名编码：已记录的 SUF-CMA 违反。** `sigEncode`（`encodings.c:1451-1496`）将三个定长 rANS 字段填零并写入 2 字节长度；`sigDecode`（`encodings.c:1509-1547`）读取长度并解码对应数量的字节，却**从不要求字段剩余字节为零**。每个字段从 `cnt+2` 到末尾的所有字节均可自由修改，因此只翻转一个填充字节，例如签名末尾、`POLYZ2`（提示）字段内的最后字节，就能为同一 (M, σ) 生成不同且被接受的编码。这对应 `security_findings.md` LH-SIGN-07-001/002/003（三个实例均接受 `sig-signature-flip`），也是 `sig-append` 结果的根因。规范未说明字节布局，因此这是实现缺陷，使规范 §4.2 的计算唯一响应 / sUF-CMA 声明失效。

2. **(a) 攻击者控制的 rANS 字节计数无界：已记录的验证者内存安全缺陷。** `sigDecode` 将 `cnt` 声明为 `int32_t cnt = 0`，通过 `memcpy((int32_t*)&cnt, sig, 2)` 填充，即可为 [0, 65535] 任意值；随后直接传给 `decode_rans(..., len = cnt, ...)`（`encodings.c:1521/1527, 1538, 1545`），后者设 `buf_end = buf + len` 并遍历流。*编码器*检查 `cnt > POLYZ0H_PACKEDBYTES - 2` 等（`encodings.c:1472, 1484, 1491`），但解码器没有对应的外层定长字段检查，故解码越过签名缓冲区末尾进入相邻栈存储。`RansDecVerify` / `size_used != len` 检查（`encodings.c:1431-1438`）仅在遍历*之后*执行，无法防止越界读取。在穷尽位扫描中复现 `stack smashing detected`（SIGABRT）。

3. **(a) 忽略 ABI 的签名长度。** `CS_Verify` 接收 `const uint8_t sig[SIGNATUREBYTES]`（`cs.c:154`），没有长度参数，故适配层的 `sn_len_bytes` 从未被强制检查；与已记录 `api-length-validation` 发现一致。

4. **(b) 规范未规定哈希、XOF 或任何序列化。** §2.3 仅称“一个哈希函数”；算法 10–12 以不同参数数量写 `H(·)`（`H(ρ, k, l)`、`H(tr, M)`、`H(µ, w', w'')`），从未定义拼接或域分离。实现将其全部落实为固定布局缓冲区上的 ICCS `pseudoXOF`（`symmetric.h:10`、`cs.c:88-95`）。因此规范描述不足以唯一确定方案；无法对照文档检查 Fiat–Shamir 转录，只能检查签名/验证自洽性（满足）。

5. **（非安全问题）`malloc` 分配的 `buf` 泄漏**：`CS_Verify` 的每个提前 `return false`（`cs.c:163, 166, 200, 207`）以及 `CS_Sign` 的 `return 1`（`cs.c:122`）均未释放；只有成功路径到达 `free(buf)`。

6. **(a) `ExpandS` nonce：已记录为 sign-07-4。** `RejBoundedPoly` 在 `rho[HBYTES]` 写入 2 字节 nonce，却仅以 `SEEDBYTES + 2` 字节初始化 DRBG（`sampling.c:248-252`），而 `HBYTES = 2·SEEDBYTES`，故 nonce 未被吸收，`ExpandS` 的全部 `l + k` 次调用（`sampling.c:300-309`）使用相同种子。

7. **(a) 消息长度：已记录为 sign-07-5。** `CS_Sign`、`CS_Verify` 接收 `int len`（`cs.c:65-68,151-154`），`H` 宏以 `int` 计算 `(INLEN) * 8`（`symmetric.h:10`）。

8. **构建层面，已在 `RESULTS.md` 记录：** `ntt.c` 包含提交中缺失的 `NTT.h`（仅提供 `ntt.h`，且其将 `MultiplyNTT` 声明为非 static，而 `ntt.c` 定义为 static），`symmetric.h` 还依赖 `DRNG_ctx drng_algorithm` 的暂定定义，因此构建需要 `-fcommon`。原始提交的参考实现未经修改无法在任何当前工具链上编译。

未验证：`RejectSample` 整数近似（算法 4–6）是否符合规范 `M0[]` 接受表及定理 3.2，rANS 频率表（`esyms_*`、`symbol_*`）是否符合定义 2.3，NTT 常量及表 4 的具体安全性估计。三个实例均 KAT 通过是这些内容的唯一端到端证据。
