# kex-04 DKEX：算法概要

[English](<pseudocode-en.md>)

签名认证（SIGMA / Canetti–Krawczyk）风格的三轮**双向认证**密钥交换：模格上的*未经认证、CPA 安全* Ding 类型协调密钥交换（DKE）提供临时秘密，双方均持有长期 **ML-DSA** 签名密钥对，对同一个转录绑定值 T 签名。困难性：机密性依赖 MLWE，认证依赖签名的 EUF-CMA。DKE 核心与 kex-01（ADKEX）逐字节相同；区别在于 ADKEX 通过 CCA KEM（KEMTLS-PDK）认证响应方，而 DKEX 通过签名认证双方。

规范：`kex-04-spec.pdf`（45 页）。§2.2.1 Sig/Rec（算法 2–3）、§2.3 DKE（算法 8–12）、§2.4 DKEX（算法 13–19、图 1）、§2.5 表 1–2。英文。

## 参数

| 参数 | DKEX-128 | DKEX-256 | DKEX-512 | 含义 |
|---|---|---|---|---|
| n | 256 | 256 | 512 | 环次数，R_q = Z_q[X]/(X^n+1) |
| q | 3329 | 3329 | 7681 | 模数 |
| k | 2 | 4 | 4 | 模秩 |
| η | 3 | 2 | 3 | s、e 的 CBD 宽度 |
| ℓ | 4 | 5 | 4 | 每个系数的信号位数（2^ℓ 个子区间） |
| d (= d_B) | 10 | 11 | 11 | 密文压缩位数 |
| d_A | 12 | 12 | 13 | pk 系数宽度（未压缩，⌈log2 q⌉） |
| N = λ = λ_K | 256 | 256 | 512 | 种子/共享密钥位数 |
| SIG | ML-DSA-44 | ML-DSA-87 | ML-DSA-87 ⋆ | 规范表 1；⋆ 为规范自身的保留说明 |
| H、KDF | SM3-256 | SM3-256 | pseudoXOF-512 | 规范表 1 |
| 失败概率 | 2^-132.7 | 2^-181.2 | 2^-167.0 | 规范表 2 |
| NGCC 等级 | 1 | 2 | 3 | |

长度（字节）。规范没有给出 DKEX 长度表；下方“规范”列由算法定义（VKBITS/SIGKBITS/SIGBITS = ML-DSA，PKBITS/SKBITS/CTBITS = DKE）以及算法 15/16/17/19 明确规定的状态长度推导。

| 实例 | 规范 pk | 实现 pk | 规范 sk | 实现 sk | 规范 st_A | 实现 st_A | 规范 st_B | 实现 st_B | 消息总长 | ss | 轮数 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DKEX-128 | 1312 | 1312 | 2560 | 2560 | 2880 | 2880 | **64** | **1312** | 6408 / 6408 | 32 / 32 | 3 / 3 |
| DKEX-256 | 2592 | 2592 | 4896 | 4896 | 5696 | 5696 | **64** | **2592** | 12390 / 12390 | 32 / 32 | 3 / 3 |
| DKEX-512 | 2592 | 2592 | 4896 | 4896 | 9312 | 9312 | **128** | **2592** | 15718 / 15718 | 64 / 64 | 3 / 3 |

除 st_B 外全部一致，参见差异 1。核对通过的推导：
st_A = |sk_e| + |M_1| + |pk_A| = k·d_A·n/8 + (k·d_A·n/8 + |seed|) + VKBITS/8;
m1 = M_1 = DKE 公钥；m2 = M_2 ‖ σ_B，其中 M_2 = k·d·n/8 + ℓ·n/8；m3 = σ_A。

## 信号/协调函数（安全关键部分）

与 kex-01 相同（两个提交提供相同的 `dke_utils.c` / `poly.c`）。令 ℓ 满足 2^{ℓ+1} | (q−1)，并设 **L = (q−1)/2^ℓ**，将*中心化* Z_q = {−(q−1)/2,…,(q−1)/2} 划分为 2^ℓ 个长度为 L、以 L 的倍数为中心的区间：

