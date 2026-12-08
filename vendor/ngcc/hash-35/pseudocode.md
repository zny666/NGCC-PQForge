# hash-35 Wish — 算法概述

[English](pseudocode-en.md)

Wish 是**基于宽 AES 的哈希族**，由可调置换 `Wish-P_τ` 在 Guo 等的**带前馈海绵（Sponge-F）**模式中构成（规范参考文献 [GHJ+25]，与 hash-33 Thunder 同属 CRYPTO-2026 模式族）。`Wish-P_τ` 遵循“并行 AES 轮后混合”范式：`n` 位状态为 `ℓ = n/128` 个 AES 通道；每*步*执行 AddTweak，在每个通道并行执行两个无密钥 AES 轮（每轮后向通道 0 加入 128 位轮常量），再执行全状态字节置换 `Mix`。调节量是吸收**块计数器**，每次置换都前馈容量，摘要为最终**容量**（`r = c = h = n/2`）。

规范：`hash-35-spec.pdf`（24 页），§3“算法描述”（算法 1–2、表 2–4、式 1–5），英文。

## 参数

| 参数 | Wish-512 | Wish-1024 | 含义 |
|---|---|---|---|
| n | 1024 | 2048 | 状态宽度（位） |
| ℓ = n/128 | 8 | 16 | AES 通道数 |
| t | 9 | 12 | Wish-P 步数 |
| 每步 AES 轮数（ρ） | 2 | 2 | 无密钥 `MixColumns∘ShiftRows∘SubBytes` |
| 总 AES 轮数 | 18 | 24 | = 2t |
| r（速率） | 512 | 1024 | = n/2，前 ℓ/2 个通道 |
| c（容量） | 512 | 1024 | = n/2，后 ℓ/2 个通道 |
| h（摘要） | 512 | 1024 | = c |
| Mix | `Mix_1024`（式 2） | `Mix_2048`（式 3） | 字节置换，128 / 256 项 |
| 使用的 Rcon | Rcon[0..17] | Rcon[0..23] | 表 3 前 2t 项 |
| 调节量 τ_i | `enc64(i) ‖ 0^64` | 相同 | 每步异或至通道 `L_{ℓ/2}` |
| θ（末块常量） | `0^{c-1}1` | `0^{c-1}1` | 域分离量 |
| IV | 全零 | 全零 | `R_0 = 0^r, C_0 = 0^c` |
| 最大消息 | 2^64 − 1 | 2^64 − 1 | 位 |
| 声称的碰撞强度 | 256 | 512 | 位，表 4（= h/2） |
| 声称的原像强度 | 512 | 1024 | 位，表 4（= h） |
| 声称的第二原像强度 | 512 | 1024 | 位，表 4（= h） |
| 声称的量子碰撞/原像/第二原像强度 | 128† / 256 / 256 | 256† / 512 / 512 | † 保守提升界 |

大小（字节）：规范与构建后的参考库（OBSERVED）对比：

| 实例 | 规范摘要 | 实现摘要 | 是否一致 |
|---|---|---|---|
| Wish512（规范名称“Wish-512”） | 64 | 64 | 是 |
| Wish1024（规范名称“Wish-1024”） | 128 | 128 | 是 |

## 伪代码

### Wish-P_τ（规范算法 1，§3.3）
```
State S = L_0 || L_1 || ... || L_{l-1},  each L_k a 128-bit AES lane
         (byte i+4j+16k of S is row i, column j of lane k — AES column order)
AESR(L) = MixColumns o ShiftRows o SubBytes(L)      # key-less AES round

Wish-P_tau(S):
  for j = 0 .. t-1:                                  # Step_j
      L_{l/2} <- L_{l/2} XOR tau                     # AddTweak, every step
      for k = 0 .. l-1:  L_k <- AESR(L_k)            # AESR_{2j}
      L_0 <- L_0 XOR Rcon[2j]                        # AddConsts_{2j}
      for k = 0 .. l-1:  L_k <- AESR(L_k)            # AESR_{2j+1}
      L_0 <- L_0 XOR Rcon[2j+1]                      # AddConsts_{2j+1}
      S   <- Mix_n(S)         # byte perm: out[i] = in[Mix[i]]
  return S

Rcon[0] = 243f6a8885a308d313198a2e03707344            # frac(pi), 32 hex digits
Rcon[j] = LFSR(Rcon[j-1]),  LFSR(x) = (x6,x5,x4,x3,x2,x1,x0, x7 XOR x5) per byte
                                                      # Skinny/Deoxys LFSR
```

