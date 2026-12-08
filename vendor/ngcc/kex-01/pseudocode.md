# kex-01 ADKEX：算法概要

[English](<pseudocode-en.md>)

遵循 KEMTLS-PDK 模板的两轮**单向认证**密钥交换：临时 KEM 和静态 KEM 均采用 DKEM。DKEM 是在 DKE 上通过一次一密/FO 变换构造的 IND-CCA KEM；DKE 则是采用精细（2^ℓ 值）信号、基于*协调*的 Ding 风格 module-LWE 密钥交换。困难性仅依赖 MLWE，不引入 DKEM 所需假设之外的新假设。响应方 B 持有静态 DKEM 密钥对；**发起方 A 完全不持有长期密钥**（规范图 1：“发起方 A 不持有长期密钥；响应方的静态封装密钥 pk_B 预先分发”）。

规范：`kex-01-spec.pdf`（53 页）。§2.2.1 Sig/Rec（算法 2–3）、§2.3 DKE（算法 8–12）、§2.4 DKEM（算法 13–16）、§2.5 ADKEX（算法 17–21、图 1、表 1）、§2.6 表 2。英文。

## 参数

| 参数 | ADKEX-128 | ADKEX-256 | ADKEX-512 | 含义 |
|---|---|---|---|---|
| n | 256 | 256 | 512 | 环次数，R_q = Z_q[X]/(X^n+1) |
| q | 3329 | 3329 | 7681 | 模数（二次 NTT 分裂） |
| k | 2 | 4 | 4 | 模秩 |
| η | 3 | 2 | 3 | s、e 的 CBD 宽度 |
| ℓ | 4 | 5 | 4 | 每个系数的信号位数（2^ℓ 个子区间） |
| d (= d_B) | 10 | 11 | 11 | 密文压缩位数 |
| d_A | 12 | 12 | 13 | pk 系数宽度（未压缩，⌈log2 q⌉） |
| N | 256 | 256 | 512 | 共享密钥/种子的位长度 |
| H、KDF | SM3-256 | SM3-256 | pseudoXOF-512 | 规范表 1 |
| 失败概率 | 2^-131.7 | 2^-180.2 | 2^-166.0 | 规范表 2 |
| NGCC 等级 | 1 | 2 | 3 | |

长度（字节）：规范（表 1）与构建出的参考库对比：

| 实例 | 规范轮数 | 实现轮数 | pk | sk | st_A | st_B | 消息总长 | ss | 一致 |
|---|---|---|---|---|---|---|---|---|---|
| ADKEX-128 | 2 | 2 | 800 / 800 | 1600 / 1600 | 3232 / 3232 | 96 / 96 | 2400 / 2400 | 32 / 32 | 是 |
| ADKEX-256 | 2 | 2 | 1568 / 1568 | 3136 / 3136 | 6336 / 6336 | 96 / 96 | 4768 / 4768 | 32 / 32 | 是 |
| ADKEX-512 | 2 | 2 | 3392 / 3392 | 6784 / 6784 | 13376 / 13376 | 192 / 192 | 9664 / 9664 | 64 / 64 | 是 |

(各单元格为规范值/实现值；所有数值均一致，包括轮数。)
推导：pk = k·d_A·n/8 + |seed|; ct = k·d·n/8 + ℓ·n/8 + N/8; sk = k·d_A·n/8 + |pk| + N/8;
m1 = pk_e ‖ ct_S, m2 = ct_e; st_A = sk_e ‖ ss_s ‖ m1; st_B = ss_e ‖ ss_s ‖ T (3N 位)。

## 信号/协调函数（安全关键部分）

令 ℓ 满足 2^{ℓ+1} | (q−1)，并设 **L = (q−1)/2^ℓ**（q=3329、ℓ=4 时为 208）。Z_q 采用**中心化**表示 {−(q−1)/2, …, (q−1)/2}，划分为 2^ℓ 个长度为 L、以 wL 为中心的区间 I_w：

```
I_0 = [−L/2, L/2],   I_w = ((2w−1)L/2, (2w+1)L/2]  for w = 1..2^ℓ−1   (wrapping at ±q/2)
```

**Sig（算法 2）。** 对每个系数：采样 b ←$ {0,1}（每个系数使用新鲜随机位），找到满足 `f[i] − b[i] mod q ∈ I_w` 的唯一 w，输出 w ∈ {0,…,2^ℓ−1}。单比特抖动 b 消除了信号的统计偏差。

**Rec（算法 3）。** `ss[i] = (f[i] − w[i]·L mod q) mod 2`：减去 wL 将 I_w 旋转回 I_0，随后取*中心化*代表元的奇偶性作为密钥位。

