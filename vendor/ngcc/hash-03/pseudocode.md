# hash-03 C Hash（Chìtù）算法概述

[English](pseudocode-en.md)

这是一种 JH 风格的宽管道哈希（"Rocket-JH"），基于单个 1536 位公开置换 **C-Engine**。每次迭代通过基于计数器的域分离获得*不同*的派生置换：将 1536 位置换输入划分为 1472 位块 `x` 和 64 位计数器 `ctr`，仅保留输出最左侧的 1472 位（CTR-Perm），并可选择与 `x` 进行前馈异或（CTR-Func）。消息吸收采用 JH 轮（`x1 = h1 ⊕ m`, `h2' = y2 ⊕ m`），速率为 736 位；终结使用独立通道。短消息（`|M| < 1472`）必须进入快速路径 LDRH，该路径对两次域分离置换调用的结果进行异或。它**不是**海绵结构：不存在通常意义上的容量/速率划分。

规范：`hash-03-spec.pdf`（63 个物理页面），§1.2（Rocket-JH，算法 1）、§1.2.4（CTR-Perm/CTR-Func）、§1.2.5（LDRH，算法 2）、§1.3（C-Engine，算法 3）、§1.4 + 表 5（参数）、§3.1 + 表 6（安全性声明）、附录 A（端序/填充/LMB 说明）、附录 D（M64 矩阵）。规范为英文；源代码注释为中文。

## 参数

| 参数 | C-Hash-512 | C-Hash-1024 | 含义 |
|---|---|---|---|
| 置换宽度 `b` | 1536 | 1536 | C-Engine 状态（规范 §1.3） |
| 计数器宽度 `w` | 64 | 64 | 域分离后缀 |
| 有效块 `n = b - w` | 1472 | 1472 | 模式所见的“状态宽度” |
| 消息块/速率 `n/2` | 736 | 736 | 每次置换调用吸收的位数 |
| “容量” `n/2` | 736 | 736 | JH 状态中不参与异或的一半 |
| 丢弃的计数器位数 | 64 | 64 | 从每次置换输出中截去 |
| C-Engine 轮数 | 28 | 28 | §1.3.1，算法 3 |
| 状态布局 | 6 x 64 个半字节 | 相同 | 384 个半字节 = 1536 位 |
| S 盒 | 4 位，`1 4 0 c 3 2 5 b a 8 6 f 7 9 d e` | 相同 | 表 3 |
| 列 S 盒 | 24 位 SPS = S, `M6x6`, `^0xC908B2`, S | 相同 | §1.3.2，式 (4) |
| M 层 | 每行作用的 GF(2^4) 上 64x64 二进制矩阵 `M64` | 相同 | 附录 D，分支数 18 |
| 轮常量 | 28 x 32 位，来自 frac(pi) | 相同 | 表 4 |
| 模式 | CTR-Perm | CTR-Func | 表 5 |
| `IV_hashlen` | `[512]_736` | `[1024]_736` | 大端，92 字节 |
| 输出块 `h` | 736 | 1472 | 表 5 |
| `z = ceil(hashlen/h)` | 1 | 1 | 一次终结调用 |
| LaneIDs（VIL, FIL, LDRH） | 0x01, 0x02, 0x03 | 0x81, 0x82, 0x83 | 表 5 |
| LDXOF LaneID（不属于哈希 API） | 0x04 | 0x84 | 附录 B |
| 摘要长度 | 512 | 1024 | |
| 声称的不可区分性 | 538 位 | 708 位 | 表 6 |
| 声称的碰撞安全性（经典） | 256 | 512 | 表 6 |
| 声称的原像/第二原像安全性 | 512 / 512 | 1024 / 1024 | 表 6 |
| 声称的量子碰撞/原像安全性 | ~171 / 256 | ~341 / 512 | 表 6 |

摘要大小，规范与已构建参考库的对比（`OBSERVED/hash-03.txt`）：

