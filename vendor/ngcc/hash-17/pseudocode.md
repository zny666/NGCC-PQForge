# hash-17 MasterCube — 算法概述

[English](pseudocode-en.md)

该海绵哈希族的内部函数是**变换**（而非置换）：`Cube-f` 采用 ZIP 构造，将同一输入经过 `Cube-p` 轮函数的 9 轮运算与经过*逆* `Cube-p` 轮函数的 9 轮运算异或。`Cube-p` 是 **AndRX** 设计：唯一的非线性来自在 16 位单元上使用 AND + 旋转 + XOR 的 6 轮 Feistel 网络（`MAndRX`）；其余步骤（ShiftRows、MixRows、SwapRows、CrossMixs、MixColumns）均为 GF(2) 上的线性运算。AndRX 设计天然适合旋转异或和差分线性密码分析，因此下文完整给出轮函数。

规范：`hash-17-spec.pdf`（32 页，英文），第 2.1–2.3 节、算法 1–4、附录 A（测试向量）。

## 参数

| 参数 | MasterCube-512 | MasterCube-768 | MasterCube-1024 | 含义 |
|---|---|---|---|---|
| 状态 b | 1536 | 1536 | 1536 | 6 x 8 通道 x 32 位 = 12 行 x 8 单元 x 16 位 |
| 速率 r | 960 | 704 | 448 | 表 1 |
| 容量 c | 576 | 832 | 1088 | `c = d + 64`，第 3.1 节 |
| 摘要 d | 512 | 768 | 1024 | 表 1 |
| Cube-p 轮数 | 18 | 18 | 18 | 算法 3（`for i = 0..17`） |
| Cube-f 分支轮数 | 9 + 9 | 9 + 9 | 9 + 9 | 算法 4 |
| 挤出块数 | 1 | 2 | 3 | `ceil(d/r)` |
| 最大消息 | 2^64 - 1 位 | " | " | 第 2.3 节 |
| 声称的（第二）原像强度 | 512 | 768 | 1024 | 表 2（采用变换界 `2^(c-1)`） |
| 声称的碰撞强度 | 256 | 384 | 512 | 表 2 |

摘要长度：规范与构建后的参考库对比（`OBSERVED/hash-17.txt`）：

| 实例 | 规范 d | 实现 digest_bits | 实现 digest_bytes | 是否一致 |
|---|---|---|---|---|
| MasterCube-512 | 512 | 512 | 64 | 是 |
| MasterCube-768 | 768 | 768 | 96 | 是 |
| MasterCube-1024 | 1024 | 1024 | 128 | 是 |

没有 XOF 实例；`CryptHash()` 拒绝与自身长度不同的 `digest_len_bits`。

## 伪代码

状态：12 行 x 8 个 16 位单元。第 0–5 行为切片 `A0xy`，第 6–11 行为切片 `A1xy`；通道 `(x,y)` 是 32 位二元组 `(row[y][x], row[6+y][x])`。在“片”视图中，列 `x` 为 12 个单元 `v_0 .. v_11 = row[0..11][x]`。

### `MAndRX` — AndRX 层（规范第 2.1.1 节）— 唯一的非线性步骤
```
# one AndRX round on a 32-bit lane X = L ‖ R (L,R are 16-bit cells):
#    L' = ((L >>> a) AND (L >>> b)) XOR (L >>> g) XOR R
#    R' = L                                    (>>> = 16-bit rotate RIGHT)
# MAndRX = 6 such rounds with these (a,b,g), in this order:
   (0,1,8), (14,5,0), (9,12,8), (14,5,0), (0,1,8), (8,9,0)
# applied in parallel to all 48 lanes.
# Implemented in place by alternating which half plays the role of L:
#   round 1,3,5: L = A0 cell, R = A1 cell ;  round 2,4,6: swapped.
```

