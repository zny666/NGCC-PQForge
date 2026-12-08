# hash-19 MoFang — 算法概述

[English](pseudocode-en.md)

基于分组密码的哈希族（不是海绵）。原语为 **MoFang-BC**，一种 576 位分组密码（3 x 3 的 64 位字数组，执行 16 轮 S-box / MixColumn / ShiftRow / AddRoundKey），以消息块为密钥（k = 2n = 1152 位，倍长模式下为 3n = 1728）。MoFang-256/512 使用 **Davies–Meyer + MDP**（在最后一块前对链值施加置换的 Merkle–Damgård）。MoFang-768/1024 使用 **MDPH**，即 Hirose 双分组长度构造 + MDP。两个 XOF 通过迭代带置换的压缩函数（“MDMP”）扩展 MDP 尾部。

规范：`hash-19-spec.pdf`（36 页，英文），第 2.2–2.8 节、算法 1–6、表 1–8。

## 参数

| 参数 | -256 | -512 | -768 | -1024 | -256-XOF | -768-XOF | 含义 |
|---|---|---|---|---|---|---|---|
| 模式 | DM+MDP | DM+MDP | MDPH | MDPH | DM+MDP | MDPH | 表 1 |
| 分组密码 n | 576 | 576 | 576 | 576 | 576 | 576 | MoFang-BC 状态 |
| 链状态 | 576 (n) | 576 (n) | 1152 (2n) | 1152 (2n) | 576 (n) | 1152 (2n) | 表 1 |
| 消息块 | 1152 | 1152 | 1152 | 1152 | 1152 | 1152 | = 密钥大小，算法 5/6 |
| 轮数 r | 16 | 16 | 16 | 16 | 16 | 16 | 表 1 |
| 摘要 h | 256 | 512 | 768 | 1024 | 任意 ℓ | 任意 ℓ | 表 1 |
| 域值（IV 低 4 位） | 0101 | 0110 | 1010 | 1011 | 0111 | 1111 | 表 7 |
| MDP 置换 π | ⊕1 | ⊕1 | ⊕2（作用于 L） | ⊕2（作用于 L） | ⊕1 | ⊕2（作用于 L） | 算法 5 第 11 行 / 算法 6 第 15 行 |
| 声称的碰撞强度 | 128 | 256 | 384 | 512 | min(128, ℓ/2) | min(384, ℓ/2) | 表 8 |
| 声称的原像强度 | 256 | 512 | 768 | 1024 | min(256, ℓ) | min(768, ℓ) | 表 8 |
| 声称的第二原像强度 | 256 | 512 | 768 | 1024 | min(256, ℓ) | min(768, ℓ) | 表 8 |

摘要长度：规范与构建后的参考库对比（`OBSERVED/hash-19.txt`）：

| 实例 | ALGORITHM_INSTANCE | 规范 h/ℓ | 实现 digest_bits | 实现 digest_bytes | 是否一致 |
|---|---|---|---|---|---|
| MoFang-256 | MoFang_256 | 256 | 256 | 32 | 是 |
| MoFang-512 | MoFang_512 | 512 | 512 | 64 | 是 |
| MoFang-768 | MoFang_768 | 768 | 768 | 96 | 是 |
| MoFang-1024 | MoFang_1024 | 1024 | 1024 | 128 | 是 |
| MoFang-256-XOF | MoFang_256_XOF | 任意 | 256 | 32 | 是（仅一块） |
| MoFang-768-XOF | MoFang_768_XOF | 任意 | 768 | 96 | 是（仅一块） |

与 hash-18 / hash-20 不同，hash-19 Makefile 按头文件中的 `DIGEST_BIT_LENGTH` 为每个 XOF 构建**一个**库，即恰好一个输出块。因此，任何 KAT 都没有执行多块挤出路径，参见差异 3。

## 伪代码

