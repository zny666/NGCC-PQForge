# hash-24 QuantaSylva Hash (QSH) — 算法概述

[English](pseudocode-en.md)

QSH 是 **BLAKE3 风格的二叉树哈希**，节点函数为类似 JH 的压缩函数 `F_{3,w}`，基于 **ChaCha Bahru**，一种将 ChaCha 的 4×4 列/对角节奏扩展到 w 位字的 4×4×4 立方体的 ARX 置换。消息经填充后分成 m 位块，再分组为 16 块的*消息段*独立计算哈希（并行性来源），消息段链值通过 `PARENT` 节点二叉树合并；四个域分离标志（CHUNK_START / CHUNK_END / PARENT / ROOT）标记每次压缩调用。

规范：`hash-24-spec.pdf`（44 页），§2（参数/标志）、§3（置换）、§4（压缩）、§5（模式）、§7.1–7.2（声明）。

## 参数

| 参数 | QSH-512 | QSH-768 | QSH-1024 | 含义 |
|---|---|---|---|---|
| 字宽 w | 32 | 64 | 64 | 位 |
| d | 3 | 3 | 3 | 立方体维度，4³ = 64 字 |
| 状态 h | 2048 | 4096 | 4096 | 位 = 4^d · w |
| 每状态字数 u | 64 | 64 | 64 | 4^d |
| 消息块 m | 1024 | 2048 | 2048 | 位 = h/2 |
| 每块字数 v | 32 | 32 | 32 | u/2 |
| 链值 m/2 | 512 | 1024 | 1024 | 位（16 字） |
| 摘要 n | 512 | 768 | 1024 | 位 |
| 完整轮数 n_r | 9 | 18 | 18 | `n_r = d·(3w/32)`，§3.4 |
| + 最后仅含列操作的层 | 1 | 1 | 1 | `R*_{d,w}`（算法 2 第 5 行） |
| **轮数，规范表 3** | **10** | **19** | **19** | 将最后列层计入 |
| 每完整轮 G 调用数 | 48 | 48 | 48 | 3 遍 × 16 |
| σ = (σ1..σ4) | (1,15,0,8) | (1,31,0,16) | (1,31,0,16) | `(1, w/2−1, 0, w/4)` |
| τ = (τ1..τ4) | (16,12,8,7) | (32,28,16,15) | (32,28,16,15) | `(w/2, w/2−4, w/4, w/4−1)` |
| 每消息段块数 ρ | 16 | 16 | 16 | §2.2 |
| IV 常量 H⁽⁻¹⁾₀ | 17 | 1 | 7 | §5.3 — 768 与 1024 间唯一按变体变化的分离量 |
| 碰撞（经典） | 256 | 384 | 512 | 位，规范表 5 |
| （第二）原像（经典） | 512 | 768 | 1024 | 位 |
| 碰撞（量子） | 512/3 | 256 | 1024/3 | 位 |
| （第二）原像（量子） | 256 | 384 | 512 | 位 |

**没有速率/容量**，QSH 不是海绵。类似的量为 h 位压缩函数状态与 m/2 位链值：§7.2.2 引用完整状态的 JH 界，碰撞为 Θ(2^{h/2})、原像为 Θ(2^h)，并指出 h = 4n（512、1024）或 h = (16/3)n（768）。

大小（字节）：规范与构建后的参考库对比：

| 实例 | 规范摘要 | 实现摘要（OBSERVED） | 是否一致 |
|---|---|---|---|
| QSH-512 | 64 | digest_bits=512, digest_bytes=64 | 是 |
| QSH-768 | 96 | digest_bits=768, digest_bytes=96 | 是 |
| QSH-1024 | 128 | digest_bits=1024, digest_bytes=128 | 是 |

## 伪代码

### 填充（§5.1）与解析（§5.2）
```
Pad(M, m):   # l = |M|
    return M || 1 || 0^{2m - 129 - (l mod m)} || <l>_128        # length LITTLE-endian
    # |padded| = l + 2m - (l mod m), always a multiple of m and >= l + m + 1

N  = |padded| / m                      # m-bit blocks M^(1)..M^(N)
Pi = ceil(N / rho)                     # rho = 16 blocks per chunk
C^(t) = M^((t-1)rho+1) || .. ;  the last chunk may be short but is never empty
```

### F_{3,w} — 压缩（算法 3，§4）
```
F(H, M, flag):                          # H: u words, M: v words, flag: one word
    for j = 0..v-1:
        S_j     = H_j
        S_{v+j} = H_{v+j} + M_j  (mod 2^w)      # first message injection
    S_0 = S_0 XOR flag                          # domain separation (Remark 1)
    S   = E_{3,w}(S)                            # ChaCha Bahru
    for j = 0..v-1:
        H'_j     = S_j + M_j  (mod 2^w)         # second (feed-forward) injection
        H'_{v+j} = S_{v+j}
    return H'
```
标志（§2.3，表 2）：`CHUNK_START = 1, CHUNK_END = 2, PARENT = 4, ROOT = 8`，通过按位或合并；没有适用角色的调用使用 `flag = 0`。

