# hash-11 Garnet 算法概述

[English](pseudocode-en.md)

基于置换的哈希家族，采用**排列为 4 x 4 个 128 位字矩阵的 2048 位状态**。置换一轮为 `P = zeta o theta o rho o sigma`：`sigma` 使用随阶段变化的轮密钥 `B`，对每个 128 位字执行一轮 AES（AESL / `AESENC`）；`rho` 和 `zeta` 在两个*不同*的 `GF(2^128)` 域上进行字级 MDS 变换，分别作用于列和对角线；`theta` 将斐波那契常量异或到最后一列。Garnet-512 和 Garnet-768 运行 **Sponge** 模式；Garnet-1024a 运行 **Sponge-DM** 模式（全状态 Davies–Meyer 前馈）。两种模式均增加了消息长度注入和独立的挤出前置换，每个阶段采用不同 AES 轮密钥 `B` 实现域分离。

规范：`hash-11-spec.pdf`（39 页），§2（§2.2 填充、§2.3 状态/IV、§2.4 置换、§2.5 模式 + 表 3/4、§2.6 吸收/挤出模式），声明位于 §4 / 表 5。规范为英文。

## 参数

每个实例的状态宽度均为 b = 2048 位（16 x 128 位字）。

| 参数 | Garnet-512 | Garnet-768 | Garnet-1024a |
|---|---|---|---|
| 模式 | Sponge | Sponge | **Sponge-DM** |
| 速率 r（规范性） | 512 … 1024（5 个变体） | 512 | 896 |
| 容量 c = 2048 − r | 1536 … 1024 | 1536 | 1152 |
| 初始化轮数 P^a | 14 | 15 | 16 |
| 吸收轮数 P^b | 10 | 11 | 12 |
| 中间轮数 | 14 | 15 | 16 |
| 挤出轮数 | 10 | 11 | 12 |
| `B`（初始化/吸收/中间/挤出） | 0 / 0 / 1 / 2 | 0 / 0 / 3 / 4 | 0 / 0 / 7 / 8 |
| 摘要字 | S0, S7, S9, S14 | S0, S3, S6, S9, S13, S15 | S0, S2, S5, S7, S9, S11, S12, S14 |
| 规范摘要 | 512 | 768 | 1024 |
| 声称的碰撞/原像/第二原像安全性 | 256 / 512 / 512 | 384 / 768 / 768 | 512 / 1024 / 1024 |

构建标签、速率和 OBSERVED 摘要大小（全部五个 `Garnet_512_Cap*` 标签均为由 `counter0..counter4` 选择的 Garnet-512 速率变体）：

| 标签 | 源文件 | 速率 r | 容量 c | 规范摘要 | 实现摘要 | KAT |
|---|---|---|---|---|---|---|
| `Garnet_512_Cap512` | `Garnet_512_512.c` | 512 | 1536 | 512 | 512 / 64 B | 通过 |
| `Garnet_512_Cap640` | `Garnet_512_640.c` | 640 | 1408 | 512 | 512 / 64 B | 通过 |
| `Garnet_512_Cap768` | `Garnet_512_768.c` | 768 | 1280 | 512 | 512 / 64 B | 通过 |
| `Garnet_512_Cap896` | `Garnet_512_896.c` | 896 | 1152 | 512 | 512 / 64 B | 通过 |
| `Garnet_512_Cap1024` | `Garnet_512.c` | 1024 | 1024 | 512 | 512 / 64 B | 通过 |
| `Garnet_768` | `Garnet_768.c` | 512 | 1536 | 768 | 768 / 96 B | 通过 |
| `Garnet_1024` | `Garnet_1024.c` | 896 | 1152 | 1024 | 1024 / 128 B | 通过 |
| `Garnet_1024_DM4x4` | *（无 C 源代码）* | ? | ? | 1024 | 1024 / 128 B | **不一致** |

OBSERVED 中全部摘要大小均与规范一致。KAT/标签名中的 `Cap` 是**误称**：数值 512/640/768/896/1024 是由 `counter0..counter4` 编码的*速率* `r`（规范 §2.1），而非容量。

## 伪代码

### 填充（规范 §2.2）

```
Pad(M): append a single 1 bit and the minimum number of 0 bits so that
        |M| + 1 + z is a multiple of 128.
        M = M_0 || ... || M_{m-1},  |M_i| = 128
        then regroup into w-bit rate blocks M'_0 .. M'_{m'-1}, zero-filling
        the tail of the last w-bit block.
Serialization: input bits are MSB-first within each byte; each 128-bit word is
a little-endian 16-byte integer; the first serialized word goes to the
lowest-numbered selected rate cell, later words to increasing indices.
```