```
I_0 = [−L/2, L/2],   I_w = ((2w−1)L/2, (2w+1)L/2]   for w = 1 … 2^ℓ−1  (wrapping at ±q/2)
```

**Sig（算法 2）。** 对每个系数，采样新鲜抖动位 b ←$ {0,1}，输出满足 `f[i] − b[i] mod q ∈ I_w` 的唯一 w。抖动消除了信号的统计偏差。

**Rec（算法 3）。** `ss[i] = (f[i] − w[i]·L mod q) mod 2`：减去 wL 将 I_w 旋转到 I_0，再取中心化代表元的奇偶性。

容差：只要 x − y 为偶数且
|x − y| ≤ (q/2)(1 − 2^{−ℓ}) − 2，就有 Rec(x, Sig(y)) = Rec(y, Sig(y))。ℓ = 1 为原始 Ding Key Exchange；更大的 ℓ 将
容差从 ≈ q/4 − 2 扩大到 ≈ q/2 − 2，代价是每个系数泄漏 ℓ 位。引理 2.1：给定公开信号 w 后，Rec(x,·) 仍完全无偏。双方在 Sig/Rec 前强制值为偶数（`k ← 2·k`），因此中心化代表元的奇偶性即为密钥位。

**密钥复用风险：这是 DKEX 的关键部分。** 与 ADKEX 不同，DKEX 直接使用*裸* DKE，没有 FO 变换和重加密检查：`DKE.DeriveSecret` 是裸协调预言机。若发起方的 DKE 密钥对 (M_1, sk_e) 在会话间复用，经典 Ding 信号泄漏/密钥复用攻击可直接适用（自适应选择 M_2，并观察协调成功/失败以恢复 sk_e）。这里有两个阻断条件，必须同时成立：
1. **(M_1, sk_e) 是临时密钥**，在每次第 1 轮新生成（算法 15 第 2 行），并在第 3 轮显式擦除（算法 17 第 10 行）。
2. **A 在调用 DKE.DeriveSecret *之前*验证 σ_B**（算法 17 第 4–8 行）：主动攻击者若要将选择的 M_2 送入 A 的协调过程，必须伪造 B 对包含 M_1、M_2 的转录的 ML-DSA 签名。
实现满足两点（见下文），因此算法 17 的顺序是安全性的必要条件，并非形式安排。

## 伪代码

### DKE：未经认证的核心（算法 10、11、12）
```
DKE.Initiate(coins ∈ {0,1}^n):                          # A, ephemeral
    (r, ρ) ← XOF(coins; 2n);   Ā ← GenMatrix(ρ)
    (s_A, nonce) ← SampleSecret_η(r, 0);  e_A ← SampleSecret_η(r, nonce)
    ū_A ← Ā ∘ NTT(s_A) + NTT(e_A)
    pk ← ByteEncode(ū_A) ‖ ρ            sk ← ByteEncode(NTT(s_A))

DKE.Response(pk, coins ∈ {0,1}^{2n} = (r, b)):          # B
    (ū_A, ρ) ← pk;   Ā^T ← GenMatrix(ρ, 1)
    (s_B, nonce) ← SampleSecret_η(r, 0);  e_B ← SampleSecret_η(r, nonce)
    u_B  ← NTT^-1(Ā^T ∘ NTT(s_B)) + e_B;   u'_B ← Compress(u_B, d_B)
    k_B  ← NTT^-1(ū_A ∘ NTT(s_B)) + SampleBinomialPoly(XOF(r‖nonce))
    k_B  ← 2·k_B
    w    ← Sig(k_B, b)                  # ℓ bits per coefficient
    c    ← u'_B ‖ w                     ss ← Rec(k_B, w)

DKE.DeriveSecret(c = (u'_B, w), sk = s̄_A):              # A
    k_A ← 2·NTT^-1(NTT(Decompress(u'_B, d_B)) ∘ s̄_A)
    ss  ← Rec(k_A, w)
```

