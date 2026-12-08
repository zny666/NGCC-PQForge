# kem-38 UVW-KEM：算法概述

[English](pseudocode-en.md)

基于编码（**不是**多变量）：在含 Reed–Solomon 子码的广义 (U+V, U+W) 码上构建 IND-CPA PKE，通过带**显式拒绝**的 Fujisaki–Okamoto 变换得到 IND-CCA。困难性依赖 F_q 上的一般译码/伴随式译码，以及 (U+V, U+W) 公开矩阵与随机生成矩阵的不可区分性。解密先使用 F_q 上 RS 的 Guruswami–Sudan **列表译码器**（q = 433/857/1709，*不是* F_3），再求解信息集。

规范：`kem-38-spec.pdf`（34 页，英文；`中文资料/` 目录有配套中文资料）。§1.2.1 算法 2–5（PKE）、§1.2.2 算法 6–9（KEM）、§1.3 表 1 和 §4.2 表 2（参数与大小）。

## 参数

| 参数 | UVW128 | UVW256 | UVW512 | 含义 |
|---|---|---|---|---|
| q | 433 | 857 | 1709 | 域大小（⌈log2 q⌉ = 9/10/11 位） |
| n | 860 | 1708 | 3412 | 码长 |
| k = k1+k2 | 430 | 854 | 1706 | 码维数 |
| k1 = k2 | 215 | 427 | 853 | 半维数（GU / GW 行数） |
| w | 116 | 232 | 463 | e 的错误重量 |
| m | 256 | 256 | 512 | 消息 / 种子位长 |
| RS 码 | [430,215] | [854,427] | [1706,853] | α = (1,2,…,n/2) |
| GS 重数 / 列表上限 | 4 / 5 | 5 / 6 | 5 / 6 | `RS_M` / `RS_L`（仅实现中给出） |
| 单次解封装成功概率 | 0.988123 | 0.987827 | 0.987803 | 规范 §2.2 定理 2 |
| 声称的安全性 | 128 C / 80 Q | 256 C / 128 Q | 512 C / 256 Q | 位（规范 §1.3） |

大小（字节），规范（§4.2 表 2）与构建的参考库比较：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| UVW-KEM-128 | 208013 | 208013 | 35 | 35 | 1032 | 1032 | 64 | 64 | 是 |
| UVW-KEM-256 | 911645 | 911645 | 35 | 35 | 2199 | 2199 | 64 | 64 | 是 |
| UVW-KEM-512 | 4001850 | 4001850 | 67 | 67 | 4820 | 4820 | 64 | 64 | 是 |

全部十二个数值一致。sk = 种子（m/8 字节）‖ i1 ‖ i2 ‖ i3；pk = ⌈k(n−k)·⌈log2 q⌉/8⌉；ct = ⌈n·⌈log2 q⌉/8⌉ + 2·(m/8)。*每个*等级的会话密钥均为 512 位。

## 伪代码

### PKE.KeyGen（算法 3）
```
seed <- {0,1}^m ; i1 = i2 = i3 = 0
repeat i1++ : GU <- PRNG(seed || i1 || 1) in Fq^{k1 x n/2}  until rank(GU) = k1
repeat i2++ : GW <- PRNG(seed || i2 || 2) in Fq^{k2 x n/2}  until rank(GW) = k2
GRS = generator of the [n/2, k2] RS code with alpha = (1,2,...,n/2)
GV  = GRS + GW
repeat i3++ : D <- PRNG(seed || i3 || 3), a monomial matrix in DP(n)
              Gsk = [[GU, GU], [GV, GW]] * D
              row-reduce Gsk -> (I_k || T)          # fails iff left k x k block singular
sk = (seed, i1, i2, i3)    pk = T
```
Fq 元素的拒绝采样：取 2 个 PRNG 字节，保留低 ⌈log2 q⌉ 位，小于 q 时接受（规范 §1.2.1 文字）。

