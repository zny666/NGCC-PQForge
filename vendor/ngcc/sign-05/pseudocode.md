# sign-05 Chinith (SM4th / uBlockith / Vistrutith)：算法概要

[English](pseudocode-en.md)

VOLE-in-the-Head（FAEST 风格）签名：使用 QuickSilver 变体对分组密码 OWF 原像给出零知识知识证明，经带研磨的 3 挑战 Fiat–Shamir 变换实现非交互化。无需数论假设，安全性依赖 SM4、uBlock、Vistrutah 的 PRP/单向性及作为随机预言机的 SM3（规范 §3.1）。三个 OWF 后端（SM4th 128 位、uBlockith 256 位、Vistrutith 512 位）均有标准形式 `y = E_k(x)`，SM4/uBlock 另有 Even–Mansour 形式 `y = E_x(k) ⊕ k`；`k` 始终为秘密分量。

规范：`sign-05-spec.pdf`（125 页），§2（概览）、§3.2（参数）、§5.1（BAVC/VOLE）、§6.6 / §7.6 / §8.5（KeyGen/Sign/Verify）。

## 参数

`param = (λ, λ_Q, λ_F, τ, w_grind, T_open, d, B, OWF, ℓ, λ_iv, N_block)`（规范 §3.2）。抽样：展示 14 个实例中的 5 个（每个 OWF/EM/宽松-紧凑家族各一个）；其余 9 个仅在 (τ, w_grind, T_open) 的 f/s 划分上不同。

| 参数 | SM4th-d3-128s-lo | SM4th-EM-d2-128f-lo | SM4th-d3-128s-ti | uBlockith-EM-d3-256s | Vistrutith-d3-512f | 含义 |
|---|---|---|---|---|---|---|
| OWF | SM4_k(x) | SM4_x(k)⊕k | SM4_k(x) | uBlock_x(k)⊕k | Vistrutah_k(x) | 单向函数（表 1） |
| λ / λ_Q | 128 / 80 | 128 / 80 | 128 / 80 | 256 / 128 | 512 / 256 | 经典 / 量子安全参数 |
| λ_F | 128 | 128 | 160 | 256 | 512 | VOLE/QuickSilver 域 GF(2^λ_F) |
| ℓ | 1808 | 1024 | 1808 | 3072 | 6912 | 扩展见证位数（表 2） |
| ℓ̂ = ℓ+dλ_F+B | 2208 | 1296 | 2304 | 3856 | 8464 | 填充后见证（表 3） |
| τ (=τ₁+τ₀) | 11 (0+11) | 16 (8+8) | 14 (13+1) | 22 (8+14) | 64 (56+8) | GGM 子树数 |
| k | 12 | 8 | 11 | 12 | 8 | τ₁ 棵较大树的深度 |
| w_grind | 7 | 8 | 7 | 6 | 8 | 研磨（PoW）位数 |
| T_open | 102 | 112 | 131 | 218 | 481 | BAVC 打开中的种子上限 |
| d | 3 | 2 | 3 | 3 | 3 | 最大约束次数 |
| B | 16 | 16 | 16 | 16 | 16 | VOLE 检查填充（固定） |
| C | 453 | 257 | 453 | 3073 | 2881 | OWF 约束数量（表 2） |
| λ_iv / N_block | 128 / 128 | 128 / 128 | 256 / 256 | 256 / 256 | 256 / 512 | IV 长度 / PRG 块长 |
| 声称的安全性 | 128 | 128 | 128 | 256 | 512 | 经典安全位数（规范表 1、15） |

“lo”/“ti” = 宽松/紧凑：宽松变体保留原生 SM4 PRG（λ_iv = 128），仅在*多密钥*解读下声称支持 ICCS Q_sig = 2^80 预算（2^16 个密钥 × 2^64 次签名）；紧凑变体使用 Ballet-256 作为 PRG，λ_iv = 256、λ_F = 160，使*单个*密钥在紧致 QROM 界下支持 2^80 次查询（规范 §3.2，第 10–11 页）。

