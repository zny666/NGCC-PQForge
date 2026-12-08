# hash-06 Cuishen 算法概述

[English](pseudocode-en.md)

Naito 方案风格的双分组长度（DBL）Merkle–Damgård 哈希，基于专用 ARX 分组密码 **Octarx**（Octarx-256 / Octarx-512，均为 64 轮）。MD 强化被纯零填充及注入每次压缩调用的 128 位*位置计数器*替代；终结函数用最终状态、剩余消息块和计数器组成的密钥加密两个常量 `[2]_n`, `[3]_n`，这也消除了长度扩展。不是海绵结构。

规范：`hash-06-spec.pdf`（28 页），§3（算法 1，§3.1–§3.5）和 §4（算法 2–5，表 1），安全性声明位于 §5.1 / 表 2。规范为英文。

## 参数

| 参数 | Cuishen-512 | Cuishen-768 | Cuishen-1024 | 含义 |
|---|---|---|---|---|
| t（摘要） | 512 | 768 | 1024 | 规范 §3，算法 1 |
| n（密码分组） | 256 | 512 | 512 | Octarx 版本 |
| 内部状态 2n | 512 | 1024 | 1024 | 链接值 `H = t‖b`，无容量划分 |
| B（速率） | 1024 | 1024 | 1024 | 每次迭代的消息位数（统一） |
| 剩余块 m_final | 768 | 512 | 512 | 由终结函数吸收 |
| k（密码密钥） | 1408 | 1664 | 1664 | = 1024 位消息 + n 位链接值 + 128 位计数器 |
| 轮数 | 64 | 64 | 64 | Octarx，规范表 1 |
| w | 64 | 64 | 64 | 字大小 |
| Cnt | 128 位 | 128 | 128 | 已处理消息位数计数器 |
| 截断 | 无 | 1024→768（最左侧） | 无 | 规范算法 1 第 21–23 行 |
| 声称的碰撞安全性 | 2^256 | 2^384 | 2^512 | 规范表 2 |
| 声称的原像安全性 | 2^512 | 2^768 | 2^1024 | 规范表 2 |
| 声称的第二原像安全性 | 2^512 | 2^768 | 2^1024 | 规范表 2 |
| 声称的量子碰撞安全性 | 2^170 | 2^256 | 2^341 | §5.1.2（BHT，t/3） |

摘要大小，规范与已构建参考库的对比：

| 实例 | 规范摘要（位） | 实现摘要（位/字节） | 是否一致 |
|---|---|---|---|
| Cuishen-512 | 512 | 512 / 64 | 是 |
| Cuishen-768 | 768 | 768 / 96 | 是 |
| Cuishen-1024 | 1024 | 1024 / 128 | 是 |

摘要长度在每个实例中固定。§1 和 §8.3 *提及* XOF 模式，但未给出规范，也未实现。

## 伪代码

### 填充（规范 §3.1）

```
ZeroPadding(M, n):                     # pure zero padding, no 10*, no length field
    l = |M|
    x = min x >= 0 s.t.  l + x == (n == 256 ? 768 : 512)  (mod 1024)
    M' = M || 0^x
    # M' = m_1 || ... || m_N || m_final ,  |m_i| = 1024,
    #      |m_final| = 768 (n=256) or 512 (n=512)
```

域分离来自 (i) 每个密钥中的计数器 `Cnt`，以及 (ii) 终结时加密的不同常量 `[2]_n`, `[3]_n`。仅当 `t_{i-1}` 为 `[2]_n` 或 `[3]_n` 时，它们才会成为迭代调用的明文（每个分组的概率约为 2^-n），因此这种分离是概率性的，而非结构性的；其他情况下它们不会成为迭代调用的明文（迭代明文为 `t_{i-1}` 和 `t_{i-1} XOR 1`）。

### Hash（规范算法 1）

```
Cuishen-t(M):
    H_0 = t_0 || b_0  <- IV         # 64-bit fractional parts of sqrt of Chen primes > 100
    Cnt_0 = 0
    m_1..m_N, m_final <- ZeroPadding(M)

    for i = 1 .. N:                                 # iteration phase
        Cnt_i = cumulative number of ORIGINAL message bits absorbed up to m_i
        H_i   = CF_DBL(t_{i-1}, b_{i-1}, m_i, Cnt_i)

    Cnt_final = Cnt_N + (original message bits contained in m_final)
    Out1 || Out2 = g_DBL(H_N, m_final, Cnt_final)
    h = Out1 || Out2
    if t == 768:  h = Truncate(h, 768)              # leftmost 768 of 1024
    return h
```

### 压缩函数 CF_DBL（规范 §3.4）