### `Cube-p-r(A, RC)` — 一轮 Cube-p（规范算法 1）
```
A <- CrossMixs(A)    # per column x, to (v0,v2,v4,v6,v8,v10) and (v1,v3,..,v11):
                     #   M = circulant involution
                     #   [1 1 0 0 1 0; 0 1 1 0 0 1; 1 0 1 1 0 0;
                     #    0 1 0 1 1 0; 0 0 1 0 1 1; 1 0 0 1 0 1]
A <- SwapRows(A)     # swap v6<->v7, v8<->v9, v10<->v11 (i.e. rows 6..11 pairwise)
A <- MAndRX(A)       # as above
A <- CrossMixs(A)
A <- SwapRows(A)
A <- MixColumns(A)   # per column x: (v0,v2,v4) and (v1,v3,v5) x M1;
                     #               (v6,v8,v10) and (v7,v9,v11) x M2
                     #   M1 = [0 1 1; 1 0 1; 1 1 1]   M2 = [1 0 1; 0 1 1; 1 1 1]
A <- ShiftRows(A)    # row i of A0xy rotated LEFT by i cells;
                     # row i of A1xy rotated RIGHT by i cells   (i = 0..5)
A <- MixRows(A)      # per row, to (r0,r2,r4,r6) and (r1,r3,r5,r7):
                     #   [1 1 0 1; 1 1 1 0; 0 1 1 1; 1 0 1 1]
A <- A XOR RC        # RC[i] = [0x243F^i, 0x6A88^i, 0x85A3^i, 0x08D3^i,
                     #          0x1319^i, 0x8A2E^i, 0x0370^i, 0x7344^i]
                     # XORed into the first row of A0xy only (frac(pi))
return A
```
`Cube-p-ir`（算法 2）旨在通过逆序执行步骤实现精确的逆函数。但公布的算法和提交的实现都不满足这一恒等关系：`MixColumns` 在两个切片上整体并非对合，而且实现在已经逆转非线性调用后仍保留额外的切片交换。参见 `hash-17-2`。

### `Cube-f(A)` — ZIP 变换（规范算法 4）
```
A' <- A
for i = 0..8:   A  <- Cube-p-r (A , RC[i])       # forward branch, RC[0..8]
for i = 8..0:   A' <- Cube-p-ir(A', RC[i+9])     # inverse branch, RC[17..9]
return A XOR A'
```
（规范算法 4 为逆分支写的是 `RC[i]`，i = 0..8 按升序排列，参见差异章节；上面的代码行对应参考代码与规范自身测试向量的行为。）

### Hash(M, |M|)（规范第 2.3 节，图 1）
```
S <- 0^1536
Mpad = pad10*1(M, r)                # Definition 1, Keccak multi-rate padding
for each r-bit block B of Mpad:
    S[0..r-1] ^= B ;  S <- Cube-f(S)
Z <- ""
repeat ceil(d/r) times:
    Z <- Z ‖ S[0..r-1] ;  S <- Cube-f(S)
return first d bits of Z
```
可变摘要长度完全通过 `ceil(d/r)` 次海绵挤出迭代及截断处理；**没有**输出长度域分离，各实例的 IV 也相同。三个实例仅通过不同的速率（960 / 704 / 448）分离；这些速率确实不同，因此一个摘要并非另一个摘要的截断。

## 实现与规范对比

已检查：`src/MasterCube-{512,768,1024}/MasterCube-*.c`（它们*仅*在 `digest_bits` 和 `block_bits` 上不同）、`mastercube.h`（填充与分派）以及 `CryptHash_AlgorithmInstance.c`。

已验证的一致之处（均逐层与规范正文核对）：

- **轮数：** `N_ROUNDS = 18` 对应算法 3；`zip_prf` 执行 `_core(state, 9)` 和 `_core_inverse(copy, 9)`，对应算法 4 的 9 + 9。
- **MAndRX：** `MAndRXs(l, r, a, b, g)` 计算 `r = (ror16(x,a) & ror16(x,b)) ^ ror16(x,g) ^ y`，六次调用采用 `(0,1,8) (14,5,0) (9,12,8) (14,5,0) (0,1,8) (8,9,0)`，与第 2.1.1 节完全一致，包括向**右**旋转的方向。
- **CrossMixs / MixColumns / MixRows / ShiftRows / SwapRows：** 我展开了各步骤并与规范矩阵比对；`M_CrossMixs`、`M1`、`M2` 和 `M_MixRows` 均精确复现，ShiftRows 按行索引将 `A0xy` 向左旋转、`A1xy` 向右旋转。
- **速率与容量：** `block_bits` = 960 / 704 / 448，隐含容量为 576 / 832 / 1088，与表 1 完全一致。
- **轮常量：** `AddConstant` 中的 16 字节是 frac(pi)（`243F6A8885A308D3 13198A2E03707344`），`c_16[j] ^ rn` 实现 `RC[i] = base_j ^ i`；依照第 2.1.4 节，仅修改 `A0xy` 的第 0 行。（字节数组通过 `uint16_t*` 强制转换读取，因此八个单元的顺序与规范书写顺序相反；由于规范自身的测试向量可以复现，这是规范的单元索引约定，而非错误。）
- **端到端：** 我在临时目录中独立编译了三个参考文件（没有构建或运行提交目录中的内容），并**逐字节复现附录 A 的全部六个测试向量**（512/768/1024 x 16 位和 256 位消息）。因此，实现符合设计者意图。

### 差异 1 — **(a) 实际缺陷：错误的 `pad10*1` 导致平凡碰撞**

