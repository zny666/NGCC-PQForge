# sign-14 Lynxer：算法概要

[English](pseudocode-en.md)

Lynxer 是一种 VOLE-in-the-Head (VOLEitH) 签名，通过 Fiat–Shamir 变换应用于 QuickSilver 零知识知识证明，证明知道 **Lynx** 的原像。Lynx 是定义在 `F_{2^λ}` 上、以 iv 为密钥的单向函数，仅由幂映射 S 盒、域乘法/求逆和随机 `F_2` 线性层构成。因此困难关系完全基于对称密码（无格/编码/同源结构）：安全性依赖 Lynx 的原像抗性，以及 AES、Rijndael-256、SHACAL-2 和 XOF 的理想密码/ROM 假设。记录流程：BAVC（批量除一向量承诺）→ VOLE 承诺/修正 → QuickSilver → 三次 Fiat–Shamir 哈希，对 `chall_3` 进行工作量证明搜索。

规范：`sign-14-spec.pdf`（134 页），§4（Lynx）、§5（Lynxer：§5.2 顶层 API、§5.3 VOLE、§5.4 BAVC、§5.5 Lynx OWF、§5.6 QuickSilver、§5.9 对称原语）、§3.7 + §6.4（大小和参数）。

## 参数

| 参数 | 160s | 160f | 256s | 256f | 384s | 384f | 512s | 512f | 含义 |
|---|---|---|---|---|---|---|---|---|---|
| λ | 160 | 160 | 256 | 256 | 384 | 384 | 512 | 512 | 安全参数，域 `F_{2^λ}` |
| ℓ_wit | 480 | 480 | 768 | 768 | 1152 | 1152 | 1536 | 1536 | 扩展见证位数，固定为 `3λ`（§5.1） |
| ℓ_vole | 816 | 816 | 1296 | 1296 | 1936 | 1936 | 2576 | 2576 | `ℓ_wit + dλ + B` 位（表 5） |
| τ | 14 | 21 | 22 | 35 | 34 | 53 | 46 | 72 | VOLE 实例数 |
| w_grind | 6 | 8 | 12 | 8 | 10 | 9 | 6 | 8 | 工作量证明等级 |
| T_open | 129 | 139 | 224 | 223 | 332 | 336 | 439 | 447 | BAVC 打开节点阈值 |
| k0 | 11 | 7 | 11 | 7 | 11 | 7 | 11 | 7 | `⌊(λ−w_grind)/τ⌋`, `k1=k0+1`, `t1=(λ−w_grind) mod τ` (§5.1, §6.2) |
| L | 28672 | 3328 | 49152 | 4864 | 69632 | 7296 | 94208 | 9216 | BAVC 叶节点总数 `Σ N_α`（推导值） |
| d | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | QuickSilver 约束次数（§3.7） |
| B | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 通用哈希冗余，位（§5.1） |
| 分组密码 | AES-192 | AES-192 | AES-256 | AES-256 | Rijndael-256 | Rijndael-256 | SHACAL-2 | SHACAL-2 | TCCR/PRG（表 7） |
| 声称的安全性 | 160c/80q | 160c/80q | 256c/128q | 256c/128q | 384c/192q | 384c/192q | 512c/256q | 512c/256q | 位，经典/量子（§6.1） |

大小（字节），规范表 5 与已构建参考库（实测）对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| Lynxer-160s | 40 | 40 | 40 | 40 | 4607 | 4607 | 是 |
| Lynxer-160f | 40 | 40 | 40 | 40 | 5801 | 5801 | 是 |
| Lynxer-256s | 64 | 64 | 64 | 64 | 12191 | 12191 | 是 |
| Lynxer-256f | 64 | 64 | 64 | 64 | 15097 | 15097 | 是 |
| Lynxer-384s | 96 | 96 | 96 | 96 | 27495 | 27495 | 是 |
| Lynxer-384f | 96 | 96 | 96 | 96 | 34109 | 34109 | 是 |
| Lynxer-512s | 128 | 128 | 128 | 128 | 48879 | 48879 | 是 |
| Lynxer-512f | 128 | 128 | 128 | 128 | 61091 | 61091 | 是 |

**签名大小为奇数的原因。** §3.7 式 (4) 的单位是*位*：`|σ| = ℓ_wit + (τ−1)(ℓ_wit+dλ+B) + (T_open+2τ)λ + (d−1)λ + (λ+B) + λ + 120 + 32`。`120` 是 `iv_sig`（15 字节），`32` 是搜索计数器；15 是布局中唯一的奇数字节数，因此所有 `|σ|` 都是奇数。160s 的计算示例：`480 + 13·816 + 157·160 + 160 + 176 + 160 + 120 + 32 = 36856` 位 = 4607 B。已对全部八组参数计算式 (4)：**全部八组均精确复现实测大小**（160f 46408 b = 5801 B；256s 97528 b = 12191 B；512f 488728 b = 61091 B；等等）。pk = sk = `2λ/8` 字节（`ivowf‖t` 和 `ivowf‖k`），与实测 40/64/96/128 一致。

