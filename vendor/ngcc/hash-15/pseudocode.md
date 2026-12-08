# hash-15 Litchi 算法概述

[English](pseudocode-en.md)

海绵风格哈希家族，基于 1600 位 SPN 置换 `P`（ι、χ、θ、π 共 16 轮）。模式为*容量上带类似 Davies–Meyer 前馈的海绵结构*（"Sponge-FP,pd" 变体）：每次置换调用后覆盖速率部分，将容量与之前的容量异或。挤出采用**并行计数器模式**：每个 `c` 位输出块均为对 `S_{l-1} ⊕ (M_{l-1} ‖ [i]_c)` 的独立置换调用。

Litchi 与 hash-14（Laurus）为同系列候选，采用**完全相同的置换 P**（相同的 5 位 S 盒、相同的五个 `Theta[t0..t4]` 参数向量、相同 π、相同的 GF(2^64) 上 16 个轮常量 `RC_r = 2^r ⊙ e_frac`）；仅工作模式不同。

规范：`hash-15-spec.pdf`（42 页，英文），第 2.2–2.5 节。

## 参数

| 参数 | Litchi-512 | Litchi-768 | Litchi-1024 | Litchi-XOF | 含义 |
|---|---|---|---|---|---|
| b（状态宽度） | 1600 | 1600 | 1600 | 1600 | `P: {0,1}^1600 -> {0,1}^1600` |
| c（容量） | 576 | 832 | 1088 | 1024 | 第 2.4 / 2.5 节 |
| r = 1600 - c（速率） | 1024 | 768 | 512 | 576 | 每次调用吸收的位数 |
| N（轮数） | 16 | 16 | 16 | 16 | 第 2.3 节 |
| fid | 0 | 0 | 0 | 1 | 哈希与 XOF 的区分 |
| 挤出块 | c = 576 | c = 832 | c = 1088 | c = 1024 | 第 2.2 节步骤 (4) |
| 摘要 `|h|` | 512 | 768 | 1024 | 任意 | fid=0 时必须满足 `|h| <= c-64` |
| 声称的碰撞安全性（经典） | 256 | 384 | 512 | min(d/2,512) | 表 4-11 |
| 声称的原像安全性 | 512 | 768 | 1024 | min(d,1024) | 表 4-11 |
| 声称的第二原像安全性 | 512 | 768 | 1024 | min(d,960) | 表 4-11 |
| 声称的碰撞安全性（量子） | 128 | 192 | 256 | min(d/4,256) | 表 4-11 |

摘要长度，规范与已构建参考库的对比（`OBSERVED/hash-15.txt`）：

| 实例 | ALGORITHM_INSTANCE | 实现 c | 规范 d | 实现 digest_bits | 实现 digest_bytes | 是否一致 |
|---|---|---|---|---|---|---|
| Litchi-512 | litchi_512 | 576 | 512 | 512 | 64 | 是 |
| Litchi-768 | litchi_768 | 832 | 768 | 768 | 96 | 是 |
| Litchi-1024 | litchi_1024 | 1088 | 1024 | 1024 | 128 | 是 |
| Litchi-XOF | litchi_xof | 1024 | 任意 | 1024 | 128 | 是（库固定 d = 1024） |

注意 fid = 0 时的约束 `|h| <= c-64` 对三个哈希均成立（512<=512、768<=768、1024<=1024），且每种情况均取等号。

## 伪代码

### 置换 `P`（第 2.3 节）：与 Laurus 相同，状态 = 25 个 64 位通道
```
for r = 0 .. 15:
    iota:  A[0][0] ^= RC_r                       # RC_r = 2^r (*) 0xb7e151628aed2a6a
                                                 # in GF(2)[x]/(x^64+x^63+x^62+x^54+x^40+x^35+x^15+x+1)
    chi (320 parallel 5-bit S-boxes, plane-wise):
           B[0] = A0&A2&A3 ^ A2&A3&A4 ^ A0&A4 ^ A3&A4 ^ A1
           B[1] = A1&A3&A4 ^ A0&A1 ^ A2
           B[2] = A1&A2 ^ A3
           B[3] = A2&A3 ^ A4
           B[4] = A3&A4 ^ A0
    theta (per plane i, params t0..t4):
           E = X0^..^X4 ;  F = XOR_j (Xj <<< tj) ;  Yj = Xj ^ (E >>> tj) ^ F
           params: [31,1,4,21,22] [19,12,15,34,13] [28,35,58,9,23]
                   [55,18,5,27,44] [14,43,53,20,25]
    pi:    B[i][j] = A[(i+2j) mod 5][(3i+3j) mod 5]
```