`mastercube.h` 中的 `pad10star1()` 在偏移 `|M| mod r` 写入起始 `1` 位，随后无条件将 `0x01` 或入**同一块的最后一个字节**。当 `|M| mod r == r-1` 时只剩一个空闲位，两个填充 `1` 位因此落在*同一*位置，且不会生成第二块。规范定义 1（Keccak 多速率填充）要求 `1 ‖ 0* ‖ 1`，即至少两个填充位；当 `|M| mod r == r-1` 时，这必然要求**额外一块**。

结果：长度为 `L`、满足 `L mod r == r-1` 且最后一位为 `1` 的消息，与删除最后一位后的消息（`L-1`，满足 `L-1 mod r == r-2`）具有**完全相同**的哈希。已在全部三个实例上通过实验验证（临时构建，参考源代码未修改）：

| 实例 | r | 碰撞长度 | 结果 |
|---|---|---|---|
| MasterCube-512 | 960 | 959 与 958 | 相同的 512 位摘要 |
| MasterCube-768 | 704 | 703 与 702 | 相同的 768 位摘要 |
| MasterCube-1024 | 448 | 447 与 446 | 相同的 1024 位摘要 |

对于 MasterCube-512，两种长度都得到 `A5A7639CC666A9DE…9DF3FF85`。这是规范定义的面向位函数的真实碰撞（消息为位串，两输入是不同位串），发现它的工作量为**零**。该问题还存在于每个块边界，即任意 `L ≡ r-1 (mod r)`。对于这一稀疏但易于触发的输入类别，它直接违背表 2 声称的 256/384/512 位抗碰撞强度。修复需采用规范自身的规则：剩余不足 2 位时，再输出一个完整填充块。

### 差异 2 — **(b) 规范正文错误：算法 4 的逆分支常量**

规范算法 4 第 7 行写为 `A' <- Cube-p-ir(A', RC[i])`，`i = 0..8` 按升序迭代。参考实现（`_core_inverse`）按**降序**迭代 `i = 8..0`，使用 `AddConstant(state, i + 9)`，即 `RC[17] … RC[9]`，这是 18 轮 `Cube-p` 的*后*半部分常量，也是 ZIP 构造 `Cube-p_{0..8}(A) XOR Cube-p_{9..17}^{-1}(A)` 实际所需的常量。代码甚至带有注释 `// for 18 rounds mcube`。

我构建了两种变体，并对规范自身的测试输入计算哈希：

| 变体 | MasterCube-512("5D9B", 16 位) |
|---|---|
| 参考代码（RC[17..9]，降序） | `C6ADAAFA…336B3FF7` — **符合附录 A** |
| 严格按文字实现规范算法 4（RC[0..8]，升序） | `A0EE2439…22F59A5E` |
| 降序但使用 `RC[0..8]` | `7AFEA540…B304EDD6` |

因此，印刷版本的算法 4 无法生成规范自身的测试向量。实现正确而伪代码错误；规范需要明确说明逆分支的常量调度。此外，硬编码的 `+ 9` 仅在 `N_ROUNDS = 18` 时正确，修改轮数会悄然破坏常量调度。

### 其他观察（并非偏离规范）

- **可移植性与构建脆弱性。** 整个参考文件位于 `#if (!defined __AVX512F__ …) && !defined(__AVX2__) && !defined(__SSE4_2__)` 内；使用 `-msse4.2`、`-mavx2` 或 `-march=native` 编译时，`MasterCube*_plain` 退化为 `return 1`，而 `mastercube.h` 将公开名称重定向至 Reference_Implementation 目录中不存在的 `MasterCube512_sse` / `_avx2` / `_avx512_256`，从而构建失败。NGCC 构建使用普通编译选项，因此 KAT 通过。
- **字节序与对齐。** 消息块通过 `((uint16_t *)(message + …))[k]` 吸收（未对齐且依赖小端序），轮常量通过 `(uint16_t *)c` 读取。因此，该实现仅在小端机器上生成规范摘要，未对齐的 16 位加载在 C 中形式上属于未定义行为。
- `_sponge_squeeze_helper` 将 `n_m128_per_iter` 个 16 字节单元复制到 `buffer[i][96]`；对于 768 实例，复制 96 字节（恰好等于缓冲区大小），其中仅使用 88 字节（实际速率）。没有溢出，但越过速率额外读取的 16 字节属于容量位；这些位被丢弃，因而未泄漏，不过只需一个常量发生变化就可能泄漏容量。
- 未验证：针对 `MAndRX`/`Cube-p` 的旋转异或、差分线性或代数分析，以及第 3.1 节基于变换的海绵界 `2^(c-1)`；表 2 的原像强度声明依赖该界。
