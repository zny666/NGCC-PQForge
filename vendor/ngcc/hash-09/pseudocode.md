# hash-09 Eijen 算法概述

[English](pseudocode-en.md)

带**容量前馈**的海绵结构（"Sponge-F"）：每次置换调用后，将置换前容量异或回容量，并从最终状态的**容量**截取摘要。这将原像安全性从经典的 c/2 提升至 ≈ min{h, c − log2 l}，因此设计可使用 c = h + 64 而非 c ≥ 2h。底层原语为 16 轮 ChaCha 风格 ARX 置换，作用于排列为 4 × 8 个 64 位字数组的 2048 位状态。

规范：`hash-09-spec.pdf`（29 页），§2（表 1、§2.3 模式、§2.4 置换），声明位于 §3 / 表 2。规范为英文。

## 参数

五个实例均采用 b = 2048 位和相同的 16 轮置换 Π。

| 参数 | Eijen-256 | Eijen-384 | Eijen-512 | Eijen-768 | Eijen-1024 |
|---|---|---|---|---|---|
| 状态宽度 b | 2048 | 2048 | 2048 | 2048 | 2048 |
| 速率 r | 1728 | 1600 | 1472 | 1216 | 960 |
| 容量 c = h + 64 | 320 | 448 | 576 | 832 | 1088 |
| 速率字数/字节数 | 27 / 216 | 25 / 200 | 23 / 184 | 19 / 152 | 15 / 120 |
| 容量字数 | 5 | 7 | 9 | 13 | 17 |
| 轮数 | 16 | 16 | 16 | 16 | 16 |
| 挤出宽度 r' | 256 | 384 | 512 | 768 | 1024 |
| 规范摘要 h | 256 | 384 | 512 | 768 | 1024 |
| OBSERVED 中的 digest_bits / _bytes | 256 / 32 | 384 / 48 | 512 / 64 | 768 / 96 | 1024 / 128 |
| 声称的碰撞安全性 | 128 | 192 | 256 | 384 | 512 |
| 声称的原像安全性 | 256 | 384 | 512 | 768 | 1024 |
| 声称的第二原像安全性 | 256 | 384 | 512 | 768 | 1024 |

OBSERVED 中全部大小均与规范一致。由于第二原像安全性为 `min{h, c - log2 l}`，`c = h + 64` 规则使最大消息长度 `l_max = 2^64 - 1`（规范 §2.2）下获得完整 h 位第二原像安全性。

## 伪代码

### 填充（规范 §2.3）

```
pad10*_r(M) = M || 1 || 0^k,   k smallest >= 0 with (|M| + 1 + k) mod r == 0
            = M[0] || M[1] || ... || M[l-1],   |M[i]| = r
```

没有长度字段。末块域分离通过将常量 `1_c = 0^(c-1) || 1` 异或到容量实现。

### Sponge-F 模式（规范 §2.3）

```
Eijen_h(M):
    X_0 = 0^r || IV,    IV = 0^c              # the whole state starts at zero

    for i = 1 .. l:
        if i < l:  S = X_{i-1} XOR (M[i-1] || 0^c)
        else:      S = X_{i-1} XOR (M[i-1] || 1_c)        # final-block constant
        X_i = PI(S) XOR (0^r || right_c(S))               # capacity feed-forward

    return right_h(X_l)                                   # digest from the CAPACITY
```

注意，前馈操作数为 `right_c(S)`，即消息块作用*之后*的容量；对末块而言，也是异或 `1_c` *之后*的容量。（见差异 2。）

### 置换 PI（规范 §2.4）

```
state: A[0..31] of 64-bit words; column j = (A[4j], A[4j+1], A[4j+2], A[4j+3])
PI = R(15) o ... o R(0)                                   # 16 rounds

R(t):  A --MixQuad--> Z --PosPerm--> U --AMix4--> W --PosPerm--> A'

MixQuad, per column, on (a,b,c,d) with rotations pi=(p0..p5) and constant ci:
    a = a + b ; d ^= a ; d = ROTL(d, p0) ; a = ROTL(a, p4) ^ ci
    c = c + d ; b ^= c ; b = ROTL(b, p1) ; c = ROTL(c, p5)
    a = a + b ; d ^= a ; d = ROTL(d, p2)
    c = c + d ; b ^= c ; b = ROTL(b, p3)
  columns 0..3 use p0 = (36, 54, 45, 44, 18, 9) and constant ci0^(t)
  columns 4..7 use p1 = (56, 46, 54, 34, 19, 51) and constant ci1^(t)
  the 32 constants are consecutive 64-bit words of frac(pi)

PosPerm:  U[l] = Z[sigma(l)],  sigma =
    [22, 0,29,19,26, 4, 1,23,30, 8, 5,27, 2,12, 9,31,
      6,16,13, 3,10,20,17, 7,14,24,21,11,18,28,25,15]

AMix4, per column j (L = all-ones minus identity over F2):
    W[4j+t] = XOR of the other three words of column j
```

