# hash-07 Dragon 算法概述

[English](pseudocode-en.md)

基于置换的哈希/XOF 家族，采用作者的 **sponge-forward** 模式 `Sponge-F^{P,pd10*}`（Guo 等，CRYPTO 2026）：在普通海绵结构中，每次置换调用后，将置换前状态的*内部*（容量）部分前馈并异或回内部部分。前馈将（第二）原像安全性从经典的 c/2 提升至 ≈ min{c, h}，因此 1600 位状态足以满足 1024 位原像安全目标。底层原语为 **Dragon-p**，即作用于 5×5 个 64 位通道数组的 16 轮 ARX 置换。

规范：`hash-07-spec.pdf`（42 页），§2（图 1、§2.4 置换、§2.5 哈希实例化、§2.6 XOF、§2.7 声明）。规范为英文。下述比较采用的实现树为 `Dragon/Implementations and Test_vector/Dragon-x86/`。于 2026-11-17 审查了 `Dragon-ARM/` 树以及优化实现和附加实现：ARM 参考源代码除空白外与 x86 相同，两棵树中的优化和附加源代码均为普通 C，且在从 0 到 4,200 位的所有消息长度上，每份实现均与 x86 参考实现一致。

## 参数

六个实例均采用 b = 1600 位和相同的 16 轮 Dragon-p；仅 c、r、IV 和输出规则不同。

| 参数 | Dragon-512 | Dragon-768 | Dragon-1024 | XOF-256 | XOF-384 | XOF-512 |
|---|---|---|---|---|---|---|
| 状态宽度 b | 1600 | 1600 | 1600 | 1600 | 1600 | 1600 |
| 容量 c | 576 | 832 | 1088 | 576 | 832 | 1088 |
| 吸收速率 r | 1024 | 768 | 512 | 1024 | 768 | 512 |
| n_c = c/64 | 9 | 13 | 17 | 9 | 13 | 17 |
| n_r = r/64 | 16 | 12 | 8 | 16 | 12 | 8 |
| 轮数 | 16 | 16 | 16 | 16 | 16 | 16 |
| 挤出速率 r' | —（单次读取） | — | — | 1280 | 1152 | 1024 |
| 规范摘要长度 | 512 | 768 | 1024 | ν（任意） | ν | ν |
| OBSERVED 中的 digest_bits | 512 | 768 | 1024 | **1280** | **1152** | **1024** |
| digest_bytes | 64 | 96 | 128 | 160 | 144 | 128 |
| 声称的碰撞安全性 | 256 | 384 | 512 | — | — | — |
| 声称的原像安全性 | 512 | 768 | 1024 | — | — | — |
| 声称的通用安全级别 log2 Q | — | — | — | 256 | 384 | 512 |

**关于 XOF 名称和 OBSERVED 摘要长度的说明。** `Dragon-XOF-256/
384/512` 表示*安全级别*（log2 Q，规范表 6），而非输出长度。ICCS 单次调用 API 报告的数值是挤出速率 r'，即一个挤出块，分别为 1280 / 1152 / 1024 位（规范表 6）。因此 XOF-256 的 `digest_bits` 大于 XOF-512。这符合规范，但对阅读元数据的人而言存在命名陷阱；实现确实支持任意 ν（见下文）。

## 伪代码

### 模式：sponge-forward（规范图 1）

```
Sponge-F^{P,pd10*}(M, nu):
    (M[1..L]) <- split_r( pd10*(M) )            # pd10*(M) = M || 1 || 0^(r-((|M|+1) mod r))
    X <- 0^r || IV                              # rate zero, capacity = public IV
    # --- absorb ---
    for i = 1..L:
        if i != L:  X <- X XOR (M[i] || 0^c)
        else:       X <- X XOR (M[i] || C)      # C = 0^(c-1)||1, final-block domain constant
        X <- P(X) XOR (0^r || right_c(X))       # <-- the feed-forward; right_c(X) is the
                                                #     inner part BEFORE the permutation
    # --- squeeze ---
    lambda <- ceil(nu / r')
    for i = 1..lambda:
        Z[i] <- right_{r'}(X)
        if i < lambda:  X <- P(X) XOR (0^r || right_c(X))
    return left_nu( Z[1] || ... || Z[lambda] )
```

