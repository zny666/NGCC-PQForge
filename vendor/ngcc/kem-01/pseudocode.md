# kem-01 Aigis-Enc+：算法概述

[English](pseudocode-en.md)

这是定义在二次幂分圆环上的结构化格 KEM，其困难问题是采用半均匀（舍入）种子的*非对称* RLWE（ARLWE）；秘密与误差分别从*不同*的中心二项分布 B_{η_s}、B_{η_e} 采样。IND-CPA 公钥加密方案 Aigis-PKE+ 使用 4 维格明文编码和模数切换压缩，再通过带隐式拒绝的 Fujisaki–Okamoto 变换提升为 IND-CCA KEM。

规范：`kem-01-spec.pdf`（61 个物理页面，英文），§3.1–3.3 为数学描述，§5.3–5.6 为算法 3–20，即实现层面的伪代码。三个构建实例对应规范中的 Aigis-Enc+-512/-1024/-2048。

## 参数

| 参数 | Aigis-enc1 | Aigis-enc2 | Aigis-enc3 | 含义 |
|---|---|---|---|---|
| n | 512 | 1024 | 2048 | R_q = Z_q[x]/(x^n+1) 的次数 |
| q | 3329 | 3329 | 3329 | 模数（共用，128 维 NTT） |
| χ_α（秘密） | B_5 | B_2 | B_2 | s、r 的 CBD |
| χ_β（误差） | B_6 | B_6 | B_3 | e、e1、e2 的 CBD |
| d_t | 10 | 10 | 10 | 公钥压缩位数 |
| d_u | 10 | 10 | 10 | 密文 u 的压缩位数 |
| d_v | 4 | 3 | 4 | 密文 v 的压缩位数 |
| κ' = κ/8 | 16 | 32 | 64 | 消息 / 共享秘密字节数 |
| k = n/ℓ | 4 | 4 | 4 | 每个明文比特对应的系数数（Pt2poly） |
| 解密失败率 | 2^-145 | 2^-145 | 2^-157 | 规范表 1 |
| 声称的安全性 | 130 C / 114 Q | 273 C / 240 Q | 572 C / 503 Q | 比特，原始攻击，Core-SVP（规范表 2） |

尺寸（字节）：规范与构建出的参考库对照：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| Aigis-enc1 | 656 | 656 | **16**（表 1）/ 1456（算法 18） | 1456 | 896 | 896 | 16 | 16 | pk/ct/ss 一致；sk 见下文 |
| Aigis-enc2 | 1312 | 1312 | **32**（表 1）/ 2912（算法 18） | 2912 | 1664 | 1664 | 32 | 32 | " |
| Aigis-enc3 | 2624 | 2624 | **64**（表 1）/ 5824（算法 18） | 5824 | 3584 | 3584 | 64 | 64 | " |

规范自身表 1 的 `|sk|` 列（16/32/64）与规范算法 18 内部不一致；后者的私钥为 `sk ∈ B^{3n/2 + 3κ' + n·d_t/8}` = 1456/2912/5824。实现遵循算法 18。见下文“实现与规范的对照”。

## 伪代码

### 明文编码（规范 §3.1）

```
Pt2poly(M):                  # M in {0,1}^ℓ, ℓ = κ
  return m = M_0 + M_1 x + ... + M_{ℓ-1} x^{ℓ-1}   in R_q
# k = largest integer with k | n and n/k >= ℓ;  f^{-1} = (q+1)/2 · (1 + x^{n/k} + ... + x^{(k-1)n/k})
# so f^{-1}·m replicates each bit, scaled by (q+1)/2, into k coefficients.

Poly2Pt(w):                  # w in R_q
  for i in [n]:  w~_i := (w_i - (q+1)/2) mod± q
  for j in [ℓ]:  t_j := sum_{i = j mod n/k} |w~_i|
                 M_j := 1 if t_j < k(q-1)/4 else 0
  return M
# Lemma 1: correct whenever the accumulated error per residue class is < k(q-1)/4.
```

### 密钥生成 KeyGen（规范算法 18，基于算法 14）