### DKEX：轮次结构（算法 13–19、图 1）

规范定义 **3 轮**；OBSERVED 报告 `passes=3`。一致。

```
Init_A()                                   # Algorithm 13
    ρ ←$ {0,1}^{|ρ_SIG.KeyGen|}
    (pk_A, sk_A) ← SIG.KeyGen(ρ)           # long-term ML-DSA key pair
    st_A ← ε

Init_B()                                   # Algorithm 14 — symmetric to Init_A
    (pk_B, sk_B) ← SIG.KeyGen(ρ);   st_B ← ε
    (pk_A and pk_B are assumed pre-distributed / mutually known)

pass 1  A → B   (Algorithm 15)
    ρ1 ←$ {0,1}^N
    (M_1, sk_e) ← DKE.Initiate(ρ1)         # EPHEMERAL CPA key pair
    m1   = M_1                                                (|m1| = PKBITS)
    st_A = (sk_e, M_1, pk_A)                                  (SKBITS+PKBITS+VKBITS)

pass 2  B → A   (Algorithm 16)
    M_1 ← m1;   ρ2 ←$ {0,1}^{2N}
    (M_2, ss) ← DKE.Response(M_1, ρ2)      # B's DKE secret, via Sig
    T  ← H(LABEL_A ‖ LABEL_B ‖ pk_A ‖ pk_B ‖ M_1 ‖ M_2 ; N)
    σ_B ← SIG.Sign(sk_B, T)
    m2   = (M_2, σ_B)                                         (CTBITS + SIGBITS)
    st_B = (ss, T)                                            (2N bits)

pass 3  A → B   (Algorithm 17)   # final pass
    (M_2, σ_B) ← m2;   (sk_e, M_1, pk_A) ← st_A
    T ← H(LABEL_A ‖ LABEL_B ‖ pk_A ‖ pk_B ‖ M_1 ‖ M_2 ; N)
    if SIG.Verify(pk_B, T, σ_B) ≠ 1: return ⊥           # <-- BEFORE touching sk_e
    ss  ← DKE.DeriveSecret(M_2, sk_e)      # A's DKE secret, via Rec
    σ_A ← SIG.Sign(sk_A, T)
    erase sk_e, M_1, pk_A;   st_A = (ss, T);   m3 = σ_A       (SIGBITS)

DeriveSS_A(st_A)                           # Algorithm 18
    ss ← KDF(st_A ; N)                     # st_A = (ss_raw ‖ T)

DeriveSS_B(m3, st_B, pk_A)                 # Algorithm 19
    σ_A ← m3;   (ss, T) ← st_B
    if SIG.Verify(pk_A, T, σ_A) ≠ 1: return ⊥
    ss ← KDF(st_B ; N)
```
LABEL_A = "DKEX-KSIG-ℓ-A", LABEL_B = "DKEX-KSIG-ℓ-B", ℓ ∈ {128,256,512}。

## 实现与规范对照

已检查：`ADKEX_parameters.h`、`adkex_sig.h`、`parameters.h`、`KEX_AlgorithmInstance.c`、`adkex_derand.c`（算法 13–19）、`adkex_sig_mldsa.c`（SIG 适配器）、`dkecpa.c`（算法 10–12）、`dke_utils.c` + `poly.c`（Sig/Rec）、`random_sampling.c`、`randombytes.c`。构建使用 `-DDKE_FORCE_SCALAR -DDKE_HASH=0 -DDKE_RANDOM=0 -DADKEX_SIG_BACKEND_MLDSA`，即标量 SM3/DRNG 参考路径及 `dilithium/` 下引入的 pq-crystals ML-DSA。