## 伪代码

### Lynx OWF（规范 §4，式 5–7；§5.5）
```
Lynx.SampleMatVec(iv_owf):                       # Alg. §5.5.1
  buf := MatVecHash(iv_owf; 3(λ−1)λ + (2 or 3)λ)     # 3λ tail only if λ>160
  for i in 0..2: L_i := U'_i · L'_i                  # upper×lower triangular from buf
  c1,c2 [,c3 if λ∈{256,384,512}] := BitsToField(tail slices)
  # L3 is a fixed invertible matrix, irreducible char. poly (§4.2)
Lynx.ExtendWitness(...,k):                       # Alg. §5.5.2
  v1 := (k + c1)^{d1}     # λ=160: d1 = 2^λ−2 (inverse); else d1 = (2^i−1)^{-1} etc., Table 3
  v2 := (L0(k) + c2)^{d2} # Table 3
Lynx.EvalOutput(...):                            # Alg. §5.5.3, Eq.(7)
  t := δ_λ( L1(v1)·L2(v2), (k+c3)^{-1} ) + L3(k+v1+v2)
      where δ_λ(x,y) = x for λ=160, x·y otherwise
```

### KeyGen（规范 §5.2.1）
```
loop:
  iv_owf <-$ {0,1}^λ ;  k <-$ F_{2^λ}
  (L0,L1,L2,c1,c2[,c3]) := Lynx.SampleMatVec(iv_owf)
  (v1,v2)               := Lynx.ExtendWitness(L0,L1,L2,c1,c2[,c3],k)
  if λ=160 and v1 = 0            : retry      # no zero input to an inversion box
  if λ∈{256,384,512} and k = c3  : retry
  t := Lynx.EvalOutput(...)
  return pk := (iv_owf, t), sk := (iv_owf, k)
```

### Sign（规范 §5.2.2）
```
 2-5: recompute (L*,c*), (v1,v2), t, pk from sk
 6:   (mu, s)  := MsgHash(pk, msg)
 7-8: rho <-$ {0,1}^λ (or 0^λ, deterministic); (r, iv_sig) := CoinHash(sk, mu, rho)
 9:   (com, decom, {c_i}_{i∈[1,τ)}, u, V) := VOLE.Commit(r, iv_sig, mu, s)
10:   V := [V, 0^{ℓ_vole}, ..., 0^{ℓ_vole}]        # pad λ−w_grind columns up to λ
11:   chall_1 := FSHash1(com, {c_i})
12-13: ũ := VOLEHash(chall_1, u);  Ṽ := VOLEHash(chall_1, V)
14-15: w := FieldToBits(k)‖FieldToBits(v1)‖FieldToBits(v2);  d := w ⊕ u[0, ℓ_wit)
16:   chall_2 := FSHash2(chall_1, ũ, Ṽ, d)
17-19: u,V := first ℓ_wit+λ rows;  (ã1, ã0) := QS.LynxProve(w,u,V,L*,c*,t,chall_2)
20-30: ctr := 0; repeat
         chall_3 := FSHash3(chall_2, ã1, ã0, ctr)
         if chall_3[λ−w_grind, λ) != 0^{w_grind}: ctr++; continue     # grinding
         I := VOLE.ChalDecAll(chall_3);  decom_I := BAVC.Open(decom, I, iv_sig)
       until decom_I != ⊥                                            # |decom_I| ≤ T_open
31:   return σ := ({c_i}_{i∈[1,τ)}, ũ, d, ã1, decom_I, chall_3, iv_sig, ctr)
```

### Verify（规范 §5.2.3）
```
 2-3: (L0,L1,L2,c1,c2[,c3]) := Lynx.SampleMatVec(iv_owf);  (mu,s) := MsgHash(pk,msg)
 4-5: (com, Q) := VOLE.Reconstruct(chall_3, decom_I, {c_i}, iv_sig, mu, s); pad Q to λ cols
 6-8: chall_1 := FSHash1(com,{c_i}); Q' := VOLEHash(chall_1,Q); Q̃ := VOLE.Fix(Q',ũ,chall_3)
 9-10: chall_2 := FSHash2(chall_1, ũ, Q̃, d);  Q := Q[0 .. ℓ_wit+λ−1]
11:   ã0 := QS.LynxVerify(d, Q, chall_2, chall_3, ã1, L*, c*, t)
12-13: chall_3' := FSHash3(chall_2, ã1, ã0, ctr)
       accept iff chall_3' = chall_3 AND chall_3[λ−w_grind, λ) = 0^{w_grind}
```

### 哈希 / 对称层（规范 §5.9）
`MsgHash, CoinHash, BAVCHash, MatVecHash, FSHash1..3` 是对同一 XOF 的域分隔调用；`LeafHash(x, iv) = (x, PRG(x, iv, 0^8; 2λ))`（§5.4.7）；`PRG` 及 GGM/BAVC 树中的 `TCCR` 基于表 7 的分组密码构建（AES-192/AES-256/Rijndael-256/SHACAL-2）。表 6 提供两个 XOF 后端：`pseudoXOF`（NGCC，基于 SM3）和 `Keccak[2λ]`。