### 模式（规范 §2.5）

```
I_r(X) = the 2048-bit state with the r-bit block X in the selected rate cells
         and zeros everywhere else.

S^0  = [ c0  0   0   0 ;  0  c1  0   0 ;  0  0  c2  t0 ;  t1  0  0  c3 ]
          # c0..c3 = first 512 bits of pi ; t0 = digest length ; t1 = counter_i
          # (b) Garnet-768's precomputed S (Appendix A, p. 36; Garnet_768.c:762-780)
          #     is P^15(S^0) with t0 = 512, not 768
S    = P^a(S^0)                                   # PRE-COMPUTED per instance

# Sponge (Garnet-512, Garnet-768)
for j = 0 .. m'-1:   S = P^b( S XOR I_r(M'_j) )

# Sponge-DM (Garnet-1024a)
for j = 0 .. m'-1:   X = S XOR I_r(M'_j) ;  S = P^b(X) XOR X

# length injection + middle + pre-squeeze, common to both
S = S XOR I_r(mlength)
S = P^{middle}(S)          # B = 1 / 3 / 7
S = P^{squeeze}(S)         # B = 2 / 4 / 8
digest = the selected squeeze cells, lowest index least significant
```

### 置换轮（规范 §2.4）

```
P = zeta o theta o rho o sigma      # applied in the order sigma, rho, theta, zeta

sigma  (SubWord)      : S_i <- AESL(S_i, B) for all 16 words
                        AESL = MixColumns o SubBytes o ShiftRows  (one AESENC)
rho    (MixColumn)    : each column lambda_i <- T1 . lambda_i over
                        GF(2)[x]/(x^128 + x^7 + x^2 + x + 1)
                        columns: (S0,S4,S8,S12) (S1,S5,S9,S13)
                                 (S2,S6,S10,S14) (S3,S7,S11,S15)
theta  (AddConstant)  : (S7, S11, S15) ^= (c0^(r), c1^(r), c2^(r))
                        Fibonacci constants, Table 1, rounds 1..16
zeta   (MixDiagonal)  : each diagonal eta_i <- T2 . eta_i over
                        GF(2)[x]/(x^128 + x^29 + x^15 + x^2 + 1)
                        diagonals: (S0,S5,S10,S15) (S1,S6,S11,S12)
                                   (S2,S7,S8,S13)  (S3,S4,S9,S14)

T1 = T2 =  [ a   a+1  1   1  ]     a = the primitive element of the
           [ 1    a  a+1  1  ]         respective field
           [ 1    1   a  a+1 ]
           [ a+1  1   1   a  ]
```

## 实现与规范对比

已审查源代码：单个共享目录 `hash-11/src/<label>/`（八个标签均以符号链接指向 `Garnet/Implementations/API_CryptHash/Implementations/Reference_Implementation/Garnet`）：`CryptHash_Garnet.c`（39 行，根据 `digest_len_bits` 分派）、`Garnet_512.c` / `Garnet_512_{512,640,768,896}.c`、`Garnet_768.c`、`Garnet_1024.c`。下述行号来自 `Garnet_1024.c` 和 `Garnet_512_512.c`。

已验证的一致项：