| 实例（实现标签） | 规范摘要（位） | 实现摘要（位） | 字节 | 是否一致 |
|---|---|---|---|---|
| C-Hash-512（`CHash_512`） | 512 | 512 | 64 | 是 |
| C-Hash-1024（`CHash_1024`） | 1024 | 1024 | 128 | 是 |

## 伪代码

### 填充（规范 §1.2.2，附录 A）

```
Pad(M): return M || 1 || 0^k,  k = min{j>=0 : |M|+1+j = 0 mod 736}
        -> l blocks m_1..m_l of 736 bits
# byte-oriented: the 1 bit goes at bit position (7 - |M| mod 8) of byte |M|/8
LDRH/LDXOF use a different, fixed-width padding: x = M || 1 || 0^(1471-|M|)
```

### CTR-Perm / CTR-Func 与计数器（规范 §1.2.4，表 1）

```
ctr  = [LaneID]_8 || [Payload]_56                     # big-endian, 8 bytes
P_ctr (x)  = LMB(1472, C-Engine(x || ctr))            # CTR-Perm   (C-Hash-512)
P'_ctr(x)  = LMB(1472, C-Engine(x || ctr)) XOR x      # CTR-Func   (C-Hash-1024)
```

### Hash(M, hashlen)：规范算法 1，包含强制短消息路径

```
 1  if |M| < n (=1472):  return LDRH(M, hashlen, IDldrh)      # Alg. 2, mandatory
 2  IV <- [hashlen]_736
 3  h_{0,1} || h_{0,2} <- P_{ctr(IDvil,0)}(IV || 0^736)  XOR  (0^736 || IV)
 4  m_1..m_l <- Pad(M)
 5  for i = 1..l:                                            # VIL compression
 6      x <- (h_{i-1,1} XOR m_i) || h_{i-1,2}
 7      y_1 || y_2 <- P_{ctr(IDvil,i)}(x)                    # |y_1|=|y_2|=736
 8      h_{i,1} <- y_1 ;  h_{i,2} <- y_2 XOR m_i
 9  z <- ceil(hashlen / h)                                   # = 1 for both
10  for i = 1..z:                                            # FIL finalisation
11      h_{l+i,1} || h_{l+i,2} <- P_{ctr(IDfil,i)}(h_{l+i-1,1} || h_{l+i-1,2})
12      r_i <- h_{l+i,1}                                     # leftmost h bits
13  return LMB(hashlen, r_1 || ... || r_z)
```

在**全部三个阶段**（初始化、VIL、FIL）中，C-Hash-512 的 `P_ctr` 为 CTR-Perm，C-Hash-1024 的为 CTR-Func；LDRH 始终使用 CTR-Perm。

### LDRH(M, hashlen, LaneID)：规范算法 2（|M| < 1472）

```
 1  x    <- M || 1 || 0^(1471-|M|)                # a single 1472-bit block
 2  y1   <- LMB(1472, C-Engine(x || [LaneID||1]_64))
 3  y2   <- LMB(1472, C-Engine(x || [LaneID||2]_64))
 4  return LMB(hashlen, y1 XOR y2)
```

### C-Engine(X)：规范算法 3，对 6x64 半字节状态执行 28 轮

```
S <- ParseToMatrix(X)            # row i = bytes X[32i..32i+31]; hi nibble -> even col
for r = 0..27:
    # S-Layer: 64 independent 24-bit S-boxes, one per column (SPS structure)
    for j = 0..63:
        b_i  <- S4(s_{i,j})                   i = 0..5        # 4-bit S-box
        c    <- M6x6 * b                                      # binary, over GF(2^4)
        c    <- c XOR (0xC,0x9,0x0,0x8,0xB,0x2)               # = 0xC908B2, frac(sqrt 2)
        s_{i,j} <- S4(c_i)                    i = 0..5
    # M-Layer: 64x64 binary matrix M64 applied to each of the 6 rows
    for i = 0..5:  (s_{i,0..63}) <- M64 * (s_{i,0..63})^T
    # K-Layer: 32-bit round constant into the first 8 nibbles of row 0
    (s_{0,0..7}) <- (s_{0,0..7}) XOR EightNibbles(RC[r])      # high nibble first
return Serialize(S)
```