### MoFang-BC（规范算法 1），状态 `I[y][x]` 由 64 位字组成，16 轮
```
K = message block (2 or 3 sub-blocks of 576 bits)
A = I XOR (XOR of all K sub-blocks)                      # whitening
for i = 0..15:
    K  = KeyExp(K, i)
    A  = SBox(A)         # 3-bit S-box down each column, i.e. per row-triple:
                         #   y0 = (x1 & x2) ^ x0
                         #   y1 = (y0 & x2) ^ x1          <- sequential, see Disc. 1
                         #   y2 = (y0 | y1) ^ x2
    A  = MDS(A)          # M = [[3,2,2],[2,3,2],[2,2,3]] over GF(2^3):
                         #   t = S0^S1^S2 ; t = MUL(t) ; S_j ^= t  for j = 0,1,2
                         #   MUL(x0,x1,x2) = (x2, x0^x2, x1)
    A  = ShiftRow(A, i)  # rotate each word by rho[i mod 2][y][x], Table 3
    A  = A XOR (XOR of all K sub-blocks)
return A

KeyExp(K, i):   # per sub-block: S-box on the FIRST ROW only, then a word
                # transposition (Table 5), then a per-word rotation (Table 6);
                # finally  K_last[0][0] ^= RC[i]     (RC = hex digits of pi)
```

### MoFang-256 / -512 / -256-XOF（规范算法 5）
```
I = 0^572 ‖ domain4              # domain4 = 0101 / 0110 / 0111
M_1..M_s = M ‖ 1 ‖ 0*            # blocks of 1152 bits
for i = 1..s-1:  I = CF(I, M_i)
I = CF(I XOR 1, M_s)             # MDP permutation before the LAST block
CF(h, M)  =  MoFang-BC_M(h) XOR h                        # Davies-Meyer
          # (b) Sect. 2.3.1 (p. 5) writes BC-DM as BC_h(m) XOR m (MMO); Algorithm 5,
          # Sect. 2.4.4 and Sect. 6.1 key the cipher with the message, as here
T = MSB_min(ℓ,256 or 512)(I)
# XOF extension (ℓ > 256):
for i = 1..floor(ℓ/256):
    I = CF(I XOR 1, 0)           # SPEC: the message block is ALL ZERO
    T = T ‖ MSB_t(I)
return T
```

### MoFang-768 / -1024 / -768-XOF（规范算法 6，Hirose DBL + MDP）
```
L = 0^572 ‖ domain4              # 1010 / 1011 / 1111 ;  R = 0^576
M_1..M_s = M ‖ 1 ‖ 0*            # 1152-bit blocks
CF(L, R, M):
    T  = R ‖ M                                  # 1728-bit key
    L' = MoFang-BC_T(L)     XOR L
    R' = MoFang-BC_T(L ^ 1) XOR L XOR 1         # Hirose constant c = 1
    return (L', R')
for i = 1..s-1:  (L,R) = CF(L, R, M_i)
(L,R) = CF(L XOR 2, R, M_s)      # MDP permutation, applied to L
T = MSB_{ℓ/2}(L) ‖ MSB_{ℓ/2}(R)
# XOF extension (ℓ > 768):
for i = 1..floor(ℓ/768):
    (L,R) = CF(L XOR 2, R, 0)
    T = T ‖ MSB_t(L) ‖ MSB_t(R)
return T
```
可变摘要长度通过截断与额外的 `CF(· XOR π, 0)` 迭代获得；**实例分离仅依赖 IV 中的 4 位域值**。

## 实现与规范对比

已检查：全部六个 `src/MoFang-*/CryptHash_AlgorithmInstance.c`（各自独立完整；每个文件重复包含密码源代码）。

已验证的一致项：

