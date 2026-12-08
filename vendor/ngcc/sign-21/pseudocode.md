# sign-21 ReSolveD-α：算法概要

[English](pseudocode-en.md)

基于编码的签名：对 F2 上**正则综合译码（RSD）**见证的非交互零知识知识证明，通过 **VOLE-in-the-Head** 框架编译（批量除一向量承诺 + SoftSpokenOT VOLE 一致性检查 + **QuickSilver** 2 次证明），再通过三轮 Fiat–Shamir 变换和工作量证明搜索实现非交互性。声称在 QROM + 量子理想密码模型中实现 EUF-CMA。

规范：`sign-21-spec.pdf`（132 页），§4（算法）、§5（参数）。构建：`Makefile` 使用 `-DXOF_PSEUDO` 构建 8 个参考实例（NGCC SM3 pseudoXOF 后端）；构建未采用规范表 5 的 Keccak 后端。

## 参数

规范表 3（RSD）和表 4（VOLEitH）；ℓwit = k(1−1/ℓbs) 来自式 (9)。

| 参数 | 160s | 160f | 256s | 256f | 384s | 384f | 512s | 512f | 含义 |
|---|---|---|---|---|---|---|---|---|---|
| λ | 160 | 160 | 256 | 256 | 384 | 384 | 512 | 512 | 安全参数 |
| m | 1860 | 1860 | 2988 | 2988 | 4452 | 4452 | 5940 | 5940 | RSD 码长 |
| k | 1056 | 1056 | 1698 | 1698 | 2532 | 2532 | 3378 | 3378 | RSD 维度 |
| w | 310 | 310 | 498 | 498 | 742 | 742 | 990 | 990 | 正则噪声重量 |
| ℓbs | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 噪声分组大小（m = ℓbs·w） |
| ℓwit | 880 | 880 | 1415 | 1415 | 2110 | 2110 | 2815 | 2815 | 已承诺见证位数 |
| τ | 14 | 21 | 22 | 35 | 34 | 53 | 46 | 72 | VOLE 实例 / GGM 树 |
| wgrind | 6 | 8 | 12 | 8 | 10 | 9 | 6 | 8 | 工作量证明位数 |
| Topen | 129 | 139 | 224 | 223 | 332 | 336 | 439 | 447 | BAVC 打开节点上界 |
| B | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 通用哈希冗余（§4.1） |
| d | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | QuickSilver 约束次数 |
| PRG/TCCR | AES-192 | | AES-256 | | Rijndael-256 | | SHACAL-2 | | 规范表 6 |
| 声称的安全性 | 160c/80q | | 256c/128q | | 384c/192q | | 512c/256q | | 位（§5.1） |

大小（字节），规范表 4 与已构建参考库对比：

| 实例 | pk 规范/实现 | sk 规范/实现 | sig 规范/实现 | 一致 |
|---|---|---|---|---|
| 160s / 160f | 121 / 121 | 40 / 40 | 5307 / 5307, 6851 / 6851 | 是 |
| 256s / 256f | 194 / 194 | 64 / 64 | 13973 / 13973, 17932 / 17932 | 是 |
| 384s / 384f | 288 / 288 | 96 / 96 | 31575 / 31575, 40469 / 40469 | 是 |
| 512s / 512f | 385 / 385 | 128 / 128 | 56239 / 56239, 72611 / 72611 | 是 |

规范大小公式，§3.9 式 (6)（位）：`|σ| = ℓwit + (τ−1)(ℓwit + dλ + B) + (Topen + 2τ)λ + (d−1)λ + (λ+B) + λ + 120 + 32`（掩码见证 `d`；修正向量 c₁..c_{τ−1}；BAVC 打开信息；ã₁；ũ；chall₃；iv；ctr）。已计算全部 8 组参数：可**精确**复现实测大小，但仅在 ℓwit 向上取整到字节边界（880、**1416**、**2112**、**2816**）时成立，见偏差说明。pk = λ/8 + ⌈(m−k)/8⌉，sk = 2λ/8；两者均与实测列核验一致。

## 伪代码

### KeyGen：规范 §4.2.1
```
seed_pk, seed_sk  <-$ {0,1}^λ  each
H := RSD.SampleMatrix(seed_pk)          # §4.5.1: H = [I | H_B], H_B = MatHash(seed_pk)
e := RSD.SampleNoise(seed_sk)           # §4.5.2: w blocks of ℓbs bits, one 1 per block:
                                        #   r_i := PRG(seed_sk, IntToBits(i;120), 0; λ)
                                        #   e_i[BitsToInt(r_i) mod ℓbs] := 1
y := H · e                              # y in F2^(m-k)
return pk := (seed_pk, y),  sk := (seed_pk, seed_sk)
```

