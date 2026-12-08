# sign-15 ⌊MORNING−ATLAS⌉：算法概要

[English](pseudocode-en.md)

ATLAS 是基于 **Module-LWR** 的带中止 Fiat–Shamir 格签名：公钥为*舍入后的*乘积 t = ⌈(p/q)·A·s₁⌋ ∈ R_p^k（无显式误差向量，s₂ 在签名时确定性恢复），模数 q = 2^QBITS、p = 2^PBITS 均为二的幂，因此不用 NTT，而采用 Toom-Cook/Karatsuba。其余结构遵循 Dilithium（§2.2）：通过 `decompose_keygen` 压缩公钥、提示向量 h、两个拒绝采样判定。声称由 MLWR + SelfTargetMSIS 在 (Q)ROM 中实现 EUF-CMA 和 SUF-CMA。

规范：`sign-15-spec.pdf`（61 页），§2.2（算法 1–3）、§2.3（算法 4–7）、§2.7（大小，表 3）、§4.1（表 2）、§4.7（NGCC API）。

## 参数

规范表 2（§4.1）；Λ 是规范自身声称的量子安全强度。

| 参数 | ATLAS-128 | ATLAS-192 | ATLAS-256 | ATLAS-512 | 含义 |
|---|---|---|---|---|---|
| n | 128 | 128 | 256 | 512 | 环次数，R = Z[x]/(x^n+1) |
| (q, p) | (2²³, 2¹⁸) | (2²³, 2¹⁹) | (2²³, 2²⁰) | (2²⁵, 2²²) | 模数（舍入 q→p） |
| (k, l) | (9, 6) | (13, 10) | (8, 7) | (8, 7) | 模维度 |
| η | 16 | 8 | 4 | 4 | 秘密界，s₁ ∈ S_η^l |
| κ | 31 | 69 | 60 | 60 | 挑战汉明重量 |
| (β₁, β₂) | (51, 8) | (33, 12) | (73, 12) | (73, 12) | 拒绝界 |
| (γ₁, γ₂, γ̄₁, γ̄₂) | (2¹⁹,2¹⁸,2¹⁴,2¹³) | (2¹⁹,2¹⁸,2¹⁵,2¹⁴) | (2¹⁹,2¹⁸,2¹⁶,2¹⁵) | (2²¹,2²⁰,2¹⁸,2¹⁷) | 掩码 / 分解界 |
| pkdrop (d) | 10 | 10 | 10 | 10 | 公钥截断位数 |
| ω | 128 | 128 | 128 | 128 | 提示最大汉明重量 |
| 声称的安全性 | 128（80 q） | 192（96 q） | 256（128 q） | 512（256 q） | 位，经典（量子） |

大小（字节），规范（表 1 / 表 3 公式）与已构建库对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| lwrdsa128 | 1328 | 1328 | 2128 | 2128 | 2081 | 2081 | 是 |
| lwrdsa192 | 2112 | 2112 | 3152 | 3152 | 3365 | 3365 | 是 |
| lwrdsa256 | 2848 | 2848 | 4016 | 4016 | 4656 | 4656 | 是 |
| lwrdsa512 | 6688 | 6688 | 7920 | 7920 | 10081 | 10081 | 是 |

声明的长度全部一致。**但 `sig_sign` 仅写入 `sig spec` 字节，却*报告* `sig spec + |M|`**，见偏差 1。

规范公式（§2.7，表 3），128/192/256 均已复现：`|pk| = (n/8)·k·(⌈log p⌉ − pkdrop + 1) + 32`、`|sk| = 112 + (n/8)·(l·6 + pkdrop·k)`、`|σ| = (n/8)·l·log(2γ₁) + ω + k + n/8 + 8`。

## 伪代码

### KeyGen（规范算法 1，§2.2）
```
ρ ←$ {0,1}^256 ;  K ←$ {0,1}^256
A ∈ R_q^{k×l} := expand_mat(ρ) ;  s1 ←$ S_η^l
t  := ⌈(p/q)·A·s1⌋ ∈ R_p^k                      # rounding, not noise
(t1, t0) := decompose_keygen(t, 2^d) ;  tr := CRH(ρ ‖ t1)
pk := (ρ, t1) ;  sk := (ρ, K, tr, s1, t0)
return (pk, sk)
```