大小（字节）：规范（表 16）与已构建参考库（实测）的对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| sm4th_d3_128s_loose | 32 | 32 | 32 | 32 | 5056 | 5056 | 是 |
| sm4th_d3_128f_loose | 32 | 32 | 32 | 32 | 6724 | 6724 | 是 |
| sm4th_em_d2_128s_loose | 32 | 32 | 32 | 32 | 3818 | 3818 | 是 |
| sm4th_em_d2_128f_loose | 32 | 32 | 32 | 32 | 4932 | 4932 | 是 |
| sm4th_d3_128s_tight | 32 | 32 | 32 | 32 | 9176 | 9176 | 是 |
| sm4th_d3_128f_tight | 32 | 32 | 32 | 32 | 11864 | 11864 | 是 |
| sm4th_em_d2_128s_tight | 32 | 32 | 32 | 32 | 7556 | 7556 | 是 |
| sm4th_em_d2_128f_tight | 32 | 32 | 32 | 32 | 9450 | 9450 | 是 |
| ublockith_d3_256s | 64 | 64 | 64 | 64 | 24144 | 24144 | 是 |
| ublockith_d3_256f | 64 | 64 | 64 | 64 | 31556 | 31556 | 是 |
| ublockith_em_d3_256s | 64 | 64 | 64 | 64 | 19056 | 19056 | 是 |
| ublockith_em_d3_256f | 64 | 64 | 64 | 64 | 25028 | 25028 | 是 |
| vistrutith_d3_512s | 128 | 128 | 128 | 128 | 83004 | 83004 | 是 |
| vistrutith_d3_512f | 128 | 128 | 128 | 128 | 106788 | 106788 | 是 |

全部 14 个实例一致。签名大小（规范 §10.1）：`τ·(ℓ + dλ_F + B) + (2τ + T_open)·N_block + λ_F + λ_iv + 32` 位。

## 伪代码

哈希（规范 §3.2，“哈希函数”），均为带不同域标签的 SM3 基 XOF：`H1 → 2N_block`（向量承诺）；`H2^0 → 2λ`（µ）、`H2^1 → 5λ_F+64`、`H2^2 → 3λ_F+64`、`H2^3 → λ_F`（Fiat–Shamir）；`H3: {0,1}^{4λ+ξ} → N_block+λ_iv`（根种子 + 预 IV，按 PRF 建模，ξ = λ+128）；`H4: λ_iv → λ_iv`。

### KeyGen（规范 §6.6.1，`SM4th.KeyGen`；§7.6.1、§8.5.1 类似）
```
if EM:   x ← {0,1}^128                       // public cipher key
         repeat k ← {0,1}^128 until k[0]∧k[1] = 0
         y ← SM4_x(k) ⊕ k
else:    repeat k ← {0,1}^128 until k[0]∧k[1] = 0   // secret cipher key
         x ← {0,1}^128 ; y ← SM4_k(x)
sk ← (x, k) ;  pk ← (x, y) ;  return (sk, pk)
```
（`k[0]∧k[1] = 0` 拒绝条件使见证扩展的 S 盒路径定义良好。uBlockith 宽度为 256 位，Vistrutith 为 512 位。）

