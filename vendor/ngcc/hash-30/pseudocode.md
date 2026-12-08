# hash-30 ZC-DM — 算法概述

[English](pseudocode-en.md)

ZC-DM **不是** Merkle–Damgård 构造，而是**海绵**（SPONGE-DM，规范参考文献 [1] 称“即将发表于 IACR CRYPTO 2026”），吸收更新包裹 Davies–Meyer 前馈 `F(x) = f(x) ⊕ x`，挤出使用裸置换 `f`。`f` 是 **ZC-m**，一种具有 3 维状态、12 轮、轮函数为 `p = ρ ∘ θ ∘ ρ ∘ χ ∘ ι` 的“放大版 Xoodoo”。两种宽度：ZC-1280（5 平面 × 4 通道 × 64 位，5 位 χ）与 ZC-1536（3 平面 × 8 通道 × 64 位，3 位 χ）。作者团队与 hash-29（XRH-2）及 hash-31/32 相同。

规范：`hash-30-spec.pdf`（35 页），第 1 章 §1.1–§1.3（算法 1–3，表 1.1/1.2），英文。

## 参数

| 参数 | ZC-DM-1280-512 | -1280-768 | -1280-1024 | -1536-512 | -1536-768 | -1536-1024 | 含义 |
|---|---|---|---|---|---|---|---|
| m（状态宽度） | 1280 | 1280 | 1280 | 1536 | 1536 | 1536 | 位 |
| 平面 × 通道 | 5×4 | 5×4 | 5×4 | 3×8 | 3×8 | 3×8 | 64 位通道 |
| χ 宽度 | 5 位 | 5 位 | 5 位 | 3 位 | 3 位 | 3 位 | 列 χ |
| n（摘要） | 512 | 768 | 1024 | 512 | 768 | 1024 | 位 |
| c = n+64 | 576 | 832 | 1088 | 576 | 832 | 1088 | 容量 |
| r = m−c | 704 | 448 | 192 | 960 | 704 | 448 | 吸收速率（位） |
| r′ | 704 | 448 | 192 | 960 | 704 | 448 | 挤出速率（= r） |
| n_r | 12 | 12 | 12 | 12 | 12 | 12 | 置换轮数 |
| 挤出块数 ⌈n/r′⌉ | 1 | 2 | 6 | 1 | 2 | 3 | |
| “安全级别”（表 1.2） | 512 | 768 | 1024 | 512 | 768 | 1024 | 规范自身的列 |
| 碰撞（§3.1.1） | 256 | 384 | 512 | 256 | 384 | 512 | min{c/2, n/2} = n/2 |
| 原像（§3.1.1，定理 2） | 512 | 768 | 1024 | 512 | 768 | 1024 | n 位 |
| 第二原像 | min{n, c−log₂α} | ← | ← | ← | ← | ← | |
| 不可区分性 | c/2 = 288 | 416 | 544 | 288 | 416 | 544 | 位 |

大小（字节）：规范与构建后的参考库（OBSERVED）对比：

| 实例 | 规范摘要 | 实现摘要 | 是否一致 |
|---|---|---|---|
| ZC-DM-1280-512 / -1536-512 | 64 | 64 | 是 |
| ZC-DM-1280-768 / -1536-768 | 96 | 96 | 是 |
| ZC-DM-1280-1024 / -1536-1024 | 128 | 128 | 是 |

## 伪代码