```
CF_DBL(t_{i-1}, b_{i-1}, m_i, Cnt_i):
    K  = m_i || b_{i-1} || Cnt_i                    # k bits
    P1 = t_{i-1}
    P2 = t_{i-1} XOR [1]_n                          # single LSB flip
    t_i = E(K, P1) XOR P1                           # Davies-Meyer, top branch
    b_i = E(K, P2) XOR P2                           # bottom branch
    return t_i || b_i
```

### 终结 g_DBL（规范 §3.5）

```
g_DBL(H_N, m_final, Cnt_final):
    K = H_N || m_final || Cnt_final                 # = t_N || b_N || m_final || Cnt
    Out1 = E(K, [2]_n)                              # 0^(n-2)||10 ; NO feed-forward
    Out2 = E(K, [3]_n)                              # 0^(n-2)||11
    return Out1 || Out2
```

### Octarx 轮函数（规范算法 2 和 3）

```
Octarx-256, state (A,B,C,D), rk (w^a..w^d), 64 rounds:
    T = C XOR D
    A' = C ;  B' = D
    C' = ((A XOR w^a XOR c_i) <<< 7)  +  ((T XOR w^d) <<< 20)     # + is mod 2^64
    D' = ((B XOR w^b)         <<< 31) +  ((T XOR w^c) <<< 56)

Octarx-512, state (A..H), rk (w^a..w^h), 64 rounds:
    T = E XOR F XOR G XOR H
    A'..D' = E,F,G,H
    E' = ((A XOR w^a XOR c_i) <<< 18) + ((T XOR w^h) <<< 21)
    F' = ((B XOR w^b)         <<< 33) + ((T XOR w^g) <<< 16)
    G' = ((C XOR w^c)         <<< 47) + ((T XOR w^f) <<< 20)
    H' = ((D XOR w^d)         <<< 60) + ((T XOR w^e) <<< 49)

Key schedule (Algs 4/5), K = M(16 w) || B(n/64 w) || Cnt(2 w), per round:
    w^a = m0 XOR b0 XOR c0 ;  w^b = m1 XOR b1 XOR c1
    w^c = m8 XOR b2        ;  w^d = m9 XOR b3        [ w^e..w^h = b4..b7 for -512 ]
    M-register: m0'=m6, m1'=m7,
                m2' = (m8<<<29) + ((m10^m11)<<<6),  m3' = (m9<<<63) + ((m10^m11)<<<12),
                m4..m9' = m10,m11,m12,m13,m14,m15,
                m10'= (m0<<<14) + ((m2^m3)<<<19),   m11'= (m1<<<43) + ((m2^m3)<<<28),
                m12..m15' = m2,m3,m4,m5
    B-register: rotate left by one word, last' = (b0 <<< 27|47) XOR b1
    Cnt:        c0' = c1, c1' = c0 <<< 2
    c_i: 64 round constants from frac(pi) [Octarx-256] / frac(e) [Octarx-512],
         injected only into the A-branch.
```

## 实现与规范对比

已审查源代码：`hash-06/src/Cuishen-{512,768,1024}/CryptHash_Cuishen-<inst>.c`（400/410/410 行；三个独立、自包含的 C99 文件，-768 和 -1024 文件仅 IV 常量和最终存储宽度不同）。

已验证的一致项（除另行注明外，行号来自 `CryptHash_Cuishen-512.c`）：

