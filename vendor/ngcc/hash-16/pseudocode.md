# hash-16 LLH 算法概述

[English](pseudocode-en.md)

超低延迟哈希家族，构造为**带容量前馈的海绵变体**。状态为 24 x w 位矩阵（24 个 w 位“字”）；置换 `P` 完全采用位切片：对 w 列中的每列应用 24 位“超级 S 盒” `S24`，逐字旋转（ShiftRows），并在最后一个字上施加轮常量。实例仅字大小 w ∈ {32, 64, 96, 128} 不同，它同时缩放状态、速率、容量、轮数和摘要。

规范：`hash-16-spec.pdf`（16 页，英文），第 2.2–2.4 节 + 附录 A。

## 参数

| 参数 | LLH-256 | LLH-512 | LLH-768 | LLH-1024 | 含义 |
|---|---|---|---|---|---|
| w（字大小） | 32 | 64 | 96 | 128 | 每个状态行的位数 |
| b = 24w（状态） | 768 | 1536 | 2304 | 3072 | 表 1-3 |
| r = 8w（速率） | 256 | 512 | 768 | 1024 | 前 8 个字 |
| c = 16w（容量） | 512 | 1024 | 1536 | 2048 | 后 16 个字 |
| N_r（轮数） | 16 | 24 | 32 | 40 | `N_r = 8 + ceil(w/4)`，第 1.4.2 节 |
| d（摘要） | 256 | 512 | 768 | 1024 | `d = r` |
| 声称的碰撞安全性 | 128 | 256 | 384 | 512 | `min(d/2, c/2) = d/2` |
| 声称的原像安全性 | 256 | 512 | 768 | 1024 | `d` 位，第 1.1 节 |
| 最大消息 | 2^64 - 1 位 | " | " | " | 第 1.1 节 |

摘要长度，规范与已构建参考库的对比（`OBSERVED/hash-16.txt`）：

| 实例 | 规范 d | 实现 digest_bits | 实现 digest_bytes | 是否一致 |
|---|---|---|---|---|
| LLH-256 | 256 | 256 | 32 | 是 |
| LLH-512 | 512 | 512 | 64 | 是 |
| LLH-768 | 768 | 768 | 96 | 是 |
| LLH-1024 | 1024 | 1024 | 128 | 是 |

没有 XOF 实例。`d` 始终恰好等于速率 `r`，因此没有挤出循环，也没有输出长度参数；`CryptHash()` 拒绝任何 `digest_len_bits != DIGEST_BIT_LENGTH`。

## 伪代码

### 轮函数 `RoundFun`（第 2.4 节），状态 = W[0..23]，每个 w 位
```
# (1) SubColumn — the ONLY nonlinear layer, applied to each of the w columns
#     (bitsliced: every operation below is a full w-bit word operation)
#     24 bits v0..v23 laid out row-major as a 6 x 4 matrix; the four COLUMNS
#     (v_{4k+j})_{k<6} each go through the 6-bit S-box S6:
#        S6(x) = x ^ (x >>> 2) ^ ((x >>> 1) & (x >>> 3)) ^ 0x1B     (6-bit rotations)
for j = 0..3:                                    # the four columns
    x_k = W[4k + j],  k = 0..5
    T[4k+j] = x_k ^ x_{k+2 mod 6} ^ (x_{k+1 mod 6} & x_{k+3 mod 6}) ^ bit_k(0x1B)
    # 0x1B = 0b011011 -> complement rows k = 0,1,3,4 ; rows k = 2,5 uncomplemented

#     derangement (spec Table 2-3) then row x D:
#        D = [[0,1,1,1],[1,0,1,1],[1,1,0,1],[1,1,1,0]]  ->  R'_j = XOR_{i != j} R_i
DER = [ (4,9,18,23), (8,1,22,15), (12,17,6,3),
        (20,5,10,19), (0,21,14,11), (16,13,2,7) ]     # one 4-tuple per output row
for row = 0..5:  (a,b,c,d) = DER[row]
    W[4*row+0] = T[b]^T[c]^T[d]
    W[4*row+1] = T[a]^T[c]^T[d]
    W[4*row+2] = T[a]^T[b]^T[d]
    W[4*row+3] = T[a]^T[b]^T[c]

# (2) ShiftRows
for i = 0..23:  W[i] = W[i] <<< sigma_i        # sigma table per w, spec Table 2-4

# (3) AddConstant — last word only
W[23] ^= RC_t                                  # RC_t = bits [t*w, (t+1)*w) of frac(e)
```
`P(S) = RoundFun applied N_r times.`