### KEM.Encaps（算法 8）
```
m  <- {0,1}^m
(r, e) = H1(m)               # r in Fq^k, e in E^{q,n}_w  (weight-w)
c1 = r * (I_k || T) + e
c2 = m XOR H3(r, e)
d  = H2(m)
K  = H4(m, c1, c2)           # 512 bits
return ct = (c1, c2, d), K
```

### KEM.Decaps（算法 9 + PKE.Dec 算法 5）
```
# --- PKE.Dec ---
rebuild GU, GW, D from (seed, i1, i2, i3); GV = GRS + GW; Gsk = [[GU,GU],[GV,GW]]D = (A || B)
(c11 || c12) = c1 * D^{-1}
(r2, ebar)   = ListDec.RS(GRS, c11 - c12, w)       # r2*GRS + ebar = c11-c12, |ebar| <= w
I = [n/2] \ supp(ebar)
loop:  pick I1 subset of I, |I1| = k1
       r1 = (c12 - r2*GW)_{I1} * (GU)_{I1}^{-1}
       r  = (r1 || r2) * A ;  e = c1 - r*(I_k||T)
       until wt(e) <= w
m' = c2 XOR H3(r, e)
# --- FO re-encryption (explicit rejection) ---
(r',e') = H1(m') ; d' = H2(m')
(c1',c2') = PKE.Enc(pk, m'; r', e')            # pk recomputed from the seed
if (c1,c2,d) != (c1',c2',d') : abort
return K = H4(m', c1, c2)
```

### 列表译码步骤（规范 §1.1.3；实现 `src/list_decoding.c`）
```
Guruswami-Sudan, interpolation multiplicity M, list bound L (per Table above):
1. Koetter interpolation over the n/2 points (alpha_i, y_i):
   maintain L+1 bivariate polys G_j initialised to y^j; for every point and every
   (a,b) with a+b < M, evaluate the (a,b) Hasse derivative of each G_j, pick the
   survivor of least (1, k2-1)-weighted degree and cross-cancel the others.
2. Take Q = the G_j of minimum weighted degree.
3. Roth-Ruckenstein factorisation (`rr_dfs`): depth-first over the k2 message
   coefficients; at each depth enumerate ALL y in Fq with Q(0,y) = 0, substitute
   y -> y + root, divide out x^h, recurse. Capped at MAX_LIST_SIZE = 10 candidates.
4. Filter: for every candidate f(x), count the Hamming distance between its
   evaluation vector and the received word; keep the minimiser; accept only if
   that distance <= w.
```
译码半径：规范未明确给出 GS 半径；代码对长度 n/2 的字采用接受测试 `min_err_dist <= UVW_W`（UVW128 为 430 中的 116，对比唯一译码半径 107 和约 127 的 GS 半径）。

## 实现与规范的对照

已检查：`Implementations/Reference_Implementation/UVW-KEM-*/src/KEM_AlgorithmInstance.c`（KeyGen/Encaps/Decaps、矩阵扩展、打包）、`src/list_decoding.c`（GS 译码器）、`src/gf_math.c`、`include/params.h`、`src/uvw_constants.c`。哈希为官方 ICCS `auxfunc.c`（`pseudoXOF`/`sm3hash`，基于 SM3），符合 §1.3 的“通过基于 SM3 的可扩展输出函数算法实例化”。

**一致之处。** 三组参数的 `include/params.h` 中全部七个参数精确符合表 1（q、q_bits、n、k、k1、k2、w、m，完整核对而非抽样）。全部十二个大小符合 §4.2 表 2。四个哈希预言机通过 1 字节前缀 0x01..0x04 实现域分离（`KEM_AlgorithmInstance.c:42-45`），这是 §1.2.2“四个安全哈希函数”允许的方式。FO 重加密比较 c1、c2 *以及* d，任一不匹配均中止，完全符合算法 9 第 4 行的显式拒绝。`uvw_constants.c` 的 `FIXED_G_RS` 使用预计算 GRS，替代算法 3 第 4 步的即时构建；因 α = (1,2,…,n/2) 固定，这是合法的等价优化。密钥生成和封装均从官方 `drng_algorithm` 获取随机性（UVW-KEM-128 的 `KEM_AlgorithmInstance.c:160`、`:314`）。