性质（规范 §2.2.1）：若 x − y 为偶数且 |x − y| ≤ (q/2)(1 − 2^{−ℓ}) − 2，则 Rec(x, Sig(y)) = Rec(y, Sig(y))。ℓ = 1 即原始 Ding Key Exchange；增大 ℓ 将容差从 ≈ q/4 − 2 扩大到 ≈ q/2 − 2，代价是每个系数泄漏 ℓ 位。引理 2.1：在*给定*已公开信号 w 的条件下，Rec(x,·) 仍完全无偏；这正是安全公开 w 的依据。

**密钥复用风险。** 基于信号的交换是密钥复用/信号泄漏攻击的经典来源（自适应选择的密文揭示信号对长期秘密的依赖；规范 §5.2.5）。ADKEX 从结构上阻断此类攻击：参与方复用的 DKE 公钥从不用于裸 DKE 会话；发起方的 DKE 密钥 (M_1, sk_e) 是**临时**的，在第 1 轮新生成并擦除；响应方的静态 pk_B 仅在 `DKEM.Decaps` 内使用，后者先重新封装并比较**完整**密文（含标签），再释放密钥，失配时回退到 KDF(z ‖ c_2)。因此，自适应选择的信号不会未经筛选就作用于复用秘密。

## 伪代码

### 底层 DKE（算法 10、11、12）
```
DKE.Initiate(coins):                                    # A
    (r, ρ) ← XOF(coins; 2n)
    Ā ← GenMatrix(ρ);  s_A ← SampleSecret_η(r,0);  e_A ← SampleSecret_η(r,nonce)
    ū_A ← Ā ∘ NTT(s_A) + NTT(e_A)
    pk ← ByteEncode(ū_A) ‖ ρ            sk ← ByteEncode(NTT(s_A))

DKE.Response(pk, coins):                                # B, coins ∈ {0,1}^{2n} = (r, b)
    (ū_A, ρ) ← pk;   Ā^T ← GenMatrix(ρ, 1)
    s_B ← SampleSecret_η(r,0);  e_B ← SampleSecret_η(r,nonce)
    u_B ← NTT^-1(Ā^T ∘ NTT(s_B)) + e_B;   u'_B ← Compress(u_B, d_B)
    k_B ← NTT^-1(ū_A ∘ NTT(s_B)) + SampleBinomialPoly(XOF(r‖nonce))
    k_B ← 2·k_B                                        # force even -> parity is the key
    w  ← Sig(k_B, b);   c ← (u'_B ‖ w);   ss ← Rec(k_B, w)

DKE.DeriveSecret(c, sk = s̄_A):                          # A
    (u'_B, w) ← c;   k_A ← 2·NTT^-1(NTT(Decompress(u'_B, d_B)) ∘ s̄_A)
    ss ← Rec(k_A, w)
```

### DKEM：在 DKE 上构造的 IND-CCA KEM（算法 13–16）
```
KeyGen():   coins,rej ←$ {0,1}^n;  (pk,sk) ← DKE.Initiate(coins);  dk = sk‖pk‖rej
Internal(ek, coins):
    ρ ← last n bits of ek;  r ← XOF(coins‖ρ; 2n)
    (c1, ss) ← DKE.Response(ek, r)
    c2 ← coins ⊕ ss            ct = c1‖c2            K ← KDF(ss; n)
Encaps(ek): coins ←$ {0,1}^n; return Internal(ek, coins)
Decaps(dk, ct = c1‖c2):
    ss ← DKE.DeriveSecret(c1, sk);  coins ← c2 ⊕ ss
    (ct', K) ← Internal(ek, coins);  K̄ ← KDF(rej‖c2; n)
    return  ct = ct' ? K : K̄                            # implicit rejection
```

### ADKEX：轮次结构（算法 17–21、图 1）

规范定义 **2 轮**；OBSERVED 报告 `passes=2`。一致。