### BAVC / VOLE 承诺（规范 §5.1.1–§5.1.3）
```
BAVC.LeafCommit(r,iv,twk):  com ← PRG(r,iv,twk; 2N_block) ;  sd ← r      // Alg. p.32
BAVC.Commit(sd_tree,iv):                                                  // Alg. p.33
  k_0 ← sd_tree ; for α ∈ [0,L-1): (k_{2α+1},k_{2α+2}) ← PRG(k_α,iv,α; 2N_block)
  for i ∈ [0,τ), j ∈ [0,N_i):  α ← PosInTree(i,j)          // interleaved leaves
       (sd_ij, com_ij) ← LeafCommit(k_α, iv, i+L-1)
  h_i ← H1(com_i,0 ‖ … ‖ com_i,N_i-1) ;  com ← H1(h_0 ‖ … ‖ h_{τ-1})
BAVC.Open(decom, I=(Δ_0..Δ_{τ-1})):                                       // Alg. p.34
  mark the τ root-to-leaf paths; n_h ← #marked nodes
  if n_h - 2τ + 1 > T_open: return ⊥
  decom_I ← (com_{i,Δ_i})_{i<τ} ‖ every node whose sibling subtree is fully opened
  zero-append decom_I to exactly 2N_block·τ + T_open·N_block bits
ConvertToVOLE(sd_0..sd_{N-1}, iv, twk, ℓ̂):                                // Alg. p.38
  r_{0,i} ← PRG(sd_i,iv,twk; ℓ̂)  (0^ℓ̂ if sd_i = ⊥)
  for j ∈ [0,D): v_j ← ⊕_i r_{j,2i+1} ; r_{j+1,i} ← r_{j,2i} ⊕ r_{j,2i+1}
  u ← r_{D,0}; return (u, v_0..v_{D-1})
VOLECommit(sd_tree,iv,ℓ̂):                                                 // Alg. p.39
  (com,decom,{sd_ij}) ← BAVC.Commit;  per tree i: (u_i,V_i) ← ConvertToVOLE(…, i+2^31, ℓ̂)
  V ← [V_0 ‖…‖ V_{τ-1} ‖ 0^{ℓ̂×w_grind}] ;  u ← u_0 ;  c_i ← u ⊕ u_i  (i ≥ 1)
```

### Sign（规范 §6.6.2，`SM4th.Sign`；uBlockith §7.6.2、Vistrutith §8.5.2 结构相同）
```
 1: ctr ← 0 (32-bit);  ρ ← {0,1}^ξ
 2: µ ← H2^0(pk ‖ msg; 2λ)                       // pk = (x,y)
 3: (r, iv_pre) ← H3(sk_2 ‖ µ ‖ ρ);  iv ← H4(iv_pre; λ_iv)
 4: ℓ̂ ← ℓ + dλ_F + B
 5: (com, decom, c_1..c_{τ-1}, u, V) ← VOLECommit(r, iv, ℓ̂)
 6: chall_1 ← H2^1(µ ‖ com ‖ c_1 ‖…‖ c_{τ-1} ‖ iv; 5λ_F+64)
 7: ũ ← VOLEHash(chall_1, u) ;  Ṽ ← VOLEHash(chall_1, V)     // VOLE consistency
 8: w ← [EM.]ExtendWitness(sk_2, sk_1) ∈ {0,1}^ℓ ;  d ← w ⊕ u[0..ℓ)
 9: chall_2 ← H2^2(chall_1 ‖ ũ ‖ Ṽ ‖ d; 3λ_F+64)
10: u_zk ← u[ℓ .. ℓ+(d-1)λ_F) ;  V_zk ← V[0 .. ℓ+2λ_F)
11: (ã_0,…,ã_{d-1}) ← OWFProve(w, u_zk, V_zk, pk, chall_2)   // QuickSilver, degree d
12: repeat                                                    // grinding loop
13:    chall_3 ← H2^3(chall_2 ‖ ã_0 ‖…‖ ã_{d-1} ‖ ctr; λ_F)
14:    if chall_3[λ_F-w_grind .. λ_F) ≠ 0^{w_grind}: ctr++ ; continue
15:    I ← DecodeChall(chall_3[0, λ_F-w_grind)) ;  decom_I ← BAVC.Open(decom, I)
16: until decom_I ≠ ⊥
17: return σ ← ({c_i}_{i∈[1,τ)}, ũ, d, ã_1,…,ã_{d-1}, decom_I, chall_3, iv_pre, ctr)
```
注意 ã_0 *不*传输：验证者重新计算并通过 chall_3 检查它。

