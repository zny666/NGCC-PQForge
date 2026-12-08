# hash-29 XRH-2 — 算法概述

[English](pseudocode-en.md)

XRH-2 是基于 **SPONGE-DM** 构造的置换哈希族（属于 SPONGE-EDM 族，规范参考文献 [1] 称“即将发表于 CRYPTO 2026”）：将普通海绵的*吸收*更新替换为 Davies–Meyer 单向映射 `F(x) = f(x) ⊕ x`，*挤出*使用裸置换 `f`。`f` 是 **XRH-p**，在 20×64 位矩阵上采用 5 位 almost-bent S 盒与 GF(2^5) 上 4×4 MDS 矩阵的 1280 位、18 轮广义轨迹 SPN。与 hash-28（XRH-1）同系列，提交团队相同（Sun 等，UCAS）。

规范：`hash-29-spec.pdf`（34 页），第 1 章 §1.1–§1.3（算法 1–4、表 1.1），英文。

## 参数

| 参数 | XRH-2-512 | XRH-2-768 | XRH-2-1024 | 含义 |
|---|---|---|---|---|
| b | 1280 | 1280 | 1280 | 置换宽度（20 通道 × 64 位） |
| n | 512 | 768 | 1024 | 摘要位数 |
| c = n+64 | 576 | 832 | 1088 | 容量位数 |
| r = b−c | 704 | 448 | 192 | 吸收速率（= 88/56/24 字节） |
| r′ | 704 | 448 | 192 | 挤出速率（规范：r′ = r） |
| R | 18 | 18 | 18 | XRH-p 轮数 |
| S 盒 | 5 位 AB，δ=2，线性偏差 4 | ← | ← | 全部相同 |
| 挤出块数 β=⌈n/r′⌉ | 1 | 2 | 6 | |
| 声称的碰撞强度 | 256 | 384 | 512 | 位，表 1.1（= min{n/2, c/2}） |
| 声称的原像强度 | 512 | 768 | 1024 | 位，表 1.1（= n，“没有 c/2 障碍”） |
| 声称的第二原像强度 | 512 | 768 | 1024 | 位（= min{n, c − log2 α}） |
| 声称的不可区分性 | c/2 = 288 | 416 | 544 | §3.2.1 |

大小（字节）：规范与构建后的参考库（OBSERVED）对比：

| 实例 | 规范摘要 | 实现摘要 | 是否一致 |
|---|---|---|---|
| XRH-2-512 | 64 | 64 | 是 |
| XRH-2-768 | 96 | 96 | 是 |
| XRH-2-1024 | 128 | 128 | 是 |

## 伪代码

### XRH-p 置换 f（规范算法 3，§1.2.2）
```
State: S[0..19][0..63] (20 rows × 64 columns = 1280 bits), row i = one 64-bit lane.
A "column" j is 20 bits = four 5-bit nibbles S[5i..5i+4][j], i = 0..3.

f(S):
  for r = 0 .. 17:
      # Super S-box layer S' = S^{⊗4} o M o S^{⊗4}, applied to all 64 columns
      for j = 0..63: for i = 0..3: S[5i:5i+4][j] <- Sbox(S[5i:5i+4][j])
      for j = 0..63: S[*][j] <- M · S[*][j]            # MDS over F_2[x]/(x^5+x^2+1)
      for j = 0..63: for i = 0..3: S[5i:5i+4][j] <- Sbox(S[5i:5i+4][j])
      # Super MixColumn M' = SR^{-1} o M o SR  (inter-column diffusion)
      SR <- SR_X if r mod 3 = 0;  SR_Y if r mod 3 = 1;  SR_Z otherwise
      S <- SR(S);  for j: S[*][j] <- M · S[*][j];  S <- SR^{-1}(S)
      # Round constant
      S[0][*] <- S[0][*] XOR RC_r          # 64 bits of frac(pi), row 0 only
  return S

Sbox = [4,14,10,5,9,24,20,0,18,28,30,21,2,23,29,13,
        22,27,15,7,26,12,16,3,8,1,19,31,25,11,17,6]   # 5-bit, almost bent
M    = [[3,2,1,3],[3,1,4,4],[1,3,6,4],[2,2,3,1]]      # applied as b3..b0 = M·(a3..a0)
SR_X: shift within groups of 4 columns by floor(i/5)
SR_Y: shift within groups of 16 columns by 4*floor(i/5)
SR_Z: global rotate of 64 columns by 16*floor(i/5)
```

### Hash(M, n) — XRH-2-n（规范算法 4，§1.3）
```
XRH-2-n(msg):                                  # n in {512,768,1024}
  c <- n + 64;  r <- 1280 - c
  m <- msg || Pad10*1(r, |msg|)                # msg || 1 || 0^k || 1, k minimal
  parse m = (m_1,...,m_alpha), |m_i| = r
  state <- 0^1280
  for i = 1 .. alpha:                          # absorption, DM mode
      state  <- state XOR (m_i || 0^c)
      state' <- state
      state  <- f(state) XOR state'            # F(x) = f(x) XOR x, non-invertible
  z <- Trunc_r(state)                          # first squeeze block, no extra f
  while |z| < n:                               # squeezing, plain sponge
      state <- f(state)
      z <- z || Trunc_r(state)
  return Trunc_n(z)
```
注意不对称性：DM 前馈**仅**在吸收中应用；挤出置换调用使用普通 `f`（规范算法 4 第 12–13 行）。

## 实现与规范对比