### Sign（规范算法 2，§2.2）：确定性，拒绝循环
```
A := expand_mat(ρ);  t := t1·2^d + t0;  s2 := t − (p/q)·A·s1
µ := CRH(tr ‖ M);  count := 0
repeat
  count ← count + 1
  y ∈ S_{γ1−1}^l := Sam(K ‖ µ ‖ count)          # deterministic mask
  w  := ⌈(p/q)·A·y⌋ ∈ R_p^k ;  ξ1 := ⌈(p/q)Ay⌋ − (p/q)Ay
  (w1, _) := decompose_sign(w, 2γ̄2)
  c  := H(µ ‖ w1) ∈ B_κ                         # κ coeffs in {−1,+1}
  z  := y + c·s1
  ξ2 := ⌈c·s2⌋ − c·s2 ;  ν := ⌈ξ2 − ξ1⌋
  (r1, r0) := decompose_sign(w − ⌈c·s2⌋ + ν, 2γ̄2)
  h  := make_hint(−c·t0, w − ⌈c·s2⌋ + ν + c·t0, 2γ̄2)
  accept ← ¬( ‖z‖∞ ≥ γ1−β1  ∨  ‖r0‖∞ ≥ γ̄2−β2  ∨  r1 ≠ w1 )
  accept ← accept ∧ ¬( HW(h) > ω  ∨  ‖c·t0‖∞ ≥ γ̄2 )
until accept
return σ = (z, h, c)
```

### Verify（规范算法 3，§2.2）
```
A := expand_mat(ρ)
µ  ← CRH( CRH(pk) ‖ M )
w1' ← use_hint( h, ⌈(p/q)·A·z⌋ − c·t1·2^pkdrop, 2γ̄2 )
c'  := H(µ ‖ w1')
return [ ‖z‖∞ < γ1 − β1  ∧  c' = c  ∧  HW(h) ≤ ω ]
```

### 辅助例程（规范算法 4–7，§2.3）
```
decompose_keygen(a): a1 := (a − 1 + 2^{pkdrop−1}) >> pkdrop ;  a0 := q + a − (a1 << pkdrop)
decompose_sign(a)  : a1 := (a − 1 + γ̄2) >> bitsγ̄1 ;  a0 := p + a − (a1 << bitsγ̄1)
                     a1 &= ((p >> bitsγ̄1) − 1)
make_hint(a, b)    : v := (a+b) & (p−1);  return [ high(a) ≠ high(v) ]
use_hint(a, hint)  : (a1,a0) := decompose_sign(a & (p−1)); if hint = 0 return a1
                     mask := (p >> bitsγ̄1) − 1
                     return (a0 > p) ? (a1+1)&mask : (a1−1)&mask
```

### 哈希 / XOF 层（规范 §4.5–4.6）
```
CRH(·) = pseudoXOF(48 bytes out)              # ICCS pseudoXOF, 48-byte digests
A: a_{i,j} := SampleUniform( pseudoXOF(ρ ‖ i ‖ j) ), rejection v < q
c: absorb µ ‖ pack(w1) into pseudoXOF; place exactly κ nonzero coefficients
   in {−1,+1} by rejection sampling without replacement; signs from the stream
```

## 实现与规范对照

已检查：`src/lwrdsa128/params.h`、`api.h`、`SIG_lwrdsa128.c`（`sig_keygen`、`sig_sign`、`sig_verify`、`sig_get_*_len_bytes`）、`packing.c`（`pack_sig` / `unpack_sig`）、`rounding.c`；以及 `lwrdsa192`、`lwrdsa256`、`lwrdsa512` 的 `params.h`/`api.h`。各实例目录通过 `MODE` 开关（0/1/2/3）选择参数组。