### Verify（规范 §6.6.3，`SM4th.Verify`）
```
 1: parse σ ;  µ ← H2^0(pk ‖ msg; 2λ) ;  iv ← H4(iv_pre; λ_iv)
 2: if chall_3[λ_F-w_grind .. λ_F) ≠ 0^{w_grind}: reject      // grinding check
 3: (com, Q) ← VOLEReconstruct(decom_I, chall_3[0,λ_F-w_grind), c_1..c_{τ-1}, iv)
 4: if ⊥: reject
 5: chall_1 ← H2^1(µ ‖ com ‖ c_1 ‖…‖ c_{τ-1} ‖ iv; 5λ_F+64)
 6: Q̃ ← VOLEHash(chall_1, Q) ;  parse chall_3 = (δ_0..δ_{λ_F-1})
 7: Ṽ' ← Q̃ ⊕ [δ_0·ũ … δ_{λ_F-1}·ũ]
 8: chall_2 ← H2^2(chall_1 ‖ ũ ‖ Ṽ' ‖ d; 3λ_F+64)
 9: ã_0 ← OWFVerify(d, Q[0,ℓ+2λ_F), chall_2, chall_3, ã_1..ã_{d-1}, pk)
       // ⟨w[i]⟩ ← ToField(Q|_i) + d[i]·Δ ;  q* ← q*_0 + q*_1·Δ
       // ⟨z⟩ ← OWFConstraints(⟨w⟩,pk) ; q̃ ← ZKHash(chall_2, b ‖ q*)
       // return q̃ + Σ_{i∈[1,d)} ã_i·Δ^i
10: chall_3' ← H2^3(chall_2 ‖ ã_0 ‖…‖ ã_{d-1} ‖ ctr; λ_F)
11: accept iff chall_3' = chall_3
```

## 实现与规范对照

已检查：`src/<label>/params.{h,c}`（全部常量）、`sig_impl.c` + `sig_impl_internal.h`（Sign/Verify 流程、Fiat–Shamir 吸收顺序、签名布局）、`bavc.c`（Commit/Open/Reconstruct）、`vole.c`、`universal_hashing.c`、`random_oracle.c`（域分离符）。随后对照 §7.2–§7.5 及 §8.3–§8.4 检查了 uBlockith-EM 见证布局与 Vistrutith 聚合路径；其余 OWF 约束代码尚未逐行审阅。

一致项：

- 抽查 14 个实例中的 5 个参数常量（`sm4th_d3_128s_loose`、`sm4th_d3_128s_tight`、`sm4th_em_d2_128f_loose`、`ublockith_em_d3_256s`、`vistrutith_d3_512f`）：λ、λ_Q、λ_F、λ_iv、ℓ、S_ke、S_enc、R、ℓ_ke、ℓ_enc、τ、w_grind、T_open、d 均与表 1–2 完全一致，`ell_hat_bits = ℓ + d·λ_F + 16` 复现表 3 的 ℓ̂。
- `params.c` 的 `sig_size()` 逐项实现 §10.1 公式（A=(τ−1)ℓ̂、B=ũ、C=d、D=(d−1)λ_F、E=(2τ+T_open)·N_block、F=λ_F、G=λ_iv、H=4）。手工重算 `sm4th_d3_128s_loose`（5056）与 `vistrutith_d3_512f`（106788），均符合规范表与实测值。
- 紧凑变体正确区分 λ（=128）与 N_block（=256）：`params.h` 新增 `lambda_prg`/`prg_block_bits` = 256，`sig_size()` 的 BAVC 项使用 `prg_lambda_bytes`，因此得到正确的 9176/11864/7556/9450。若在那里使用 λ，`sm4th_d3_128s_tight` 将得到 6632。
- Fiat–Shamir 吸收顺序逐字节符合 §6.6.2：`hash_mu` 吸收 `x ‖ y ‖ msg`（= pk ‖ msg），`hash_challenge_1` 吸收 `µ ‖ com ‖ c ‖ iv`，`..._2` 吸收 `chall_1 ‖ ũ ‖ Ṽ ‖ d`，`..._3` 吸收 `chall_2 ‖ ã_0..ã_{d-1} ‖ ctr`，其中 `ctr` 为小端 `uint32`（`sig_impl.c:511`、`H2_3_final_u32_le`）。末尾添加不同 `H2` 域分离符（例如 `H2_DOMAIN_SEP_3 = 11`，`sig_impl.c:213`）。
- `sig_impl_internal.h:27-65` 的签名布局按顺序精确对应规范 σ 元组：`c_1..c_{τ-1} ‖ ũ ‖ d ‖ ã_1..ã_{d-1} ‖ decom_I ‖ chall_3 ‖ iv_pre ‖ ctr`，全部字段定长。按规范要求不含 `ã_0`。
- *双方*均强制研磨检查：`check_challenge_3(...)` 位于 `sig_impl.c:482`（签名者）和 `sig_impl.c:543`（验证者，在任何重构之前）。
- `bavc_open` 在 `bavc.c:487` 强制 `n_h − 2τ + 1 > T_open ⇒ ⊥`，符合 BAVC.Open 步骤 16–17；`bavc_reconstruct` 将种子读取范围限制为 `T_open·λ_bytes`（`bavc.c:546`）。