### Hash(M, h) — Wish-n（规范算法 2，§3.4–§3.5）
```
Wish(M):
  r <- n/2 ; c <- n/2 ; h <- c
  # Padding pd10*: append 1 then zeros to the smallest multiple of r > |M|
  b  <- floor(|M|/r) + 1
  M_0 || ... || M_{b-1} <- pd10*(M),  |M_i| = r
  R <- 0^r ;  C <- 0^c ;  theta <- 0^{c-1} || 1
  for i = 0 .. b-1:
      tau_i <- enc64(i) || 0^64                    # block counter as 128-bit tweak
      R <- R XOR M_i                               # absorb into the rate
      if i = b-1:  C <- C XOR theta                # mark the final block
      F <- C                                       # feed-forward value
      R || C <- Wish-P_{tau_i}(R || C)
      C <- C XOR F                                 # feed-forward into capacity
  return left_h(C)                                 # digest IS the capacity
```
因为 `h ≤ c`，挤出**不需**额外置换调用（Sponge-F 的“FOL”性质）。

## 实现与规范对比

已检查：`src/Wish512/wish.c`（257 行，与 `src/Wish1024/wish.c` **逐字节相同**）、`CryptHash_AlgorithmInstance.c`（27 行，也相同）和两个头文件。注意实例*目录*名为 `Wish512_reference` / `Wish1024_reference`，而 `ALGORITHM_INSTANCE` 为 `"Wish512"` / `"Wish1024"`；OBSERVED 与 RESULTS.md 标签遵循实例字符串。两实例均通过 KAT（`results/summary.tsv`）。

一致项：

- `S_Box[]` 为标准 AES S 盒（`63 7c 77 7b f2 6b …`）；`MC_Matrix` 为标准 AES MixColumns 矩阵；`ShiftRows()` 在 AES 列优先顺序中将行 `r` 左移 `r` 位；`AESR()` = `MixColumns∘ShiftRows∘SubBytes`，不执行 AddRoundKey，符合 §3.3。
- `mix_1024[128]` 与 `mix_2048[256]` 按行优先顺序逐项复现式 2 和 3，以 `temp[i] = state[mix[i]]` 应用，正是规范 `σ(S)[i] = S[σ(i)]` 约定（§2）。
- `rcon[24]` 精确复现表 3（已逐字节核对第 0、1、12、23 行）；`rcon[0] = 24 3f 6a 88 …` 为 frac(π)。我还验证 LFSR 规则：`0x24 = 0b00100100 → 0b01001001 = 0x49 = rcon[1][0]`，符合式 4。
- 步结构 `AddTweak → AESR → Rcon[2j] → AESR → Rcon[2j+1] → Mix`，**每**步重新加入调节量，常量仅进入**通道 0**，符合算法 1 第 3–10 行。
- `num_steps = (n == 1024) ? 9 : 12` = 表 2 的 `t`。
- 填充：`num_blocks = msg_len_bits / block_len_bits + 1` = `b = ⌊|M|/r⌋ + 1`（§3.4 的式子）；`1` 位按 MSB 优先放置（`0x80 >> msg_tail_bits`，字节边界时为 `0x80`），其余为零，即 `pd10*`。消息为 `r` 的倍数时正确获得完整额外块。
- 将 `theta[15] = 0x01` 异或至**最后**通道 = `θ = 0^{c-1}1`（§3.4），且仅当 `blk == num_blocks - 1`，符合算法 2 第 7–8 行。
- 前馈：消息与 `θ` 异或进入**之后**，从容量保存 `feedfwd` 快照（`F_i = right_c(X_i)`），置换后异或回容量，符合算法 2 第 9–11 行。
- 摘要 = 最终状态的容量半部（`memcpy(digest,
  &state[num_lanes/2], …)`）= `left_h(C_b)`，其中 `h = c`，符合式 5。