**(a) 偏差：H1 在每个安全等级都被限制为 256 位。** UVW-KEM-512 的 `KEM_AlgorithmInstance.c:314-315`（封装）和 `:411`（解封装）声明 `unsigned char seed_h1[32]`，并调用 `kem_hash(H1_PREFIX, m, UVW_M, …, 256, seed_h1)`；随后 DRNG 从该 256 位种子扩展 (r, e)。三组参数目录均同样硬编码常量 `256`（已在 UVW-KEM-512 验证）。UVW512 规范设 m = 512，声称 512 位经典 / 256 位量子安全，但加密随机性 (r, e)，因而 c1，最多只有 2^256 个取值。由于 c2 = m ⊕ H3(r, e)，猜测 256 位 H1 种子、对照 c1 检查并去除 c2 掩码，可用 2^256 次经典 / 约 2^128 次 Grover 步骤恢复明文，低于 512/256 位主张。这正是任务说明指出的缺陷类型：规范参数 (m) 随参数组变化，实现却硬编码常量。

**(a) 偏差：解封装随机化并消耗全局 DRNG。** 规范定义 7(3) 要求 Decaps *确定性*。`uvw_pke_dec` 通过 `get_rand_range_batched(limit, rand_pool, &pool_pos, &drng_algorithm)` 选择信息集 I1（UVW-KEM-128 的 `KEM_AlgorithmInstance.c:1274`），即使用共享 KAT DRNG。结果：解封装改变全局 RNG 状态，插入密钥生成/封装序列会改变后续所有操作；同一 (sk, ct) 的两次解封装也可能走不同重试路径。算法 5 第 10 步确实允许*重新抽取* I1，因此重试循环本身符合规范；偏差在于从 `drng_algorithm` 抽取，而非使用从 sk‖ct 派生的私有流。（这也很可能是 `kem-38/security_findings.md` 中“密文完整性测试不完整或异常”备注的原因。）

**(a) 偏差：规范中的无界重试循环被设为有界。** `max_attempts = 1000`（UVW-KEM-128 的 `KEM_AlgorithmInstance.c:1256`）和 `KEM_KEYGEN_MAX_ATTEMPTS 100`（`:35`）限制了算法 3 第 2/3/8 步和算法 5 第 10 步规定无条件“重复”的循环。耗尽时返回错误，而非重试；产生的失败概率远低于 DFR，因此这是不影响正确性的工程选择，但与规范所写不同。

**(b) 规范歧义：解封装失败用不同代码报告。** `kem_dec` 在三个不同位置，对 PKE 译码失败返回 −2，对 `d` 不匹配返回 −1，对密文不匹配返回 −1；UVW-KEM-128 的 `:436` 和 `:475-476` 使用 `memcmp`（非常数时间）比较。规范只写“中止”。显式拒绝配合提前退出形成典型的明文检查 / 计时预言机攻击面；规范未处理它。

**(c) 等价实现：非规范密文编码不可利用。** `compress_gf_array`/`decompress_gf_array` 每个系数打包 ⌈log2 q⌉ 位，因此可解析编码 [q, 2^⌈log2 q⌉) 值的字节串。但它们会被发现，因为 FO 检查将*解包后*的重加密 `c1`（始终 < q）与解包后的收到的 `c1` 比较。不会产生可塑性。

**稳健性备注（非规范偏差）。** UVW-KEM-256/512 的 `hasse_derivative_fast` 在 `uint64_t` 中累加五个小于 q 的因子的乘积，未作约简（256 目录的 `list_decoding.c:148-165`）；q = 857、约 2·10^4 项时，累加器峰值接近 9.1·10^18，未超过但接近 `UINT64_MAX`。

**未验证。** 按指令未构建或运行此候选（参考解封装需约 10^8–2·10^10 周期），因此这里没有执行证据；列表译码器的数值行为和 `uvw_constants.c` 的 GRS 表（5816 行）已阅读，但未独立重算。