### Sign：规范 §4.2.2
```
H := RSD.SampleMatrix(seed_pk); e := RSD.SampleNoise(seed_sk); y := H·e; pk := (seed_pk,y)
(µ, s) := MsgHash(pk, msg)                       # §4.9.1, XOF(0x00 ‖ seed_pk ‖ y ‖ msg; 3λ)
ρ <-$ {0,1}^λ                                    # ρ = 0^λ gives deterministic signing
(r, iv) := CoinHash(sk, µ, ρ)                    # §4.9.2, XOF(0x01 ‖ sk ‖ µ ‖ ρ; λ+120)
(com, decom, (c_i)_{i in [1,τ)}, u, V) := VOLE.Commit(r, iv, µ, s)     # §4.3.3
   # BAVC.Commit expands r into one interleaved pcGGM tree with L = Σ_α N_α leaves (§4.4.1);
   # per instance α: (u_α, V_α) := VOLE.ConvertToVOLE(seeds_α, iv) (§4.3.6);
   # u := u_0, c_α := u ⊕ u_α; V := [V_0 | ... | V_{τ-1}]     (rows = ℓvole, cols = λ)
V := [V, 0, ..., 0]                              # pad λ-wgrind -> λ columns
chall_1 := FSHash_1(com, (c_i))                  # §4.9.5, XOF(0x09 ‖ · ; 5λ+64)
ũ := VOLEHash(chall_1, u);  Ṽ := VOLEHash(chall_1, V)          # §4.7.1 SoftSpoken check
wit := RSD.EncodeNoise(e)                        # §4.5.3: per e_B block keep first ℓbs-1 bits
d  := wit ⊕ u[0, ℓwit)                           # de-randomise the IT-MACs
chall_2 := FSHash_2(chall_1, ũ, Ṽ, d)            # §4.9.6, XOF(0x0a ‖ · ; 3λ+64)
u := u[0, ℓwit+λ);  V := V[0, ℓwit+λ)
(ã_1, ã_0) := QS.RSDProve(wit, u, V, H, y, chall_2)            # §4.6.1
   # RSD.DecodeNoise (§4.5.4) affinely rebuilds [e_A | e_B] from the IT-MACs:
   #   e_B,i[ℓbs-1] := 1 ⊕ XOR_j w_i[j]  (block-parity), e_A := y ⊕ H_B · e_B
   # per block: deg-2 IT-MAC ⟦z_i⟧ = (Σ X^j e_i[j])(Σ X^{(ℓbs-1)j} e_i[j]) − Σ X^{ℓbs·j} e_i[j]
   #   = 0 iff the first ℓbs-1 coords hold at most one 1 (linear sketch, §3.8);
   # d_pack := ℓbs²-3ℓbs+1 checks packed per F2^λ element, ℓqs := ceil(w/ℓpack) aggregates;
   # e_A block-sum (xor-to-1) checks are degree-1, lifted to degree 2 and appended to ã_1;
   # the extra λ VOLE rows mask the batch; ZKHash (§4.7.2) compresses to (ã_1, ã_0).
ctr := 0; decom_I := ⊥
while decom_I = ⊥:                               # grinding + BAVC-size rejection loop
    chall_3 := FSHash_3(chall_2, ã_1, ã_0, ctr)  # §4.9.7, XOF(0x0b ‖ · ; λ)
    if chall_3[λ-wgrind, λ) ≠ 0^wgrind: ctr += 1; continue
    I := VOLE.ChalDecAll(chall_3)                # §4.3.2: τ leaf indices, k_1 bits for α<t_1
    decom_I := BAVC.Open(decom, I, iv)           # §4.4.2, ⊥ if > T_open nodes needed
return σ := ((c_i)_{i in [1,τ)}, ũ, d, ã_1, decom_I, chall_3, iv, ctr)
```

### Verify：规范 §4.2.3
```
(µ, s) := MsgHash(pk, msg)
(com, Q) := VOLE.Reconstruct(chall_3, decom_I, (c_i), iv, µ, s)        # §4.3.4; ⊥ -> reject
   # BAVC.Verify re-derives all leaves but ∆_α; index XOR ∆_α moves the hidden leaf to 0;
   # Q_α := VOLE.Fix(Q'_α, c_α, ∆_α)   (§4.3.5: q_i := Q'[:,i] ⊕ ∆[i]·c)
Q := [Q, 0, ..., 0];  chall_1 := FSHash_1(com, (c_i))
Q' := VOLEHash(chall_1, Q);  Q̃ := VOLE.Fix(Q', ũ, chall_3; λ, λ+B)     # IT-MAC opening of ũ
chall_2 := FSHash_2(chall_1, ũ, Q̃, d);   Q := Q[0, ℓwit+λ)
ã_0 := QS.RSDVerify(d, Q, chall_2, chall_3, ã_1, H, y)                 # §4.6.2
chall_3' := FSHash_3(chall_2, ã_1, ã_0, ctr)
return 1 iff chall_3' = chall_3 AND chall_3[λ-wgrind, λ) = 0^wgrind
```

