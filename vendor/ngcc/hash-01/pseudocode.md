# hash-01 AFS-TrEDM：算法概要

[English](pseudocode-en.md)

基于 1600 位置换、采用“对齐 TrEDM”（截断加密 Davies-Meyer）海绵的杂凑：将置换 `P = h o g` 分成两半，每个吸收块处理为 `X ^= B; T = proj_S(X); X = g(X); X[S] ^= T;
X = h(X)`，即在两个半部之间对容量窗口进行 Davies-Meyer 前馈。前馈窗口、链接窗口和输出窗口均为同一位集合 `S`（整个容量区），这就是“对齐”的含义。**没有挤出循环**：摘要是最后一次吸收后容量区最左侧的 `d` 位，每个实例均有 `c = d + 64`。置换 `AFS-p-S6[1600, nr]` 为 ARX 设计：25 个通道各通过一个 64 位 ARX-Feistel S 盒（AFS64_t5_k2），再经过在 6 个射影方向间旋转的 GF(32) Cauchy-MDS 线性层。

规范：`hash-01-spec.pdf`（76 页），§1.3（表 1，参数）、§1.4（算法 1-2，解析与帧编码）、§1.5（算法 3，S 盒）、§1.6（线性层，算法 4-5）、§1.7（轮常量）、§1.8（算法 6，置换及 g/h 拆分）、§1.9（算法 7，IV）、§1.10（算法 8，模式）、§3.1 表 8（安全性声明）。规范语言为英语。

## 参数

| 参数 | AFS-TrEDM-512 | AFS-TrEDM-768 | AFS-TrEDM-1024 | 含义 |
|---|---|---|---|---|
| 状态宽度 `b` | 1600 | 1600 | 1600 | 25 x 64 位通道（5x5x64） |
| 速率 `r` | 1024 | 768 | 512 | 每次调用吸收的位数 |
| 容量 `c` | 576 | 832 | 1088 | `c = b - r = d + 64` |
| 前馈宽度 `a` | 576 | 832 | 1088 | `a = c`，整个容量区 |
| 对齐窗口 `S` | 通道 16..24 | 通道 12..24 | 通道 8..24 | `state[r..1599]` |
| 轮数 `nr` | 12 (6+6) | 20 (10+10) | 24 (12+12) | `g` = 第 0..s-1 轮，`h` = 第 s..2s-1 轮 |
| 拆分 `s = nr/2` | 6 | 10 | 12 | |
| S 盒 | AFS64_t5_k2 | 相同 | 相同 | 64 位 ARX-Feistel，A8=11000011，K8=[17,24,1,1,16,31,24,0] |
| 线性层 | AFS-LMDS-1600-S6 | 相同 | 相同 | `mu o pi o rho o M_col`，6 方向旋转 |
| 轮常量 | 300 | 500 | 600 | `RC32(ir,l)`，SplitMix64，32 位，每个（轮，通道）一个 |
| 摘要 `d` | 512 | 768 | 1024 | `S` 最左侧的 `d` 位 |
| 状态 | 必选 | 可选 | 必选 | §1.3 |
| 经典碰撞 | 256 | 384 | 512 | `d/2`（表 8） |
| 经典原像 | 512 | 768 | 1024 | `d` |
| 经典第二原像 | 512 | 768 | 1024 | `min{d, c-log2(lmax)} = d` |
| 量子碰撞 | 170.7 | 256 | 341.3 | `d/3` |
| 量子原像 / 第二原像 | 256 | 384 | 512 | `d/2` |

摘要大小，规范与构建出的参考库对比（`OBSERVED/hash-01.txt`）：

| 实例 | 规范摘要（位） | 实现摘要（位） | 字节数 | 是否一致 |
|---|---|---|---|---|
| AFS-TrEDM-512 | 512 | 512 | 64 | 是 |
| AFS-TrEDM-768 | 768 | 768 | 96 | 是 |
| AFS-TrEDM-1024 | 1024 | 1024 | 128 | 是 |

## 伪代码

### 填充 / 帧编码：规范算法 2（§1.4）

