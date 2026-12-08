# hash-21 Neulaser — 算法概述

[English](pseudocode-en.md)

Neulaser 是基于 PRNG 的迭代哈希族（不是海绵，也不是经典 Merkle–Damgård 压缩函数）。每个填充消息块 `M_i` 是一次耦合 NLSR 流生成器调用的*种子/密钥*输入，链值 `V_i` 是其 *IV* 输入；前 `v` 个输出位成为下一个链值，最后一块额外输出 `n` 位作为摘要。安全性归约至理想 PRNG 假设（不可区分性证明见 §5.2）。

规范：`hash-21-spec.pdf`（28 页），§2（模式）、§3（PRNG 原语）、§4.2（常量推导）、§5（安全声明）。

## 参数

| 参数 | Neulaser-512 | Neulaser-768 | Neulaser-1024 | 含义 |
|---|---|---|---|---|
| n | 512 | 768 | 1024 | 摘要长度（位） |
| k | 960 | 1216 | 1472 | 消息块 = PRNG 种子/密钥长度（位） |
| v | 576 | 832 | 1088 | 链值 = PRNG IV 长度（位） |
| k+v | 1536 | 2048 | 2560 | 耦合 NLSR 状态 = 512·µ 位 |
| µ | 3 | 4 | 5 | 16 级 NLSR 模块数 |
| 级所处域 | F_p, p = 4294967291 | 同左 | 同左 | 小于 2^32 的最大素数 |
| 模块状态 | 16 × 32 位 | 同左 | 同左 | 每模块 512 位 |
| 空转轮数 | 32 | 32 | 32 | `N_blank`，§3.3 |
| 输出轮数 | ⌈λ/32µ⌉ | 同左 | 同左 | λ = v（非末块）或 v+n（末块） |
| IV | first₁₈(IV⋆) | first₂₆(IV⋆) | first₃₄(IV⋆) | §2.3 / §4.2 |
| 碰撞（经典） | 256 | 384 | 512 | 位，规范表 1 |
| 原像（经典） | 512 | 768 | 1024 | 位 |
| 第二原像（经典） | min{512, 576−λ} | min{768, 832−λ} | min{1024, 1088−λ} | λ = log₂(块数) |
| 碰撞（量子） | 128 | 192 | 256 | 位 |
| 原像（量子） | 256 | 384 | 512 | 位 |

注意：Neulaser **没有通常意义上具有“轮数”的固定置换**。每次 PRNG 调用的轮预算为 `N_blank = 32` 个空转轮，加上每输出 32µ 位执行一次状态更新；即非末块为 32 + ⌈v/32µ⌉ 轮，末块为 32 + ⌈(v+n)/32µ⌉ 轮（512：32+6 / 32+12；768：32+7 / 32+13；1024：32+7 / 32+14）。

大小（字节）：规范与构建后的参考库对比：

| 实例 | 规范摘要 | 实现摘要（OBSERVED） | 是否一致 |
|---|---|---|---|
| Neulaser-512 | 64 | digest_bits=512, digest_bytes=64 | 是 |
| Neulaser-768 | 96 | digest_bits=768, digest_bytes=96 | 是 |
| Neulaser-1024 | 128 | digest_bits=1024, digest_bytes=128 | 是 |

## 伪代码

### 填充与块常量（§2.1、§2.2）
```
Pad(M):                                   # spec §2.1
    z = smallest z>=0 with |M| + 1 + z + 64 == 0 (mod k)
    M* = M || 1 || 0^z || len64(|M|)      # len64 big-endian, MSB first
    return M* split into l = |M*|/k blocks M_0 .. M_{l-1}

C_i = (0^{v-64} || i_high || i_low),  i_high = floor(i/2^32), i_low = i mod 2^32
                                          # v-bit block constant, §2.2
```
末尾长度字段使编码具有前缀无关性（规范自身的长度扩展论证，§6.3）。