一致项：
- **参数抽查，全部四个实例**（n、k、l、q=2^QBITS、p=2^PBITS、η、κ、β₁、β₂、ω、d）：所选 `MODE` 块中所有常量均与表 2 一致，**唯独 ATLAS-192 的 κ 不同**（偏差 2）。η 不是字面量，而由 `ETA = 1<<(QBITS−PBITS−1)` 得到 16/8/4/4，与表 2 一致。同样，`GAMMA1_BITS = QBITS−4` 和 `GAMMA1_BAR_BITS = GAMMA1_BITS+PBITS−QBITS` 精确复现全部四组 (γ₁, γ₂, γ̄₁, γ̄₂)，包括 512 参数组（q = 2²⁵, p = 2²², γ₁ = 2²¹, γ̄₁ = 2¹⁸）。
- 各 `api.h`/`params.h` 中的 `CRYPTO_PUBLICKEYBYTES / CRYPTO_SECRETKEYBYTES / CRYPTO_BYTES` 等于表 1 数值，`PK_SIZE_PACKED`、`SK_SIZE_PACKED`、`SIG_SIZE_PACKED`（`params.h:105-109`）复现表 3 公式。
- `SIG_lwrdsa128.c` 的签名循环逐行遵循算法 2，包括两个拒绝判定和 ν = ⌈ξ₂−ξ₁⌋ 补偿，但掩码步骤例外：nonce 从 0 开始，每个多项式递增一次（`:273,327`），而算法 2 的 `count` 每次尝试递增一次；其调用的掩码采样器存在 sign-15-4（ATLAS-128/-192/-256）和 sign-15-13（ATLAS-512）记录的缺陷。`rounding.c` 按原文实现算法 4–7（包括位掩码形式）。

差异：

1. **(a) 实际偏差：`sig_sign` 超出自身声明的长度（已知问题：`security_findings.md` 报告全部四个实例溢出，2137 > 2081、3421 > 3365、4712 > 4656、10137 > 10081；超出部分恰为 56 字节 KAT 消息，`KAT_SIG.c:56`）。** *规范规定。* §2.2 和算法 2 第 27 行定义签名为 `σ = (z, h, c)`；§2.7.2 和表 3 给出大小 `(n/8)·l·log(2γ₁) + ω + k + n/8 + 8` 字节，表 1 固定四个数值为 2081 / 3365 / 4656 / 10081。另一方面，§4.7（“NGCC API 实现”）说明 `sig_sign` “输出签名消息 `sm`，由打包签名与原始消息拼接而成”，即规范自身描述 SUPERCOP 风格的 `σ‖M` 输出，却仅声明签名长度 `|σ|`。在 NGCC API 中，调用方根据 `sig_get_sn_len_bytes()` 分配输出缓冲区，这两项规定互不兼容。*代码行为。* `SIG_lwrdsa128.c:33-35` 的 `sig_get_sn_len_bytes()` 返回 `CRYPTO_BYTES`（= 2081）。`sig_sign` 通过 `pack_sig(sn, &z, &h, &c)`（`:426`）恰好写入 `SIG_SIZE_PACKED = CRYPTO_BYTES` 字节，然后设置 `*sn_len_bytes = m_len_bytes + CRYPTO_BYTES;`（`:428`）。**消息从未复制到 `sn`**，`sig_sign` 中唯一的消息复制发生在本地 CRH 临时缓冲区 `buf`（`:288-291`，其“将消息复制到 sn 缓冲区末尾”注释已过时）。因此，函数对调用方按 `sig_get_sn_len_bytes()` 分配的缓冲区报告了比实际写入多 `|M|` 字节的长度；候选自身驱动（`KAT_SIG.c:97-100,136,144`）随即从 2081 字节 `calloc` 区域读取并打印 `sn_len_bytes` 字节，导致堆越界读取，每个 KAT `Sn` 字段尾部是未初始化内存而非消息。全部四个实例代码相同（`SIG_lwrdsa192.c` / `256` / `512`）。
2. **(a) 实际偏差：ATLAS-192 挑战重量。** 表 2 为 ATLAS-192 规定 κ = 69；`src/lwrdsa192/params.h:68` 设置 `#define KAPPA 64U`，源码注释为*“KAPPA 应为 69 而非 64，由于实现限制，我们暂时使用 64”*。因此挑战空间 C(n,κ)·2^κ 小于 §3.3 安全估计采用的集合。其他 ATLAS-192 常量均一致。`challenge()` 从一次 136 字节 `pseudoXOF` 输出读取位置字节，用尽时重复同一调用并从位置 0 重新开始（`SIG_lwrdsa192.c:138-149`）；sign-15-3 记录几乎每次 ATLAS-192 挑战都会发生此情况。
3. **(a) 实际偏差：验证遗漏算法 3 的提示检查。** 算法 3 第 5 行要求 `HW(h) ≤ ω`。`sig_verify` 只检查 `‖z‖∞ < γ1 − β1`（`SIG_lwrdsa128.c:470`）和 `c' = c`，从不检查提示重量；`unpack_sig`（`packing.c:208-230`）返回 `void` 且不验证任何内容：每个多项式的累积计数器 `sig[OMEGA+i]` 未经检查就用作循环边界（`packing.c:222-226`），因此构造 `sig[OMEGA+i] > OMEGA+K+N/8+8` 的签名会令解码器越过签名缓冲区末尾读取。（Dilithium 的参考 `unpack_sig` 正是对这些情况返回错误。）后果：畸形签名破坏内存安全，并丧失 §1.1/§3.4 的 SUF-CMA 声明所依赖的规范编码性质。
4. **(a) 实际偏差：`sig_verify` 越过签名读取。** 检查成功后执行 `for(i=0;i<m_len_bytes;++i) m[i] =
   sn[CRYPTO_BYTES + i];`（`SIG_lwrdsa128.c:525-526`），从 `sig_sign` 从未写入的字节恢复消息。它也仅检查 `sn_len_bytes < CRYPTO_BYTES`（`:462`），从不检查长度是否匹配。