`M6x6`（式 4）的异或方程为：
`c0=b0+b2+b3, c1=b0+b1+b4, c2=b1+b2+b5, c3=b0+b1+b2+b3+b4,
c4=b0+b1+b2+b4+b5, c5=b0+b1+b2+b3+b5`。

`M64`（附录 D）由 4 轮扩展 Lai-Massey 网络生成，该网络作用于一行的两个 32 半字节部分 `L`, `R`，旋转量为 `(15, 7, 23, 16)`：

```
for a in (15, 7, 23, 16):
    T <- rotl32(L XOR R, a)          # rotate by a nibble positions
    L <- L XOR T
    R <- rotr32(R XOR T, 1)
```

### 可变摘要长度

不是 XOF。`CryptHash()` 仅接受 `digest_len_bits in {512, 1024}`，并据此选择整套参数（模式、IV、通道、`h`）；其他值均返回 `-1`。规范确实定义了 XOF：LDXOF（附录 B，LaneID 0x04/0x84），但它不属于哈希 API，也无法通过该 API 调用。

## 实现与规范对比

已检查：`hash-03/src/CHash_512/CryptHash_AlgorithmInstance.c` 和 `hash-03/src/CHash_1024/CryptHash_AlgorithmInstance.c`（598/597 行）。这两个文件**除三行中文注释和一个空行外逐字节相同**，均包含完整的 512+1024 逻辑，并根据 `digest_len_bits` 选择；仅头文件不同（`ALGORITHM_INSTANCE`, `DIGEST_BIT_LENGTH`）。目录树中没有其他算法实现。

已验证的一致项（并非仅抽查）：

- **4 位 S 盒** `SBOX[16]` 与表 3 完全一致。
- **全部 28 个轮常量** `RC_U32[]` 与表 4 完全一致，K 层将其注入第 0 行的前 8 个半字节，高半字节在前（`nib = (rc >> (28-4k)) & 0xF`），与 §1.3.2 一致。
- **`M6x6`** 通过九次原地 `row_xor_row` 操作实现（`CryptHash_AlgorithmInstance.c:131-133`）。我进行了符号展开，六个输出方程均与式 (4) 完全一致。
- **`COL_CONST = {0xC,0x9,0x0,0x8,0xB,0x2}`** = 0xC908B2，在 `M6x6` 之后、第二次 S 盒之前施加，与 §1.3.2 的 SPS 顺序一致。
- **`M64`**：我输入了 64 个单位向量，构造实现中 4 轮 Lai-Massey 循环（`:148-164`，旋转量为 15/7/23/16，另将 `R` 右旋 1 个位置）的 64x64 GF(2) 矩阵，并与附录 D 给出的 64x64 矩阵逐项比较。**全部 4096 项均一致**（转置矩阵不一致，因此方向也正确）。该矩阵在 GF(2) 上满秩 64，行/列重量属于 {21,29}；一次短暂随机搜索找到了输入/输出半字节重量之和为 18 的一对，与规范声称的差分分支数 18 一致。
- **轮数为 28**，没有减少（`C_Engine1536_Perm28_plain:183`），轮内顺序为 `S-Layer -> M-Layer -> K-Layer`，与算法 3 一致。
- **模式参数**（`make_variant:234-254`）与表 5 完全一致：512 -> `h=736`、CTR-Perm、通道 `0x01/0x02/0x03`；1024 -> `h=1472`、CTR-Func、通道 `0x81/0x82/0x83`。
- **`b/w/n` 常量** `1536/64/1472/736` 与 §1.4 一致。
- **初始化**（`:535-546`）计算 `P(IV||0^736)`，随后将 `IV` 异或到*右*半部，与算法 1 第 1 行一致。
- **VIL 循环**（`:551-566`）与算法 1 第 4-6 行一致，计数器 `i` 从 1 开始，初始化调用使用 `i = 0`。
- **填充**（`pad_message:482-511`）使用 `M||1||0*` 将消息补至 736 位的倍数，对末尾不完整字节施加掩码，并将 1 位放在 `0x80 >> (|M| mod 8)` 位置，与 §1.2.2 和附录 A 的示例一致。
- **计数器序列化**（`make_CTR_bytes:259-265`）为大端，LaneID 位于最高有效字节，与 §1.2.4 / 附录 A 一致。
- **IV**（`build_IV:224-228`）将 `hashlen` 以大端写入 92 字节中的最后两个字节，与附录 A 示例一致（偏移 90 为 0x02，91 为 0x00）。
- **LDRH 路由**（`C_HASH:530`）按 §1.2.5 要求在 `|M| < 1472` 时触发，使用计数器 `[LaneID||1]` 和 `[LaneID||2]` 以及 CTR-Perm（从不使用 CTR-Func），与算法 2 和附录 A 注释一致。
- **LDXOF**（`C_HASH_LDXOF:422-475`）与附录 B 算法 4 一致，包括表 1 中的计数器布局 `[LaneID]8||[OutputByteLen]24||[0x00]8||[i]24`。