### Hash(M, n) — 模式（§2.3）
```
IV_n  = first_{n_words}(IV*)              # 18/26/34 32-bit words, §2.3
V_0   = IV_n XOR C_0
for i = 0 .. l-2:
    V_{i+1} = PRNG_v(V_i, M_i) XOR C_{i+1}
Z     = PRNG_{v+n}(V_{l-1}, M_{l-1})
return HashOut(Z) = last n bits of Z      # = Z^R
```
`IV*` 按 §4.2 推导：对 0 <= j < 34，取 γ = 0x9e3779b9，η* = 0x6a09e667 XOR 1024：
```
IV*_j = rotl32(γ·(j+1) mod 2^32, j mod 32) XOR rotl32(η*, 7j mod 32)
```

### PRNG(V, K) — 耦合 NLSR 生成器（§3）
```
S = (L^0..L^{µ-1}) <- (V || K) parsed as 16µ big-endian 32-bit words   # §3.3
for r = 0 .. 31: S = U_r(S)               # N_blank = 32 blank rounds
for tau = 0,1,2,...:
    S = U_{32+tau}(S)
    O_tau = O_tau^0 || .. || O_tau^{µ-1}  # 32µ bits
    where O_tau^i = ( s13^i  XOR s8^{[i+1]} ) + ( s4^{[i+2]} XOR s2^{[i+3]} ) mod 2^32
emit first λ bits of O_0 || O_1 || ...
```

### 轮函数 U_r（§3.1、§3.2）
```
# nonlinear word function F, reused locally and globally
F(R0,R1,R2,R3):
    A = (R0 + R1) mod 2^32 ;  B = R2 XOR R3
    U || V = rotl64(A || B, 16)
    P_L = S_box(L1(U)) ;  P_R = S_box(L2(V))     # L1/L2 = ZUC rotation-xor layers
    return ((P_L XOR rotl32(R1,8)) + P_R) mod 2^32

# local feedback, per module i
l_lin  = 8193*s0 + 16777217*s4 + 4194304*s9 + 9*s13 + 524288*s15 (mod p)
Phi^i  = red_p( l_lin + F(s15, s10, s5, s0) )

# global confusion, per module i, round r
A_i=s14^i, B_i=s9^i, C_i=s6^i, D_i=s1^i
X = A_[i+r+aX] XOR rotl(B_[i+r+bX], 7)     # offsets (a,b) from the µ-table, §3.2
Y = (B_[i+r+aY] + C_[i+r+bY]) mod 2^32
Z = C_[i+r+aZ] XOR rotl(D_[i+r+bZ], 11)
W = (D_[i+r+aW] + A_[i+r+bW]) mod 2^32
kappa = rotl(0x9e3779b9 XOR r XOR i, (r+i) mod 32)
Gamma^i = F(X,Y,Z,W) XOR kappa

# shift + injection, per module i;  (e1,e2,e3) = (1,2,1) for µ=3, (1,2,3) for µ=4,5
t_j  = s_{j+1}                         for j not in {3,7,11,15}
t_3  = red_p( s4  XOR rotl(Gamma^{[i+e1]},  5) )
t_7  = red_p( s8  XOR rotl(Gamma^{[i+e2]}, 13) )
t_11 = red_p( s12 XOR rotl(Gamma^{[i+e3]}, 21) )
t_15 = red_p( Phi^i XOR Gamma^i )
```

### 可变摘要长度
仅有 512/768/1024 三种定长实例；摘要提到“可扩展输出长度”，但提交 API 是一次性定长接口。三个变体仅在 (n, k, v, µ) 和 IV *前缀长度*上不同，IV 字本身来自共同的前缀序列，摘要长度之间**没有显式域分离字节**（规范 §4.2 有意说明：“仅公开参数集与 IV 前缀长度变化”）。由于各变体 µ 不同，三个函数结构不同，因此这是设计选择而非缺陷。

## 实现与规范对比

已将 `src/Neulaser-{512,768,1024}/CryptHash_AlgorithmInstance.c` 与规范 §§2–4 核对（三个文件**逐字节相同**，仅 `.h` 中的 `DIGEST_BIT_LENGTH` 不同）。`drng.c` 是未修改的官方 DRNG，不参与哈希。全部 3 个实例通过 KAT（RESULTS.md）。