差异 / 说明：

- **(a) uBlockith-EM 约束错位。** EM 见证已以 `S0=in` 开头，但 `OWFConstraints` 从 `l_ke=0` 开始选择，随后 `EncCstrnts` 再次前置 `in`。因此规范最终转换读取 `S22` 而非 `out`；代码同样重复起始状态，但在最终轮分支直接读取 `out`。见 `sign-05-4`。
- **(a) Vistrutith 聚合不匹配。** 证明者将三个不同约束族的标签作为同一个多项式的三个系数，验证者则在 `delta` 处计算该人为多项式。一旦最终挑战绑定重构的常数项，诚实证明也会失败。见 `sign-05-5`。
- **(b) 规范歧义，未验证。** `decom_I` 以零填充到固定长度 `2N_block·τ + T_open·N_block`（BAVC.Open 步骤 27）。规范的 `SM4th.Verify` 与 `VOLEReconstruct` 均未要求验证者检查未使用尾部是否为零，而 `decom_I` 仅间接影响 `chall_3'`（通过 `com → chall_1 → chall_2 → ã_0`），因此未读取的填充字节可能不影响接受。尚未确认 `bavc_reconstruct_em` 是否拒绝非零尾部；这是尚待解决的规范唯一编码问题，与 `security_findings.md` 记录的 `signature-encoding-malleability: not_found` 一致（仅为抽样位测试，并非穷尽）。值得针对性测试。
- **(b) 命名问题，无害。** `params.h:60` 定义 `is_em(params) ((params)->ske == 0)`。Vistrutith 的 `S_ke = 0`（表 2）是因为 Vistrutah 密钥扩展*线性*，而非 EM 构造；规范明确指出不存在 Vistrutith 的 EM 变体（§3.2，第 12 页）。Vistrutith 实例使用自己的 `utils_vistrutah/sig_impl_vistrutith.c` 路径，故此宏似乎不会错误分派，但谓词命名不准确。
- **(c) 有意设计。** `use_em_bavc` 被赋值（除 `vistrutith_*` 外均为 `true`，`params.c:26`），但 Vistrutith 实例中从未读取，是无用配置字段。规范仅给出一种 `BAVC.LeafCommit`（基于 PRG、FAEST-EM 风格，§5.1.1），故无需选择。
- **构建脆弱性（已在 `security_findings.md` 记录，并非新发现）：** `vole.c` 对未声明变量执行 `assert()`；构建仅在 `-DNDEBUG` 下成功。
- 14 个已构建实例的规范表 16 与实测值均无差异；据 `RESULTS.md:194` 及后续内容，全部 14 个 KAT 通过。
