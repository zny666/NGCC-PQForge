# hash-10 FEILIAN 算法概述

[English](pseudocode-en.md)

HAIFA 风格迭代哈希：采用单个 1024 位压缩函数 **FEILIAN-f(h, m, tw)**，包含 1024 位链接状态、1024 位消息块和 256 位微调值 `tw = (ver, flag, t0, t1)`，微调值携带实例版本、末块标志以及已处理消息位数的 128 位计数器。内部状态为 4 x 4 个 64 位字矩阵，压缩函数执行 5 个阶段 x 4 轮 = 20 轮 ARX SubColumn / ShiftRow / AddConstant 结构，以 Davies–Meyer 风格前馈 `h' = h XOR v5` 收尾。三个实例共享一个压缩函数；仅 `ver` 和最终 1024 位状态的输出长度不同。

规范：`hash-10-spec.pdf`（68 页），第 2 章（§2.1 常量、§2.2 压缩函数、§2.3 哈希函数），声明位于 §4.1 / 表 4.1。规范为英文。

## 参数

| 参数 | FEILIAN-512 | FEILIAN-768 | FEILIAN-1024 | 含义 |
|---|---|---|---|---|
| 链接状态 | 1024 | 1024 | 1024 | 4 x 4 个 64 位字矩阵 |
| 消息块（“速率”） | 1024 | 1024 | 1024 | 每次压缩调用吸收的位数 |
| 容量 | 不适用 | 不适用 | 不适用 | 非海绵结构；HAIFA 迭代 |
| 微调值 | 256 | 256 | 256 | `(ver, flag, t0, t1)` |
| `ver` | 0x200 | 0x300 | 0x400 | = 512 / 768 / 1024 |
| 阶段数 x 轮数 | 5 x 4 = 20 | 5 x 4 = 20 | 5 x 4 = 20 | §2.2.4 |
| 计数器 t | 128 位 | 128 | 128 | 已处理消息位数 |
| 规范摘要 | 512 (= h0..h7) | 768 (= h0..h11) | 1024 (= h0..h15) | 截断最终状态 |
| OBSERVED 中的 digest_bits / _bytes | 512 / 64 | 768 / 96 | 1024 / 128 | 与规范一致 |
| 声称的碰撞安全性 | 256 | 384 | 512 | 表 4.1 |
| 声称的原像安全性 | 512 | 768 | 1024 | 表 4.1 |
| 声称的第二原像安全性 | 512 | 768 | 1024 | 表 4.1 |
| 最大消息长度 | < 2^128 位 | | | §2.3 |

OBSERVED 中全部摘要大小均与规范一致。

## 伪代码

### 填充与迭代（规范 §2.3）

```
Split M into 1024-bit blocks M_0 || M_1 || ... || M_l
If |M_l| < 1024:  M_l' = M_l || 0...0      (zero bits, up to 1024)
else:             M_l' = M_l
# NO 10* bit, NO length block: unambiguity comes from the counter t and flag

h_0  = IV ;  t = 0 ;  flag = 0x0000000000000000
for i = 0 .. l-1:
    t   = t + 1024
    tw  = (ver, flag, t0, t1)
    h_{i+1} = FEILIAN-f(h_i, M_i, tw)
t    = t + |M_l|                       # BIT length of the unpadded last block
flag = 0xFFFFFFFFFFFFFFFF
tw   = (ver, flag, t0, t1)
h_{l+1} = FEILIAN-f(h_l, M_l', tw)

digest = h0 || ... || h_{d-1},   d = 8 / 12 / 16 words for 512 / 768 / 1024
```

### 压缩函数（规范 §2.2.4）

```
FEILIAN-f(h, m, tw):
    v0 = h
    v1 = P_0(v0, m) ; v2 = P_1(v1, m) ; v3 = P_2(v2, m)
    v4 = P_3(v3, m) ; v5 = P_4(v4, m)          # the SAME m in every phase
    return v0 XOR v5                            # feed-forward

P_i(v, m):  v = R_xor(v, m) ; v = R(v) ; v = R(v) ; v = R(v)     # 4 rounds

R_xor(v, m):                       R(v):
    v = v (+) m0..m7                   v = SC(v)
    v = SC(v) ; v = SR(v)              v = SR(v)
    v = v (+) m8..m15                  v = SC(v)
    v = SC(v) ; v = SR(v)              v = SR(v)
    v = AC(v)                          v = AC(v)

  (+) injects a half-block into rows 0 and 2 only:
      row0 ^= (m0,m1,m2,m3)   row2 ^= (m4,m5,m6,m7)     [first half]
      row0 ^= (m8..m11)       row2 ^= (m12..m15)        [second half]
```

