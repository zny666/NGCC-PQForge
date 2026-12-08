# hash-13 JuziHash 算法概述

[English](pseudocode-en.md)

基于置换的哈希家族，以单个 24 轮、2048 位 SPN 置换 `P2048` 为基础（8 位 Feistel S 盒、AES MixColumns MDS、字节置换、来自 pi 的轮常量）。两种模式共享置换和消息注入路径：**JuziHash-512** 为普通海绵结构（速率 1024 / 容量 1024），截断至 512 位；**JuziHash-1024** 为*类似全状态 Davies–Meyer* 的模式，前馈旧容量分支并输出 1024 位容量投影（速率半部保持隐藏，从而消除长度扩展）。

规范：`hash-13-spec.pdf`（37 页，英文），第 2–4 节 + 附录 A/B。

## 参数

| 参数 | JuziHash-512 | JuziHash-1024 | 含义 |
|---|---|---|---|
| b | 2048 | 2048 | 置换状态宽度（位） |
| h | 2048 | 2048 | 链接状态宽度 |
| m（速率） | 1024 | 1024 | 消息块/速率（S0,S1,S4,S5） |
| 容量 | 1024 | 1024 | S2,S3,S6,S7 |
| 轮数 r | 24 | 24 | `P2048^(24)`，r 为 4 的倍数 |
| 模式 | 海绵 `f_sp` | 全状态 DM `f_DM` | 第 3.5.1 / 3.5.2 节 |
| d（摘要） | 512 | 1024 | 第 4.4 节 |
| 输出投影 | `Tr512 = S0‖S1`（速率） | `Cap1024 = S2‖S3‖S6‖S7` | 第 4.4 节 |
| H(-1) 域常量 | `0x0200‖0^2032` | `0x0400‖0^2032` | 第 4.2 节（唯一域分离） |
| 最大消息 ℓ | < 2^64 位 | < 2^64 位 | 第 4.1 节 |
| 声称的碰撞安全性 | 2^256 | 2^512 | 规范表 2 |
| 声称的（第二）原像安全性 | 2^512 | 2^1024 | 规范表 2 |

摘要长度，规范与已构建参考库的对比（`OBSERVED/hash-13.txt`）：

| 实例 | 规范 d | 实现 digest_bits | 实现 digest_bytes | 是否一致 |
|---|---|---|---|---|
| JuziHash-512 | 512 | 512 | 64 | 是 |
| JuziHash-1024 | 1024 | 1024 | 128 | 是 |

仅有两个实例；没有 XOF 变体，也没有可变输出模式。`CryptHash()` 拒绝任何 `digest_len_bits != DIGEST_BIT_LENGTH`，因此摘要长度对每个库固定，不是运行时参数。

## 伪代码

### 置换 `P2048^(r)`（规范算法 1，第 3.3 节；布局见附录 A）
```
state = 8 words S0..S7, each 256 bits = 32 bytes  (2048 bits total)
RC(i) = r(i) ‖ 0^1536   # 512 bits, xored into S0‖S1 only
r(0)  = floor((pi-3)*2^512)  as 8 big-endian 64-bit words
r(i+1)_j = rotl64(r(i)_j,3) ^ rotl64(r(i)_j,7) ^ rotl64(r(i)_j,12)

for t = 0 .. r-1:                       # r = 24
    if t mod 4 == 0: S0‖S1 ^= r(t/4)    # AddConstant
    SubBytes:  every byte  b <- S(b)
    MDS:       for each byte index j<32:
                   (S0j,S1j,S2j,S3j)^T <- A * (...)^T   # A = AES MixColumns
                   (S4j,S5j,S6j,S7j)^T <- A * (...)^T
    BytePerm_t:  (depends on t mod 3, Appendix A.4)
        t≡0 (3): rotate each 4-byte group of S_i left by (i mod 4)
        t≡1 (3): rotate each 16-byte group of S_i left by 4*(i mod 4)
        t≡2 (3): rotate the 512-bit pair (S_i‖S_{i+4}) left by 16*i bytes, i<4
```
8 位 S 盒（第 3.1 节），基于 4 位 S4 表的 3 轮 Feistel：
```
x = L0‖R0;  R1 = L0 ^ S4(R0);  R2 = R0 ^ S4(R1);  R3 = R1 ^ S4(R2)
S(x) = R2‖R3
```

### 更新函数（第 3.5 节）
```
In(M) = (M0, M1, 0, 0, M2, M3, 0, 0)          # M = M0‖M1‖M2‖M3, 256 bits each
f_sp(S, M) = P2048^(24)( S ^ In(M) )
f_DM(S, M): Y = f_sp(S, M)
            return (Y0,Y1, S2^Y2, S3^Y3, Y4,Y5, S6^Y6, S7^Y7)
```