### Hash(M, L)（第 2.2 节）
```
r = 8w ;  blocks are loaded LITTLE-ENDIAN into the first 8 words

# padding (Sect. 2.2.1) — all-ONES padding, no length field in the message
if L mod r == 0:  M' = M                       # NO padding block at all
else:             M' = M ‖ 1^(r - (L mod r))
M' = M_1 ‖ .. ‖ M_k,  |M_i| = r
# within a partial byte the valid message bits occupy the LOW bit positions
# (little-endian bit order), the high bits are the '1' padding.

# initialization (Sect. 2.2.2 (1)) — HAIFA-style, L is the domain/length constant
S^(0) = 0^(b-64) ‖ L                           # message bit length in the last 64 bits

# absorbing (Sect. 2.2.2 (2))
for i = 1..k:
    S^(i) = P( S^(i-1) )  XOR  ( M_i ‖ S^(i-1)_{r..b-1} )
            #                     ^ rate injection   ^ capacity feed-forward

# squeezing (Sect. 2.2.2 (3)) — a single extra permutation, no loop
S^(k+1) = P( S^(k) )
return Z = S^(k+1)_{0..d-1}                    # d = r = the first 8 words
```
编码单射性**不**来自填充（`1*` 填充不是后缀无关的，长度为 `r` 倍数的消息完全不填充），而是来自将 `L` 嵌入初始状态。

## 实现与规范对比

已检查：`src/LLH-*/llh_core.c`（算法）和 `src/LLH-*/CryptHash_AlgorithmInstance.c`（API 包装，在 `#define W ...` 后 `#include` `llh_core.c`；`hash-16/Makefile` 正确地仅编译 `CryptHash_AlgorithmInstance.c` + `drng.c`）。按要求忽略了 LLH_ASIC 树。四份 `llh_core.c` 副本仅 `word_t`/`llh_rotl`（32 / 64 / 96-as-{u32,u64} / `__uint128_t`）、`SIGMA` 表和 `RC` 表不同。

已验证的一致项：

- **轮数：** `NR_DEFAULT = 8 + (W/32)*8` 得到 16 / 24 / 32 / 40，对全部四种 w 均与规范规则 `N_r = 8 + ceil(w/4)` 和表 1-3 一致。**未削减轮数。**
- **速率/容量：** `RATE_ROWS 8`、`CAP_ROWS 16`、`ROWS 24` ⇒ r = 8w、c = 16w、b = 24w，每个实例均与表 1-3 一致。
- **S6：** `llh_round` 的六个 `T[]` 方程恰为作用于四列 {0,4,8,12,16,20}、{1,5,…}、{2,6,…}、{3,7,…} 的 `x_k ^ x_{k+2} ^ (x_{k+1} & x_{k+3})`，在 k = 0,1,3,4 行施加 `WORD_NOT`，在 k = 2,5 行不施加，即按规范最低有效位优先的 6 位约定异或 `0x1B = 0b011011`。完全一致。
- **错排：** 我提取了规范表 2-3 的图片（PDF 第 9 页，是无法提取为文字的图），与六个 `LLH_MIX_FAMILY` 索引元组比较。规范输出矩阵为 `4 9 18 23 / 8 1 22 15 / 12 17 6 3 / 20 5 10 19 / 0 21 14 11 / 16 13 2 7`，与代码元组相同。它是真正的错排（无不动点），也是 0..23 上的双射。
- **D 矩阵：** `LLH_MIX_FAMILY` 计算 `R'_j = XOR_{i != j} R_i`，即在 GF(2) 上右乘规范的 `D`。一致。
- **ShiftRows：** w = 32、64、96、128 时，全部 24 个 `SIGMA` 值均与规范表 2-4 一致（检查了全部 96 项）。
- **AddConstant：** `state[23] ^= rc` = `W_23 ^= RC_t`（仅最后一个字）。全部轮常量与附录 A 的表 A-1…A-4 一致（16 / 24 / 32 / 40 项，frac(e) 的数字）；w = 64 和 w = 128 的表就是 w = 32 的流重新分段，符合规范派生规则。
- **模式：** `hash_process_block` = `permutation(); capacity ^= prev_capacity;
  rate ^= block` = 第 2.2.2(2) 节的 `S^(i) = P(S^(i-1)) ⊕ (M_i ‖ S^(i-1)_cap)`，`hash_final` 执行最后的 `P` 并读取前 8 个字，见第 2.2.2(3) 节。一致。