```
Aigis-PKE+.KeyGen():                                     # Algorithm 14
  ξ  <-$ B^{κ'}
  (ρ, σ) := H2(ξ)                                        # κ' + κ' bytes
  â  := GenA(ρ)                             # Alg. 11, rejection sampling, already in NTT domain
  s  := SamplePolyCBD(χ_α, σ, 0)                         # Alg. 13
  e  := SamplePolyCBD(χ_β, σ, 1)
  ŝ  := NTT(s)
  t  := NTT^{-1}(â ∘ ŝ) + e
  t̄  := Compress_{d_t}(t)
  pk' := ρ || Encode_{d_t}(t̄);   sk' := Encode_12(ŝ)

Aigis-Enc+.KeyGen():                                     # Algorithm 18
  s <-$ B^{κ'}                                           # implicit-rejection seed z
  (pk', sk') := Aigis-PKE+.KeyGen(1^κ)
  pk := pk'
  sk := sk' || pk || H1(pk) || s
  return (pk, sk)
```

### 封装 Encaps（规范算法 19，基于算法 15）

```
Aigis-Enc+.Encap(pk):                                    # Algorithm 19
  M <-$ B^{κ'}
  h := H1(pk)                                # multi-target / contributory countermeasure
  (K, ρ') := H2(M || h)                      # κ' bytes key, κ' bytes coins
  c := Aigis-PKE+.Enc_internal(pk, M, ρ')
  return (c, K)

Aigis-PKE+.Enc_internal(pk, M, ρ'):                      # Algorithm 15
  ρ := pk[0:κ'];  t̄ := Decode_{d_t}(pk[κ':]);  t' := Decompress_{d_t}(t̄)
  â := GenA(ρ)
  r  := SamplePolyCBD(χ_α, ρ', 0);  e1 := SamplePolyCBD(χ_β, ρ', 1);  e2 := SamplePolyCBD(χ_β, ρ', 2)
  u  := NTT^{-1}(â^T ∘ NTT(r)) + e1
  y  := NTT^{-1}(NTT(t') ∘ NTT(r)) + e2
  m  := Pt2poly(M)
  ū  := Compress_{d_u}(u);   v̄ := Compress_{d_v}(y + f^{-1} m)
  return C := Encode_{d_u}(ū) || Encode_{d_v}(v̄)
```

### 解封装 Decaps（规范算法 20，基于算法 17）：**FO 拒绝路径**

```
Aigis-PKE+.Dec(sk', C):                                  # Algorithm 17
  ŝ := Decode_12(sk')
  ū := Decode_{d_u}(C[0 : n·d_u/8]);  v̄ := Decode_{d_v}(C[n·d_u/8 : ])
  z := Decompress_{d_v}(v̄) - NTT^{-1}(ŝ ∘ NTT(Decompress_{d_u}(ū)))
  return M' := Poly2Pt(z)

Aigis-Enc+.Decap(sk, c):                                 # Algorithm 20
  parse sk = sk' || pk || h || s                         # h = H1(pk), s = rejection seed
  M'       := Aigis-PKE+.Dec(sk', c)                     # line 5
  (K', ρ'') := H2(M' || h)                               # line 6
  c'       := Aigis-PKE+.Enc_internal(pk, M', ρ'')       # line 7  (deterministic re-encryption)
  K        := H3(s, c)                                   # line 8  <-- implicit-rejection value
  if c' = c then K := K'                                 # lines 9-11 (constant-time select)
  return K                                               # line 12
```

§3.3 用文字表述了同一规则：*“若 c′ = c，则返回 K = K′；否则返回 K = H3(s, c)。”* K′ 和 H3(s,c) 均为 κ′ 字节；根据表 3，H3 为 XOF-128/256/512。

### 哈希（规范 §5.2，表 3）

```
Hash-d(M)   = Keccak[2d](M || 01,   d)      # d = 128, 256, 512
Hash-1024(M) = Keccak[1024](M || 01, 1024)
XOF-d(M, r) = Keccak[2d](M || 1111, r)      # d = 128, 256, 512

              XOF1          XOF2          H1         H2          H3
  -512     XOF-128       XOF-128      Hash-128   Hash-256    XOF-128(·,128)
  -1024    XOF-128       XOF-256      Hash-256   Hash-512    XOF-256(·,256)
  -2048    XOF-128       XOF-512      Hash-512   Hash-1024   XOF-512(·,512)
```

## 实现与规范的对照

已检查：由 `kem-01/Makefile`（`-DPARAMS={1,2,3} -DUSE_NICCS_API`）接入的 `Implementations/Reference_Implementation/Aigis-Enc+-{I,II,III}`。`kem.c` 对应算法 18–20；`owcpa.c` 对应算法 14/15/17；`pack.c` 对应 Encode/Decode/Compress/Decompress；`cbd.c` + `poly.c` 对应算法 12–13；`gen_a.c` 对应算法 11；`poly.c` 中的 `poly_frommsg` / `poly_tomsg` 对应 Pt2poly / Poly2Pt；`verify.c` 对应常数时间比较 + cmov；`hashkdf.c` + `api.h` 对应表 3 的实例化。`kat_test/KEM_AlgorithmInstance.c` 是透传包装器（第 48/58/67 行）。