## 实现与规范对照

已检查各参数标签对应的原始参考源码：`parameters.h`/`instances.c`（参数组）、`voleith_impl.c`（Sign/Verify 和签名序列化）、`owf.c` + `lynx_matrices.c`（Lynx）、`quicksilver.c`（QS 约束）、`bavc.c`、`vole.c`、`universal_hashing.c`、`xof.h`。

一致项：
- 参数抽查（抽查 Lynxer-160s/160f/256s/384s 的 λ、ℓ_wit、τ、w_grind、T_open、|σ|，即 8 组中的 4 组）：`Implementations/Reference_Implementation/Lynxer-160s/parameters.h` 给出 `CSP 160, LENWIT 480, TAU 14, POW_LEVEL 6, T_OPEN 129, SIG_SIZE 4607`，160f/256s/384s 参数块给出 `(21,8,139,5801)`、`(22,12,224,12191)`、`(34,10,332,27495)`，均与规范表 5 完全一致。
- `instances.c:33-36` 推导 `k1 = ⌊(λ−w_grind)/τ⌋+1`、`t1 = (λ−w_grind) mod τ`、`L = t1·2^{k1} + t0·2^{k1−1}`，与 §5.1/§6.2 完全一致。
- `instances.h:18-21`：`UNIVERSAL_HASH_B_BITS 16`、`IV_SIZE 15`（=120 位），与 `B = 16` 和 `iv_sig ∈ {0,1}^120` 一致。
- `voleith_impl.c:17-77` 中的签名布局逐字段对应式 (4)：`(τ−1)·ℓ_vole/8` 修正向量，然后是 `ũ (λ/8+2)`、`d (ℓ_wit/8)`、`ã1 ((d−1)λ/8)`、`decom_I`，以及从 `sig_size` 向后定位的尾部 `chall_3 (λ/8) ‖ iv (15) ‖ ctr (4)`。`quicksilver_degree()` 返回常量 2，与 §3.7 的 `d = 2` 一致。
- 签名端包含搜索和 `decom_I = ⊥` 重试循环，验证端重新检查 `chall_3' = chall_3` 和 `w_grind` 零后缀。

差异：
- **(a) 实际偏差，仅 λ=160：未使用第二个 Lynx 常量。** 规范式 (6)/§5.5.2 设置 `v2 := S2(L0(k) + c2)`，其中 `c1, c2` 是从 `iv_owf` 扩展出的两个独立常量。实现对 160 位参数组的*两个* S 盒都使用 `c1`（即 `mats.C0`）：`owf.c:602-605`，`v1 = bf160_s1(k + c0); ... v2 = bf160_s2(L0k + c0);`；`lynx_extend_witness` 中也一样，见 `owf.c:765-766`。128/192/256/384/512 路径正确地先用 `c0` 再用 `c1`（`owf.c:574-577, 629-632, 658-661, ...`）。`lynx_matrices.c:484-485` 确实提取了 `C0` 和 `C1`，因此 λ=160 时生成了 `C1` 却未使用。QuickSilver 约束生成器与这一有偏差的求值一致：`quicksilver.c:335` 在 λ=160 时仅加载 `mats.C0`，所以方案内部一致且 KAT 通过；但构建出的 Lynxer-160s/160f **未**实现规范规定的 OWF。影响：少了一个独立随机常量，且 `k + c1` 和 `L0(k) + c1` 成为两个 S 盒的相关输入。未尝试量化安全影响。
- **(b) 规范歧义（轻微）。** §6.2 写作 `k0 = ⌈(λ−w_grind)/τ⌉`，而 §5.1 定义 `k1 = k0 + 1`，其中 `t1` 个实例采用较大的类型；两者仅在整除时一致。实现遵循 §5.1 的解读（`k0 = ⌊·⌋`），该解读内部自洽。
- **(c) 有意的构建选择，并非偏差。** 本地审计构建使用 `-DXOF_PSEUDO`，选择 ICCS `auxfunc.c` 中基于 NGCC SM3 的 `pseudoXOF`（`xof.h:31ff`）；未编译 `sha3/` Keccak 后端（`-DWITH_KECCAK_X4`、`hash_shake.h`）。规范表 6 认可这两种后端，因此此处仅测量 `pseudoXOF` 变体；标准化的 `Keccak[2λ]` 变体在此未经测试。

未验证（受时间限制）：未逐行对照 §5.3/§5.4/§5.6/§5.7 跟踪 `bavc.c`、`vole.c`、`universal_hashing.c` 内部实现及 λ≥256 时的 QuickSilver 约束代数；未审计 §5.9 七个哈希函数的域分隔标签。参见原始源码审查（KAT 8/8 通过；Fiat–Shamir 记录绑定和哈希域分隔在其中标记为 `not_tested`）。