一致项：
- 三组参数精确复现表 2，包括 DKEX-256 的 η = 2（`parameters.h:165-171` 仅在 `DKE_MODE == 256` 时将 `DKE_CBD_ETA` 设为 2；保留为 3 的 `DKE_NOISE_A`/`DKE_NOISE_B` 宏是死代码）。原语选择符合表 1：通过 `ADKEX_SIG_MLDSA_LEVEL` = 2/5/5 选择 ML-DSA-44 / ML-DSA-87 / ML-DSA-87；N ≤ 256 时 H/KDF = `sm3hash(256)`，DKEX-512 时为 `pseudoXOF(512)`。
- **Sig 和 Rec 与规范区间定义逐位一致。** 代码计算 `Compress_q(x, ℓ) = round(2^ℓ·x/q) mod 2^ℓ`（`poly.c` 的 `DKE_getsignal`）和 `⌊w·q/2^ℓ⌋`（`DKE_poly_fromsignal`）。推导边界：首个映射到 w+1 的 x 为 ⌈(2w+1)q/2^{ℓ+1}⌉ = (2w+1)L/2 + 1，恰好是 I_{w+1} 下端点；对每个 w < 2^ℓ，⌊w·q/2^ℓ⌋ = w·L。抖动以 k + (0 或 −1) 施加，即 k − b，b ∈ {0,1}；奇偶性取自**中心化**代表元（`DKE_mod2` 前执行 `DKE_poly_reduce_center`），这是唯一符合规范中心化 Z_q 的解释（q 为奇数，使用最小非负代表元会翻转每个负系数的位）。双方均执行 `k ← 2·k`（`DKE_poly_scale2`）。
- **签名检查存在、完整且顺序正确。** `adkex_derand.c` 的 `ADKEX_pass3_msg_a_derand` 重算 T，调用 `adkex_sig_verify(pk_B, σ_B, T)`，失败时在 `DKE_CPA_dec(ss, sk_e, M_2)` *之前*返回 −1，因此 sk_e 从不作用于未经认证的 M_2。`ADKEX_derive_ss_b` 用 `pk_A` 验证 `σ_A`，失败时返回 −1，所以也未跳过 B 的算法 19 检查。两个检查均未反向；仅当 `crypto_sign_verify_internal` 返回 0 时，`adkex_sig_verify` 才返回 1。
- 第 3 轮按算法 17 第 10 行擦除临时状态（写入 (ss ‖ T) 前执行 `memset(sta, 0, ADKEX_STA_MAX_BITS/8)`），并清零中间 `T`、`ss`、`pk_*_tmp` 缓冲区。
- 随机性预算一致：ρ1 = N 位（`ADKEX_PASS1_COINBITS = ADKEX_SEEDBITS`），ρ2 = 2N 位（`ADKEX_PASS2_DKEX_COINBITS = SEEDBITS + N`），SIG 密钥生成为 32 字节。
- 所有随机性均来自已播种 DRNG。`kex_init_a`、`kex_init_b`、`kex_generate_pass1_msg_a` 和 `kex_generate_pass2_msg_b` 均调用 `get_random_number(&drng_algorithm, …)`；候选自身的 `randombytes.c` 是 DRNG 支持的替代实现，没有操作系统熵路径，ML-DSA 密钥生成种子经 `adkex_sig_random_hook` 接入该路径。