对于 h < c 的固定输出实例，整个摘要只需一次 `right_h(X)` 读取，因此挤出无需额外置换调用。

### 填充与末块规则（规范 §2.5.3）

```
t = |M| mod r
  0 < t < r-1 : final block = M_rem || 1 || 0^(r-t-1)      ; domain constant C applied
  t = r-1     : block  = M_rem || 1                        ; C NOT applied here,
                then one extra block 0^r                   ; C applied to that block
  t = 0       : one extra block 1 || 0^(r-1)               ; C applied
```

`C` 异或到通道 `S[0,0]` 的最低有效位。

### 通道布局（规范 §2.5.2、§2.5.4）

```
linear lane index l(x,y) = x + 5y           # 0..24, S[0,0] .. S[4,4]
capacity = lanes 0 .. n_c-1                 # lane j holds IV_j at initialization
rate     = lanes 25-n_r .. 24
message block M' = M_{n_r-1} || ... || M_0  # M_{n_r-1} = most significant, first on the wire
    M_i  ->  lane  k_i = 25 - n_r + i
digest (fixed output, n_d = h/64 lanes):
    D = D_{n_d-1} || ... || D_0,  D_j = lane j,  each lane serialized MSB-first
```

### 置换 Dragon-p（规范 §2.4）

```
P = R_15 o ... o R_0 ,   R_i = phi o iota_i          # 16 rounds
iota_i:  S[0,0] ^= RC_i                              # RC_i = 0x0F,0x1E,0x2D,...,0xF0 (i*15+15)
phi   =  Col o Diag
    Diag_j(T) = Update( S[0,j], S[1,j+1], S[2,j+2], S[3,j+3], S[4,j+4] ), j=0..4
    Col_x(U)  = Update( T[x,0], T[x,1], T[x,2], T[x,3], T[x,4] ),         x=0..4

Update(a,b,c,d,e):                                   # + is mod 2^64, <<< is rotl
    b += e ;  d = (d <<< 33) ^ b
    a += d ;  c = (c <<< 24) ^ a
    e += c ;  b = (b <<< 10) ^ e
    d += b ;  a = (a <<< 1)  ^ d
    c += a ;  e = (e <<< 49) ^ c
    # (r_a, r_b, r_c, r_d, r_e) = (1, 10, 24, 33, 49)
```

## 实现与规范对比

已审查源代码：`hash-07/src/Dragon-*/CryptHash_AlgorithmInstance.{c,h}`。Dragon-512 / -768 / -1024 的 `.c` 文件相同（191 行）；三个 XOF 实例共享第二个 245 行版本，增加了真正的多块挤出循环。全部实例参数位于头文件。

已验证的一致项：

