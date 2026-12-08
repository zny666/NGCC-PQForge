# hash-12 Iphe 算法概述

[English](pseudocode-en.md)

带**容量前馈**的海绵结构（"Sponge-F"，与 hash-09 Eijen 属于同一家族）：每次置换调用前保存状态容量部分，调用后异或回去，摘要从**容量**而非速率部分挤出。这将原像安全性提升至 ≈ d，第二原像安全性提升至 `min{d, c - log2 L}`，因此容量只需 `c = d + tau` 且 `tau = 64`，而非 `c >= 2d`。置换为纯 ARX 设计，作用于 32 x 64 位字：5 个大轮，每个包含 5 个小轮；小轮 `ir` 使用分组跨度 `l = 2^(ir+1)`，将每组混入经位反转置换得到的目标组，旋转每个字，再应用完美字洗牌。

规范：`hash-12-spec.pdf`（39 页），§2（参数、端序、填充）、§3（算法 1，Sponge-F）、§4（置换组件 AC/GM/WR/WP），声明位于 §6.1 / 表 4。规范为英文。

## 参数

`Iphe[w, n, d, tau, Nr]`，其中 `b = nw`、`nr = log2 n`、`c = d + tau`、`r = b - c`。所有提交实例均采用 `w = 64`、`n = 32`、`tau = 64`、`Nr = 5`，故 `b = 2048`、`nr = 5`。

| 参数 | Iphe-512 | Iphe-768 | Iphe-1024 |
|---|---|---|---|
| 状态宽度 b | 2048 | 2048 | 2048 |
| 字数 n / 字大小 w | 32 / 64 | 32 / 64 | 32 / 64 |
| 容量 c = d + 64 | 576 | 832 | 1088 |
| 速率 r = 1984 − d | 1472 | 1216 | 960 |
| 速率字数/容量字数 | 23 / 9 | 19 / 13 | 15 / 17 |
| 大轮数 Nr | 5 | 5 | 5 |
| 每个大轮的小轮数 | 5 | 5 | 5 |
| 小轮总数 | 25 | 25 | 25 |
| 旋转常量 | rho_i = ((7i) mod 32) + 16 | 相同 | 相同 |
| 规范摘要 d | 512 | 768 | 1024 |
| OBSERVED 中的 digest_bits / _bytes | 512 / 64 | 768 / 96 | 1024 / 128 |
| 所需挤出块数 | 1（c > d） | 1 | 1 |
| 声称的碰撞安全性 | 256 | 384 | 512 |
| 声称的原像安全性 | 512 | 768 | 1024 |
| 声称的第二原像安全性 | 512 | 768 | 1024 |
| 声称的量子碰撞/原像安全性 | 128 / 256 | 192 / 384 | 256 / 512 |

OBSERVED 中全部摘要大小均与规范一致（规范表 2）。每个实例均满足 `c > d`，因此一次挤出产生整个摘要，无需额外置换调用。

## 伪代码

### 端序（规范 §2.2）和填充（规范 §2.3）

```
Bits are LSB-first inside a byte internally: bits x0..x7 -> byte
  x0*2^0 + ... + x7*2^7 ; eight bytes -> one little-endian 64-bit word.
The ICCS API delivers a message MSB-first within each byte, so the
implementation reverses the bit order of every input byte. Output bytes are
NOT bit-reversed.

Padding(m), |m| = l:                    # "1 0* 1", not the usual 10*
    append one 1 bit
    append k zero bits, k smallest >= 0 with l + 1 + k + 1 == 0 (mod r)
    append one more 1 bit
```

### Sponge-F（规范算法 1）

```
Hash(m):
    S = 0^2048 ;  H = empty                      # no IV
    m' = Padding(m) ;  t = |m'|/r
    m' = B(0) || ... || B(t-1),  |B(i)| = r,  B(i) = B(i)_0 .. B(i)_{r/w-1}

    # absorbing
    for i = 0 .. t-1:
        for j = 0 .. r/w-1:  S_j ^= B(i)_j        # rate words only
        C = S AND Mc                              # Mc = 0^r || 1^c
        S = f(S)
        S = S XOR C                               # capacity feed-forward

    # squeezing, from the CAPACITY
    while |H| < d:
        H = H || S_{r/w} || ... || S_{n-1}        # c bits per squeeze
        if |H| >= d: return H[0 : d-1]
        C = S AND Mc ; S = f(S) ; S = S XOR C
```