差异：
1. **(a) 实际偏离：st_B 为 |pk_SIG| 字节，而非 2N。** 规范算法 14 设 st_B = ε，算法 16 设 st_B ∈ {0,1}^{2N}（64 / 64 / 128 字节）。实现**在 `kex_init_b` 时将 pk_B 存入 st_B**（`KEX_AlgorithmInstance.c:63`，`memcpy(stb, pkb, ADKEX_SIGPKBITS/8)`），因为 ICCS 的 `kex_generate_pass2_msg_b` 签名没有 pk_B 参数，而算法 16 第 4 行需要它计算转录。因此 `ADKEX_STB_MAX_BITS = max(SIGPKBITS, 2·SSBITS)`，`kex_get_stb_len_bytes()` 报告 1312 / 2592 / 2592 而非 64 / 64 / 128：等级 1 多声明约 20×，也是整个候选唯一不符合规范的长度。（*第 2 轮后*经 `*stb_len_bytes` 返回的长度正确，为 2N；只有声明最大值和 init_b 状态偏离。）kex-01 通过从 sk_B 截取 pk_B 解决同一 API 问题，因此保持 st_B 为 3N。`kex_init_a` 中也用同一技巧将 pk_A 存入 st_A（`:45`），但 st_A 的第 1 轮布局本来就以 pk_A 结尾，因此看不出差异。
2. **(a) 实际偏离：标签编码不符合规范，域分离字符串连同末尾 NUL 字节一起哈希。** `ADKEX_LABEL_BITS` 固定为 128（16 字节），但 `ADKEX_LABEL_A` = `"DKEX-KSIG-128-A"` 和 `ADKEX_LABEL_B` = `"DKEX-KSIG-128-B"` 都只有 **15** 个 ASCII 字符。`adkex_derand.c:22-23` 执行 `memcpy(p, ADKEX_LABEL_A, ADKEX_LABEL_BITS/8)`，从 16 字节字符串字面量中复制 16 字节，因此 T 实际吸收的是 `"DKEX-KSIG-128-A\0"`。没有越界，双方也一致，所以协议可以运行，但严格按规范 `LABEL_A = "DKEX-KSIG-ℓ-A"` 实现会得到不同 T，握手失败。同源提交 kex-01 没有此错误，因为其 `"ADKEX-KEMTLS-128"` 恰好为 16 字符，这使该差异更像意外而非有意设计。三个等级均受影响（六个标签均为 15 字符）。
3. **(b) 规范不一致：算法 18 的 st_A 长度。** 算法 17 第 11 行设 st_A ← (ss, T)，输出行写 st_A ∈ {0,1}^{2N}，但算法 18 输入行写 st_A ∈ {0,1}^N。实现使用 2N（`ADKEX_KDF_INBITS = 2*ADKEX_SSBITS`，且 `kex_generate_pass3_msg_a` 报告 `*sta_len_bytes = ADKEX_KDF_INBITS/8`），这是唯一自洽的解释。
4. **(b) 规范遗漏：未固定随机性来源和签名变体。** 算法 13/14 写 ρ ←$ {0,1}^{|ρ_SIG.KeyGen|}，未固定长度，也未说明 SIG.Sign 是否确定性。实现使用 32 字节 ML-DSA 密钥生成种子和**确定性** ML-DSA 变体（`adkex_sig_mldsa.c:72-80`，调用 `crypto_sign_signature_internal` 时将 `rnd` 清零，并使用 FIPS 204 空上下文前缀 `{0,0}`）。这是合法 FIPS 204 模式，也是 KAT 可复现性的要求，但应作规范性说明。
5. **(b) 继承自 DKE 核心的规范歧义**：算法 11 第 14 行的 `SampleBinomialPoly` 没有 η 下标；规范未说明 `nonce` 计数器从 s_B/e_B 循环延续（代码如此执行，留下 nonce = 2k）。重新实现若重置 nonce，将无法互操作。
6. **（信息项）规范自身指出 DKEX-512 的认证强度不足。** §2.1.3 和表 1 的 ⋆ 说明 ML-DSA-87 不能支持 512 位认证声明；只有机密性达到该等级。
7. **（信息项）** `KEX_AlgorithmInstance.c` 中的 `skb_len_bytes`、`pka_len_bytes`、`m1_len_bytes`、`m2_len_bytes` 和 `sta_len_bytes` 均转为 `(void)`，从未验证；调用方若提供短缓冲区，会导致越界读取而非错误返回。ICCS 测试框架始终传入声明长度，因此无法从 KAT 驱动触发。

未验证：假定引入的 `dilithium/` 树为未修改的 pq-crystals 参考实现，未与上游比较；已阅读 NTT/`basemul` 层及 `GenMatrix` 拒绝采样器，未逐常量检查；未重算表 2 的 DFR。仅逐行阅读 DKEX-128 树。已确认 DKE 核心文件（`dke_utils.c`、`poly.c`、`dkecpa.c`、`parameters.h`、`random_sampling.c`）与 kex-01 逐字节相同，因此其 Sig/Rec 发现原样适用于此。