差异：

- **(a) 实际偏差：调节量采用小端编码（记录为 hash-35-5）。** 规范 §3.3.2：“`τ = enc64(i) ‖ 0^64`，enc64 表示块索引的**大端** 64 位编码”，§2 进一步强调“所有多字节串按大端序处理”。实现执行 `for (b = 0; b < 8; ++b) tweak[b] = (byte)(blk >> (b * 8));`，将计数器**最低**有效字节放在 `tweak[0]`，即**小端序**。两者仅在块索引 0 时一致，因此超过一个速率块（Wish-512 为 64 字节，Wish-1024 为 128 字节）的每条消息都受影响。随附 KAT 包含 8 388 608 位（1 MiB，约 16 384 块）消息，由小端代码生成并通过，因此按规范编写的独立实现会**无法通过**提交测试向量。安全影响为零（计数器仍为单射、各位置不同的调节量，§5.2 第二原像论证仍成立），但规范没有定义实际实现的函数。
- **(b) 健壮性：未验证摘要长度，可能越界读取。** `CryptHash()` 未检查就将 `digest_len_bits` 传入 `Wish_hash(digest_len_bits, 2*digest_len_bits, …)`，从不与实例 `DIGEST_BIT_LENGTH` 比较。在 `Wish_hash` 内，`num_steps` 与 `mix` 按 `state_len_bits == 1024 ? … : …` 选择，因此**任何**非 1024 状态宽度都会落入 `mix_2048` 与 12 步。例如以 `digest_len_bits = 256` 调用库，512 位（64 字节）状态被 `mix_2048[]` 最大 255 的项索引，导致最多 192 字节堆越界读取及无意义摘要。NGCC 测试框架仅传入 `DIGEST_BIT_LENGTH`，KAT 不受影响，但导出 `CryptHash` ABI 对其自身文档参数并不安全。对比 hash-34，其拒绝其他长度。
- (b，后果) `CryptHash` 忽略 `DIGEST_BIT_LENGTH`，两个目录的 `wish.c` 相同，所以 `libWish512.so` 与 `libWish1024.so` 为**同一函数**，实例完全由调用方参数选择。
- （表面问题）算法 2 第 3 行将分离常量写为“`θ = 1c`”，§3.4 却定义 `θ = 0^{c-1}1`。实现遵循 §3.4。此外，`wish.h` 注释描述了原型不存在的 `num_steps` 参数。
- （表面问题）从不检查 `malloc()` 返回值，最内层步循环每次还对新 `temp` 缓冲区调用 `malloc`/`free`。正确但浪费，无安全影响。

### 摘要长度之间的域分离

Wish-512 与 Wish-1024 **不**共享置换：`n`（1024 与 2048）、`t`（9 与 12）、`Mix`（式 2 与式 3）均不同，速率、容量、摘要长度也不同。两者从全零状态开始，共享同一 `Rcon` 数组（512 实例用前 18 项，1024 实例用全部 24 项），但状态宽度不同，输出不存在截断关系，不需实例专属 IV。同一实例中摘要长度固定为 `h = c`，没有需要后缀处理的可变输出长度问题。逐块调节量 `τ_i` 还分离吸收位置，`θ` 分离末块；规范正确依赖后者提供长度扩展抗性（§5.2）：摘要为状态容量，速率半部（`r = h` 位）永不暴露；若后续还有块，同一块将使用 `0^c` 而非 `θ` 处理。

未验证：§5.3 的活跃 S 盒/差分轨迹计数，以及 `Mix_1024`/`Mix_2048` 是否具备 §4.2 声明的分支数性质。