### 置换 f（规范 §4）

```
rnd = WP o WR o GM o AC                # i.e. AC, then GM, then WR, then WP
Rnd = rnd^nr        f = Rnd^Nr         # 5 x 5 = 25 small rounds

small round (large round Ir, small round ir):   l = 2^(ir+1), groups = n/l

AC:  for each group i:  S_{i*l} ^= alpha[i] XOR beta[ir] XOR gamma[Ir]
       alpha[0..15], beta[0..4], gamma[0..4] = 26 consecutive 64-bit words
       of frac(pi)

GM:  treeSum        TS_1(a) = S_a
                    TS_l(a) = TS_{l/2}(a)  +  TS_{l/2}(a+l/2)   if s odd   (l = 2^s)
                    TS_l(a) = TS_{l/2}(a) XOR TS_{l/2}(a+l/2)   if s even
     target group   q = log2(n/l),  D_l(i) = rev_q((rev_q(i)+1) mod 2^q)
                    ("increment the group index with carry from the MSB down")
     writeback      u_i = TS_l(i*l),  d = D_l(i)*l,  mu_j = 1 + 2^(j+1)
                    T_d     = S_d     +   mu_0 * u_i           # mu_0 = 3
                    T_{d+j} = S_{d+j} XOR mu_j * u_i,  1 <= j < l
                    (mu_j * u = u + (u << (j+1)), plain left shift)
                    all right-hand S are the pre-GM state; then S <- T

WR:  S_i = S_i <<< rho_i,  rho_i = ((7i) mod n) + (w-n)/2 mod w  = (7i mod 32) + 16

WP:  perfect shuffle:  S'_i = S_{2i} (i < n/2),  S'_i = S_{2(i-n/2)+1} (i >= n/2)
```

## 实现与规范对比

已审查源代码：`hash-12/src/Iphe-{512,768,1024}/CryptHash_AlgorithmInstance.c`（196 行；三个文件**逐字节相同**，仅头文件中的 `ALGORITHM_INSTANCE` / `DIGEST_BIT_LENGTH` 不同）。代码高度压缩（用单行递归 `S()` 实现 treeSum，用位操作循环实现 `D_l`），因此通过展开检查了每个组件。

已验证的一致项：

- `rate_bits = 2048 - digest_len_bits - 64`（第 149 行）得到 1472 / 1216 / 960，三个实例均与规范表 2 一致；`capacity_words = 32 -
  rate_words` 得到 9 / 13 / 17。