逐行验证的一致项：

- 参数 `nl_params_from_digest()`：(n,k,v,µ) = (512,960,576,3)、(768,1216,832,4)、(1024,1472,1088,5)，与表 1 完全一致。
- `NL_P 4294967291`、`NL_BLANK_ROUNDS 32`、`NL_LENGTH_FIELD_BITS 64` 符合 §3/§3.3。
- 填充 `nl_padding_zero_bits()` / `nl_build_padded_block()` 实现 `M || 1 || 0^z || len64`，长度以 MSB 优先表示，完全符合 §2.1；末尾不完整消息字节经过位掩码处理，未使用位不会混入。
- `nl_make_iv()` 按 §4.2 的无隐藏参数规则*计算* IV*，而非查表读取 34 个常量。我验证推导复现规范表：j=0 时 rotl32(0x9e3779b9,0) XOR rotl32(0x6a09e667^0x400,0) = 0xF43E9BDE = §2.3 的 IV*_0。表达式中硬编码的 `1024U` 是**规范要求**（三个变体均采用 η* = η ⊕ 1024），并非遗漏的实例参数。字数 = v/32 = 18/26/34，核对通过。
- `nl_F()`：`u = (a<<16)|(b>>16)`、`v = (b<<16)|(a>>16)` 正是 `rotl64(A||B,16)`，核对通过；L1/L2 旋转常量 (2,10,18,24) 和 (8,14,22,30) 也符合规范。
- `nl_linear_core()`：抽头 0,4,9,13,15 上的系数 8193、16777217、4194304、9、524288 符合 §3.1.1；在 64 位中累加后对 p 取模，核对通过。
- `nl_offsets()` 中 tab3/tab4/tab5 表复现 §3.2 偏移表，核对通过。
- 抽头注入偏移：`(mu==3 ? 1 : 1)`、`2`、`(mu==3 ? 1 : 3)` = (e1,e2,e3)，µ=3 时为 (1,2,1)，µ=4,5 时为 (1,2,3)，核对通过（写法奇怪但正确）。
- `kappa` 与输出提取抽头（13、8、4、2，偏移 +1,+2,+3）核对通过。
- 块常量：`nl_xor_block_constant()` 将 64 位索引异或至 V 最后 8 字节，即 `C_i = 0^{v-64} || i`，符合 §2.2；`C_0 = 0`，因此 `V_0 = IV_n`，核对通过。
- `CryptHash()` 模式循环：非末块挤出 `v` 字节，末块挤出 `v+n`，并从偏移 `v` 取摘要，符合 §2.3。

差异/说明：

- **(b) 规范空缺 → (a) 轻微实现偏差：非规范 F_p 状态字。** §3 声明每一级 `s_j` 是 F_p 元素，但 §3.3 仅称状态“由 (V,K) 初始化”，未给出映射。`nl_init_state()` 将 V||K 原样加载为 16µ 个大端字，**不对 p 取模**，因此 5 个值 {p,…,2^32−1} 作为非规范/域外元素进入寄存器。`nl_redp32()`/`nl_redp64()` 将所有*后续*字保持在 [0,p)，所以只影响初始状态。未证实实际后果（随机输入每次调用概率约为 5·16µ/2^32，V||K → S 映射仍为单射），但规范应明确编码。这符合 `security_findings.md` 中已记录的 `noncanonical field inputs` 线索。
- **(c) 等价优化：** 轮索引计算在模块查找前使用 `rmu = round mod µ`，与规范的 `[i + r + a]_µ` 相同。
- **覆盖范围：** 无法通过提交 API 验证摘要中“可扩展输出长度”的声明；任何 `digest_len_bits != DIGEST_BIT_LENGTH` 都使 `CryptHash()` 返回 −2，因此没有可检查的 XOF 模式。此处未尝试耦合 NLSR 的减轮密码分析；原语在 32 个空转轮下对猜测确定/相关攻击的抵抗能力仍待研究（见 `security_findings.md`）。
