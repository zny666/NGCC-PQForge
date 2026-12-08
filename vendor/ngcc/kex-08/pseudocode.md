# kex-08 NIIKE 算法概述

[English](<pseudocode-en.md>)

这是真正的**非交互**密钥交换（0 轮），基于理想类群在**带定向**超奇异椭圆曲线上的自由且传递作用；风格类似 CSIDH，但定向来自大判别式虚二次整环 `O = Z[sigma]`（`Nrd(sigma) = M^r`），作用于 `F_{p^2}` 上的曲线，而非 `F_p` 上的 Frobenius。定向以*完整核表示*显式携带：由 `M`-同源连接的 `r` 条曲线构成环，`E = {(E_j, P_j, Q_j) | 1 <= j <= r}`。公钥和私钥均为静态；共享秘密为 `j([a] * E_other)`，即作用后曲线的 j-不变量。安全性依赖该类群作用的向量化/并行化问题。

规范：`kex-08-spec.pdf`（63 页），§3.3-3.6（类群作用、算法 2-3、尾部剪枝），§4.1-4.4（初始化、算法 4 KeyGen、算法 5 KeyAgr、密钥长度），§5.1-5.5（参数），§8（实现），§9.3（侧信道），§10（失败分析）。规范为英文。

**未运行本候选**：依据规范表 7.2 和构建自身说明，参考实现每次操作在 NGCC-I 约需 15-18 十亿周期，在 NGCC-III 约需 68000 十亿周期（每次交换约一天）。下文全部基于规范和源码阅读。

## 参数

| 参数 | NIIKE-lv128 | NIIKE-lv256 | NIIKE-lv512 | 含义 |
|---|---|---|---|---|
| `lambda` | 128 | 256 | 512 | 目标经典安全性 |
| `log2 p`（规范值） | 248 | 511 | 16392 | §5.5 |
| `log2 p`（实际值） | **255** | 511 | ~16393+ | 由所列 `p` 测得 |
| `p mod 4` | 3 | 3 | 3 | 因此 `E0: y^2 = x^3 + x` 为超奇异曲线 |
| `r` = 环长度 | 13 | 14 | 2 | 核表示中的曲线数量 |
| `B` = 迭代次数 | 35 | 70 | 1 | 类群作用重复次数 |
| `n` = 素数数量（规范） | 49 (31 + 18) | **83** (53 + 30) | 758 (implied) | `M = M+ * M-` |
| `n` = 素数数量（实现） | 49 (31 + 18) | **84** (54 + 30) | 759 (759 + 0) | `P_LEN + M_LEN` |
| `M+` | 整除 `p+1` | 整除 `p+1` | `p+1` | lv128 时为 `3^4*5*7*11^2*...*269` |
| `M-` | 整除 `p-1` | 整除 `p-1` | `1` | lv128 时为 `13*17*...*241` |
| `e_i` | 大多为 1（`3^4`、`11^2`） | 大多为 1（`2^6,7^3,11^2`） | 1 or 2 | 指数 |
| 私钥空间 | `prod (1 + B*e_i)` | 相同 | 相同 | 式 (4.1)，须 `>= 2^{2 lambda}` |
| 该值的 `log2`（实现） | 256.28 | 521.71 | 1202.4 | 已重新计算这些值 |
| 共享秘密 | `j(E) in F_{p^2}` | 相同 | 相同 | **无 KDF，直接使用 j-不变量** |
| 轮数 | 0 | 0 | 0 | 真正的 NIKE |

长度（字节）：比较规范表 7.1（“当前实现”列）与已构建参考库（`OBSERVED/kex-08.txt`）：

| 实例 | 规范 sk | 实现 sk | 规范 pk | 实现 pk | 规范 ss | 实现 ss | sta/stb/消息 | 一致 |
|---|---|---|---|---|---|---|---|---|
| NIIKE-lv128 | 196 | 196 | 4030 | **4160** | 62 | **64** | 0 / 0 / 0 | sk 一致，pk/ss 不一致 |
| NIIKE-lv256 | 332 | **336** | 8943 | **8960** | 128 | 128 | 0 / 0 / 0 | ss 一致，sk/pk 不一致 |
| NIIKE-lv512 | 3032 | **3036** | 40980 | **41000** | 2049 | **4100** | 0 / 0 / 0 | 无 |

实现的所有值均符合 `pk = r * 5 * FP2_ENCODED_BYTES`、`sk = 4*n`、`ss = FP2_ENCODED_BYTES`，其中 `FP_ENCODED_BYTES` = 32 / 64 / 2050。下文分析不一致之处。