### Hash(M, ℓ)（第 4.1–4.4 节）
```
# 1. padding (Sect. 4.1) — zero extension + mandatory length block
z = (-ℓ) mod 1024
Padded = M ‖ 0^z ‖ Len1024(ℓ),  Len1024(ℓ) = 0^960 ‖ enc64_BE(ℓ)
split into N blocks M(1..N);  M(N) is always the length block

# 2. initial state (Sect. 4.2) — the only domain separation
H(-1) = 0x0200‖0^2032   (512)      |  0x0400‖0^2032   (1024)
H(0)  = f_sp(H(-1), 0^1024)        |  f_DM(H(-1), 0^1024)
        # concrete H(0) values are tabulated in Appendix B

# 3. absorb (Sect. 4.3)
for i = 1..N:  H(i) = f_sp(H(i-1), M(i))   |   f_DM(H(i-1), M(i))

# 4. output (Sect. 4.4) — no squeezing loop, single truncation
return S0‖S1 of H(N)              (512-bit digest)
return S2‖S3‖S6‖S7 of H(N)        (1024-bit digest)
```
没有挤出阶段，也没有输出长度编码：摘要是最终状态的一个固定投影。不支持可变摘要长度。

## 实现与规范对比

已检查：`Juzi/Implementations/Implementation/Reference_Implementation/JuziHash-512/CryptHash_AlgorithmInstance.c` 和 `Juzi/Implementations/Implementation/Reference_Implementation/JuziHash-1024/CryptHash_AlgorithmInstance.c`（两个文件仅下述 5 行不同）。`drng.c` 仅为 KAT 随机数生成器；`KAT_CryptHash.c` 是附带 KAT 驱动，由 `hash-13/Makefile` 排除。

逐行验证的一致项：

- **轮数：** `juzi_ref_permute` 执行 `group = 0..5` x `k = 0..3` = **24 轮**，每组 4 轮添加一次轮常量，与规范算法 1 完全一致。
- **轮常量：** 8 个 pi 字与第 3.4 节完全一致（`CryptHash_AlgorithmInstance.c:202-207`），更新 `rotl(3)^rotl(7)^rotl(12)` 一致，`juzi_ref_add_rc` 仅将它们异或到 `s[0..63]` = S0‖S1，即 `RC = r(i)‖0^1536`（附录 A.5）。
- **S 盒：** `juzi_sbox8` 为第 3.1 节的 3 轮 Feistel，采用与表 1 完全相同的 S4 表。
- **MDS：** `juzi_ref_mds_group` 在 z^8+z^4+z^3+z+1 上实现 AES MixColumns 行（02 03 01 01 / 01 02 03 01 / 01 01 02 03 / 03 01 01 02），逐字节列作用于 (S0..S3) 和 (S4..S7)，见附录 A.3。
- **BytePerm：** `juzi_ref_byteperm` 使用 `round % 3` 及位移 `w%4`、`4*(w%4)`、`16*w`，与附录 A.4 完全一致。（注意第 3.3 节文字称 MDS 扩散维度以周期 4 循环，而附录 A 的规范性八字描述在字节置换层中安排周期为 3 的循环，MDS 分组固定。这是同一个 4 维数组的两种视角；实现遵循附录 A。归类为**规范表示歧义**，而非偏离。）
- **注入/模式：** `juzi_update_sp` 将块异或到 S0,S1,S4,S5（`In(M)`，附录 A.6）；`juzi_update_dm` 额外将*保存的旧*容量异或到新容量，即第 3.5.2 节的 `f_DM`。
- **填充：** `juzi_make_data_block` 将尾部填零，`juzi_make_length_block` 始终附加独立的 1024 位块，最后 8 字节为 `enc64_BE(ℓ)`，即 `M‖0^z‖0^960‖enc64(ℓ)`，见第 4.1 节。无条件附加长度块，包括 ℓ = 0 和 ℓ 为 1024 的倍数时。
- **初始化/域分离：** 512 使用 `state[0] = 0x02`，1024 使用 `0x04`，随后用变体自身的更新函数吸收一次全零块，见第 4.2 节。
- **输出：** 512 → 前 64 字节（S0‖S1）；1024 → 显式复制 S2‖S3‖S6‖S7，见第 4.4 节。
- **强端到端检查：** 我独立编译了两个参考置换文件（在暂存副本中进行，未触碰或构建提交树），打印计算的 `H(0)`。两者均**逐字节复现附录 B.1 和 B.2**，验证了 S 盒、MDS、字节置换、轮常量、轮数和两个更新函数与规范一致。

差异：**未发现。** 无轮数削减，无填充修改，无速率/容量不一致，也没有将规范要求变化的常量硬编码。

说明（非偏离）：

- 两个实例间的域分离完全依赖 16 位 `H(-1)` 前缀（0x0200 / 0x0400）；规范明确说明这一点（第 4.1 节：“不使用独立终结域常量”）。由于两个变体还使用不同更新函数和不同输出投影，不可能存在跨变体前缀关系。
- 面向位的 API 对最后不完整字节的未使用低位施加掩码（`juzi_make_data_block`），因此仅在 `msg_len_bits` 以外位不同的两个字节缓冲区得到相同哈希。这符合预期的位串语义。
- 第 5.9 节 / 附录 C 的 AVX2/位切片常数时间声明未在此参考代码中体现，代码使用含 16 项的 `JUZI_S4[]` 数组查表（`CryptHash_AlgorithmInstance.c:86`）。查找作用于 16 字节表，索引来自消息；规范明确将缓存计时声明限定于优化实现，因此这是已记录的适用范围限制，而非偏离。
- 未验证：MILP 活跃 S 盒声明（8 轮中 >=200 个活跃 S 盒）及第 5 节全部安全性声明；未尝试密码分析。