- 轮内顺序 `subword -> mix_column -> add_constant -> mix_diagonal`（`permutation_p_4x4_st`，`Garnet_1024.c` 第 652–658 行）与 `P = zeta o theta o rho o sigma` 一致。
- `mix_column_4x4_st` 和 `mix_diagonal_4x4_st` 计算 `t0 = a*A + (a+1)*B + C + D`, `t1 = A + a*B + (a+1)*C + D`, `t2 = A + B + a*C + (a+1)*D`, `t3 = (a+1)*A + B + C + a*D`，恰为 `T1`/`T2`，采用两个不同的 `gf128_mul_alpha` 辅助函数（列域为 `_MC4_st`，对角线域为 `_MD4_st`）。对角线索引集 `(0,5,10,15) (1,6,11,12) (2,7,8,13) (3,4,9,14)` 与 §2.4 一致。
- `add_constant_4x4_st` 异或到 `S7, S11, S15`（第 638–648 行），`Fibonacci_4x4[16][3]`（第 301–311 行）与**规范表 1 逐字节相同**（`{1,1,2} … {1836311903, 2971215073, 4807526976}`）。
- 所有构建实例的轮数均与规范表 3 一致：五个 Garnet-512 速率变体的吸收/中间/挤出轮数均为 10 / 14 / 10，Garnet-768 为 11 / 15 / 11，Garnet-1024a 为 12 / 16 / 12。初始化 `P^a` 被合并到硬编码起始状态中，符合 §2.3 许可。
- 域分离密钥与规范表 4 一致：512 / 768 / 1024a 文件中，吸收使用 `zero_key = 0`，中间处理使用 `one_key = 1 / 3 / 7`，挤出使用 `two_key = 2 / 4 / 8`。
- `Garnet_512_512.c` 的硬编码起始状态（`0xde30d1b89ddaa011782b1463e5b448c2`、`0x634ee0b3bf88f484d92183bde01eaf39`、`0x149d3ee603859d70f8fb07c0f0d96f62`、`0xf48dce216aa60cac4c92e211237707ef`、…）恰为规范 §2.3 给出的 Garnet-512 使用 `counter0` 时的 `S^a` 列表，因此 `Garnet_512_Cap512` 是规范的 r = 512 实例。
- 吸收模式：r = 512 按 `msg[0..3]` 顺序使用 `S0, S5, S10, S15`，与规范示例 `M_i = S15||S10||S5||S0` 一致，其中 `M_{i,0}`（首先序列化、最低有效）位于 `S0`。其他速率按索引递增顺序增加单元（640：+S12；768：+S3；896：+S6；1024：+S9）。Garnet-1024a 使用 `{S0,S3,S5,S6,S9,S10,S15}`（896 位），容量为 `{S1,S2,S4,S7,S8,S11,S12,S13,S14}`。
- 摘要提取：512 输出 `S0, S7, S9, S14`；768 输出 `S0, S3, S6, S9, S13, S15`；1024a 输出 `S0, S2, S5, S7, S9, S11, S12, S14`，对应规范的 `H = S14||S9||S7||S0`、`S15||S13||S9||S6||S3||S0`、`S14||S12||S11||S9||S7||S5||S2||S0`，`S0` 为最低有效，采用小端优先序列化。一致。
- 仅 `Garnet_1024.c` 包含 `keep_capacity5_4x4_st` / `absorb_capacity5_4x4_st`。置换后重新异或消息和保存的容量，但不异或旧速率状态：更新为 `S' = P^12(X) XOR I_r(M) XOR (0_r || S_c)`，其中 `X = S XOR I_r(M)`。与 §2.5 的全状态 Davies–Meyer 前馈 `P^12(X) XOR X` 相差 `I_r(S_r)`（hash-11-2）。`Garnet_512*.c` 和 `Garnet_768.c` 为普通 Sponge。
- **正确处理不完整字节输入。** `pad_message()`（`Garnet_1024.c` 第 683–724 行及其他文件的对应代码）先将调用者最后字节掩码至声明的 `bit_len % 8` 位（`mask1 = 0xFF << (8 - bit_idx)`），再设置位置 `7 - bit_idx` 的填充位，并清除其下所有位。`msg_len_bits` 以外的位无法进入状态。

### 差异 1（真实偏离，全部实例；记为 hash-11-4）：每 64 种消息长度中有 1 种会吸收多余的全零速率块

吸收循环在 `(i + W) <= byte_num` 时处理完整速率块，其中 `byte_num = ceil(mlength/8)`，`W` 为以字节计的速率（`Garnet_512_512.c` 第 662 行、`Garnet_768.c` 第 787 行、`Garnet_1024.c` 第 728 行）。随后末块代码**无条件**执行（`absorb_message*; for j < b: permutation`）。

当*填充后*消息恰好占整数个速率块，且填充位落在最后一个消息字节内时，即 `mlength mod 8 != 0` 且 `ceil(mlength/8)` 是 `W` 的倍数，循环已经吸收了整个填充消息，代码却会吸收**一个额外全零速率块并多运行一次 `P^b`**。

具体而言，Garnet-512 的 r = 512（W = 64 字节）时，每个属于 `{512k-7, …, 512k-1}`、k >= 1 的 `mlength` 均发生此事（如 505..511、1017..1023）：规范 `Pad(M)` 恰好给出 `512k` 位 = `k` 个速率块，因此执行 `k` 个吸收步骤，而实现执行 `k+1`。Garnet-768（W = 64）和 Garnet-1024a（W = 112，即 `mlength` 属于 `{896k-7,…,896k-1}`）亦如此。

额外块是确定性的，后续 `mlength` 注入保持映射单射，因此这不是碰撞；但每 `w` 种消息长度中有 7 种的实现函数不同于规范。附带 KAT（确实覆盖长度 505–511）由此代码生成，因此编码了这种偏离。

### 差异 2（真实偏离，全部实例；记为 hash-11-4）：消息长度注入复制到四个速率单元，而非 `I_r(mlength)`

§2.5 称“全部消息块被吸收后，`mlength` 以**相同序列化约定**注入速率部分”，§2.5 并将 `I_r(X)` 定义为“将 r 位速率块 X 放入选定速率单元，其余单元填零”。根据 §2.2 约定（首先序列化的 128 位字进入编号最低的速率单元），单个 128 位 `mlength` 字仅应位于 `S0`。