- 两个 Octarx 版本均为 `ROUNDS = 64`（第 16 行），与表 1 一致。
- 轮函数 `round_function()`（第 215–228 行）逐项转录算法 2，旋转量 A/B/C/D = 7/31/56/20（第 25–28 行）。Octarx-512 版本（`Cuishen-768` 第 25–32、224–248 行）采用 18/33/47/60 和 49/20/16/21，与算法 3 完全一致。
- 密钥调度 `key_schedule()`（第 160–212 行）逐项复现算法 4，包括全部消息旋转量（MA..MH = 14,43,28,19,29,63,12,6）、`BA = 27`（Octarx-512：47）和计数器更新 `c0'=c1, c1'=c0<<<2`。(b) 图 9（第 13 页）旋转的是另一个字（`c0'=c1<<<2, c1'=c0`）；该规则只能复现空消息 KAT。
- 轮密钥派生 `m[0]^b[0]^cnt[0]`, `m[1]^b[1]^cnt[1]`, `m[8]^b[2]`, `m[9]^b[3]`（第 178–181 行）与算法 4 第 19–20 行一致，包括计数器*不*混入 `w^c`, `w^d` 这一点。
- 轮常量 `PI[64]`（第 51–73 行）与规范的 π 表完全一致；-768/-1024 文件使用由 e 派生的表。
- 有效密码密钥宽度：Octarx-256 为 20 个密钥字 + 2 个计数器字 = 1408 位，Octarx-512 为 24 + 2 = 1664，与表 1 一致。（第 22 行源代码注释“1280 位”仅计算通过 `key[]` 数组传入的部分；计数器是单独的参数。）
- `CF_DBL`：`lsb_separate()`（第 252–256 行）得到 `P1 = t`, `P2 = t XOR 1`，异或作用于大端最低有效字，与 `P2 = t_{i-1} XOR [1]_n` 一致。存在前馈 `XOR P1 / XOR P2`（第 280–287 行）。
- `finalization()`（第 296–330 行）以 `t‖b‖m_final` + 计数器为密钥加密 `make_const256(2)` 和 `make_const256(3)`，**没有**前馈，与 §3.5 式 (4)–(5) 一致。
- Cuishen-768 通过 `store768_be()` 存储 16 个输出字中的前 12 个，即最左侧 768 位，与算法 1 第 22 行一致。
- 计数器语义与 §3.2 一致：每次迭代使用 `(block+1)*1024`（第 378 行），`final_counter_bits = msg_len_bits`（第 373 行），空消息使用 0。
- **正确处理不完整字节输入。** `copy_partial_bits()`（第 120–134 行）在复制前用 `0xFF << (8 - tail_bits)` 对最后一个字节施加掩码，因此 `msg_len_bits` 以外的位无法影响摘要。这是 hash-05 和 hash-10 所缺少的正确行为，也与附带 ICCS `README` 规定的最高有效位优先的不完整字节约定一致。
- `CryptHash()` 对 `digest_len_bits != DIGEST_BIT_LENGTH` 返回 `-1`（第 359 行），也拒绝非零长度的 NULL 消息。

### 差异 1（规范错误/歧义，实现采用合理解读）：`N = floor(l/1024)`

规范 §3.1 和算法 1 第 6 行称完整迭代块数为 `N = floor(l/1024)`。当 `l mod 1024 > 768`（n = 256）或 `> 512`（n = 512）时，这与填充规则不一致：例如 `l = 1000`、n = 256 时，规则得到 `x = 792`，故 `|M'| = 1792 = 1*1024 + 768`，*必须*吸收一个完整块，但 `floor(1000/1024) = 0`。正确计数为 `N = (l + x - |m_final|)/1024`。

实现处理正确：吸收 `floor(l/1024)` 个完整块后，当 `rem_bits > 768`（第 386 行；-768/-1024 文件第 399 行为 `> 512`）时，压缩一个额外的零填充块，然后使用全零 `m_final`。因此这是**规范缺陷**，而非实现缺陷：算法 1 无法解析这些长度的 M′，因而没有在这些长度上定义摘要。

### 差异 2（真实偏离，全部实例）：128 位计数器实际只有 64 位

`compress_one_block()` 第 271–272 行和 `finalization()` 第 310–311 行：

```c
counter[0] = 0;
counter[1] = (uint64_t)msg_bits_processed;
```

128 位 `Cnt` 的高半部固定为零。规范 §1 声称支持“最多 2^128 − 1 位”的消息，§2 将 `Cnt` 定义为 128 位计数器；因此实现将可区分消息长度限制为 2^64 − 1 位。实际中 ICCS API 仅传入 `unsigned long long msg_len_bits`，故通过受测接口无法触发此缺陷，但声明的 2^128 位能力没有实现，且计数器字 `c0` 从常量开始，而非依赖消息的值。

### 次要观察

- 无 `params.h`/`config.h`；所有常量均为单个实例 `.c` 文件中的 `enum` 和 `static const` 数组。上述参数抽查涵盖轮数、每个 Octarx 版本全部 13 个旋转常量、64 个轮常量、密钥/字布局和截断宽度。
- 对 IV 字仅验证了它们可合理视为各范围首个陈氏素数的 `frac(sqrt(p))·2^64` 值（101 → `0x0cc4a61194f81760`，149 → `0x34e0d42e61a33f99`）；其余 36 个字未重新计算。
- 未审查 §5 的不可区分性、差分和 MitM 分析；上表中的安全性数值来自规范本身。

## 2026-11-17 审查

根据给定规则重新生成了全部 40 个 IV 字和全部轮常量，均一致。结构性确认了 §5.2.2 的扩散数值。Octarx-256 的 6 轮和 Octarx-512 的 5 轮概率为 1 的路径，与 §5.2.1 中情形 1、2、4 的差分数值矛盾；已以 `hash-06-1` 提交。算法 1 的块数 `N = ⌊ℓ/1024⌋` 对最长剩余部分有误，而代码会处理填充所需的额外块。对于从 0 到 4,400 的每个位长，全部实现树均与参考实现一致。