### Hash / XOF：`h = Litchi[c,fid](M, |h|)`（第 2.2 节，步骤 (1)–(5)）
```
r = 1600 - c

# (1) padding — plain 10* to a multiple of r, no length encoding
Mpad = M ‖ 1 ‖ 0^(r-1-(|M| mod r)) = M_0 ‖ .. ‖ M_{l-1},  l = ceil((|M|+1)/r)

# (2) initial state — the ONLY domain separation between instances
S_0 = [ 2^63 * fid + c ]_1600           # 1600-bit big-endian integer

# (3) absorb blocks M_0 .. M_{l-2}   (the LAST block M_{l-1} is not absorbed here)
for i = 1 .. l-1:
    S_i = P( S_{i-1} XOR (M_{i-1} ‖ 0^c) )  XOR  (0^r ‖ LSB_c(S_{i-1}))
                                            #  ^ DM-like capacity feed-forward

# (4) squeeze — parallel, counter-indexed, one permutation call per block
for i = 1 .. ceil(|h|/c):
    ST  = S_{l-1} XOR ( M_{l-1} ‖ [i]_c )   # counter XORed into the capacity
    h_i = LSB_c( P(ST) ) XOR LSB_c(ST)

# (5)
return MSB_|h|( h_1 ‖ h_2 ‖ ... )
```
可变摘要长度：仅 `Litchi-XOF`（fid = 1、c = 1024）可变。较短 XOF 输出是较长输出的前缀，符合定义的 XOF 语义，规范中仅有一个 `Litchi-XOF` 对象。四个实例通过 `S_0 = [2^63·fid + c]_1600` 分离：三个哈希的 `c` 不同，XOF 的 `fid` 不同，因此在构建库中均输出 1024 位的 `Litchi-XOF`（c = 1024、fid = 1）和 `Litchi-1024`（c = 1088、fid = 0），初始状态与速率*均*不同，任一输出均非另一个的截断。

## 实现与规范对比

已检查：`src/Litchi-512/litchi_512.c` 及 768/1024/XOF 文件。Diff 显示四者仅最终包装调用不同：`litchi(h, 512, in, inlen, 576, 0)` / `(768, …, 832, 0)` / `(1024, …, 1088, 0)` / `litchi(out, outlen, in, inlen, 1024, 1)`。`CryptHash_AlgorithmInstance.c` 是 3 行包装；`drng.c`/`KAT_CryptHash.c` 为 KAT 测试框架。

已验证的一致项：

- **轮数：** `#define NROUNDS 16` = 规范 N = 16（`litchi_512.c`）。完整轮数。
- **置换：** χ、θ（全部 25 个旋转常量）、π 和 16 个轮常量与第 2.3 节 / 表 2-1 / 表 2-2 完全一致。我将置换源代码与 Laurus 的 `F1600_StatePermute` 比较，除空白外逐字节相同，与两份规范包含相同第 2.3 节一致。
- **速率/容量：** `r = 1600 - c` 及每实例 `c` 值 576 / 832 / 1088 / 1024 与第 2.4 节和第 2.5 节完全一致。无不一致。
- **初始状态/域分离：** `S[24] = (fid << 63) + c` = `S_0 = [2^63·fid + c]_1600`（字 24 为最低有效通道）。
- **吸收：** 速率字 `A[j] = M[j] ^ S[j]`，容量字 `A[j] = S[j]`，置换后在速率部分执行 `S[j] = A[j]`，容量部分执行 `S[j] ^= A[j]`，就是步骤 (3) 的 `P(S ⊕ (M‖0^c)) ⊕ (0^r ‖ LSB_c(S))`。
- **块数：** 吸收循环执行 `floor(|M|/r)` 次，对每个 `|M|`（包括 `|M| = 0` 和 `|M|` 为 `r` 倍数时），该数均等于 `l = ceil((|M|+1)/r)` 中的 `l-1`，因此恰好吸收 `M_0..M_{l-2}`，而 `M_{l-1}` 为用于挤出的填充尾部，符合规范要求。
- **填充：** 普通 `10*` 填充至 `r` 的倍数，使用位级尾部掩码 `in[pos/8] & (0xFF << (8-pos%8)) | 1 << (7-pos%8)`，尾部字节对齐时使用 `0x80`。与第 2.2 节“填充”一致。按规范不使用长度编码。
- **挤出：** 构造 `ST` 前执行 `S[24] ^= i+1`（因此计数器同时属于 `P(ST)` 和 `LSB_c(ST)` 前馈，与步骤 (4) 一致），置换后对容量字执行 `A[j] ^= S[j]`，输出 `A[r/64 .. 24]` = `LSB_c`，再恢复 `S[24]`。计数器从 1 开始（循环 `i` 从 0 开始，使用 `i+1`），符合规范 `1 <= i <= ceil(|h|/c)`。
- **输出截断：** `MSB_|h|`，对最后不完整字节施加位级掩码。

差异：**未发现。** 轮数、填充规则、速率/容量划分、域分离常量和计数器模式挤出均与规范完全一致；未将规范要求变化的内容硬编码（不同于 Laurus 的 `g1` 固定常量 1088，Litchi 的挤出正确地对每实例使用 `c/64` 个字）。

说明（非偏离）：

- Litchi-512/768/1024 的 `CryptHash()` 忽略 `digest_len_bits` 参数，始终写入 `DIGEST_BIT_LENGTH/8` 字节；调用 `litchi_xof` 时传入编译期 `DIGEST_BIT_LENGTH`（1024）而非调用者值，因此共享库将 XOF 固定为 1024 位。与 hash-14 采用相同 API 简化。
- `ROL/ROR` 在旋转 0 位时会有未定义行为；没有 `theta` 常量为 0。
- Litchi 声称的量子碰撞抗性（表 4-11）为 `c/4`，*低于*通用的 `2^{|h|/3}`；规范承认这是证明带来的结果。未独立检查。
- 未验证：第 4.1.1 节的模式安全性证明和第 4.1.2 节的置换密码分析。由于 Litchi 与 Laurus 共享相同置换，关于 `P` 的任何结构性结果（例如 Laurus 规范报告的完整 16 轮零和区分器）均适用于两者。