5. **(b) 规范内部不一致：512 等级签名公式。** §2.7.2 / 表 3 为 512 等级给出 `|σ| = (n/8)·l·log(2γ₁) + ω·log(n)/8 + k + n/8 + 8`；代入 n=512, l=7, γ₁=2²¹, ω=128, k=8 得到 **10080**，而表 1 和实现均为 **10081**。额外字节来自 `src/lwrdsa512/params.h:165` 的 `+ 1`（`SIG_SIZE_PACKED = L*POLZ_SIZE_PACKED + ((9*(OMEGA>>3)) + K + 1) + (N/8+8)`），即 512 等级采用每个索引 9 位的提示编码（n = 512 > 256），再加一个字节。实现内部一致；规范公式与自身表格相差一。
6. **(c) 有意的等价实现。** 算法 1 第 1 行独立采样 ρ 和 K；实现从 NGCC `drng_algorithm` 获取 32 字节，通过 `pseudoXOF` 扩展为 (ρ, ρ′, K)（`SIG_lwrdsa128.c:191-203`），再从 ρ′ 采样 s₁。这是标准 Dilithium 种子扩展，在 ROM 中不可区分，但与算法 1 原文不同。ATLAS-512 的单个 256 位根种子记录为 sign-15-10。
7. **(a) 实际偏差：ATLAS-512 矩阵扩展（sign-15-18）。** §4.6.1 从 `pseudoXOF(ρ ‖ i ‖ j)` 推导 `a_{i,j}`，接受低于 q 的候选。`expand_mat` 追加单字节 `i + (j << 4)`（`SIG_lwrdsa128.c:64`），并用三个字节构建各候选；`SIG_lwrdsa512.c:73-76` 用 `0x1FFFFFF` 掩码处理 24 位值，再与 q = 2²⁵ 比较，因此所有系数都低于 2²⁴。

未验证：未将 `poly.c` 的 Toom-Cook/Karatsuba 乘法链（§4.3 / 附录 B）与规范分解调度核对，也未验证 §2.5 的失败概率计算。