## 伪代码（轮次结构）

`kex_get_passes_num() = 0`，符合 OBSERVED 的 `passes=0`、`msgs=0`、`sta=0`、`stb=0`。**完全没有协议消息**：各方发布静态公钥，均以自己的私钥和对端公钥派生同一秘密。

### Init_A / Init_B：规范算法 4 `NIIKE.KeyGen()`

双方完全相同。

```
Init_X():
 1  sk = (sk_i)_{i=1..n}  <- uniform in [0, B*e_i]        # rejection-sampled
 2  E <- E0                                               # distinguished origin
 3  (s_i) <- sk
 4  for j = 1 .. B:
 5      for k = 1 .. n:  s_k <- s_k - e_k ;  s'_k <- max(min(s_k, e_k), 0)
 6      E <- GroupActionofNIIKE(E, (s'_i))
 7  pk <- E = {(E_j, P_j, Q_j) | 1 <= j <= r}
 8  st <- (empty, 0 bytes)
```

第 1 行是 NIIKE-lv128 的做法。NIIKE-lv256 同样采样，随后设置 `sk[0] = 0`（`NIIKE-lv256/protocols/bundleprotocols_internal.c:63`）。NIIKE-lv512 不采样：`make_SecretKey` 在两个硬编码向量间交替（`NIIKE-lv512/protocols/bundleprotocols_internal.c:53-79`、kex-08-2）。

截断 `s'_k = max(min(s_k, e_k), 0)` 将秘密 `sk_k in [0, B e_k]` 转为以 `e_k` 为基的“一元”调度：每次迭代最多执行 `e_k` 个 `l_k`-同源步骤，贪心地集中在前部，因此 `B` 次迭代中恰有 `sk_k` 步沿 `+` 方向，其余 `B e_k - sk_k` 步沿 `-` 方向。这使游走具有确定性、无虚拟操作且为常数时间：始终计算*相同数量*的同源，仅方向依赖秘密。

### 第 1、2、3 轮

无。`kex_generate_pass1_msg_a`、`kex_generate_pass2_msg_b` 和 `kex_generate_pass3_msg_a` 均为返回 0 且不输出内容的桩函数。

### DeriveSS_A / DeriveSS_B：规范算法 5 `NIIKE.KeyAgr(E_peer, sk)`

双方完全相同（这就是非交互部分）。

```
DeriveSS(pk_peer, sk):
 1  E <- decode(pk_peer) ;  (s_i) <- sk
 2  for j = 1 .. B:
 3      for k = 1 .. n:  s_k <- s_k - e_k ;  s'_k <- max(min(s_k, e_k), 0)
 4      if j <= B - r + 1:
 5          E <- GroupActionofNIIKE(E, (s'_i))                       # full cycle
 6      else:
 7          E <- GroupActionofNIIKETailPruning(E, (s'_i), B - j + 1) # short cycle
 8  (E, _, _) <- E[1]
 9  ss <- j(E)                                            # returned raw, unhashed
```

**尾部剪枝**：`{(E'_j, P'_j, Q'_j)}` 仅依赖输入的第 `j` 和 `j+1` 个元组，所以最后 `r-1` 次迭代无需维护完整环；迭代 `j > B-r+1` 时只更新前 `B-j+1` 个元组，节省 `r(r-1)/2` 次元组更新。剪枝调度只依赖公开索引。

### 类群作用：规范 §3.5、算法 2

对完整核表示 `E` 和向量 `(s_i) in [0, e_i]^n`，逐元组计算 `[prod l_i^{s_i}] * E`：

```
for each cycle position j = 1..r:
    # forward direction: r isogenies from P_j
    for i = 1..n:
        phi+_{j,i} has kernel < [M / l_i^{s_i}] phi+_{j,i-1} o ... o phi+_{j,0}(P_j) >
    # backward direction: from Q_{j+1}
    for i = 1..n:
        phi-_{j,i} has kernel < [M / l_i^{e_i - s_i}] phi-_{j,i-1} o ... o phi-_{j,0}(Q_{j+1}) >
    phi+_j = phi+_{j,n} o ... o phi+_{j,1} ;  phi-_j = phi-_{j,n} o ... o phi-_{j,1}
    E'_j = codomain(phi+_j) = codomain(phi-_j)
    P'_j = phi-_j (P_{j+1}) ;  Q'_j = phi+_j (Q_j)
```

每个 `l_i` 步骤按 `t > s_i`（`t = 1..e_i`）选择 `+` 或 `-` 方向；实现通过常数时间掩码交换两个工作顶点，而非分支，因此始终计算全部 `sum_i e_i` 个同源。没有虚拟同源。