```
suffix <- enc64(|M|) || enc16(d) || enc16(r) || enc16(c) || enc16(2)   # 128 bits
j      <- ( -|M| - 1 - 128 ) mod r
F      <- M || 1 || 0^j || suffix                    # |F| is a multiple of r
```

128 位后缀同时绑定消息长度和 `(d, r, c, version)`，因此即使消息字节相同，三个实例的吸收输入也不同。若 `(|M| mod r) + 1 + 128 <= r`，最后一帧占一个速率块，否则占两个。IV 还绑定 `nr`、S 盒名称和线性层名称。最大消息长度：`2^64 - 1` 位。

### 杂凑：规范算法 8（§1.10）

```
 1  (r, c, nr) <- by d: (1024,576,12) / (768,832,20) / (512,1088,24)
 2  s <- nr/2 ;  X <- IV_d                            # 25 lanes, Alg. 7
 3  B_0..B_{L-1} <- parse( frame_d(M, r, d, c), r )   # no tail block
 4  for k = 0 .. L-1:                                 # absorb
 5      X[0 .. r-1] <- X[0 .. r-1] XOR B_k            # rate lanes only
 6      T <- proj_S(X)                                # back up the capacity
 7      X <- g(X)                                     # rounds 0 .. s-1
 8      X[S] <- X[S] XOR T                            # EDM feed-forward
 9      X <- h(X)                                     # rounds s .. 2s-1
10  return left_d( proj_S(X) )                        # lanes r/64 .. r/64+d/64-1
```

没有独立挤出阶段：始终有 `d <= c`（`c = d + 64`），因此截断容量区一次即可。

### 置换 AFS-p-S6[1600, nr]：规范算法 6（§1.8）

```
round(A, ir):
    for l = 0..24:  A[l] <- AFS64( A[l], RC32(ir, l) )     # nonlinear layer
    A <- L(A, ir)                                          # linear layer
permute(A, nr):  for ir = 0..nr-1: A <- round(A, ir)
g(A) = rounds 0..s-1 ;  h(A) = rounds s..2s-1   # round index CONTINUES into h,
                                                # so RC32 and the S6 direction
                                                # schedule do not reset
```

### AFS-64 S 盒：规范算法 3（§1.5），8 个 ARX-Feistel 步骤

```
x <- W >> 32 ;  y <- W mod 2^32
x <- (x + ROTR32(y,17)) XOR k        # step 0, modular add
y <- (y + ROTR32(x,24)) XOR k        # step 1, modular add
x <- x XOR ROTR32(y, 1)              # step 2
y <- y XOR ROTR32(x, 1)              # step 3
x <- x XOR ROTR32(y,16)              # step 4
y <- y XOR ROTR32(x,31)              # step 5
x <- (x + ROTR32(y,24)) XOR k        # step 6, modular add
y <- (y + ROTR32(x, 0)) XOR k        # step 7, modular add (ROTR by 0 = identity)
return (x << 32) | y
```

四次模加法是唯一的非线性来源。`k = RC32(ir, l)`。

### 线性层：规范算法 4-5（§1.6）

```
L(A, ir):  dir <- [INF,0,1,2,3,4][ir mod 6]
           if dir != INF: A <- tau_dir(A)      # lane rewiring, tau_d(x,y)=((y-d*x) mod 5, x)
           A <- L_P(A)
           if dir != INF: A <- tau_dir^{-1}(A)

L_P(A) = mu o pi_AFS o rho_AFS o M_col :
  M_col : per coordinate x, U_x = A[x,0] + a*A[x,1] + ... + a^4*A[x,4] in GF(32)
          (bit-sliced, 64 parallel symbols);  V = C * U  with the Cauchy matrix C
  rho   : A[x,y] <- ROTR64(A[x,y], rho[x,y])         # Table 3
  pi    : A[x,y] -> A[(x+y) mod 5, 3x mod 5]         # 1 + 24 orbit structure
  mu    : A[i]  <- A[i] XOR ROTR64(A[i],17) XOR ROTR64(A[i],32)
```

`GF(32) = F2[a]/(a^5+a^2+1)`；`a*(s0..s4) = (s4, s0, s1^s4, s2, s3)`。

### 轮常量：§1.7