差异/观察：

- **(c) 表示方式差异，并非偏离规范：`M64` 实现为网络而非矩阵。** 规范算法 3 第 13 行称“矩阵 `M64` 是 64 x 64 二进制矩阵”，附录 D 给出了该矩阵；实现则运行生成该矩阵的 4 轮 Lai-Massey 网络。我验证了两者是相同的线性映射，因此这是有意采用的等价优化。注意，附录 D 称矩阵“以下以十六进制行格式给出，每个 16 位十六进制值表示四个连续的 GF(2^4) 元素”，但实际给出的是 0/1 矩阵，这是**规范文字与图表不一致**，而非实现不一致。
- **(b) 未使用/误导性常量。** `CH_LANE_INJECT`（0x01）和 `CH_LANE_GEN`（0x03）在 `:200-201` 定义，但从未使用；`CH_LANE_GEN` 被设为 `0x03`，这是 LDRH 通道，而非 FIL 通道 `0x02`。实际代码路径（`make_variant`）使用正确的 `0x02`/`0x82`，因此 KAT 不受影响；但复用该宏会使 FIL 与 LDRH 通道无声地发生冲突，破坏整个安全性论证所依赖的域分离。值得向提交者指出。
- **(b) 健壮性。** `pad_message()` 使用 `calloc` 分配整个填充消息（`l * 92` 字节），从不检查 `NULL`；调用者立即解引用该指针。因此，长消息导致分配失败时会崩溃，而且尽管该模式支持流式处理，仍必须缓存整条消息。这并非规范偏离。
- **(b) 未强制执行规范上界。** §1.1 将消息限制为 `|M| < n * 2^(w-8) =
  1472 * 2^56` 位，防止 56 位 VIL 轮索引回绕；代码不检查此限制。实际中不可达到（~2^66 位）。
- **(b) 导出符号。** `C_HASH_LDXOF` 不是 static，因此从构建的共享库导出，但未在 `CryptHash_AlgorithmInstance.h` 中声明。无害；仅因其不属于 ICCS API 而记录。
- **未验证：** 我没有穷举独立验证声称的分支数 18（仅通过随机搜索获得上界 18，另根据 `M64` 及其逆矩阵的最小行/列重量得到平凡上界 22），没有检查附录 C 的不可区分性证明，也未对 C-Engine 进行差分/代数分析。构建中两个实例的 KAT 检查均通过（`hash-03/security_findings.md`），这仅表明 C 代码与附带向量自洽。
- 在轮数、填充规则、速率/容量划分、通道标识、IV 和摘要截断方面**未发现偏离**。就本次审查要求探查的维度而言，hash-03 是所检查的四个哈希候选中最忠实于规范的一个。