- `TOTAL_ROUNDS 16`、`RC[16]`（c 文件第 18–25 行）与规范表 3 完全一致，`ra,rb,rc,rd,re = 1,10,24,33,49`（第 28 行）与规范偏移量一致。
- `Update()`（第 36–52 行）逐语句转录规范的 Update；`phi()`（第 55–67 行）先处理五条对角线 `(S[0][j],S[1][j+1],...)`，再处理五列，即 `phi = Col o Diag`；`permutation()` 每轮先做 `iota` 再做 `phi`，与 `R_i = phi o iota_i` 一致。
- 每实例 `CAPACITY_BITS` = 576 / 832 / 1088（三个 XOF 相同），且 `RATE_BITS = 1600 - CAPACITY_BITS`，六个实例均与表 4 和表 6 一致。`SQUEEZE_BIT_LENGTH` = 1280 / 1152 / 1024，与表 6 的 r' 一致。
- IV 加载：头文件按规范的**逆序**存储 IV 数组（`IV[0] = IV_{n_c-1}`，头文件注释已说明），代码将 `IV[IV_LANE_NUM-1-i]` 读入通道 `i`，因此通道 j 接收规范的 `IV_j`。已将 Dragon-512 和 Dragon-XOF-256 的 9 个通道与表 5 比较，均一致。速率通道初始为零（`u64 X[5][5] = {0}`）。
- 消息到通道的映射（第 111–114 行）：`msg` 的字节 `8i..8i+7` 以大端加载到通道 `24-i`，即第一个线上传输字进入通道 24，最后一个进入通道 `25-n_r`，与规范的 `M_i -> lane 25-n_r+i` 及 `M' = M_{n_r-1}||...||M_0` 完全一致。
- 前馈：置换前将容量通道复制到 `S[]`，置换后异或回去（第 108–120、161–169 行），与 `X <- P(X) XOR (0^r || right_c(X))` 一致。末块在 `X[0][0] ^= 1` *之后*保存，这是正确的：规范第 9 行作用于已经包含 `C` 的状态。
- 末块规则（第 126–184 行）：`X[0][0] ^= (!need_extra_zero_block)` 实现规范例外，即当 `M_rem || 1` 恰好填满整块时，*不*对该块进行域分离，改由后续的 `0^r` 块携带 `C`。`t = 0` 时得到 `pad_block[0] = 0x80`，即 `1 || 0^(r-1)`。
- 摘要提取（第 186–189 行）：先通道 `n_d-1`，最后通道 0，各自为大端，与 §2.5.4 的 `D = D_{n_d-1}||...||D_0` 一致。每个固定实例均满足 `n_d < n_c`，因此摘要完全来自容量，符合 §2.7 的假设（`c > h`）。
- **正确处理不完整字节输入**（第 134–139 行）：`pad_block[k] = msg[k] & (0xFF << (8-partial_bits)); pad_block[k] |= 0x80 >> partial_bits;` 在插入 `1` 位之前对 `msg_len_bits` 以外的位施加掩码，因此摘要仅依赖声明的位。这是 hash-05 和 hash-10 所缺少的正确行为。
- XOF 挤出循环（XOF `.c` 第 211–241 行）：对任意 ν 均遵循调用者的 `digest_len_bits`，每次置换调用输出 `SQUEEZE_BIT_LENGTH` 位，挤出间应用前馈，并通过 `copy_bits_msb()` 进行位精确的最高有效位优先组装。这与图 1 第 11–16 行一致。头文件中的固定 `DIGEST_BIT_LENGTH` 仅为向 KAT 测试框架公布的值。

**hash-07 未发现偏离规范。** 参数常量、轮常量、旋转偏移、通道映射、填充、域分离规则、前馈和摘要顺序均一致。

### 次要观察（非偏离）

- 固定输出实例中的 `CryptHash()` 完全忽略 `digest_len_bits`：始终写入 `DIGEST_LANE_NUM` 个通道并返回 0。调用者传入较小值会发生缓冲区溢出；传入较大值会获得较短且无声截断的结果。XOF 变体仅拒绝 `digest_len_bits < 0`。已以 `hash-07-2` 提交。
- `ROTL64(x, shift)` 在 `shift == 0` 时存在未定义行为，但使用的旋转常量均不为 0，因此无法触发。
- 安全性声明适用于“长度最多为 2^64 位的消息”（§2.7）；实现的吸收循环全程使用 `unsigned long long`，没有更低的内部限制。

### 2026-11-17 验证

- 按给定规则重新计算了全部六个 IV 表，与头文件和表 5 一致：对从 0 开始的 32 位大端计数器，`SM3(string ‖ ctr)` 流先填充 `IV_{n_c-1}`，最后填充 `IV_0`，使用字符串 `Dragon-512|IV|r=1024|c=576|`、`Dragon-XOF-256|IV|r=1024|c=576|r'=1280|` 及其对应变体。
- 表 7（位级扩散）被完全复现：正向一轮和两轮后完全扩散的位数为 568 和 1600，逆向一轮、两轮和三轮后为 0、879 和 1600。
- 复现了表 9（所列位对一轮后相关性为 1，两轮后为 2^-0.42）。所列两轮位对并非最强的单比特位对：相同输入差分 `S[2][0]` 的第 39 位在 `S[3][2]` 第 0 位上得到 2^-0.22。三轮后，没有单比特位对超过对全部 1600 个输入位进行 2^22 样本扫描的噪声底（约 2^-8.5）。

### 未验证

- 未重新运行模式安全性证明（§4.1）、MILP 路径搜索和 UNSAT 界（§4.2.3）以及积分搜索（§4.2.5）；参数表中的数值来自规范声明。