### 各层（规范 §2.2.2）

```
SubColumn SC, per column (a1, b1, a0, b0) = (v[0][c], v[1][c], v[2][c], v[3][c]):
    a1 = a1 + b1                     # + is mod 2^64
    s0 = a1
    a0 = a0 + b0
    b0 = b0 XOR s0 ;  b0 = b0 >>> 8
    a0 = a0 + Sigma0(b0)             # Sigma0(x) = x ^ (x>>>5)  ^ (x>>>48)
    s1 = a0
    b1 = b1 XOR s1 ;  b1 = b1 >>> 63
    a1 = a1 + Sigma1(b1)             # Sigma1(x) = x ^ (x>>>11) ^ (x>>>40)

ShiftRow SR: rotate row i left by i positions (row 0 unchanged)

AddConstant AC (spec §2.2.2):
    row0 ^= (0, 0, 0, 0)
    row1 ^= (ver, flag, t0, t1)                  <-- tweak in ROW 1
    row2 ^= (0, 0, 0, 0)
    row3 ^= (C0', C1', C2', C3')                 <-- constants in ROW 3
  where at phase i, (C0',C1',C2',C3') = (C_{i%4}, C_{(i+1)%4}, C_{(i+2)%4}, C_{(i+3)%4})
```

常量：`IV` = frac(pi) 的前十六个 64 位字；`Const = (C0..C3)` = frac(sqrt(2)), frac(sqrt(3)), frac(sqrt(5)), frac(sqrt(7))。

## 实现与规范对比

已审查源代码：`hash-10/src/FEILIAN{512,768,1024}/CryptHash_AlgorithmInstance.c`（367 行；三个文件除 `FEILIAN_VERSION`、`HASH_BYTES`、`HASH_ROWS` 和注释外相同）。行号来自 512 文件。

已验证的一致项：

- `TOTAL_ROUNDS 20`，五个 4 轮阶段，通过 `rnd % 4 == 0` 选择 `round_with_msg`（第 281–288 行），与 §2.2.4 / Phase 定义一致。
- 阶段常量 `rc_groups[5] = { RC1, RC2, RC3, RC4, RC1 }`（第 279 行），其中 `RC1..RC4` 为 `Const` 的四个循环旋转（第 144–162 行），与 i = 0..4 时的 `(C_{i%4}, C_{(i+1)%4}, C_{(i+2)%4}, C_{(i+3)%4})` 一致。四个 `Const` 值与规范 `C0..C3` 完全相同。
- `sbox_column()`（第 179–187 行）忠实转录规范 `SubColumn`，按规定采用 `Sigma0 = x ^ (x>>>5) ^ (x>>>48)` 和 `Sigma1 = x ^ (x>>>11) ^ (x>>>40)`（第 46–54 行），列映射为 `(a1,b1,a0,b0) = (row0,row1,row2,row3)`。
- `shift_rows()`（第 199–212 行）产生的结果与规范显示的 `(v0,v1,v2,v3 / v5,v6,v7,v4 / v10,v11,v8,v9 / v15,v12,v13,v14)` 完全一致。
- `round_with_msg()` 将 `m0..m3` 注入第 0 行、`m4..m7` 注入第 2 行，随后在 SC/SR 后注入 `m8..m11` / `m12..m15`，与规范 `R_xor` 注入矩阵一致（第 1、3 行不接收消息）。
- `feilian_compress()` 保存 `h_initial`，最后执行 `add_state(h_out, h_initial)`，即 `h' = v0 XOR v5` 前馈。
- 各实例的 `ver` = 0x200 / 0x300 / 0x400；`flag` = 0 / 全一（第 267–269 行），与 §2.2.1 一致。
- 计数器：非末块加 1024，末块加 `msg_bits - i*1024`，即 `M_l` 未填充的位长（第 316–324 行），与 `t <- t + ||M_l||` 一致。`t0` 为高半部，`t1` 为低半部（`set_hash_bits`，第 133–138 行，以及 `flag_and_bits[2]/[3]`）。
- 摘要截断：`store_state()` 输出前 `HASH_ROWS` 行（2 / 3 / 4）= `h0..h7` / `h0..h11` / `h0..h15`，与 §2.3 一致。
- 末块处理：长度恰为 1024 整数倍的消息不增加额外块（`pad_bits = 0`），符合“若末块已满，则 M_l' = M_l”；空消息为一个全零块，`t = 0`。

### 差异 1（真实偏离，全部实例）：填充未对末尾不完整字节施加掩码，即**已定位的 `hash-unused-bits` 问题**