一致之处：
- 三个 `params.h` 文件完全相同，均通过 `PARAMS` 选择三组参数。抽查常量与上表一致：`PARAM_Q 3329`、`PARAM_N 512/1024/2048`、`(ETA_S, ETA_E) = (5,6)/(2,6)/(2,3)`、`BITS_PK 10`、`BITS_C1 10`、`BITS_C2 4/3/4`、`SEED_BYTES = MSG_BYTES = 16/32/64`。（每个实例抽查 6 个常量；未验证 `precomp.c` 中的 NTT 表。）
- `SK_BYTES = POLYVEC_BYTES + PK_BYTES + SEED_BYTES + SEED_BYTES`（`params.h:70`）恰好等于算法 18 的 `3n/2 + 3κ' + n·d_t/8`，所有 pk/sk/ct/ss 字节数均与 OBSERVED 完全一致。
- `mkem_keygen`（`kem.c:11-21`）逐行实现算法 18，包括通过新的 `randombytes` 调用将隐式拒绝种子 z 采样到 `sk[SK_BYTES-SEED_BYTES ..]`（`kem.c:18`）。
- `mkem_enc`（`kem.c:23-37`）实现算法 19：`buf = M || H1(pk)`、`Hash2(kr, buf, 2·SEED_BYTES)` = H2、`kr[0:κ']` = K、`kr[κ':2κ']` = 随机币。
- `owcpa_keypair` 从一次 κ' 字节采样中派生 `(noiseseed, publicseed) = H2(ξ)`，对应算法 14 第 1–2 行（两半的使用顺序与规范的 `(ρ, σ)` 命名相反，属于表面差异，类型 (c)）。
- 两处字节布局差异，类型 (c)：`pack_pk`/`unpack_pk`（`pack.c:8-10,15-17`）将公钥存为 `Encode_{d_t}(t̄) || ρ`，而非算法 14 第 9 行的 `ρ || Encode_{d_t}(t̄)`；对于 η = 3，`cbd3`（`cbd.c:49-57`）从 z 的前 n/4 字节取得 CBD_1，从其后 n/2 字节取得 CBD_2，而算法 12 第 11–12 行先取 CBD_2。

### 差异 1：**解封装的隐式拒绝分支是死代码**（实质偏差，严重）

`Implementations/Reference_Implementation/Aigis-Enc+-I/kem.c:55-83`（`-II` 和 `-III` 中相同）：

```c
70   Hash2(kr, buf, 2*SEED_BYTES);                  /* (K',rho'') = H2(M' || h)   -- Alg.20 line 6 */
71   memcpy(ss, kr, SEED_BYTES);                    /* ss := K'  ** BEFORE the check **            */
72   owcpa_enc(cmp, buf, pk, kr+SEED_BYTES);        /* c' = Enc(pk, M'; rho'')    -- Alg.20 line 7 */
74   fail = verify(ct, cmp, CT_BYTES);              /* 0 if c' == c, else 1                        */
76   memcpy(buf2, sk-SEED_BYTES, SEED_BYTES);       /* z  ** out-of-bounds, see Discrepancy 2 **   */
77   memcpy(buf2 + SEED_BYTES, ct, CT_BYTES);
78   KDF(buf2, SEED_BYTES, buf2, SEED_BYTES + CT_BYTES);   /* buf2 := H3(z, c)   -- Alg.20 line 8  */
80   cmov(buf, buf2, SEED_BYTES, fail);             /* writes into **buf**, not ss  -- Alg.20 l.9-11*/
81   fail = 0;
82   return 0;
```

与算法 20 的对应关系：

| 算法 20 步骤 | 实现 | 状态 |
|---|---|---|
| 5 `M' := PKE.Dec(sk',c)` | `owcpa_dec(buf, ct, sk)` (`kem.c:65`) | 已实现 |
| 6 `(K',ρ'') := H2(M'‖h)` | `kem.c:67-70` | 已实现 |
| 7 `c' := Enc(pk,M';ρ'')` | `kem.c:72` | 已实现 |
| 8 `K := H3(s, c)` | `kem.c:76-78`，写入 `buf2` | 已实现，但从未到达输出 |
| 9-11 `if c'=c then K := K'` | `kem.c:74,80`：`cmov` 的目标是 `buf`，而非 `ss` | **遗漏 / 目标错误** |
| 12 `return K` | `ss` 在 `kem.c:71` 已固定为 `K'` | **失败时结果错误** |