### 常数时间考量（设计实现的保证及其边界）

- **构造本身具有确定性且无虚拟操作**（§3.5、§9.3）。始终计算调度中的每个 `l_i`-同源；只有*方向*（两个顶点 `R[0]`、`R[1]` 中哪一个为“活动”顶点）是秘密，由 `bundleswap_vertices(R[0], R[1], b, len)` 选择，其中 `b = compare_gt(t, s[i])` 是整字 0/-1 掩码，而非分支。
- **同源度数调度是公开的**：循环边界为公开的 `e_i` 和 `n`；“策略”数组 `strategy_s/strategy_t` 为公开预计算数据；策略游走中的唯一条件 `if (stack_scalar[top] < degree_s_num - jj)` 依赖公开计数器，源码也如此标注。
- **尾部剪枝仅使用公开索引**（`tasklength = min(B-i, r)`），因此不泄漏信息。
- **未达到常数时间之处**：私钥采样。`make_SecretKey()` 为拒绝循环（`do { draw; mask; } while (sk[i] > B*e_i);`），迭代次数依赖抽样值。这是标准且无害的拒绝采样形式（拒绝值独立于接受值），但与 §9.3 笼统声称的“执行流程和指令序列独立于秘密输入”及实现避免“依赖秘密的循环边界”矛盾。
- **`fp2_inv` / `fp2_sqrt` / `ec_isomorphism`** 用于编码和闭环修正；在派生自 SQIsign 的代码中基于幂运算（Fermat），但未审计其常数时间性质。
- **没有公钥验证**：`decode_bundlevertex()` 读取 `5*r` 个域元素，将全部 `Z` 坐标设为 1 后返回。**不检查**曲线是否超奇异、点是否具有阶 `M`、`<P_j> cap <Q_j> = {0}` 是否成立，或元组是否真正构成定向的完整核表示。对双方均使用*静态*密钥的方案，这是经典自适应攻击面（GPST 风格）；见下文。

## 实现与规范对照

已检查：`kex-08/src/NIIKE-lv128/{ngccapi/KEX_AlgorithmInstance.c, protocols/bundleprotocols.c, protocols/include/protocols_helper.h}`，以及各等级的 `precomp/{torsion_constants.c, protocol_constants.c, include/{encode_sizes.h, ec_params.h, protocol_setup.h}}`，还有三个等级的 `NIIKE-lvN/protocols/bundleprotocols_internal.c`。三个实例共用 `ngccapi/KEX_AlgorithmInstance.c` 和 `protocols/bundleprotocols.c`；仅 `precomp/` 数据及 `CYCLE_LENGTH` / `ITERATIONS` / `P_LEN` / `M_LEN` 不同。代码源自 SQIsign 1.0 和“Project OSIDH-LD”（SPDX 头），符合规范对 [AAA+24] 和 [Hou25b] 的引用。

一致之处（经过重新计算，而非仅阅读）：

- **`CYCLE_LENGTH` = `r`** = 13 / 14 / 2，**`ITERATIONS` = `B`** = 35 / 70 / 1，三个等级均精确符合 §5.5。
- **NGCC-I 参数完全一致。** 已解析所列 `p`、`M+` 和 `M-` 并验证：`p` 为 255 位**素数**，`p = 3 mod 4`，所列分解 `3^4 * 5 * 7 * 11^2 * ... * 269` 精确等于所列 `M+` 十六进制值，`M-` 分解也精确等于其十六进制值，`M+ | p+1`、`M- | p-1`，故符合 §4.1 要求的 `M+ * M- | p^2 - 1`。实现的 `TORSION_ODD_PRIMES[49]` 和 `TORSION_ODD_POWERS[49]` 正好为规范的 `M+` 列表接上 `M-` 列表，`p_plus_minus_bitlength[49]` 逐项符合这些素数的位长。
- **NGCC-II 的 `p` 是 511 位素数 `= 3 mod 4`**，且 `M+ | p+1`、`M- | p-1`。
- **`B` 的最小性（式 4.1）。** NGCC-I 的 `sum_i log2(1 + 35 e_i) = 256.28 >= 2*128`，而 `B = 34` 得到 `254.28 < 256`，因此 `B = 35` 恰为满足 (4.1) 的最小整数，符合 §4.1。NGCC-III 在 `B = 1` 时得到 1202.4 >= 1024，显然已最小。
- **尾部剪枝符合算法 5。** `niike_SecretAgreement()` 使用 `tasklength = (ITERATIONS - i >= CYCLE_LENGTH) ? CYCLE_LENGTH : ITERATIONS - i`；对从 0 开始的 `i`，这恰为“`j <= B-r+1` 时维护完整环，否则参数为 `B-j+1`”。
- **截断 `max(min(s,e),0)` 实现正确**且为常数时间：`digit_t b = compare_gt(t, s[i])` 在 `t = 1..e_i` 时驱动掩码顶点交换；`s_i >= e_i` 时全部沿 `+` 方向，`s_i <= 0` 时全部沿 `-` 方向，中间值正确分割步骤。
- **公钥内容**：`encode_bundlevertex()` 在每个环位置写入五个 `F_{p^2}` 值 `A24, Ps, Pt, Qs, Qt`（批量求逆后的仿射坐标），即 Montgomery 系数和 `P_j`、`Q_j` 各自的 `M+`、`M-` 部分，为 §4.4 描述的分解。
- **共享秘密**为结果环第一条曲线的 `ec_j_inv`，符合算法 5 第 13-14 行。