`pad_message()` 第 84–90 行：

```c
size_t msg_bytes = (msg_bits + 7) / 8;
...
*padded = (uint8_t *)calloc(*padded_len, 1);
memcpy(*padded, msg, msg_bytes);
```

整个最后字节被复制，因此声明消息末尾*之后*的 `8 - (msg_bits mod 8)` 位被吸收进压缩函数。其他任何地方均未对这些位施加掩码。

**规范在这里没有问题，错误在实现。** §2.3 将输入定义为位长 `< 2^128` 的位串 `M`，划分为 1024 位块，并用 `'0'` **位**填充末块（`M_l' <- M_l || 0...0`）；计数器更新 `t <- t + ||M_l||` 同样以位为单位。不存在可利用的不完整字节歧义：填充块必须是 `M_l` 后接零。附带 ICCS `README` 还规定了不完整字节的最高有效位优先约定，在该约定下，正确代码为

```c
if (msg_bits % 8) padded[msg_bytes-1] = msg[msg_bytes-1] & (0xFF << (8 - msg_bits % 8));
```

这是三个实例已记录的 `hash-unused-bits` 问题的来源（`hash-10/security_findings.md`）。与 hash-05 的填充不同，这里没有进位缺陷，声明消息位被保留；只有尾部垃圾泄露进来。计数器 `t` 仍区分不同长度消息，因此 `hash-zero-padding` 检查通过。

### 差异 2（真实偏离，全部实例）：AddConstant 层将微调值和轮常量放入错误的行

规范 §2.2.2 显示 `AC` 异或

```
row 0 : 0,   0,    0,  0
row 1 : ver, flag, t0, t1
row 2 : 0,   0,    0,  0
row 3 : C0', C1',  C2', C3'
```

`round_without_msg()`（第 226–229 行）和 `round_with_msg()`（第 249–252 行）均采用相反做法：

```c
for (int c = 0; c < MATRIX_COLS; c++) {
    state[1][c] ^= rc[c];                 /* constants -> row 1 */
    state[3][c] ^= flag_and_bits[c];      /* tweak     -> row 3 */
}
```

相对规范，第 1、3 行被交换。其他位置的状态行索引没有歧义且与规范一致（`FEILIAN_IV` 矩阵、消息注入行，以及摘要 = 第 0..k 行），因此这是真实不一致，而非转置约定。忠实于规范的实现会产生与附带 KAT 不同的摘要。从安全性看，两种位置可能强度相当（SubColumn 将第 0/2 行视为 `a` 字、第 1/3 行视为 `b` 字，因此交换将微调值从 `b1` 位置移到 `b0` 位置），但规范与代码定义了不同函数。

### 差异 3（规范笔误）：`IV7`

规范 §2.1 列出 `IV7 = 0x3D84D5B5B5470917`。实现使用 `0x3f84d5b5b5470917`（第 170 行）。文档称 IV 来自“pi 的前若干十进制数字”；frac(pi) 正确的第八个 64 位字为 `0x3F84D5B5B5470917`（知名 pi 字表含相同值，规范本身在 hash-06/hash-08 的相同表副本中也使用 `0x3F84D5B5B5470917`）。因此实现正确，**规范有一个半字节的笔误**。仅根据文档实现的人会产生与 KAT 不同的摘要。

### 次要观察

- 规范从未说明消息字节映射到 64 位字 `m0..m15` 的字节序，也未说明摘要字的序列化顺序。实现对每个 64 位字使用**小端**（`load_block`、`store_state`，第 60–68 / 115–127 行）。这是规范空缺，而非偏离。
- 计数器使用 `size_t msg_bits` 和两个 64 位累加器，高字只能由 `size_t` 值进位而递增，因此有效最大消息长度为 2^64 - 1 位，而非 §2.3 的 `< 2^128`。无法通过 ICCS API 达到，该 API 自身也以 `unsigned long long` 为上限。
- `CryptHash()` 接受任意 `0 < digest_len_bits <= DIGEST_BIT_LENGTH` 并截断（对最后不完整字节施加掩码），而非要求相等。无害，但不符合该 API 的通常约定。
- 当 `msg_bits` 不是 8 的倍数时，`pad_message()` 多分配一个字节（`msg_bytes + ceil(pad_bits/8)`）；块数和所有读取仍在边界内，因此只是内存浪费。

### 未验证

- 剩余 15 个 `IV` 字与 pi 展开值的对比（仅因 `IV7` 不同而交叉检查了它）。
- 不可区分性论证（§4.3）和 §4.6 的专用攻击；参数表中的数值来自规范本身的声明。
