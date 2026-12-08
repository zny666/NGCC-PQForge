# sign-24 Sigurd：算法概要

[English](pseudocode-en.md)

Sigurd 是一种 VOLE-in-the-Head (VOLEitH) 签名，其单向函数是 **F2 上的正则综合译码**（不是分组密码）：`pk = (seed_H, y=He)`，`e` 为分组正则向量，`B=6`。与 FAEST/ReSolveD 不同，它**不使用 GGM 树**：不采用除一 GGM 种子树加 SoftSpokenOT，而是通过 Reed–Solomon 向量承诺（Merkle 根 + DEEP 商线性关系证明，类似 DEEP-FRI）*直接*承诺 sVOLE 发送方向量 `(ê', v̂')`，在 Fiat–Shamir 挑战 ∆ 后打开 `ŵ' = ∆ê' + v̂'`。RSD 陈述提升至塔式域 F2 ⊂ F2^ι ⊂ F2^(ιτ)：每个独热分组变为 `ê_i = Y^{a_i}`，正则性通过对 `F(x)=∏_{j<B}(x−Y^j)` 的 QuickSilver 风格消失性论证实现，`He=y` 则是读取 `Ĥŵ'` 的 `Y^{B−1}` 系数的掩码 Σ 协议。

规范：`sign-24-spec.pdf`（57 页），§4（VC/编译器）、§5（RSD 证明系统）、§6（方案）。

## 参数

| 参数 | NGCC-128 | NGCC-256 | NGCC-512 | 含义（规范表 2，§6.2） |
|---|---|---|---|---|
| (m, k) | (1302, 738) | (2748, 1564) | (5676, 3230) | RSD 码维度 |
| B, n=m/B | 6, 217 | 6, 458 | 6, 946 | 分组大小 / 分组数 |
| (ι, τ) | (16, 10) | (16, 16) | (16, 32) | 塔式扩张次数，τ>B, ιτ≥λ |
| t_Σ | 10 | 16 | 32 | Σ 协议重复次数（ε_Σ = 2^{-ι·t_Σ}+2^{-ιτ}） |
| Q_VC | 160 | 171 | 256 | RS/Merkle 查询数 |
| ρ | 1/4 | 1/8 | 1/16 | Reed–Solomon 码率 |
| N_VC | 1568 | 5208 | 19824 | 求值域大小 = N'/ρ |
| TAIL_LEN | 175 | 193 | 293 | = t_Σ + 5 + 额外随机尾部 |
| N' = n+TAIL_LEN | 392 | 651 | 1239 | 承诺向量长度 |
| 哈希套件 | SM3-256 + pseudoXOF | pseudohash-512 | pseudohash-1024 | 摘要 32/64/128 B |
| seed_H, seed_e（位） | 320 | 512 | 1024 | |
| 声称的安全性 | 128（80 q） | 256（128 q） | 512（256 q） | 位，规范自身声明 |

大小（字节），规范与已构建参考库对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| Sigurd-128 | 112 | 112 | 80 | 80 | ≈25108 | 62868 | pk/sk 一致，**sig 不一致** |
| Sigurd-256 | 212 | 212 | 128 | 128 | ≈74756 | 137412 | pk/sk 一致，**sig 不一致** |
| Sigurd-512 | 435 | 435 | 256 | 256 | ≈282692 | 494532 | pk/sk 一致，**sig 不一致** |

**签名为何如此大，以及两列为何不同。** §6.3.4 给出序列化；每个域元素占 `|F| = ιτ/8` 字节，`|H|` 为摘要长度，`h` 为 Merkle 高度，公式为

```
|σ| = g·|H|                       (Merkle roots, g = 2 / 6 / 8 groups)
    + (2 + 2t_Σ + 6 + N')·|F|     (e_eval,v_eval | p_poly,rv_out | G0..G5 | ŵ')
    + 4 + h_open·|H|              (LE32 count + Merkle authentication hashes)
    + Q_VC·|F|                    (opened RS witness symbols)
```
库的 `sig_get_sn_len_bytes()` 返回**最坏情况** `h_open = Q_VC·h`（`MAX_SIGNATURE_BYTES`，sig_core.h:70-77）。Sigurd-128：64 + (2+20+6+392)·20 + 4 + 160·10·32 + 160·20 = 62868，与实测完全一致；256 和 512 同样复现 137412 和 494532。仅 Merkle 路径分组就占 51200/109440/393216 B，即签名的 **81 % / 80 % / 79 %**：这是 Q_VC 条完整认证路径的代价，没有 GGM 树用于共享种子。规范“样本编码签名长度”计算*实际*去重路径集合（约 420/731/1417 个哈希，而非 1600/1710/3072），即 `sig_sign` 写回 `*sn_len_bytes` 的长度。两个数值均自洽；ABI 只是声明上界。