```
Init_A()                                   # Algorithm: none — A has NO long-term key
    pk_A = ε, sk_A = ε, st_A = ε

Init_B(ρ ∈ {0,1}^{2N})                     # Algorithm 17
    (pk_B, sk_B) ← DKEM.KeyGen(ρ)          # static CCA key pair, pre-distributed
    st_B ← ε

pass 1  A → B   (Algorithm 18, inputs ρ1 ∈ {0,1}^{2N}, ρ3 ∈ {0,1}^N)
    (M_1, sk_e) ← DKEM.KeyGen(ρ1)          # EPHEMERAL CCA key pair
    (ct_S, ss_s) ← DKEM.Encaps(pk_B; ρ3)   # encapsulate to B's static key
    m1  = M_1 ‖ ct_S                                          (|m1| = PKBITS+CTBITS)
    st_A = sk_e ‖ ss_s ‖ m1                                   (SKBITS+N+PKBITS+CTBITS)

pass 2  B → A   (Algorithm 19, input ρ2 ∈ {0,1}^N)             # final pass
    (M_1, ct_S) ← m1
    (M_2, ss_e) ← DKEM.Encaps(M_1; ρ2)     # encapsulate to A's ephemeral key
    ss_s        ← DKEM.Decaps(sk_B, ct_S)  # B authenticates itself by being able to do this
    m2 = M_2                                                   (|m2| = CTBITS)
    T  = H(LABEL ‖ pk_B ‖ m1 ‖ m2 ; N)
    st_B = ss_e ‖ ss_s ‖ T                                     (3N bits)

DeriveSS_A(m2, st_A, pk_B)                 # Algorithm 20
    (sk_e, ss_s, m1) ← st_A
    ss_e ← DKEM.Decaps(sk_e, m2)           # includes implicit rejection
    T    ← H(LABEL ‖ pk_B ‖ m1 ‖ m2 ; N)
    ss   ← KDF(ss_e ‖ ss_s ‖ T ; N)        ;  erase sk_e, m1

DeriveSS_B(st_B)                           # Algorithm 21 (sk_B and m1 are ignored here)
    ss ← KDF(st_B ; N)                     # st_B is already ss_e ‖ ss_s ‖ T
```
LABEL = "ADKEX-KEMTLS-ℓ", ℓ ∈ {128,256,512}（16 个 ASCII 字节）。双方均将转录绑定值 T 纳入 KDF，“即使 DKEM 不提供密钥绑定性质，也能抵御重新封装攻击”（规范图 1 图注）。

## 实现与规范对照

已检查：`ADKEX_parameters.h`、`parameters.h`、`KEX_AlgorithmInstance.c`、`adkex_derand.c`（算法 17–21）、`dkecca.c`（算法 13–16）、`dkecpa.c`（算法 10–12）、`dke_utils.c` + `poly.c`（Sig/Rec）、`random_sampling.c`（CBD、GenMatrix）、`packing.c`。构建选择 `-DDKE_HASH=0 -DDKE_RANDOM=0 -DDKE_FORCE_SCALAR`，即 SM3 / DRNG / 标量参考路径；相同文件中的 AVX2、NEON 和 Cortex-M4 变体未被编译。

一致项：
- 表 1 和表 2 的内容均精确复现：`parameters.h` 中的 (n, q, k, ℓ, d) 与表 2 的三行一致，**包括 ADKEX-256 的 η = 2**。注意 `DKE_NOISE_A`/`DKE_NOISE_B` 是保留为 3 的废弃旧宏；实际使用 `DKE_CBD_ETA`，`parameters.h:165-171` 在 `DKE_MODE == 256` 时将其设为 2，其他情况设为 3。所有声明长度（pk、sk、st_A、st_B、转录总长、ss、轮数）均与表 1 一致。
- **Sig 与规范的区间定义逐位一致**，这一点并不直观：代码计算 ML-KEM 风格的 `Compress_q(x, ℓ) = round(2^ℓ·x/q) mod 2^ℓ`（`poly.c` 的 `DKE_getsignal`：`d0 = (u<<ℓ) + q/2; d0 *= 80635; d0 >>= 28`），而规范的 I_w 边界使用 L = (q−1)/2^ℓ。推导可得，映射到 w+1 的首个 x 是 ⌈(2w+1)q/2^{ℓ+1}⌉ = (2w+1)L/2 + ⌈(2w+1)/2^{ℓ+1}⌉ = (2w+1)L/2 + 1，对每个 w < 2^ℓ 均成立，即**与 I_{w+1} 下端点具有相同的整数边界**。同样，`DKE_poly_fromsignal` 计算 ⌊w·q/2^ℓ⌋，对所有 w < 2^ℓ 恰好等于 w·L，因此 Rec 就是 `y − wL`。抖动逐位以 k + (0 或 −1) 施加（`dke_utils.c` 的 `DKE_rand_to_poly` + `DKE_signal`），即 k − b，b ∈ {0,1}。奇偶性取自**中心化**代表元（在 `DKE_mod2` 前调用 `DKE_poly_reduce_center`），这是唯一符合规范中心化 Z_q 的解释；若取最小非负代表元的奇偶性，由于 q 为奇数，每个负系数的位都会翻转。
- 双方（`DKE_CPA_enc_derand` 和 `DKE_CPA_dec`）均执行 `k_B ← 2·k_B`（`DKE_poly_scale2`），因此都在加倍值上协调，符合算法 11 第 16 行和算法 12 第 5 行。
- DKEM 的 FO 层与算法 14/16 完全一致，包括容易忽略的执行顺序：先计算 `K = KDF(ss)`，再由 `ss ^= coins` 生成标签（`dkecca.c:70-79`），因此 KDF 接收原始 DKE 秘密，符合算法 14 第 6 行。解封装比较包含标签的**完整**密文（`DKE_verify(ct, ctA, DKE_CTBYTES)`），并通过常数时间 `DKE_cmov` 选择；拒绝密钥为 KDF(z ‖ c_2)。
- 所有随机性均来自已播种的 DRNG：`kex_init_b`、`kex_generate_pass1_msg_a`、`kex_generate_pass2_msg_b` 中的 `get_random_number(&drng_algorithm, …)`；使用 `-DDKE_RANDOM=0` 时，随附的 `randombytes.c` 不生成任何代码。
- 三组参数的随机性预算均符合表 1：init_b 为 2N，第 1 轮密钥生成为 2N，第 1 轮封装为 N，第 2 轮封装为 N 位。