- **初始化：** `hash_init` 将 64 位消息长度写入状态最后 64 位：w >= 64 时 `row[23] = L`，w = 32 时 `row[22] = L_lo32,
  row[23] = L_hi32`（单字仅为 32 位）。根据第 2.2.1 节的小端字/字节约定，这在 w = 32 和 64 时是相同的 `0^(b-64) ‖ L`。w = 96 和 128 时，代码将 L 存入字 23 的第 0..63 位，并将状态最后 w−64 位留零，公式未确定这一点；C 代码、RTL 和 KAT 相互一致。
- **填充：** `hash_final` 仅在 `buf_len != 0` 时附加一块，以 `0xFF` 填充，即 `1*` 填充；`L mod r == 0` 时完全不填充。与第 2.2.1 节规则 (1) 和 (2) 完全一致。
- **位序：** `load_word` 为小端（`0A 01 03 04 -> 0x0403010A`，规范自身示例），`CryptHash_AlgorithmInstance.c` 中的非字节对齐尾部处理，将 API 的最高有效位优先尾部位反转为最低有效位优先，再或入 `0xFF << rem_bits`。对规范示例（2 位消息“10”），得到 `0xFD`，恰为规范给出的值。

差异：**未发现。** 无轮数削减，无填充规则修改，无速率/容量不一致，也未将规范要求变化的常量硬编码（特别是 `N_r`、`SIGMA` 和 `RC` 均随 `w` 缩放）。

说明/观察（非偏离）：

- 填充为 `1*`，消息流中没有长度字段；消息编码单射性完全依赖初始状态中的 `L`。规范明确说明了这一点，且 API 始终提供 `L`，因此对单次调用接口成立；但任何基于 `hash_init/hash_absorb/hash_final` 构建的增量/流式 API 都必须提前知道 `L`。附带 `hash_init(ctx, msg_len_bits)` 签名反映了该约束。
- `llh_rotl` 在旋转 0 位时有未定义行为；任意 w 下均无 `SIGMA` 项为 0。
- w = 96 实例以 `{uint32 hi, uint64 lo}` 模拟 96 位字，采用手写的带分支旋转。我审查了分支（n<32、n==32、…），未发现边界错误，但未穷举测试；LLH-768 的 KAT 通过，覆盖了所用具体 `SIGMA` 值。
- 与若干同系列候选不同，`CryptHash()` 正确验证 `digest_len_bits` 和 NULL 指针。
- 未验证：“超低延迟”的深度声明，以及对超级 S 盒 `S24` 或减轮置换的任何密码分析。规范没有可供检查的差分/线性界表。

## 2026-11-17 审查

重新计算了 S6、错排矩阵、σ、轮数和全部 112 个轮常量，与代码和附录 A 一致。参考和优化 C 树在从 0 到 11 个块的每个位长上一致。提交的 ASIC RTL 不一致：其填充器丢弃短末块；已以 `hash-16-1` 提交。优化 AVX-512 路径对未对齐的表项使用对齐加载，启用时会崩溃，但附带 Makefile 强制使用 AVX2 路径。