## 实现与规范对比

已审查源代码：`hash-09/src/Eijen-*/eijen_ref.c`（238 行）、`eijen_internal.h`、`eijen.h`、`CryptHash_AlgorithmInstance.c`。五个实例目录附带逐字节相同的 Eijen 源代码；仅 `CryptHash_AlgorithmInstance.h` 不同。行号指 `eijen_ref.c`。

已验证的一致项：

- `EIJEN_CONFIGS`（`eijen_internal.h`）列出 `{h, rate_words, capacity_words,
  digest_words, rate_bytes, digest_bytes}` = `{256,27,5,4,216,32} {384,25,7,6,200,48} {512,23,9,8,184,64}
  {768,19,13,12,152,96} {1024,15,17,16,120,128}`，每个值均与规范表 1 一致（rate_words*64 = r，capacity_words*64 = c = h + 64）。
- `EIJEN_ROUNDS 16` 与 §2.4 一致。
- `eijen_mixquad()`（第 28–45 行）逐语句转录规范的 `MQ_{pi,ci}`，包括两个新增操作 `a = ROTL(a, p4) ^ ci` 和 `c = ROTL(c, p5)`。
- 第 0–3 列采用旋转量集合 `36,54,45,44,18,9`，第 4–7 列采用 `56,46,54,34,19,51`（第 51–58 行），与 `p0` 和 `p1` 一致。
- `EIJEN_RC0`/`EIJEN_RC1` 复现规范轮常量；我将第 0、1、15 轮与 §2.4.1 给出的值比较（`0x243F6A8885A308D3`/`0x13198A2E03707344`、`0xA4093822299F31D0`/`0x082EFA98EC4E6C89`、`0xB4CC5C341141E8CE`/`0xA15486AF7C72E993`）。
- `eijen_sigma()`（第 62–72 行）通过循环分解实现 PosPerm。我展开全部八个循环，将**全部 32 个索引**的 `new s[l] = old s[sigma(l)]` 与规范 sigma 核对，完全一致。
- `eijen_linear_layer()`（第 75–85 行）计算 `x = XOR of the column`，随后 `s[b+t] ^= x`，恰好等于 `W[4j+t] = XOR of the other three`，与 AMix4 一致。
- 轮内顺序 `MixQuad, PosPerm, AMix4, PosPerm`（第 90–95 行）与 §2.4 一致。
- 初始状态全零（`eijen_init` 中的 `memset`），与 `X_0 = 0^r || 0^c` 一致。
- 摘要提取（第 190–193 行）：取状态最后 `digest_words` 个字，即 `right_h(X_l)`，与式 (1) 一致。
- 流式缓冲区逻辑：长度恰为速率整数倍的消息会正确触发独立的全填充末块（第 175–178 行），符合 `pad10*` 在 `k = r-1` 时的要求。
- 不完整字节路径对调用者最后一个字节施加掩码（`partial_byte & (0xff << (8 - partial_bits))`，第 182–184 行），因此 `msg_len_bits` 以外的位无法进入状态；自动化测试集的 `hash-unused-bits` 检查在五个实例上均通过。

### 差异 1（真实偏离，**产生碰撞**，全部实例）：字节对齐时的填充位置于字节错误的一端

`eijen_final_partial()` 第 179–185 行：

```c
if (partial_bits == 0U) {
    ctx->buf[ctx->buf_len] = 0x01U;                      /* <-- LSB of the byte */
} else {
    uint8_t keep = (uint8_t)(0xffU << (8U - partial_bits));
    uint8_t pad  = (uint8_t)(0x80U >> partial_bits);     /* <-- MSB-first */
    ctx->buf[ctx->buf_len] = (uint8_t)((partial_byte & keep) | pad);
}
```