已检查：`src/XRH-2-512/CryptHash_AlgorithmInstance.{c,h}`（296 + 52 行）及 768/1024 实例。三个实例目录**除 `ALGORITHM_INSTANCE` 与 `DIGEST_BIT_LENGTH` 外逐字节相同**；速率与容量由宏推导，因此同一代码路径服务三者。

一致项：

- `STATE_LANES 20`、`STATE_CAPACITY (DIGEST_BIT_LENGTH+64)`、`STATE_RATE (20*64 - DIGEST_BIT_LENGTH - 64)` 精确复现表 1.1（704/448/192 位；均按字节对齐，逐字节吸收循环精确）。
- `XRH1280(0, 18, buf)` 迭代轮函数 18 次 = 规范 R = 18；每轮顺序 Sbox → MDS → Sbox → SR_{X|Y|Z} → MDS → SR^{-1} → `x0 ^= RC_r` 与算法 3 逐行一致，包括 `r mod 3` 行移位调度与轮常量仅落在第 0 行（通道 `x0`）。
- `ROUND_CONSTANTS[0] = 0x243f6a8885a308d3` 为规范所述的 frac(π)。
- `XRH_dm_permute()` = `f(x) ⊕ x`（复制、18 轮、异或回去），对应规范式 1.3；挤出循环调用 `XRH1280(0,18,...)`，**没有**前馈，对应规范算法 4 第 12 行。DM/普通置换划分正确。
- 填充：`state_bytes[length] ^= 0x80 >> tail_bits` 放置起始 `1`（MSB 优先位序），`state_bytes[rate_bytes-1] ^= 0x01` 放置结束 `1`，即式 1.8 的 pad10*1。`msg_len_bits % rate == rate-1` 分支正确将结束 `1` 放入额外块。长度恰为 `r` 倍数的消息获得一个完整的额外 `10^{r-2}1` 块。通过阅读验证，未执行超出 RESULTS.md 已记录 KAT 通过范围的测试（3/3 通过）。
- 首个挤出块从吸收后状态直接读取，不额外置换（算法 4 第 10 行）。n=512 时将一个 704 位块截断到 512；n=1024 时将六个 192 位块（1152 位）截断到 1024。

观察/轻微差异（按当前构建均不影响安全性）：

- (c，表面问题) `ROUND_CONSTANTS[]` 有 **24** 项，却仅使用 18 项，额外六项无用。`XRH1280(R0,R1,...)` 还暴露轮范围，暗示 §1.1 式 (1.6) 提到的 `f = h ∘ g` 划分；§1.3 将 `f` 固定为完整 18 轮，两个调用点均使用 `(0,18)`，规范与代码一致；但 §1.1/算法 4 第 12 行“f 通常实例化为 h ∘ g”的措辞残留自通用模式，单独阅读具有**歧义**。
- (b，API 歧义) `CryptHash()` 根据 `digest_len_bits` 参数设置挤出长度，但*速率*来自编译时 `DIGEST_BIT_LENGTH`。以 `digest_len_bits = 768` 调用 512 库，得到“在速率 704 下挤出的 768 位”，不对应任何规定的 XRH-2 变体。NGCC 测试框架始终使用 `DIGEST_BIT_LENGTH` 调用，因此不影响 KAT。
- 摘要长度间的域分离是**隐式**的：每个 n 使用不同的速率/容量划分（c = n+64），因此三变体从首块起就以不同方式吸收。没有显式域常量，这符合 SHA-3 的实践，在此足够。
- 长度扩展：不存在可利用意义上的适用性；挤出输出不暴露完整状态（n=512 时仍隐藏 192 个速率位与 576 个容量位；n=1024 时隐藏 1088 位容量），且 DM 前馈使吸收不可逆。规范不可区分性声明（c/2，§3.2.1）是通常海绵界，实现未与之矛盾。
- **通过穷举求值验证**（宏提取至独立测试框架，未修改提交文件）：
  - `sbox_hw25_bitslice64_withtemp()` 对全部 32 个输入精确复现规范 32 项 S 盒表，位序 `x0` = LSB，即规范 `a_i = S[5i][j] + 2·S[5i+1][j] + 4·S[5i+2][j] + 8·S[5i+3][j] + 16·S[5i+4][j]`。
  - `MDS()` 宏在 `F_2[x]/(x^5+x^2+1)` 上等于 `(b3,b2,b1,b0)^T = M · (a3,a2,a1,a0)^T`，M 为规范矩阵，已对全部 2^20 个列值核对。`MUL()` 为该域中的乘 x 运算。
- 未逐行验证：`SR_*` / `SR_*_INV` 位置换掩码与三种行移位定义的对应关系（它们自洽，每个 `SR_x_INV` 撤销其 `SR_x`；移位量 1/2/3 个半字节、4/8/12 位、16/32/48 位符合 `floor(i/5) ∈ {1,2,3}` 分别按 1、4、16 列缩放，符合规范）。

## 2026-11-17 审查

按规范编写的模型在随机状态上与 `XRH1280` 相等，完整哈希在 0 到 2r+70 的每个位长度上相等。S 盒（almost bent，次数 2，逆次数 3）、MDS 矩阵、行移位模式及全部 24 个轮常量均重新计算并一致。表 3.1 在 1 到 8 轮的活跃 S 盒计数得到确认，前五个精确相等。两项分析声明不成立：全部单单元不可能差分在 5 轮都存在，一轮次数为 4、逆次数为 9；记录为 `hash-29-2`。参考 `CryptHash` 块数在 `msg_len_bits ≥ 2^64 − r` 时回绕，不读取消息即得到恒定摘要；记录为 `hash-29-1`。除此之外，参考与 AVX2 目录在 0 到 4r+70 的全部位长度上一致。
