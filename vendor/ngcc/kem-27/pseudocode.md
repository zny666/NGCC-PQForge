# kem-27 NTRE：算法概述

[English](pseudocode-en.md)

NTRU 风格格 KEM：在非二幂分圆环 R_q = Z_q[X]/(X^n − X^{n/2} + 1) 上的 IND-CPA PKE（f ≡ 1 mod 2 时 h = g·f⁻¹，密文 c = h·r + e，通过 c·f mod ±q mod 2 解密），规范将其安全性归约到 R-NTRU_η 与 R-LWE_η 问题。通过提交材料称为 **FOAC′** 的 FO_AC 变换变体获得 IND-CCA2：这是显式拒绝 FO，消息拆为 m1‖m2，m2 携带由 F(m1) 掩蔽的 r，重加密与 m1 相等检查决定共享秘密是否输出。对称原语为 ICCS NGCC API：G 使用 SM3，XOF/F/H 使用带单字节域前缀的 KDF-SM3 `pseudoXOF`，随机性使用 NGCC DRNG（§1.4）。

规范：`kem-27-spec.pdf`（43 页，英文），§1.3（算法 8–13），参数见 §1.4 表 1。

## 参数

| 参数 | NTRE-128 | NTRE-256 | NTRE-512 | 含义 |
|---|---|---|---|---|
| 规范自身名称 | NTRE-2593-648 | NTRE-2917-1296 | NTRE-3457-2304 | §1.4 命名 |
| n | 648 | 1296 | 2304 | 环次数，R_q = Z_q[X]/(X^n − X^{n/2} + 1) |
| q | 2593 | 2917 | 3457 | 模数（三组均为 ⌈log2 q⌉ = 12） |
| η | ψ_1 | ψ_1 | ψ_1 | 中心二项分布，Pr[±1]=0.25，Pr[0]=0.5 |
| d（NTT 基次数） | 3 | 4 | 4 | 仅实现有；`basemul` 的基环次数 |
| δ（DFR） | 2^−549 | 2^−370 | 2^−298 | 规范的解封装失败界 |
| \|m1\| = ⌊n/16⌋ | 40 | 81 | 144 | 字节 |
| \|m2\| = \|r\| = ⌈n/16⌉ | 41 | 81 | 144 | 字节 |
| \|ρ\| = 3n/8 | 243 | 486 | 864 | 加密随机币字节数 |
| 声称的安全性 | 132 经典 / 118 量子 | 290 / 259 | 584 / 513 | 比特数（规范自身声明） |

大小（字节），规范（§1.3 公式、表 1）与构建后的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| NTRE-128 | 972 | 972 | 1976 | 1976 | 972 | 972 | 64 | 64 | 是 |
| NTRE-256 | 1944 | 1944 | 3920 | 3920 | 1944 | 1944 | 64 | 64 | 是 |
| NTRE-512 | 3456 | 3456 | 6944 | 6944 | 3456 | 3456 | 64 | 64 | 是 |

编码解释了实测形态。每个传输对象都是一个环元素，每系数精确以 ⌈log2 q⌉ = 12 位序列化，因此 **pk = ct = 12n/8 字节**（pk 为 h，ct 为 c = h·r + e，类型相同；没有第二密文分量，也无压缩）。CCA 私钥为 sk = sk′ ‖ pk ‖ G(pk)（算法 11 第 2 行）= 12n/8 + 12n/8 + 32，即 **sk = 2·pk + 32**，这解释了约 ~2× 的关系。各级共享秘密固定为 64 字节（B^64），不依赖安全级别。

## 伪代码

### CPAPKE.KGen — 算法 8（§1.3.1）
```
repeat
    f' <- Sample(n)                     // f' <-$ ψ_1^n  (Algorithm 5, CBD1)
    f_hat := NTT(2·f' + 1)              // f := 2f' + 1, so f ≡ 1 (mod 2)
until f invertible in R_q
g' <- Sample(n);  g_hat := NTT(2·g')    // g := 2g'
h_hat := g_hat · f_hat^{-1}
pk := Encode_q(h_hat)                   // h = g·f^{-1}, 12 bits/coeff
sk' := Encode_q(f_hat)
return (pk, sk')
```

### CPAPKE.Enc(pk, m; r) — 算法 9
```
r      := CBD1(r_[1..n/4-1])                       // r <-$ ψ_1^n      (Algorithm 3)
r_hat  := NTT(r)
e      := CBD1'( m ‖ r_[n/4 .. 3n/8-1] )           // e := CBD1'(m, r'), Algorithm 4:
                                                   //   message bits bias the error poly
e_hat  := NTT(e)
h_hat  := Decode_q(pk)
c_hat  := h_hat·r_hat + e_hat                      // c := h·r + e
return c := Encode_q(c_hat)
```

### CPAPKE.Dec(sk, c) — 算法 10
```
f_hat := Decode_q(sk);  c_hat := Decode_q(c)
m := NTT^{-1}(c_hat · f_hat) mod 2                 // (c·f mod ±q) mod 2
return Bits2Bytes(m)
```