### E_{3,w} — ChaCha Bahru（算法 2，§3.4）
```
E(S):
    A = S as 64 w-bit words, cube index i = 16*x0 + x1 + 4*x2   (d = 3, §3.3)
    repeat n_r times:  A = R_{3,w}(A)
    A = column-only layer:  G along axis 0
    return A
```

### R_{3,w} — 轮函数（算法 1，§3.3），三遍各 16 次 G
```
R(A):
    G along axis x0                                        # "columns"
    P16 on (x0,x1)-planes ; G along axis x0 ; P16^-1       # "diagonals" of (x0,x1)
    P16 on (x1,x2)-planes ; G along axis x1 ; P16^-1       # "diagonals" of (x1,x2)

P16 : a'_{i,j} = a_{i,(j+i) mod 4}      # row i cyclically left-shifted by i (§3.2)
```

### G — 四元组变换（§3.1）
```
G(a,b,c,d):
    a = a + (b <<< s1);   d = (d XOR a) <<< t1
    c = c + (d <<< s2);   b = (b XOR c) <<< t2
    a = a + (b <<< s3);   d = (d XOR a) <<< t3
    c = c + (d <<< s4);   b = (b XOR c) <<< t4
    # (s1..s4) = (1, w/2-1, 0, w/4);  (t1..t4) = (w/2, w/2-4, w/4, w/4-1)
```
与 ChaCha 四分之一轮的区别是加数经过旋转（`a += b <<< s_i` 而非 `a += b`）；§3.1/§7.3.3 称这消除了原四分之一轮的三个概率为一的差分模式。

### 树模式与不可区分性（§5.3–§5.4、§7.2.1）
```
H^(-1) = (iv0, 0, 0, ..., 0)                 # iv0 = 17 / 1 / 7 per variant
H^(0)  = F(H^(-1), 0^m, flag = 0)            # precomputed, reused everywhere

# leaf: chunk C^(t) with L blocks (L = rho except possibly the last chunk)
ChunkCV(C, is_only_chunk):
    H = H^(0)
    for i = 1..L:
        flag = 0
        if i == 1: flag |= CHUNK_START
        if i == L: flag |= CHUNK_END
        if i == L and is_only_chunk: flag |= ROOT
        H = F(H, M^(i), flag)
    return trunc_{m/2}(H)                    # first 16 words

# internal node
Parent(cvL, cvR, is_root):
    flag = PARENT | (is_root ? ROOT : 0)
    return trunc_{m/2}( F(H^(0), cvL || cvR, flag) )

# tree shape (§5.4): left subtree is a COMPLETE binary tree whose chunk count is
# a power of two, and is >= the right subtree's chunk count.
#   Pi == 1  ->  cv_root = ChunkCV(C^(1), is_only_chunk = true)
#   Pi >= 2  ->  cv_root = topmost Parent(..., is_root = true)

Digest = trunc_n(cv_root)                    # words serialised LITTLE-endian
```
不可区分性依赖 §7.2.1 引用 [21,27,19,28] 的可靠树哈希结果：每次压缩调用以标志标记，叶子（`CHUNK_START`/`CHUNK_END`）与内部节点（`PARENT`）分离，根通过 `ROOT` 分离，树形是 Π 的确定性函数，由填充中的 128 位长度字段确定。注意，不同于 BLAKE3，**叶子压缩不混入消息段计数器**；树的可解码性来自固定消息段大小 ρ = 16 与长度编码，而非显式索引。

### 可变摘要长度
仅有 n ∈ {512, 768, 1024}。QSH-512 和 QSH-1024 输出完整根链值（n = m/2）；**QSH-768 将** 1024 位根 CV **截断**至 768 位。QSH-768 与 QSH-1024 的所有其他参数相同（w = 64、m = 2048、n_r = 18），所以防止 QSH-768 摘要成为 QSH-1024 的 768 位前缀的唯一因素是不同的 IV 常量 `H^(-1)_0`（1 与 7）。规范与代码均包含这一分离。没有 XOF 模式。

## 实现与规范对比

已检查：`src/QSH-{512,768,1024}/CryptHash_AlgorithmInstance.c`，三个文件**逐字节相同**（md5 `f2171d23…`），仅 `.h`（`ALGORITHM_INSTANCE`、`DIGEST_BIT_LENGTH`）不同。`drng.c` 是未修改的官方 DRNG。非标准目录布局：`QSH/Implementations/03_Implementations/1_Reference_Implementation`，向量位于 `QSH/Test_Vectors/04_TestVectors`；不构建 `3_Additional_Implementation`。全部 3 个实例通过 KAT。

已验证：