每个实现文件却调用 `absorb_message_4x4(state, msglen)`，将**相同** 128 位值异或到四个单元：

```c
state[0] ^= msg;  state[5] ^= msg;  state[10] ^= msg;  state[15] ^= msg;
```

（`Garnet_1024.c` 第 601–608 行，在第 767 行调用；`Garnet_512_512.c` 第 534 行，在第 711 行调用；`Garnet_768.c` 类似。）对 r = 512 的实例，这四个单元恰好*就是*整个速率部分，因此注入覆盖整个速率，但仍不符合规定的序列化；对 r = 640/768/896/1024 和 Garnet-1024a，它仅覆盖五至八个速率单元中的四个。无论哪种情况，规范与代码均定义不同函数。（规范句子简短，读者可能争辩存在歧义，但 `I_r` 在前两段已明确定义，不允许复制。）

### 差异 3（缺少参考实现）：`Garnet_1024_DM4x4`

提交包附带**两套** 1024 位 KAT：`KAT_*_Garnet_1024.txt` 和 `KAT_*_Garnet_1024_DM4x4.txt`，但仅有一个 1024 位 C 源文件。我直接比较两个 KAT 文件：4097 个共有消息长度中，`Msg_Len = 0 … 511` 一致，从 512 位起**全部 3585** 个长度不同。由于 `Garnet_1024.c` 的速率为 896（因此长度 0..895 均走相同代码路径），恰在 512 位开始分歧表明 `DM4x4` 变体使用 512 位速率；该参数集既未出现在表 3，也未出现在 `README.txt` 构建步骤中。树中唯一对应代码为 `Optimized_Implementation/Garnet_1024_DM/Garnet_1024.S`（x86-64 汇编）。因此 `Garnet_1024_DM4x4` 标签由与 `Garnet_1024` 相同的 C 源码构建，从长度 512 起与其 KAT 不一致（已记入 `RESULTS.md`）。**一个提交参数集缺少参考实现，无法从 C 代码验证。**

规范的 `README.txt` 还称 `DIGEST_BIT_LENGTH 1024` 产生“Garnet-1024a（4x4 状态 SPONGE-DM）”，即 `Garnet_1024.c` 实现的内容。因此命名不一致：名为 `Garnet_1024` 的 C 代码*就是*规范的 Garnet-1024a，而名为 `Garnet_1024_DM4x4` 的 KAT 集是未记录的第四个变体。

### 次要观察

- 附带 API 头文件对**所有**构建硬编码 `ALGORITHM_INSTANCE "Garnet"` 和 `DIGEST_BIT_LENGTH 512`；各实例名称和摘要宽度必须外部提供（NGCC 测试框架通过 `-DNGCC_INSTANCE`/`-DNGCC_DIGEST_BITS` 实现）。原样附带的 KAT 驱动只能通过编辑头文件重定向目标，ICCS 使用者看到的元数据对八个实例中的七个有误。
- `pad_message` 和 `pad_message2` 在 `Garnet_512.c` 和 `Garnet_512_512.c` 中**不是 static**（在 `Garnet_768.c`/`Garnet_1024.c` 中为 static），因此将两个速率变体链接在一起会因重复符号失败。这是 `README.txt` 构建步骤每次仅链接一个 `Garnet_512*.c` 的原因。
- 剩余块复制使用 `memcpy(lastblock, message + i, (byte_num & 0xf) + 1)`，当 `mlength % 8 != 0` 时，比消息所含字节多一个。实现始终对通过 `calloc` 分配的 `msg_len_bytes + 256` 暂存副本进行哈希，因此额外字节保证为零，不发生越界读取；直接对调用者缓冲区调用内部 `Garnet_*()` 函数则会多读一个字节。
- `mlength` 以单个 64 位字传递（`msglen.v[0] = mlength`、`v[1] = 0`），符合规范最大 2^64 − 1 位的要求。
- `CryptHash()` 对不支持的摘要长度打印误导性错误（“仅支持 768 位”）。

### 未验证

- 使用代码轮函数重新计算起始状态：计数器 0–4（t0 = 512）和 Garnet-1024a（t0 = 1024）与第 2.3 节一致；Garnet-768 仅在 t0 = 512 时一致（b）。t0 = 768 时，其 16 个状态字均不一致。
- 阅读了 `gf128_mul_alpha_aa_*` 辅助函数的域约简多项式，但未用测试向量验证。
- §4 的 MILP 活跃 S 盒界；参数表中的数值来自规范自身声明。