### CCAKEM.KGen / Encaps / Decaps — 算法 11、12、13（§1.3.2）
```
KGen:  (pk, sk') <- CPAPKE.KGen();  sk := sk' ‖ pk ‖ G(pk);  return (pk, sk)

Encaps(pk):                                        // FOAC'
  r          <-$ B^{⌈n/16⌉}
  (m1,ρ,K)   := H(r ‖ G(pk))                       // B^{⌊n/16⌋} × B^{3n/8} × B^{64}
  m2         := r ⊕ F(m1)                          // F : B^{⌊n/16⌋} -> B^{⌈n/16⌉}
  c          := CPAPKE.Enc(pk, m1‖m2; ρ)
  return (K, c)

Decaps(sk, c):
  parse sk = (sk', pk, h)                          // h = G(pk), cached
  m1‖m2      := CPAPKE.Dec(sk', c)
  r          := m2 ⊕ F(m1)
  (m1',ρ,K)  := H(r ‖ h)
  c'         := CPAPKE.Enc(pk, m1‖m2; ρ)
  if m1 = m1' and c = c' then return K else return ⊥
```

哈希实例化（§1.4）：`XOF = pseudoXOF(0x00 ‖ ·)`、`F = pseudoXOF(0x01 ‖ ·)`、`H = pseudoXOF(0x02 ‖ ·)`（均为 KDF-SM3），`G = sm3hash(·)` → 32 字节。

## 实现与规范的对照

已检查（按 `kem-27/Makefile` 构建的源码：`Implementations/Reference_Implementation/<inst>/` 中的 `src/poly.c`、`src/ntt.c`、`src/symmetric.c`、`KEM_AlgorithmInstance.c`、`auxfunc.c`、`drng.c`）。`KEM_AlgorithmInstance.c` 直接实现算法 8–13（`kem_keygen`、`kem_enc`、`kem_dec`、静态 `cpapke_enc` / `cpapke_dec`）；`src/poly.c` 包含 CBD1/CBD1′ 与 Encode_q/Decode_q 的 12 位打包；`src/symmetric.c` 包含四个哈希包装函数。

一致之处：
- 表 1 完全重现：三个实例的 `src/params.h` 分别有 `NTRE_N 648 / NTRE_Q 2593`、`1296 / 2917`、`2304 / 3457`，`poly.h:8` 将环记录为 `R_q = Z_q[X]/(X^n - X^(n/2) + 1)`，与 §1.4 相同。
- 推导字节长度符号化遵循规范公式而非手填：`NTRE_M1BYTES (N/16)`、`NTRE_M2BYTES ((N+15)/16)`、`NTRE_RHOBYTES (3*N/8)`、`NTRE_SSBYTES 64` 和 `NTRE_SECRETKEYBYTES ((NTRE_POLYBYTES << 1) + NTRE_GBYTES)` = 2·pk + 32（`src/params.h:14-25`）。全部六个大小值与实测一致。
- §1.4 的哈希实例化被直接实现，包括单字节域前缀：采样 XOF 使用 `data[0] = 0x00`，F 使用 `0x01`，H 使用 `0x02`，G 使用 `sm3hash(256, pk, ...)`（`src/symmetric.c:10,19,30,40`）。`HASH_H_OUTBYTES = M1BYTES + RHOBYTES + SSBYTES`（`src/symmetric.h:7`）与算法 12 第 2 行 H 的输出空间一致。
- `kem_dec` 的 FOAC′ 结构存在且正确（`KEM_AlgorithmInstance.c:191-209`）：重算 r = m2 ⊕ F(m1)，重新派生 (m1′, ρ, K) = H(r‖h)，重加密后用常量时间 `ct_diff` **同时**检查 m1 = m1′ 与 c = c′，即算法 13 第 6 行要求的两项。
- `f := 2f′ + 1` 与算法 8 第 1–4 行的可逆性重试循环位于 `sample_invertible_f` 及 `KEM_AlgorithmInstance.c:98-101` 的 `do { ... } while (sample_invertible_f(...))` 循环。

差异／说明：
- **(b) 命名，不是算法偏差。** 提交的构建标签为 `NTRE-128 / NTRE-256 / NTRE-512`，但 §1.4 将同三组参数命名为 `NTRE-2593-648 / NTRE-2917-1296 / NTRE-3457-2304`，声称 132 / 290 / 584 经典位。因此标签是 NGCC 安全类别，而非规范自身名称，512 级标签对应 584 位声明。
- **(b/c) 拒绝行为。** 算法 13 返回 ⊥。实现却在失败时将共享秘密掩为**全零**，返回 −1（`KEM_AlgorithmInstance.c:206-211`：`mask_byte = fail - 1; ss[i] = key[i] &
  mask_byte`）。对于必须填写缓冲区的 API，这是对“返回 ⊥”的忠实解释，但拒绝输出是*固定常量*而非伪随机值，因此忽略返回码的调用者对所有无效密文得到同一共享秘密。规范未指定拒绝时输出缓冲区应写什么，这是实现以最弱安全方式处理的规范缺口。
- 未发现参数、大小或哈希输入顺序不匹配。

未验证：未对照任何规范说明检查 `src/ntt.c` 的 NTT 常量（zetas 表、X^n − X^{n/2} + 1 环的 Montgomery 常量，NTRE-128 基次数 d = 3，NTRE-256/512 为 d = 4）；规范只指定环，不指定 NTT。未重新推导 §2.3 DFR 分析与表 2 安全估计。未执行库；KAT 符合性见 `kem-27/security_findings.md` 与 `RESULTS.md`。