差异：

- **(a) 实际缺陷：从不写入 ICCS API 的输出长度参数。** `kex_init_a` 和 `kex_init_b`（`ngccapi/KEX_AlgorithmInstance.c`）从不赋值 `*pka_len_bytes`、`*ska_len_bytes` 或 `*sta_len_bytes`；`kex_derive_ss_a` / `kex_derive_ss_b` 同样从不赋值 `*ssa_len_bytes` / `*ssb_len_bytes`。头文件将这些参数全部记为 `[out]`。调用者读取时得到调用者缓冲区原有值（一般情况下未初始化）。NGCC 测试框架恰好从 `kex_get_*_len_bytes()` 查询获得长度，因此 KAT 通过；但 kex-06 和 kex-07 均正确设置，而本实例没有。**这是明确的 API 合规缺陷。**
- **(a) 规范/实现参数不一致：NGCC-II 分解遗漏 `2^6`。** §5.5 列出 `M+ = 3 * 7^3 * 11^2 * 13 * ... * 937`（53 个素数），所列 `M+` 十六进制值恰等于该乘积。`NIIKE-lv256` 实现的 `TORSION_ODD_PRIMES[84]` 以 `{2, 3, 7, 11, 13, ...}` 开头，`TORSION_ODD_POWERS = {6, 1, 3, 2, 1, ...}`，即使用 `M+_impl = 2^6 * M+_spec`（`P_LEN = 54`，而非 53）。已验证 `64 * M+ | p+1`，所以实现选择在数学上成立，是*规范列表不完整*。影响继续传播：`n` 为 84 而非 83，私钥为 336 字节而非表 7.1 的 332。新增坐标不扩大采样密钥空间：`make_SecretKey` 采样后设置 `sk[0] = 0`（`NIIKE-lv256/protocols/bundleprotocols_internal.c:63`，两个代码树均如此；lv128 无此行），所以 `l = 2` 的指数始终为零。剩余 83 个坐标上，`B = 70` 得到 `log2 |SK| = 512.99 >= 512`，且*恰为*最小值（`B = 69` 得到 511.29），证明规范表格未计入 `2^6`。名义上的 84 坐标空间为 521.71 位，该空间中 `B = 65` 已达 512.86。**规范 §5.5 列表或实现素数表需要修正。**
- **(a) 规范/实现参数不一致：NGCC-III 私钥。** 表 7.1 给出 3032 B（`n = 758`）；实现为 `P_LEN = 759`、`M_LEN = 0`，因此为 3036 B。同样存在差一模式；§5.5 未给出 NGCC-III 显式素数列表（`M+ = p+1`），故无法判定哪方正确。
- **(a) 规范错误：NGCC-I 的 `log2 p`。** §5.5 写 `log2 p = 248`，但所列 `p` 是 **255 位**数（64 个十六进制数字，最高半字节为 5）。表 7.1 的所有 NGCC-I 值均按 248 计算（`ss = 62 = 2*248/8`、`pk = 4030 = 13*5*62`），因此与实现的 64 B 和 4160 B 不一致。此外，§5.1 要求 `log2 p >~ 2*lambda = 256`；实际 `p` 为 255 位，略*低于*要求，所写 248 则明显低于要求。**这是本候选参数部分应优先提出的发现。**
- **(a) 规范内部不一致：公钥长度公式错误。** §4.4 式 (4.3) 计算 `r * (2 log p + 4 log p) = 6 r log p` 位，即每个环位置三个 `F_{p^2}` 元素。实现（及表 7.1 自身的“当前实现”列）使用**五个**：`A24, Ps, Pt, Qs, Qt`。实际公钥因此为 `10 r log p` 位，是式 (4.3) 的 5/3 倍（NGCC-I 为 2418 B 对 4030 B）。式 (4.3) 的文字（“存储 `P_i` 和 `Q_i` 的信息需要 `2 * log(p^2) = 4 log p` 位”）只计每个点的一个 x 坐标，但每个点被拆为 `M+` 和 `M-` 部分，两个 x 坐标都需保存。
- **(a) 规范内部不一致：NGCC-III 共享秘密长度。** 表 7.1 写 2049 B，即 `log2(p)/8`，为一个 `F_p` 元素。式 (4.6) 写共享秘密为 `log(p^2) = 2 log p` 位，而实现输出 `FP2_ENCODED_BYTES = 4100`。2049 条目差了两倍。
- **(a) 规范文字错误：应为 `max` 却写 `min`。** §4.2 写“若 `s_k = sk_k - j*e_k >= e_k`，设置 `s'_k = e_k`，否则设置 `s'_k = min(s_k, 0)`”。`min(s_k, 0)` 为 `<= 0`，会使所有步骤向后；算法 4 第 6 行及代码中的正确截断为 `max(min(s_k, e_k), 0)`。文字与算法框矛盾。
- **(b) 规范伪代码存在差一错误。** 算法 4 和 5 在循环体*顶部*递减（`s_k <- s_k - e_k`），因此首次群作用使用 `j = 1`。当 `sk_k = B e_k` 时，`sum_{j=1}^{B} clamp(sk_k - j e_k, 0, e_k) = sk_k - e_k`，调度对每个素数少执行一个步骤。实现首次迭代以**未递减**密钥执行作用，之后才递减（`niike_PublicKey` / `niike_SecretAgreement` 在 `copysk[j] -= TORSION_ODD_POWERS[j]` 循环*之前*调用 `bundleeval_action_stra(R, copysk, ...)`），即 `j = 0 .. B-1`，这是正确的贪心分解。伪代码应从 0 开始计 `j`，或将递减移到循环体末尾。
- **(b) 共享秘密为原始 `j`-不变量，而非哈希密钥。** `kex_derive_ss_*` 原样返回 `fp2_encode(j(E))`（64 / 128 / 4100 字节）。规范（算法 5 第 14 行、§4.4）也明确如此。因此输出是 `F_{p^2}` 的非均匀元素：在 NGCC-I，每个 `F_p` 半部输出的 512 位中约 255 位为结构性零填充（`p` 为 255 位，编码为 256 位），且 j-不变量仅遍历超奇异 j-不变量，而非整个 `F_{p^2}`。实际部署必须对其哈希；规范未提及这一点。
- **(b) 静态密钥 NIKE 没有公钥验证。** `decode_bundlevertex()` 不对收到的 `5r` 个域元素检查超奇异性、阶或线性独立性，规范 §9 也无验证要求。由于双方密钥均静态，同一私钥对每个对端复用，这正是针对带定向/类群方案发动自适应（GPST 风格）攻击的场景。规范 §9.3 的侧信道讨论和 §10（“NIIKE 保证无瑕执行……零失败率”）完全未讨论畸形对端公钥。未构造攻击：定向的完整核结构可能使畸形输入可检测；但缺少任何验证及相关讨论，是值得向提交者提出的空白。
- **(b) 协议热路径使用 `assert()`。** `bundleeval_action_stra()` 以 `assert(top <= stack_volume)` 和 `assert(top == 0)` 保护按栈索引访问的核缓冲区；使用 `-DNDEBUG` 编译时断言消失，越界 `top` 会静默溢出 `stack_kernel[2][stack_volume]`。缓冲区还是由外部变量 `stack_volume` 决定大小的 VLA。
- **(b) 遗留调试代码。** `bundleeval_action_stra()` 含 `bool log = false;`、十余个 `if (log) { time(...); printf(...); }` 块及已注释的 `bundlexMULv2` 调用。虽不执行，却使承载全部秘密相关计算的函数杂乱，增加常数时间论证的审计难度。
- **未验证：** **未运行**任何实例（见上文）；未验证 NGCC-III 素数及其分解；未验证预计算 `bundle_base_cycle` 是所声明定向的有效完整核表示；未审计派生自 SQIsign 的域/曲线算术是否为常数时间；未评估 §9 的具体安全性估计。构建报告 lv128 的 KAT 通过，lv256 的 10 条记录中 3 条通过；lv512 默认不构建。