- `C[26]`（第 12–39 行）与规范表 3 完全一致：`C[0..15] = alpha`、`C[16..20] = beta`、`C[21..25] = gamma`；AC 行 `x[j] ^= C[j/g] ^ C[16+i] ^ C[21+r]`（第 62 行）恰为作用于每组首字的 `rc[i, ir, Ir] = alpha[i] XOR beta[ir] XOR gamma[Ir]`。
- `g = 2 << i`（第 59 行）给出跨度 2、4、8、16、32，与 `l = 2^(ir+1)` 一致。
- 递归 treeSum `S(x, k)`（第 46–50 行）在减半后根据 `k & 10` 选择 `+` 或 `^`。对 l = 2,4,8,16,32 展开得到 ADD、XOR、ADD、XOR、ADD，与规范的 `TS2 = +, TS4 = ^, TS8 = +, TS16 = ^, TS32 = +` 完全一致。
- 对 `l = 4`（8 组）手工展开了目标组计算 `for (k = 32; k > (l|g); ) { k >>= 1; l ^= k; }`（第 66–70 行）：它将组索引 `0,1,2,3,4,5,6,7` 映射到 `4,5,6,7,2,3,1,0`，**恰为规范 §4.2 给出的 `D_4` 示例**。
- 写回（第 71–76 行）：`j = 0` 时 `y[d] = x[d] + 3*s`（`mu_0 = 3`），`k >= 1` 时 `y[d+k] = x[d+k] ^ (s + (s << (k+1)))`（`mu_k = 1 + 2^(k+1)`，按规范建议展开）。全部读取来自 GM 前数组 `x`，全部写入 `y`，遵循“右侧全部 `S_j` 均指进入 GM 前的状态”。
- WR（第 79–80 行）：`rotl64(y[j], (7*j % 32) + 16)`，与 `rho_i` 一致。
- WP（第 82–83 行）：`x[j/2 + (j%2)*16] = y[j]`，与 `T_{i/2} <- S_i`（偶数）和 `T_{16 + (i-1)/2} <- S_i`（奇数）一致。
- 轮结构（第 57–58 行）：5 个大轮 x 5 个小轮 = 25 次按此顺序应用 `AC, GM, WR, WP`，与 `rnd = WP o WR o GM o AC`、`f = (rnd^5)^5` 一致。
- 初始状态全零（`word_t state[32] = {0}`，第 139 行），与 `S <- 0^b` 一致；无 IV。
- 容量前馈（第 165–171、183–189 行）：消息异或后、`f` 之前保存容量字，再异或回去，恰为 `C <- S AND Mc; S <- f(S); S <- S XOR C`。
- 填充：`padding_blocks = (remaining_bits > rate_bits - 2) ? 2 : 1`（第 155 行）正确为两个填充 `1` 位预留空间，`load_final_word()`（第 110–126 行）设置位 `remaining_bits`（第一个填充 1）、位 `final_bits - 1`（第二个填充 1），有消息处填入消息位，其他位置为零，恰为 `m || 1 || 0^k || 1`。
- 端序：`load_message_word()` 对每个输入字节进行位反转，然后以小端打包（第 100–108 行）；`store64_le()` 以小端写入摘要字，**不**进行位反转（第 128–134 行）。两者均与 §2.2 的“实现反转每个输入字节的位序。输出字节不额外进行位反转”一致。
- 摘要提取：从 `state[rate_words]` 开始取 `out_words = d/64` 个容量字（第 192–193 行），即容量的前 `d` 位；由于 `c > d`，一次挤出足够，无需额外置换，与算法 1 一致。
- **正确处理不完整字节输入。** 仅在 `local_pos < remaining_bits` 时通过 `get_message_bit()` 逐位读取消息（第 120–122 行），因此从不读取 `msg_len_bits` 以外的位。由于每种速率均为 64 的倍数，完整块始终包含完整字节。
- `CryptHash()` 拒绝 `digest_len_bits != DIGEST_BIT_LENGTH`、NULL 摘要和非零长度的 NULL 消息。

**hash-12 未发现偏离规范。** 每个参数、常量、组件、填充规则、前馈和挤出规则均与文档一致。

### 次要观察（非偏离）

- treeSum 运算符选择器 `k & 10` 仅在 `k <= 16`（即 `n <= 32`）时恰好给出正确奇偶性。对假设的 `n = 128` 实例（`l = 64`、`s = 6`，规范要求 XOR），`64 & 10 == 0` 将选择 ADD。文件其余部分也硬编码 `32`，因此该参考代码并未真正参数化通用 `Iphe[w,n,d,tau,Nr]` 家族，仅参数化了三个提交实例。
- `rotl64(x, n)` 在 `n == 0` 时会有未定义行为，但 `rho_i = (7i mod 32) + 16` 位于 `[16, 47]`，因此无法触发。
- `word_t feed_forward[17]` 恰好容纳最大容量（Iphe-1024 的 17 个字）；假设的更大容量实例会溢出。
- 三个实例附带逐字节相同的 `.c` 文件，因此参数抽查同时适用于三者。

### 未验证

- 26 个常量已与规范表 3 比较，但未从 pi 的二进制展开重新计算。
- §6.2 的差分/线性/代数次数分析，以及 [6] 的 Sponge-F 界；参数表中的数值来自规范自身声明。
- 未重新推导 KAT 文件；符合性由测试框架报告（`RESULTS.md`）。