- **轮数：** 全部六个文件中的 `#define ROUND 16` 对应表 1，没有减轮。
- **密码结构：** `encrypt1` 与规范算法 1 逐步一致（先执行白化 `I ⊕ K`，再执行 `KeyExp; SBox; MDS; ShiftRow; AddRoundKey`），轮密钥为所有密钥子块的异或，符合第 2.4.4 节要求。
- **MixColumn：** `mul_row`/`MixColumns` 精确复现规范算法 2（`MUL` LFSR 以及针对 `M = [[3,2,2],[2,3,2],[2,2,3]]` 的 `t = S0^S1^S2` 技巧）。
- **ShiftRow：** 在数组约定 `code[y][x]` 下，`rhoy0` / `rhoy1` 对两种轮奇偶性的全部 18 个常量均符合规范表 3（这也是规范自身“按行将字填入状态，(0,0),(1,0),(2,0),(0,1)…”的顺序，与消息加载循环使用的约定相同）。
- **密钥扩展：** 相对于算法 3 和 4，块转置被交换（差异 6）；`rhok[0]` / `rhok[1]` 的全部 18 项符合规范表 6；仅对第一行应用 S 盒；`key1[0][0] ^= ct[round]` 对应“轮常量与最后一块第一个字的最后一个字节异或”，`ct[0..15] = 0x24,0x3F,…,0x44` 符合表 4。
- **填充：** `0x80` 后补零至 **1152** 位的倍数，始终至少增加一位，对应算法 5 和 6 的 `M ‖ 1 ‖ 0*`。
- **MDP：** `if (t == blocks-1) state[2][2] ^= 1`（DM）和 `in_g[2][2] ^= 2`（DBL）仅在最后一块前对链值应用置换。
- **Hirose DBL：** `MoFang_BC_2_DBL` 以 `in_h ‖ m0 ‖ m1` 为密钥计算 `out_g = E(in_g) ^ in_g` 和 `out_h = E(in_g ^ 1) ^ in_g ^ 1`，对应规范算法 6 第 2-4 行，`c = 1`。
- **域值：** 全部六个实例的 `state[2][2] = 5 / 6 / 7` 和 `in_g[2][2] = 10 / 11 / 15` 均符合规范表 7（`0101 / 0110 / 0111 / 1010 / 1011 / 1111`）。
- **输出：** 按规范字顺序（`state[0][0], state[0][1], state[0][2], state[1][0], …`）对链值进行 MSB 截断；DBL 实例为 `MSB_{ℓ/2}(L) ‖ MSB_{ℓ/2}(R)`。

### 差异 1 — **(b) 规范缺陷：第 2.4.1 节的 S 盒公式错误（甚至不是置换）**

第 2.4.1 节使用*原始*输入定义 `y0 = (x1 & x2) ^ x0 ;  y1 = (x2 & x0) ^ x1 ;  y2 = (x0 | x1) ^ x2`。计算该映射得到 `S(6) = 3` 和 `S(7) = 0`，与规范自身的查找**表 2** 矛盾（`S = [0,5,6,7,4,3,1,2]`，因此 `S(6) = 1`、`S(7) = 2`）；更严重的是，公式将 0 和 7 都映射为 0，所以**不是双射**，根本不能作为分组密码 S 盒。

实现（`Sbox()`）使用*顺序*形式 `y0 = (x1&x2)^x0 ; y1 = (y0&x2)^x1 ; y2 = (y0|y1)^x2`；我验证其在全部 8 个输入上复现表 2。因此代码正确，第 2.4.1 节的代数定义需要修正（这是 SEA S 盒，确实采用顺序定义）。

第 6.2.2 节（第 25 页）还称 x0 为最高有效位。表 2 和代码将 x0 视为最低有效位；按 MSB 理解，公式和代码都不能得到表 2。代码中的 S 盒满足第 6.2.2 节声明的所有性质（双射、差分均匀度 2、线性度 4、次数 2）。

### 差异 2 — **(a) 实际弱点：域值在 MDP 置换下不封闭，违背规范自身要求**

第 2.6 节写道：*“域编码应与 MDP 构造中的最后一次置换不同，以免失去其功能。”* 对 DM 实例，π = ⊕0001，域集合为 {0101, 0110, 0111}：

```
0110 (MoFang-512)     XOR 1 = 0111 (MoFang-256-XOF's IV domain)
0111 (MoFang-256-XOF) XOR 1 = 0110 (MoFang-512's IV domain)
```
因此，MoFang-512 的*最后一块*域与 MoFang-256-XOF 的*初始*域逐位相同，反之亦然（IV 除这四位外均为零，因此两个 576 位值完全一致）。具体而言，对任意单块消息 `M`：

```
MoFang-512(M)          = MSB_512( CF(IV_0111, M) )
MoFang-256-XOF's h_1 on any message starting with M = CF(IV_0111, M)
```
即 MoFang-512 摘要向攻击者提供 MoFang-256-XOF 内部链状态 576 位中的 512 位（唯一缺少的字是 `state[2][2]`，恰好保存域位），反过来 MoFang-256-XOF 输出也暴露 MoFang-512 的第一个链值。这正是规范警告的“失去其功能”，在两个实例用于相关输入的场景下，会破坏 MDP 的长度扩展防护。DBL 三元集合 {1010, 1011, 1111} 经 π = ⊕0010 映射至 {1000, 1001, 1101}，与域集合不相交，因此这一半没有问题。修复方式是选择 ⊕1 映像位于域集合外的 DM 域值。