```
idx <- 25*ir + l
z   <- SplitMix64( 0xB4C5F1D62E1738A9 + idx * 0x9E3779B97F4A7C15 )
RC32(ir,l) <- low32( z XOR (z >> 32) )
```

### IV：规范算法 7（§1.9）

```
s  <- "AFS-TrEDM-v2|d=<d>|r=<r>|c=<c>|b=1600|nr=<nr>|sbox=AFS64_t5_k2|linear=AFS-LMDS-1600-S6"
x  <- FNV-1a64(s)
for i = 0..24:  x += 0x9E3779B97F4A7C15 ; IV[i] <- splitmix64_finalize(x)
```

### 可变摘要长度

并非 XOF；各实例的 `d` 固定。`CryptHash()` 对任意 `digest_len_bits != DIGEST_BIT_LENGTH` 返回 `-11` 拒绝；摘要为容量窗口最左侧的 `d` 位（三个实例均为整数个通道）。

## 实现与规范对比

已核查：`hash-01/src/AFS-TrEDM-512/{afs_sbox64.c, afs_lmds1600_s6.c,
afs_p1600.c, afs_tredm.c, CryptHash_AlgorithmInstance.c}`。三个实例目录附带**字节相同**的 `.c` 源码；只有 `CryptHash_AlgorithmInstance.h` 不同（`ALGORITHM_INSTANCE`、`DIGEST_BIT_LENGTH`），`afs_p1600.h` 从 `DIGEST_BIT_LENGTH` 推导轮拆分。

已验证的一致项（实际计算，而非仅目视检查）：

- **S 盒**：`afs64_t5_k2()` 逐行复现算法 3，包括第 7 步显式的 `ROTR32(x, 0)`，以及仅在第 0/1/6/7 步放置 `^= k`。
- **轮常量**：`afs_round_lane_constant()` 完全对应 §1.7 公式。我重新计算三个级别的全部 300 / 500 / 600 个常量：每组均**全部非零且无碰撞**，确认了规范归于 `check_round_constants.py` 的检查。
- **IV**：我从算法 7 的域字符串重新推导 `IV_512`、`IV_768`、`IV_1024`（FNV-1a64 种子 + 25 个 SplitMix64 输出），与 `afs_tredm.c:12-34` 中硬编码表一致。
- **Cauchy MDS 矩阵 `C`**（`afs_lmds1600_s6.c:34-40`）与表 2 一致。我在 `GF(32) = F2[a]/(a^5+a^2+1)` 上验证 `C` 的**每个**方形子式均非奇异（因此 `C` 确为 MDS，分支数 6），并求得 Cauchy 集合：`X = {1F, 0C, 1A, 09, 06}`、`Y = {07, 02, 0D, 1E, 08}`，与 §1.6.2 印出的（部分乱码）集合一致；按要求，两集合不相交且各元素互异。
- **`xtime`**（`gf32_xtime`）完全对应 §1.6.1 映射 `(s4, s0, s1^s4, s2, s3)`。
- **`rho` 表**与表 3 逐项一致；**`pi`** 为 `(x,y) -> ((x+y) mod 5, 3x mod 5)`；**`mu`** 为 `X ^ ROTR64(X,17) ^ ROTR64(X,32)`，均符合 §1.6.3-§1.6.5。
- **`tau_dir` 及其逆**：`tau_d(x,y) = ((y - d*x) mod 5, x)`、`tau_d^{-1}(x,y) = (y, (x + d*y) mod 5)`；我核查两者复合为恒等映射。方向调度 `[INF,0,1,2,3,4][ir mod 6]` 与表 4 一致。
- **层顺序** `M_col -> rho -> pi -> mu` 与算法 4 一致，`tau -> L_P -> tau^{-1}` 与算法 5 一致。
- **轮数符合规范**：`DIGEST_BIT_LENGTH` 为 512/768/1024 时，`AFS_P1600_SPLIT_ROUNDS` = 6/10/12（`afs_p1600.h`），总轮数为 12/20/24，与表 1 一致。传给 `h` 的轮索引从 `s` 而非 0 开始（`afs_p1600_h()`），因此 `RC32` 和方向调度在 g/h 边界处按 §1.8 要求连续。提交 Makefile 各目录的 `PERF_SPLIT_ROUNDS` 默认值也为 6/10/12，因此即使“性能配置”构建也是完整轮数。
- **模式**：`absorb_prepared_block()` 按顺序完全对应 §1.10 的五个步骤：在块 XOR 后取得 `T`，在 `g` 与 `h` 之间对容量通道施加前馈。
- **速率/容量划分**：`rate_bits/capacity_bits` = 1024/576、768/832、512/1088，`S` 从通道 `r/64` 开始，与表 1 及 §1.3 一致（`A[16..24]`、`A[12..24]`、`A[8..24]`）。
- **帧编码**：`absorb_final_framed_blocks()` 构造 `M||1||0^j||enc64(|M|)||enc16(d)||enc16(r)||enc16(c)||enc16(2)`，字段大端、位放置高位优先，与算法 2 一致。字节对齐快速路径写出相同字节（我核查 `suffix_byte` 不可能与 `0x80` 字节冲突，因为后缀总在最终速率块末尾，此时 `zero_pad = 7 mod 8`）。
- **摘要提取**：`extract_digest()` 从 `A[r/64]` 写出 `d/64` 个大端通道，即 `left_d(proj_S(X))`。

