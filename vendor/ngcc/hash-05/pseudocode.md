# hash-05 uHash 算法概述

[English](pseudocode-en.md)

基于分组密码的宽管道哈希：采用以 **uBlock-1024**（256 位分组、1024 位密钥、52 轮）构造的 *Counter-bDM*（带分支计数器的 b 重 Davies–Meyer）压缩函数，按 Merkle–Damgård 风格迭代，并通过对最后一次调用进行微调实现域分离。链接值宽度等于完整摘要宽度（bn = h 位），因此该设计是“不截断的宽管道”：摘要就是整个最终状态。安全性在理想密码模型中得到证明。

规范：`hash-05-spec.pdf`（39 页），§1.2“算法规范”（算法 1，表 2–7）、§2.2 填充设计理由、§3.1 安全性声明。规范为英文。

## 参数

| 参数 | uHash-512 | uHash-768 | uHash-1024 | 含义 |
|---|---|---|---|---|
| h = bn | 512 | 768 | 1024 | 摘要长度 = 链接值宽度（规范表 2） |
| n | 256 | 256 | 256 | uBlock-1024 分组大小 |
| b | 2 | 3 | 4 | 每个消息块的并行分支数（E 调用数） |
| a = 5 − b | 3 | 2 | 1 | 每个消息块包含的 n 位分组数 |
| 速率（an） | 768 位 | 512 位 | 256 位 | 每次迭代吸收的消息位数 |
| “容量” | 不适用（宽管道，bn 位链接值，不截断） | | | |
| E 的密钥长度 | 1024 | 1024 | 1024 | (b−1)·n 位链接值 ‖ a·n 位消息 |
| E 的轮数 | 52 | 52 | 52 | uBlock-1024（规范 §1.2.7） |
| 吞吐率 a/b | 3/2 | 2/3 | 1/4 | 规范表 8 |
| 声称的碰撞安全性 | 256 | 384 | 512 | h/2 位（规范表 9） |
| 声称的（第二）原像安全性 | 512 | 768 | 1024 | h 位（规范表 9） |
| 声称的不可区分性 | 256 | 384 | 512 | 规范表 9 |

摘要大小，规范与已构建参考库的对比：

| 实例 | 规范摘要（位） | 实现摘要（位/字节） | 是否一致 |
|---|---|---|---|
| uHash-512 | 512 | 512 / 64 | 是 |
| uHash-768 | 768 | 768 / 96 | 是 |
| uHash-1024 | 1024 | 1024 / 128 | 是 |

摘要长度**在每个实例中固定**；没有 XOF/可变长度模式。`CryptHash()` 根据 `digest_len_bits ∈ {512,768,1024}` 分派，每个实例均包含全部三条代码路径。

## 伪代码

### 填充与划分（规范 §1.2.1–§1.2.2）

```
padding(M, an):                       # bit-level, no length encoding
    M' = M || 1 || 0^z,   z minimal >= 0 s.t. |M'| = l*an, l >= 1
    # note: mandatory — if |M| is already a multiple of an, a whole extra
    # chunk 1||0^(an-1) is appended.
    return M1 || M2 || ... || Ml      # each Mi is an bits
```

域分离**仅**来自经微调的最后一次迭代（见下文）；填充不携带长度字段，也不含摘要长度/变体字节（改由 IV 编码 bn）。

### Hash（规范算法 1）

```
uHash-h(M):
    M1..Ml   <- padding(M)
    u1       <- IV = IV_1 || IV_2 || ... || IV_b          # §1.2.3
       IV_1 = 0^128 || 0^64  || <bn>_64
       IV_2 = 0^128 || <bn>_64 || 0^64
       IV_3 = 0^64  || <bn>_64 || 0^128
       IV_4 = <bn>_64 || 0^64  || 0^128

    for i = 1 .. l-1:                                     # CF_bn
        u_i^1 || u_i^2 || ... || u_i^b  <- u_i
        K_i <- u_i^2 || ... || u_i^b || M_i               # 1024 bits
        for j = 1 .. b:                                   # b parallel E-calls
            u_{i+1}^j <- E_{K_i}( u_i^1 XOR (j-1) ) XOR u_i^1

    # final iteration CF'_bn (§1.2.5): key tweaked per branch
    K_l <- u_l^2 || ... || u_l^b || M_l
    for j = 1 .. b:
        u_{l+1}^j <- E_{K_l XOR (j+15)}( u_l^1 XOR (j-1) ) XOR u_l^1

    return H = u_{l+1}^1 || ... || u_{l+1}^b              # h bits, no truncation
```