差异与说明：
1. **并非缺陷：`kex_init_a` 返回零长度的 pk_A、sk_A 和 st_A**（`KEX_AlgorithmInstance.c:32-42`，`*pka_len_bytes = *ska_len_bytes = *sta_len_bytes = 0`）。这正是规范要求：ADKEX 是*单向*（KEMTLS-PDK）AKE，规范中根本**没有** `ADKEX.init_a` 算法；图 1 明确说明 A 不持有长期密钥，算法 18/20 仅接收 pk_B 和新鲜随机性。规范对“发起方的长期密钥应是什么”的回答是：**空串 ε。** 唯一需要注意的是 ICCS 元数据块只有一组 `pk_len`/`sk_len`：库通过 `kex_get_pk_len_bytes()`/`kex_get_sk_len_bytes()` 报告 B 的 800/1600，而 `kex_init_a` 不输出密钥，因此声明长度只描述两个角色中的一个。按元数据分配 A 密钥缓冲区的使用方会多分配，而不会少分配。
2. **（并非缺陷，但较脆弱）`DKE_getsignal` 中的 32 位回绕。** ℓ = 4 时，恰好在预期商为 16（u ≥ 3225）时，`d0 = ((16·u + 1665) * 80635)` 超过 2^32。`uint32_t` 回绕后，`>> 28` 得到 0，恰好等于 `16 & 0xf`，因此所有 u ∈ [0, q) 的结果都正确。这是 C 中定义明确的无符号行为，但代码依赖溢出而非掩码。
3. **(b) 规范歧义：算法 11 第 14 行的 `SampleBinomialPoly` 没有 η 下标。** 实现沿用其他位置的 η（`DKE_geterrorA` 使用 `DKE_CBD_ETA`），这是唯一合理的解释，但规范应明确说明。
4. **(b) 规范歧义：nonce 的延续。** 算法 11 第 4–5 行和第 13 行共享持续递增的 `nonce`；规范未说明第 k 次调用后 nonce 为 2k，实现却明确如此（`dkecpa.c` 中，`nonce` 从 s_B/e_B 循环延续到 `DKE_geterrorA(&e, coins, nonce++)`）。重新实现若重置 nonce，将无法互操作。
5. **（信息项）第 2 轮从 sk_B 恢复 pk_B。** ICCS 的 `pass2_msg_b` 签名没有 pk_B 参数，但算法 19 需要它计算转录 T。代码从 `skb` 的 `CPA_SKABYTES` 偏移处截取公钥（`KEX_AlgorithmInstance.c:88-91`）；由于 DKEM 的 dk = sk_CPA ‖ pk ‖ z，这样做有效。实现正确，但调用方若传入截断或畸形 `skb`，会静默得到错误转录，而非错误返回；`skb_len_bytes` 被转换为 `(void)`，从未验证。
6. **（信息项）`kex_generate_pass3_msg_a` 是返回 −1 的桩函数**（`KEX_AlgorithmInstance.c:106-118`），仅因 ICCS 驱动引用该符号而存在；协议只有 2 轮，且 `pass2_msg_b` 返回 1，因此不可达。

未验证：已阅读 NTT/`basemul` 层和 `GenMatrix` 拒绝采样器，但未逐常量检查；未重算表 2 的 DFR；未审查 §5.1.2 声称的 wPFS 证明。仅逐行阅读了 ADKEX-128 源码树；由于三个实例目录除 `build.sh` 和行尾格式外逐字节相同，参数组完全由命令行 `-DADKEX_MODE=N -DDKE_MODE=N` 选择，因此这一范围足够。