### ZC-m 置换（规范图 1.3，算法 1 和 2）
```
ZC-1280: A[y][x], y=0..4 planes, x=0..3 lanes of 64 bits   (1280 bits)
ZC-1536: A[y][x], y=0..2 planes, x=0..7 lanes of 64 bits   (1536 bits)
A <<< (a,b) = rotate plane by a lane positions and each lane left by b bits.

for i = -11 .. 0:                                   # 12 rounds
    iota : A0[0] <- A0[0] XOR c_i                   # ONE lane only (x=0)
    chi  :  ZC-1280 (5-bit chi, on each 5-bit column):
              B_y <- ~A_{y+1} AND A_{y+2};  A_y <- A_y XOR B_y,  y=0..4
            ZC-1536 (3-bit chi, Xoodoo chi):
              B0 <- ~A1·A2; B1 <- ~A2·A0; B2 <- ~A0·A1; A_y <- A_y XOR B_y
    rho  :  ZC-1280: A1 <<< (1,5), A2 <<< (3,24), A3 <<< (0,1), A4 <<< (2,3)
            ZC-1536: A1 <<< (3,3),  A2 <<< (5,0)
    theta:  P <- XOR of all planes                  # one lane-vector
            ZC-1280: E <- P <<< (1,5)  XOR P <<< (1,14)
            ZC-1536: E <- P <<< (1,20) XOR P <<< (1,56)
            A_y <- A_y XOR E, for all y
    rho  :  same rho as above (applied a second time)
```

### Hash(M, n) — ZC-DM-m-n（规范算法 3，§1.3）
```
ZC-DM-m-n(M):
  c <- n + 64;  r <- m - c;  r' <- r
  # Padding: 2-bit domain suffix "01", then multi-rate pad10*1 to a multiple of r
  M <- M || 0 || 1
  j <- smallest j >= 0 with |M| + 2 + j == 0 (mod r)
  M <- M || 1 || 0^j || 1
  parse M = M_0 || ... || M_{alpha-1},  |M_i| = r
  # Absorption: F(X) = ZC-m(X) XOR X           (full-state Davies-Meyer)
  S <- M_0 || 0^c
  for i = 1 .. alpha-1:
      S <- ZC-m(S) XOR S                       # feed-forward
      S <- S XOR (M_i || 0^c)                  # absorb
  S <- ZC-m(S) XOR S                           # final feed-forward
  # Squeezing: plain sponge, no feed-forward
  Z <- leading r' bits of S
  while |Z| < n:
      S <- ZC-m(S)
      Z <- Z || leading r' bits of S
  return leading n bits of Z
```

## 实现与规范对比

已检查：`src/ZC-DM-*/CryptHash_AlgorithmInstance.c`（约 195 行，六实例基本共用一个文件）及共享置换 `ZC-DM/Implementations/lib/low/ZuD-{1280,1536}/plain/ZuD{1280,1536}-plain.c`。注意实现称置换为 **ZuD**，规范称为 **ZC-m**；两者为同一对象。全部六实例通过 KAT（`results/summary.tsv`）。

一致项：

- `absorb_block_custom()` = `AddBytes(M)` → 保存 `oldState` → `Permute_12rounds` → 异或回**完整** `oldState`。这正是 `S ← ZC-m(S ⊕ (M_i‖0^c)) ⊕ (S ⊕ (M_i‖0^c))`，即规范算法 3 第 7–11 行重新结合循环（从 0^m 开始，每块先吸收再执行 F）。
- `squeeze_bytes()` 使用 `rateBytes`（r′ = r），在提取*之间*调用 `permute()` = 12 轮，首块前不调用，符合规范算法 3 第 13–16 行。
- 填充：`append_bit_msb_custom(0)`、`(1)` = `01` 后缀，再加 `1`、零和 `xor_bit_msb(block, r-1, 1)`，即 pad10*1。MSB 优先位序。符合 §1.3 的公式与算法 3 第 2–4 行，包括额外块情形。
- `capacity = digest_len_bits + 64` 限制为 {576, 832, 1088}，因此 `r = m − (n+64)`，精确复现表 1.2 的 704/448/192（1280）和 960/704/448（1536）。
- ZuD-1280 `chi()` 使用保存的 `b0..b4`（真正并行 χ），符合算法 1。ZuD-1280 `rho()` 通道置换对应 `(1,5) (3,24) (0,1) (2,3)`，`theta()` 对应 `E[x] = P[x−1]<<<5 ⊕ P[x−1]<<<14`；ZuD-1536 `rho()` 对应 `(3,3)` 和 `(5,0)`，`theta()` 对应 `P[x−1]<<<20 ⊕ P[x−1]<<<56`。均符合规范。
- `iota()` 仅异或 `A[0]`（平面 0，通道 x = 0），符合规范自身正文（“A0[0] 表示位置 x = 0 的通道……其余通道不变”）。