## 伪代码

### KeyGen（规范算法 6.6，§6.5）
```
1. seed_H, seed_e  <-$ {0,1}^{8·SEED_BYTES}          # 40 / 64 / 128 bytes
2. H := random_H(seed_H)      # bit stream under label "SIG<n>:H", row-major
   e := random_e(seed_e)      # one 16-bit word per block; a_i := rnd_i mod 6
   y := H·e    over F2
3. pk := seed_H || pack_y(y)  # MSB-first per byte, padded to the row-block grid
   sk := seed_H || seed_e     # both seeds stored, no master seed (§6.3.3)
```

### Sign(sk, M)（规范算法 6.7，§6.6；内部算法 6.1-6.5）
```
 1. parse sk; rebuild (H,e,y); sig_build_public_state -> (Ĥ, ê', ȳ, ŷe=Ĥê)   # §6.3.1
 2. mh := Hash(M)
 3. Commitment_Raw:  append random TAIL_LEN tail to ê' (first t_Σ tail slots have
       coeff_{Y^{B-1}} forced to 0, they are the Σ masks r_Σ of Alg. 5.3 step 1);
       v̂' <-$ (F_{2^{ιτ}})^{N'};  RS-encode both to length N_VC;  Merkle trees -> root_0..root_{g-1}
 4. a_com := Hash(mh || pk || root);  z := hash_to_rand_commitment(a_com)
       (e_eval, v_eval) := (Ê(z), V̂(z))                      # DEEP evaluation point, z ∉ L
 5. ŷv := Ĥ·v̂'                                               # Initial_Computation_Prover_Raw
 6. a_ic := Hash(mh || a_com || e_eval || v_eval);  (r_s, γ_s)_{s<t_Σ} := hash_to_rand_InterCheck
 7. for s < t_Σ:   # Alg. 5.2 regularity + Alg. 5.3 syndrome check, fused
       aggregate Ĥê, Ĥv̂ row-blocks with r_s; place the binary form in the Y^{B-1} slot;
       mix in the tail element TAIL_INTERACTIVE_OFFSET+s with γ_s
       output (p_poly_s, rv_out_s)                            # p_poly_s has coeff_{Y^{B-1}} = 0
 8. a_poly := Hash(mh || a_ic || p_poly || rv_out);  (τ, ζ) := hash_to_rand_PolyRes
 9. PolyDef_Raw + ProverPolynomialResponse_Final_Raw -> G_0..G_5   # DEEP quotient response
10. a_mask := Hash(mh || a_poly || G);  ∆ := hash_to_rand_Mask(a_mask)   # ∆ ∈ F_{2^{ιτ}}
11. ŵ' := ∆·ê' + v̂'                                          # the deferred VOLE opening
12. a_open := Hash(mh || a_poly || ŵ');  Q_VC positions := hash_to_rand_Open(a_open)
13. Commitment_Open_Prover_Raw: copy out the queried encoded witness symbols e_open and the
       *minimal* set of Merkle authentication hashes (shared prefixes are emitted once)
14. sigma := sig_serialize_signature(root, e_eval, v_eval, p_poly, rv_out, G, ŵ', hash, e_open)
```
没有拒绝/中止循环，也没有搜索/工作量证明计数器：注 6.2 说明 Verify∘Sign 以概率 1 接受。

### Verify(pk, M, σ)（规范算法 6.8，§6.7）
```
1. parse pk = seed_H||packed_y; rebuild (H, Ĥ, ȳ); deserialize σ (reject on any length mismatch)
2. replay mh, a_com, a_ic, a_poly, a_mask, a_open -> z, (r_s,γ_s), (τ,ζ), ∆, open positions
3. Commitment_Open_Verifier_Raw:  w_eval := Ŵ(z);  check  w_eval = ∆·e_eval + v_eval;
      RS-encode ŵ', derive the masking symbols from ŵ', ∆ and the opened witness symbols,
      recompute each Merkle root from leaves+paths and compare with root         [else reject]
4. ŷw := Ĥ·ŵ';  for each s < t_Σ check the response identity in (p_poly_s, rv_out_s, ∆, tail_s)
      and that coeff_{Y^{B-1}}(p_poly_s) = 0                                     [else reject]
5. accept iff  Polynomial_Challenge_Raw(τ,ζ,ŵ',∆) = VerifierCheck_Raw(G,∆)
```