差异与观察：

- **(b) 规范缺口：从未定义通道序列化 `l <-> (x,y)`。** §1.7 用平坦通道索引 `l in [0,24]` 索引轮常量，§1.10 将速率区放在“通道 A[0..r/64-1]”，§1.6 用 `(x,y)` 索引 `rho` 和 `pi`；但规范仅说“按照 §1.2 的通道序列化约定”，而 §1.2 并未定义该约定。实现使用 `l = x + 5y`（`afs_lmds1600_s6.c:23` 的 `AFS_IDX`）。另一种 `l = 5x + y` 会在相同书面规范下产生不同且不兼容的杂凑。这是真实的可复现性缺口：独立实现者有 50/50 概率无法匹配 KAT。**值得报告。**
- **(b) 潜在风险：轮数为编译期常量，模式却按运行时分派。** `afs_tredm_hash()`（`afs_tredm.c:312-326`）在运行时从 `digest_len_bits` 选择 `r`、`c`、IV，并接受三个值；但 `g`/`h` 使用 `AFS_P1600_SPLIT_ROUNDS`，它在编译时由 `DIGEST_BIT_LENGTH` 固定。在 `AFS-TrEDM-512` 构建中，`afs_tredm_hash(768, ...)` 会将 768 位的速率/容量/IV 送入 **12 轮**置换，而非规范的 20 轮。导出的 `CryptHash()` 有保护（`digest_len_bits != DIGEST_BIT_LENGTH` -> `-11`），因此构建库和 KAT 不受影响；但 `afs_tredm_hash()` 是无此保护的导出符号，其 API 合约宣称支持全部三个长度。这属于“硬编码轮数”模式；此处当前不可达，因此分类为潜在缺陷，而非 KAT 可见偏差。
- **(b) 未强制长度限制。** §1.4 将 `|M|` 限为 `2^64 - 1` 位；代码接受任意 `unsigned long long`（因此自然上限是 `|M| = 2^64 - 1`），但从不拒绝越界值，实际上无害。
- **(b) `absorb_final_framed_blocks()` 的位偏移使用 `unsigned`。** 所有相关量均受 `2r <= 2048` 限制，因此无溢出；记录此项仅因周围代码混用 `unsigned` 和 `unsigned long long`。
- **未验证：** §3.3 声称的活跃 S 盒下界和求解器 UNSAT 结果、§3.2 的不可区分性论证，以及沿 24 通道 `pi` 轨道累计 `rho` 偏移为 23 的声明（我未重新计算）。未进行差分/线性/旋转分析。候选三个实例的 KAT 均在构建中通过（`hash-01/security_findings.md`），这仅说明自洽。
- 在轮数、填充/帧规则、速率/容量划分、IV、轮常量、S 盒和 MDS 矩阵中**未发现偏差**。规范中我能重新计算的数值声明均已重新计算，结果全部一致。