第 74 行的重新加密比较计算正确且为常数时间，但其结果从未用于输出。第 71 行在检查*之前*就将 `ss` 固定为 `K'`；第 80 行的条件移动覆盖的是 `buf`（恢复出的消息，在第 72 行之后已不再使用），而非 `ss`；随后第 81 行将 `fail` 清零，函数无条件返回 0。因此，解封装始终返回 `K' = H2(M'‖H1(pk))[0:κ']`，从不返回 `H3(s,c)`。FO 变换退化为简单的“先解密再哈希”，方案降为 IND-CPA，并允许 FO 变换本应防止的标准选择密文密钥恢复攻击。这对应 `security_findings.md` 中已确认的问题 `KEM-FO-REENC-FAILPATH` / LH-KEM-01-001..003：对 Aigis-enc1 的穷举扫描发现，7168 次密文单比特翻转中有 5632 次返回*相同*共享秘密；等级 2 和 3 也复现了这一现象。提交的全部三组参数均受影响。

符合规范的最小修复是删除第 71 行，在 `memcpy(ss, kr, SEED_BYTES)` 之后令第 80 行执行 `cmov(ss, buf2, SEED_BYTES, fail)`，即将选择结果写入输出，而非临时缓冲区。

### 差异 2：拒绝种子的越界读取（实质偏差，独立于差异 1）

`kem.c:76` 从 `sk - SEED_BYTES` 读取隐式拒绝种子 z，即从调用方私钥缓冲区起点*之前* SEED_BYTES 字节的位置读取。`mkem_keygen` 将 z 存于 `sk + SK_BYTES - SEED_BYTES`（`kem.c:18`），所以正确源地址是 `sk + SK_BYTES - SEED_BYTES`。当前代码的“回退”密钥派生自未初始化或其他对象的堆内存。由于差异 1，该值被丢弃，所以此缺陷目前不可观测；但仅修复差异 1 仍会留下从越界内存派生的密钥，而读取本身当前就是未定义行为。已在 `report.md` 中登记为 kem-01-2。

### 差异 3：规范内部的尺寸不一致（规范歧义 / 笔误）

规范表 1（§4）列出 `|sk|` = 16/32/64 字节，重复了 `|ss|` 列，无法容纳 `Encode_12(ŝ)`（3n/2 字节），更无法容纳 `pk‖H1(pk)‖s`。算法 18 给出 `sk ∈ B^{3n/2+3κ'+n·d_t/8}` = 1456/2912/5824，与 `params.h:70` 的实现和 OBSERVED 的记录一致。表 1 是文档错误，并非实现偏差。（另有两处表面性规范笔误：算法 19/20 在头部声明 `K ∈ B^32`，而第 8 行和表 3 给出 `K ∈ B^{κ'}`；算法 19 第 4 行 / 算法 20 第 7 行写作 `Aigis-Enc+.Enc_internal`，实际应为 `Aigis-PKE+.Enc_internal`。）

### 差异 4：对称原语并非表 3 的 Keccak 原语（有意替换）

`kem-01/Makefile` 使用 `-DUSE_NICCS_API` 构建，使 `hashkdf.c` 从 SHA-3/SHAKE 转向竞赛测试框架原语：`hash128 -> pseudoXOF`、`hash256 -> sm3hash`、`hash512/1024 -> pseudohash`、`kdf128/256/512 -> pseudoXOF`（`hashkdf.c:7-88`）。这是构建测试框架对整个对称层的替换，而非方案缺陷；但构建库因此未实现规范表 3 的 H1/H2/H3 实例化，随附的 `fips202.c` 在该路径上未使用。属于类型 (c)，为完整性予以标记。

### 未验证的内容

- `poly_frommsg`/`poly_tomsg` 的符号约定：`owcpa_enc` 计算 `v := t̂r + e2 - k`，`owcpa_dec` 计算 `mp := ŝ·u - v`（即相对于算法 17 的 `-z`）。二者内部一致，且 KAT 通过（根据 `security_findings.md` 为 3/3），但未重新推导其与引理 1 解码规则的等价性。
- `precomp.c` 的 NTT/zeta 表，以及算法 1–2 的部分 NTT（128 维）。
- 未独立重算 §3.2 的解密失败界和表 2 的 Core-SVP/MATZOV 估计。