`(j-1)` 和 `(j+15)` 分别异或到 256 位明文和 1024 位密钥的最低有效端（最后一个字节）。若 l = 1，则只运行最后一次迭代。

### 底层置换：uBlock-1024（规范 §1.2.7）

```
uBlock-1024(X, RK^0..RK^51):
    X0 || X1 <- X                       # 2 x 128 bits
    for i = 0..51:
        RK0 || RK1 <- RK^i
        X0 <- S32(X0 XOR RK0);  X1 <- S32(X1 XOR RK1)     # 32 parallel 4-bit S-boxes
        X1 ^= X0
        X0 ^= (X1 <<<32 4);  X1 ^= (X0 <<<32 8)
        X0 ^= (X1 <<<32 8);  X1 ^= (X0 <<<32 20)
        X0 ^= X1
        X0 <- PL(X0);  X1 <- PR(X1)     # nibble permutations, Table 5
    return X0 || X1

KeySchedule: K (1024 b) -> K0..K7 (128 b each); RK^0..RK^3 = K0||K1, K2||K3,
    K4||K5, K6||K7; then 12 updates
    K <- f(K2 XOR RC_i)||g(K5)||f(K1)||g(K0)||f(K3)||g(K6)||f(K7)||g(K4)
    # (c) the spec does not say where the 32-bit RC_i enters the 128-bit K2;
    #     the code uses bytes 0-3 (RC || 0^96); bytes 12-15 reproduce no KAT
  each producing the next four round keys  -> 4 + 12*4 = 52 round keys.
```

## 实现与规范对比

已审查源代码：`hash-05/src/uHash-{512,768,1024}/CryptHash_AlgorithmInstance.c`（三个目录中的 1112 行文件完全相同；仅 `CryptHash_AlgorithmInstance.h` 的 `ALGORITHM_INSTANCE` / `DIGEST_BIT_LENGTH` 不同）。下文行号指该文件。文件采用 ISO-8859/GBK 编码和 CRLF 换行。

一致项：

- `#define ROUNDS 52`、`BlockSize 32`（256 位）、密钥缓冲区 `4*BlockSize`（1024 位），与规范 §1.2.7 一致。
- S 盒表（第 38 行）与规范表 4 完全一致；第 37/40/49 行的另外三个表为相同 S 盒预先与 0x10/0x20/0x30 半字节标签进行或运算的结果。
- 密钥调度：从主密钥得到 `RK[0..3]`，随后执行 12 轮更新 → 52 个轮密钥，与 §1.2.7 一致。
- IV 常量 `IV512_1/2`, `IV768_1/2/3`, `IV1024_1/2/3/4`（第 75–85 行）在规范 IV_1..IV_4 要求的准确 64 位位置编码 bn = 0x0200 / 0x0300 / 0x0400。
- 分支明文计数器 `u^1 XOR (j-1)` 实现为 `P_j[BlockSize-1] ^= (j-1)`（第 528、723–725、925–928 行），一致。
- 消息块大小：512/768/1024 实例分别取 a = 3 / 2 / 1 个 32 字节分组（第 490、650 行及 1024 对应位置），与表 2 一致。
- 反馈 `XOR u_i^1` 通过保存的 `FB` 缓冲区实现，一致。

### 差异 1（真实偏离，全部实例）：最后一次迭代的密钥微调为 `j+14`，而非 `j+15`

规范 §1.2.5 / 算法 1 第 14 行：`u_{l+1}^j = E_{K_l XOR (j+15)}(...)`，即分支密钥为 `K_l XOR 16, 17, ..., 15+b`。