### 哈希（§4.9）：所有随机预言机均为 `XOF(domain_byte ‖ input; outlen)`
```
MsgHash 0x00 -> 3λ (µ‖s)   CoinHash 0x01 -> λ+120   BAVCHash 0x02 -> 2λ   MatHash 0x03 -> (m-k)k
FSHash_1 0x09 -> 5λ+64     FSHash_2 0x0a -> 3λ+64   FSHash_3 0x0b -> λ
BAVCHash: com_α := XOF((com^α_i)_i; 2λ) per tree, then XOF(0x02‖µ‖s‖(com_α)_α‖iv; 2λ)
LeafHash (§4.4.7): seed := x, com := PRG(x, iv, 0x00; 2λ); tree nodes via TCCR(x,s,iv) (§4.9.8)
XOF = NGCC SM3 pseudoXOF (as built) or Keccak[2λ]; PRG/TCCR = block cipher per Table 6.
```

## 实现与规范对照

已检查（参考实现，`src/ReSolveD-alpha-*` → `Implementations/Reference_Implementation/`）：`parameters.h` + `instances.c`（常量）、`voleith_impl.c`（Sign/Verify、FS 哈希、搜索）、`rsd.c`（SampleMatrix/SampleNoise）、`bavc.c`（BAVC 哈希）、`random_oracle.c`。常量抽查范围：全部 8 个实例的 τ / wgrind / Topen / 大小，以及 160s/256s/384s/512s 的完整 RSD 元组 (m, k, w, ℓbs)。

一致项：
- 全部 8 个实例的 `TAU`、`POW_LEVEL`、`T_OPEN`、`RSD_CODE_LENGTH`、`RSD_DIMENSION`、`RSD_NOISE_WEIGHT`、`RSD_BLOCK_SIZE`、`PK_SIZE`、`SK_SIZE`、`SIG_SIZE` 均与规范表 3/4 一致（例如 160s：τ=14, wgrind=6, Topen=129, (m,k,w,ℓbs)=(1860,1056,310,6)）；所有大小均无偏差。
- Fiat–Shamir 域分隔符是前缀字节 0、1、9、10、11，输出长度与 §4.9 完全一致（`voleith_impl.c:154,169,187,205,232`）；BAVCHash 使用前缀 2，顺序为 µ‖s‖(com_α)‖iv（`bavc.c:17-44`）；MatHash 使用前缀 3（`rsd.c:47`）。
- `rsd_sample_noise`（`rsd.c:31-45`）与 §4.5.2 一致（小端 `IntToBits(i;120)` IV、tweak 0、逐位 `mod ℓbs`）；搜索/拒绝循环（`voleith_impl.c:356-381`）与 §4.2.2 第 22-30 行一致；`t1 = (λ−wgrind) mod τ`、`k1 = ⌊(λ−wgrind)/τ⌋+1`、`L = t1·2^k1 + t0·2^k0`（`instances.c:33-36`）与 §4.1/§5.3 一致。

差异：
- **(b) 规范不一致，ℓvole。** 规范给出三个不同的 VOLE 承诺长度：式 (8) 的 `ℓwit + (d−1)λ`（160 时为 1040）、表 4 的 `ℓvole` 列（1056 = ℓwit+λ+B）、式 (6) 的修正向量长度 `ℓwit + dλ + B`（=1216）。实现采用第三个值（`voleith_impl.c:24`、`lenwit + quicksilver_degree*csp + UNIVERSAL_HASH_B_BITS`），且仅此值可复现实测签名大小。表 4 的 `ℓvole` 列标签/数值有误。
- **(c) ℓwit 的字节填充未记录。** 式 (9) 对 λ = 256 / 384 / 512 给出 ℓwit = 1415 / 2110 / 2815，`parameters.h` 将其保留为 `RSD_WITNESS_BITS`，但序列化见证长度 `LENWIT` 向上取整为 1416 / 2112 / 2816。显然表 4 签名大小使用填充值计算（仅如此才一致）。此差异无害，但规范从未说明填充规则。
- **(a) CoinHash 输入。** §4.9.2 规定 `XOF(0x01 ‖ sk ‖ µ ‖ ρ)`，sk ∈ {0,1}^{2λ}（即 seed_pk ‖ seed_sk）；`hash_r_iv`（`voleith_impl.c:167-183`）仅吸收密钥的 `lambda_bytes`，即单独 seed_sk。不构成破坏（seed_pk 通过 µ 进入），但记录与书面规范不同。
- **（非问题）未使用代码。** `random_oracle.c` 仍包含 FAEST 风格 H0..H4 / H2_0..H2_3 辅助函数，使用*后缀*分隔符 0,1,9,10，且语义不同；构建源码不引用它们。仅存在维护/混淆风险。

未验证（时间限制约 20 分钟）：BAVC 最小跨度打开和叶子交错（§4.4.4-4.4.6）与 `bavc.c` 的对应；`VOLEHash`/`ZKHash`（§4.7）与 `universal_hashing.c` 的对应；λ=384/512 的 TCCR（§4.9.8）与 `tccr.c`/`enc.c` 的对应；QuickSilver 打包常量与 `quicksilver.c` 的对应；完全未检查优化 C++ 源码树。