### 差异 3 — **(a) MoFang-256-XOF 挤出时使用最后一个消息块而非零块**

规范算法 5 第 16 行为 `I ← CF(I ⊕ 1^n, 0)`，即使用**零**消息块；第 2.8 节/第 3 节的 MDMP 安全证明明确依赖“迭代使用零（无）输入”。MoFang-256-XOF 实现却复用 `K`，其中仍保存吸收循环的**最后一个消息块**：

```
for (i = 0; i < output_blocks; i++)
    if (i != 0) { state[2][2] ^= 1; MoFang_BC_1_DM(state, K); }   /* K = M_s, not 0 */
```
MoFang-768-XOF 在挤出循环前执行 `memset(in_m, 0, …)`，这一点正确。两个 XOF 库都恰好按一个输出块构建（`DIGEST_BIT_LENGTH` = 256 / 768 ⇒ `output_blocks == 1`），因此错误分支在随附库中不可达，也未被 KAT 测试；任意 ℓ > 256 时该分支开始执行。

### 差异 4 — **(a) MoFang-768-XOF 在挤出时将 MDP 置换施加到错误分支**

规范算法 6 第 20 行为 `(L,R) ← CF(L ⊕ 2^n, R, 0)`，置换作用于 **L**。代码将其施加到 `in_h`，即 **R**：

```
if (i != 0) { in_h[2][2] ^= 2; MoFang_BC_2_DBL(in_g, in_h, in_m, out_g, out_h); }
```
（吸收阶段正确使用 `in_g[2][2] ^= 2`。）可达性限制与差异 3 相同：ℓ = 768 时不可达，ℓ > 768 时执行。

### 差异 5 — **(b) 规范内部不一致：填充块大小**

第 2.5 节称“消息 M 填充至 **576** 位的倍数”，但算法 5 第 8 行和算法 6 第 12 行都称块 `M_i` 为 **1152** 位（这是正确的，因为消息块*就是*密码密钥，`k = 2n`）。实现使用 1152。第 2.5 节应改为 1152。

### 差异 6 — **(a) 密钥扩展转置被交换（记录为 hash-19-4）**

在图 5 的坐标中（字 (x, y) = `key[y][x]`，这是表 3 和 6 所需的约定），`MessageExpansion1` 第 138 行计算 C[x,y] = B[x+2y, x]，这是算法 3 第 18 行的第二块公式；第 150 行计算 C[x,y] = B[y, 2x+y]，即第 7 行的第一块公式。MoFang-768 和 -1024 的全部三个块都被交换（算法 4 第 4、12 和 23 行）。根据读取方向不同，表 5 可符合任一种分配。印刷公式在 MoFang-256 和 -768 上复现 4,097 个 KAT_2_12 向量中的 0 个。两种映射都交换字 5 和 7，因此不影响差异 2 的分析。

### 其他观察

- **未定义行为：零旋转。** `rotl(x, 0)` 计算 `x >> 64`，在 C 中属于 UB。四个表项为 0（`rhoy0[0][0]`、`rhoy1[0][0]`、`rhok[0][1][1]`、`rhok[1][2][0]`），因此每次调用的每一轮都会触发。它在 x86-64 上恰好得到正确答案（硬件将移位数对 64 取模），所以 KAT 通过；但编译器有权生成任意结果，在不屏蔽移位数的目标上，哈希会悄然出错。
- 规范算法 1 第 9 行将旋转写作 `ρ^i_y`，即仅依赖轮数与 `y`，但表 3 对相同 `y` 下不同 `x` 给出不同值。仅为符号错误；表与代码一致。
- 规范式 (1) 将 ShiftRow 描述为 `RotR(·, ρ)`，代码却使用 `rotl`。式 (1) 的索引形式 `D[x,y,z] = C[x,y,z-ρ]` 在第 0 位为最左位时对应数据左移，因此按规范自身的位编号，两种理解相同；规范没有测试向量，无法独立确认。标记为**规范歧义**。
- 此处内存处理正确（不同于 hash-18）：对 `padded_input` 调用 `free()`，并检查 `malloc` 结果是否为 NULL。
- 未验证：第 6.2.3 节的差分界、第 6.2.4 节的 MitM 分析以及第 2.8 节的 MDMP 证明概要。