实现在最后一个密钥字节上累积施加：

- uHash-512（第 578、586 行）：先 `^0x0f`，再 `^0x1f` → 密钥为 `K XOR 15`、`K XOR 16`。
- uHash-768（第 749、761、763 行）：`^0xf`、`^0x1f`、`^0x1` → `K XOR 15, 16, 17`。
- uHash-1024（第 962–969 行）：`K^0x0f`、`K0^0x10`、`K1^0x11`、`K2^0x12` → `K XOR 15, 16, 17, 18`。

因此，每个实例均使用 `K_l XOR (j+14)`。忠实于规范的实现会产生不同摘要，附带 KAT 则编码了这个差一错误。对安全性仅有表面影响（微调值仍然非零且互异，因而 CF' ≠ CF 的分离仍成立），但这是明确的规范/实现不一致；第二位实现者遵循的将是规范，而非代码。

### 差异 2（真实偏离）：填充未对末尾不完整字节施加掩码，且使用 `+` 而非 `|`

`Padding()` 第 442–474 行：

```c
msg_len_bytes_col = msg_len_bits % 8;
if (msg_len_bytes_col == 0)  M[msg_len_bytes] = 0x80;
else  M[msg_len_bytes] = msg[msg_len_bytes] + (1 << (7 - msg_len_bytes_col));
```

`else` 分支存在两个问题：

1. 整个调用者字节 `msg[msg_len_bytes]` 被复制，因此声明消息末尾**之后**的 `8 - (msg_len_bits mod 8)` 位也被吸收进哈希。规范对此没有歧义：§1.2.1 和 §2.2 将*位串* M 的填充定义为 `M || 1 || 0*`，§2.2 的单射性论证也严格依赖这一点。因此这是**实现**缺陷，而非规范歧义。这是三个实例已记录的 `hash-unused-bits` 问题的来源（见 `hash-05/security_findings.md`）。
2. 使用 `+` 而非 `|`：若位置 `7 - col` 上的残留位已经为 1，加法将向**声明的消息位内**进位（例如声明长度为 1 位、缓冲区字节为 `0xFF` → `0xFF + 0x40 = 0x3F` mod 256，会翻转唯一声明的位）。因此摘要甚至不是声明位与尾部的简单函数；尾部能够破坏消息。

源代码在第 445–446 行含有作者自己的注释：
`//***NOTE*** The correctness details of padding should be verified.`

符合规范的修复为 `M[k] = (msg[k] & (0xFF << (8-col))) | (1 << (7-col));`。

### 差异 3（真实偏离）：最大消息长度远低于规范要求

规范引言称算法“应支持至少 2^64 − 1 位的最大消息长度”，API 接收 `unsigned long long msg_len_bits`。但第 450–453 / 492–494 行通过 `int` 截断消息块计数：

```c
row = (int)(msg_len_bits / AN_bits) + 1;
actual_len_bytes = (int)(row / 8);
```

对 uHash-512（`AN_bits = 6144`），约在 2^31·6144 ≈ 2^43.6 位时溢出；`actual_len_bytes` 随后以被截断/负数值传给 `malloc`。超过约 2^40 位的消息会被错误哈希或导致崩溃。KAT 测试集无法达到此范围，但这是规范中没有的硬性限制。

### 次要观察

- 当 `digest_len_bits` 不属于 512/768/1024 时，`CryptHash()` 返回 0（“成功”），且不修改 `digest`，形成无声失败的 API 路径。
- 三个实例目录附带逐字节相同的 `.c` 文件；每实例配置仅位于头文件。不存在 `params.h`/`config.h`，因此上述参数抽查针对单个源文件中的 `#define` 和初始化数组进行。

### 未验证

- 未将半字节置换表 `PL`, `PR`, `f`, `g` 和 12 个轮常量 `RC_i` 与规范表 5–7 逐项比较。
- 未审查 §3.2 的安全性证明；参数表中的声明来自规范本身。