差异：

- **(a) 实际偏差：轮常量调度（记录为 hash-30-4）。** 规范表 1.1 列出 `c_{-11..0} = 58, 38, 3C0, D0, 60, 120, 14, 2C, F0, 1A0, 380, 12`。实现（`lib/low/ZuD-1280/ZuD1280.h` 和 `ZuD-1536/ZuD1536.h`，由 `Permute_12rounds` 按 rc12 → rc1 施加）使用 `58, 38, 3C0, D0, 120, 14, 60, 2C, 380, F0, 1A0, 12`，即原始 **Xoodoo** 常量序列（头文件如此说明：“从 Xoodoo 32 位常量派生，零扩展”）。十二位置中六个不同（轮 i = −7、−6、−5 和 −3、−2、−1 是规范项的循环旋转）。结果：仅按规范文字编写的实现**不能**复现提交 KAT。同一表 1.1（因而同一差异）也出现于 hash-31（ZC-DMC）和 hash-32（ZC-EDMC）规范。密码分析影响预计可忽略（常量顺序通常不重要），但规范没有定义实际实现的函数。
- **(c) 有意的等价优化。** ZuD-1536 `chi()` 原地顺序更新 `a0, a1, a2`，而非使用保存副本。我检查全部 8 种输入模式，原地 3 位 χ 与算法 2 的并行 χ *相同*（标准 Xoodoo 原地技巧）。不是缺陷。
- **(b) 规范表述。** 表 1.2“安全级别”列等于 `n`（512/768/1024），这是*原像*级别；§3.1.1 的碰撞级别为 `min{2^{c/2}, 2^{n/2}}` = `n/2` 位（256/384/512）。列标题易被误读为碰撞声明。
- （表面问题）`.c` 文件从不读取 `DIGEST_BIT_LENGTH`；摘要长度（从而速率）来自 `digest_len_bits` 参数。因此给定宽度下六个随附库为同一函数；六实例目录仅在 `ALGORITHM_INSTANCE`/`DIGEST_BIT_LENGTH` 及 1280/1536 包含文件上不同。残留过时注释（“类似 SHA3 的规则：输出 = capacity/2”、无用 `suffix = 0x06`、若干被注释代码块）。

### 长度扩展 — 关键检查

**ZC-DM 不可进行长度扩展，“没有终结步骤的普通 Davies–Meyer Merkle–Damgård 链”这一前提不适用。** 构造是海绵，代码已验证：

- 状态为 `m` 位（1280/1536），尾部 `c = n+64` 个容量位永不输出，也不直接注入；`absorb_block_custom()` 仅在 `rateBytes` 范围异或消息，`squeeze_bytes()` 仅从偏移 0 提取至 `rateBytes`；
- 摘要为 `n` 位，速率为 `r = m − n − 64`，因此即使单次挤出的情形（n=512），攻击者也至少不知道 `c = 576` 个容量位及 `r − n` 个速率位；
- DM 前馈还使吸收不可逆。

规范确实显式声明抗长度扩展（§3.5.1“长度扩展攻击抗性”），还声明 `c/2` 不可区分性（§3.1.1）。两者均与实现构造一致，**这不是问题发现。** 无需终结步骤或计数器，也没有它们。

### DM / DMC / EDMC 之间的区别

| | 吸收映射 `F(X)`，`X = X_r‖X_c` | 挤出速率 r′ | 每吸收块轮数 |
|---|---|---|---|
| ZC-DM (hash-30) | `ZC-m(X) ⊕ X`（前馈**全部** m 位） | r | 12 |
| ZC-DMC (hash-31) | `ZC-m(X) ⊕ (0^r ‖ X_c)`（**仅容量**前馈） | **64** | 12 |
| ZC-EDMC (hash-32) | `h(g(X) ⊕ (0^r ‖ X_c))`（**中间**前馈，仅容量） | r | 12 (6+6) |

三者的填充、初始化、容量 `c = n+64` 与挤出置换相同。参见 `hash-31/pseudocode.md` 和 `hash-32/pseudocode.md`。