- **轮数。** `select_params()` 在 w = 32 时设置 `rounds = 9`，w = 64 时设为 `18`；`E3()` 执行 `rounds` 个完整 `R3` 轮，**再加**最后仅含列操作的 `G_along(s, 0, P)` 层。这精确实现算法 2（`n_r = d·(3w/32)` = 9 / 18，然后执行 `R*_{d,w}`）。规范**表 3 的“轮数 10 / 19”将最后仅含列操作的一遍计作一轮**；我专门核对了这一点，因为单看 `rounds = 9` 与表中的 10，似乎少轮。实际没有：9 + 1 = 10，18 + 1 = 19。表 3 写为 `n_r + 1` 会更清楚。
- **立方体索引。** `idx(x0,x1,x2) = 16*x0 + 4*x2 + x1` 在 d = 3 时复现 §3.3 的 `i = x0·4^{d-1} + Σ_{j≥1} x_j·4^{j-1}`（= 16x0 + x1 + 4x2），核对通过。
- **轮函数。** `R3()` 正是算法 1 在 d = 3 时的三遍：沿轴 0 执行 G；在 (x0,x1) 平面执行 P16 / G-axis-0 / P16⁻¹；在 (x1,x2) 平面执行 P16 / G-axis-1 / P16⁻¹，核对通过。
- **P16。** `src = (c + r) % 4` 得到 `a'_{r,c} = a_{r,(c+r) mod 4}`，符合 §3.2，逆运算为 `(c + 4 - r) % 4`，核对通过。
- **G 常量。** `s1=1, s2=w/2-1, s3=0, s4=w/4; t1=w/2, t2=w/2-4, t3=w/4,
  t4=w/4-1` 符合 §3.1，w=32 时得到 (1,15,0,8)/(16,12,8,7)，w=64 时得到 (1,31,0,16)/(32,28,16,15)，与图 1 一致。`rotl()` 特别处理 `r == 0`，因此 σ3 = 0 的旋转不是 UB。
- **压缩。** `F3()` 与算法 3 逐行一致，包括两次模加注入与 `S[0] ^= flag`，核对通过。
- **标志。** `1, 2, 4, 8` = `2^0..2^3`，符合表 2；消息段循环与 `tree()` 的标志逻辑符合算法 4 和 5。
- **填充。** `tot_bits = L + 2m - (L % m)` 正是 §5.1 的 `l + 1 + (2m − 129 − (l mod m)) + 128`。`padded_byte()` 在经过掩码处理的不完整字节后以 MSB 优先方式放置 `1` 位，并将长度作为 128 位小端字段写入最后 16 字节；高 64 位硬编码为零，对任何可由 `unsigned long long` 表示的 `msg_len_bits` 都正确。`1` 位绝不与长度字段重叠，因为填充始终 ≥ m + 1 ≥ 1025 位。
- **IV。** 512 / 768 / 1024 对应 `iv0 = 17 / 1 / 7`，符合 §5.3；`H^(0) = F(H^(-1), 0^m, flag = 0)`，核对通过。
- **树形。** `largest_pow2_lt(n)` 返回**严格**小于 n 的最大二次幂（n=2→1、3→2、4→2、5→4、8→4），因此左子树始终为消息段数是二次幂的完整二叉树，且从不小于右子树；§5.4 两条规则均成立。
- **截断与输出编码。** 消息段与父节点 CV 取前 `V/2 = 16` 个字 = m/2 位；摘要按小端序序列化根 CV，达到 `n/8` 字节时停止，因此实现了 QSH-768 将 1024 位 CV 截断到 768 位的操作，符合 §5.4。

差异与备注：

- **(b) 规范备注 1（§4）自相矛盾。** 正文称“标志通过 `S_0^{(i-1)} = S_0^{(i-1)} ⊕
  flag` 混入状态的**最后一个字**”；“最后一个字”与公式 `S_0` 矛盾，算法 3 第 5 行也写为 `S_0`。实现使用 `S[0]`（`CryptHash_AlgorithmInstance.c:155`），遵循公式与算法 3。仅英文措辞错误，但严格按正文理解的实现者会将标志异或到 `S_63`，得到不同函数。
- **(b) 规范表 3 的轮数与 §3.4 的 `n_r`**：见上文；两者相差最后仅含列操作的层，规范未说明。
- **(b) §7.2.1 笔误：** “采用理想压缩函数实例化时，它仍与随机预言机**可区分**”，显然应为“不可区分”。印刷句子声称的是预期结论的反面。
- **(c) 有意的低效，而非偏差：** `tree()` 在每个父节点重新计算 `initial_state(H0, P)`，即一次完整 `E_{3,w}` 求值，尽管 §5.3 称 `H^(0)`“计算一次并复用”。输出相同，只是每个内部节点额外耗费一次置换。
- **(a) 轻微健壮性问题：** `malloc((size_t)Pi * half * sizeof(uint64_t))` 未检查乘法溢出（仅影响极端长消息）；`tree()` 递归深度为 ⌈log2 Π⌉，因此栈深度没有问题。
- **未发现轮数不足、填充偏差、缺失域分离，或规范要求变化却被硬编码的常量**：按变体设置的 IV 常量 17/1/7、字宽与轮数，以及全部四个标志均存在且正确。

覆盖范围：未尝试独立对 ChaCha Bahru 执行差分/线性/旋转分析；已阅读 §7.3 的轨迹界和 §7.2 的 JH 风格界，但未重新推导。树模式不可区分性声明仅做了结构检查（标志分离 + 长度确定树形），未与引用文献的正式可靠树哈希条件核对。