哈希 / 扩展结构（规范 §6.3.2）：记录链使用单个固定宽度 `Hash`（L1 为 `Hash = SM3-256`，L3/L5 为 SM3/HMAC-SM3 级联 `pseudohash-512/1024`），另有以七个域标签 `SIG<n>:{H,e,commitment,intercheck,polyres,mask,open}` 为键的 `derive_expand_bytes`/`pseudoXOF`。Merkle 节点使用同一 `Hash`。

## 实现与规范对照

已检查：`Implementations/Reference_Implementation/Sigurd-{128,256,512}/sig_core.h`（全部常量）、`sig_core.c`（FS 标签、`hash_to_rand_*`、序列化/反序列化、密钥生成）、`SIG_AlgorithmInstance.c`（`sig_get_*_len_bytes`）、`auxfunc.c`（SM3 / pseudohash / pseudoXOF）。Makefile 对每个实例恰好构建这五份源码。

参数抽查（`sig_core.h`，6 个常量 × 3 个实例）：`M/K/M_K`、`opennum`、`SIGMA_REPETITIONS`、`RAW_POLY_LEN`（=τ）、`TAIL_LEN`、`N`（=N_VC），与规范表 2 **全部一致**：1302/738、2748/1564、5676/3230；160/171/256；10/16/32；10/16/32；175/193/293；1568/5208/19824（512 的默认值 `SIG512_RS_RATE_FACTOR=16`、`SIG512_TOTAL_GROUPS=8` 对应 ρ=1/16）。ι=16 隐含于 `uint16_t coeffs[RAW_POLY_LEN]` 表示。摘要宽度 32/64/128 B 与声明的哈希套件一致。`sig_core.c` 的 FS 链逐标签对应 §6.3.2，包括 α_com 的 `mh||pk||root`（`FS_COMMITMENT_INPUT_BYTES = HASH_DIGEST_LENGTH + PK_LEN_BYTES`）。

- **偏差（报告方式，非密码学）**：规范表 2“样本编码签名长度”25108/74756/282692，实测为 62868/137412/494532。`sig_get_sn_len_bytes()`（`SIG_AlgorithmInstance.c:281-283`）返回 `MAX_SIGNATURE_BYTES`（`sig_core.h:70-77`），即最坏 Merkle 路径数 `Q_VC·height`；实际签名因认证路径去重而短约 40-57 %。两者均可由 §6.3.4 公式复现；规范从未说明*最大值*，而 API 使用方须按此分配内存。类别 (c)/(b)。
- **规范歧义**：§6.3.3 写作 `pk := seed_H || packed_y`，无填充规则；直接使用 `⌈(m−k)/8⌉` 得到 111/212/434，而实现将综合填充至嵌入行分组网格（`Y_BITS_PACKED_BYTES = 72/148/307`，来自 `embded_num = M_K+12 / M_K / 2456`），得到 112/212/435。表 2 与实测均采用填充值，仅公式不严密。L5 的 `embded_num = 2456` 不是 16 的倍数，`ROWS = embded_num/16 = 153` 截断至 2448 ≥ M_K = 2446 位；无害，但常量内部不自洽。
- **规范歧义**：§1.5 将构造称为“**带中止** Fiat–Shamir”，而注 6.2 和代码完全没有中止/重试路径。§2.3 还提供 SHAKE128/256 实例化，但表 2 和代码固定使用 SM3/pseudohash。
- **轻微实现说明**：模偏差：`hash_to_rand_Open`（`Sigurd-128/sig_core.c:1741`，约减位于 `:1760`）获取 16 位字并做 `% remaining`（remaining ≤ N_VC），`random_e` 对 16 位字做 `% 6`。首次抽样时，各槽位原像数在 N_VC = 1568 为 42:41、N_VC = 5208 为 13:12、N_VC = 19824 为 4:3，因此偏好槽位分别高于均匀概率约 0.5%、3.3%、21%（Sigurd-512 有 6064 个偏好槽位），其他槽位分别低 1.9%、4.6%、9.3%；`% 6` 偏差 ≲2^-14。未见明显可利用性，但挑战/见证分布并非 §6.3.1 所称的完全均匀。
- **未验证（时间限制约 20 分钟）：** 未逐系数对照算法 5.2/5.3 跟踪 `Interactive_Check_Raw_*`、`PolyDef_Raw`、`ProverPolynomialResponse_Final_Raw` 和 `VerifierCheck_Raw` 的算术；未对照 `rsencode.c` 检查塔式域约减多项式（表 2 印出 `Y^16+Y^11+Y+X` 和 `Y^32+Y^31+Y^5+X`，混合 Y 和 X 不定元，推测为 X 系数常量）；未运行独立 RSD 估计器。与 `security_findings.md` 一致，其中 FS 记录绑定、域分隔和参数选择标为 `not_tested`。