不完整字节分支采用附带 ICCS `README` 要求的最高有效位优先位序（`0x80 >> partial_bits`），但字节对齐分支写入 `0x01`，即*最低*有效位。两个分支不一致；通用公式给出的 `0x80 >> 0` 为 `0x80`，而非 `0x01`。

**后果：平凡碰撞。** 令 `M` 为任意长度 `L` 是 8 的倍数的消息，令 `M' = M || 0000000`（附加七个零位）。则

- 对 `M`：`full_bytes = L/8`、`partial_bits = 0` → 填充字节 = `0x01`；
- 对 `M'`：`full_bytes = L/8`（整数除法）、`partial_bits = 7`、`keep = 0xFE`、`pad = 0x01`，且七个消息位均为零 → 填充字节 = `(0x00 & 0xFE) | 0x01` = `0x01`。

`eijen_hash_bits()` 不将 `msg_len_bits` 用于其他任何用途，因此送入海绵的字节、缓冲区长度和 `is_last` 标志完全相同。故

```
Eijen-h(M, L bits)  ==  Eijen-h(M || 0^7, L+7 bits)   for every byte-aligned M
```

五个实例均如此。两个不同位串得到一个摘要，这是可直接构造的碰撞，推翻 §3 的 h/2 位碰撞安全性声明，并违反 §2.3 规定的 `pad10*` 单射性。自动化 `hash-zero-padding` 检查未捕获它，因为该检查按整个零*字节*扩展，而非七个位。

修复：在字节对齐分支中使用 `ctx->buf[ctx->buf_len] = 0x80U;`（或删除特殊分支，统一使用 `0x80U >> partial_bits`）。

### 差异 2（真实偏离，全部实例）：末块前馈使用域常量作用*之前*的容量

规范 §2.3 对末块定义 `S_{l-1} = X_{l-1} XOR (M[l-1] || 1_c)`，随后 `X_l = PI(S_{l-1}) XOR (0^r || right_c(S_{l-1}))`。因此前馈值为**包含** `1_c` 的容量。

`eijen_absorb_block()`（第 99–120 行）*先*保存容量（第 105–107 行），再异或消息，且当 `is_last` 时异或常量（第 111–113 行）：

```c
for (i = 0; i < cap_words; i++) saved_cap[i] = ctx->state[cap_start + i];
...
if (is_last) ctx->state[EIJEN_STATE_WORDS - 1] ^= (UINT64_C(1) << 63);
eijen_permutation(ctx->state);
for (i = 0; i < cap_words; i++) ctx->state[cap_start + i] ^= saved_cap[i];
```

对中间块这等价（消息只作用于速率部分），但对末块，实现前馈 `right_c(X_{l-1})`，而非 `right_c(X_{l-1}) XOR 1_c`。因此计算的摘要等于规范摘要**异或 `1_c` 的单个位**；由于 `1_c` 的置位位于最后一个状态字，而该字始终属于 `right_h`，*每个* Eijen 摘要都恰好与规范相差一位。对安全性没有影响（输出上无条件异或常量），但附带 KAT 不会与忠实于规范的实现一致。

### 规范歧义（b 类）：`1_c` 的位位置

§2.3 称“在小端字节序下，`1_c` 的最后一个 64 位字表示为 `(10000000, 00000000, ..., 00000000)`”，这可解读为该字的第 0 字节为 `0x80`，即字值 `0x0000000000000080`。实现使用 `1 << 63` = `0x8000000000000000`，小端序列化后 `0x80` 位于*最后*一个字节。两者都是最后一个容量字中的单个位，域分离均有效，但规范句子没有确定位置；第二位实现者合理地可能选择另一个位置。

### 次要观察

- `CryptHash()` 正确拒绝 `digest_len_bits != DIGEST_BIT_LENGTH` 和非零长度的 NULL 消息。
- `eijen_rotl64(x, n)` 在 `n == 0` 时存在未定义行为；使用的旋转常量均不为 0，因此参考路径无法触发。
- 包中还含有由 `__AVX2__` 保护的 AVX2 4 路变体（`eijen_avx2.c`）；NGCC 构建仅编译 `eijen_ref.c`（根据附带 `CMakeLists.txt` 和 `hash-09/Makefile`），未审查 AVX2 路径。

### 未验证

- 剩余 26 个轮常量与 π 展开值的对比。
- §4 的差分/差分线性/积分分析；参数表中的数值来自规范自身声明。
- §3 的 Sponge-F 安全性界按其声明接受，未另行验证。
