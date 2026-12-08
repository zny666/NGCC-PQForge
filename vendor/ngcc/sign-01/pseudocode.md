# sign-01 Aigis-Sig+：算法概要

[English](pseudocode-en.md)

基于模格、采用 Fiat–Shamir 中止机制的签名（Dilithium 变体），其安全性归约到*非对称* MLWE / MSIS / SelfTargetAMSIS 问题（s1 的噪声界为 η1，s2 的噪声界为 η2，二者不同，故称“非对称”）。签名使用拒绝采样，并增加两项“增强”拒绝条件（针对 `v = r0+ct0` 与提示重量）；验证使用 Dilithium 风格的提示。

规范：`sign-01-spec.pdf`（91 个物理页；文档页码 = 物理页码 − 3）。方案描述见 §3.2（文档第 12–13 页）；参数见 §4 表 1/2（文档第 14–15 页）；编码见 §5.3 算法 8–21（文档第 19–25 页）；完整伪代码见 §5.5 算法 29–31（文档第 29–31 页）。哈希实例化见表 3（文档第 19 页）。

## 参数

| 参数 | 参数 I（Aigis-sig1） | 参数 II（Aigis-sig2） | 参数 III（Aigis-sig3） | 含义 |
|---|---|---|---|---|
| n | 512 | 512 | 512 | 环次数，R = Z[X]/(X^n+1) |
| q | 4171777 | 4171777 | 4171777 | 模数 = 2^22 − 11·2^11 + 1 |
| (k, ℓ) | (2, 2) | (4, 4) | (8, 7) | A ∈ R_q^{k×ℓ} 的模维度 |
| d | 15 | 15 | 13 | Power2Round 舍弃位数 |
| (η1, η2) | (1, 5) | (1, 1) | (1, 1) | s1、s2 的秘密系数界 |
| τ (PARAM_C) | 24 | 44 | 118 | c 中非零 ±1 系数的数量 |
| (β1, β2) | (24, 120) | (44, 44) | (118, 118) | ‖cs1‖∞、‖cs2‖∞ 的界 |
| γ1 | 2^14 = 16384 | 2^16 = 65536 | 2^19 = 524288 | 掩码范围，y ∈ S̄_{γ1}^ℓ |
| γ2 | (q−1)/12 = 347648 | (q−1)/12 = 347648 | (q−1)/8 = 521472 | α = 2γ2 分解步长 |
| γ3 | 504000 | 575000 | 612000 | v = r0 + c·t0 的界 |
| ω | 72 | 176 | 102 | 提示总重量上限 |
| A_ω | B_{64,15,ω} | B_{64,15,ω} | B_{64,15,ω} | 每 64 个系数中至多有 15 个一，**且**总数 ≤ω |
| (κ1, κ2) | (32, 48) | (32, 48) | (64, 96) | 种子 / CRH 字节长度 |
| H, CRH, XOF2 | SHA3-256, XOF-256(·,48) | SHA3-256, XOF-256(·,48) | SHA3-512, XOF-512(·,96) | 表 3（见差异 1） |
| 预期重复次数 | 6.41 | 5.16 | 5.71 | 规范表 2 |
| 声称的安全性（经典/量子） | 134/117 AMLWE 原始攻击，129/113 AMSIS-SUF | 287/252, 274/241 | 561/494, 551/484 | 规范表 2，位 |

大小（字节）：规范与已构建参考库的对比（实测 `sign-01.txt`；规范表 2 仅给出 |pk|、|σ|，|sk| 根据算法 18 重新计算）：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| Aigis-sig1 | 928 | 928 | (2800) | 2800 | 2015 | 2015 | 是 |
| Aigis-sig2 | 1824 | 1824 | (4976) | 4976 | 4533 | 4533 | 是 |
| Aigis-sig3 | 4672 | 4672 | (8800) | 8800 | 9134 | 9134 | 是 |

签名大小为**最大值**：`SIG_MAX_SIZE_PACKED`。签名长度可变（规范 §5.3：“HintPack 的可变长度输出使签名长度不固定”）；实际签名更短（`security_findings.md` 中实测为 2004 / 4512 / 9106）。`SIG_MIN_SIZE_PACKED = ℓ·⌈n·bitlen(2γ1)/8⌉ + κ1 + 1`。

## 伪代码

### KeyGen（规范算法 29，§5.5）
```
ξ  <-$ B^κ1
(rnd, ρ, K) := XOF2(ξ, 3κ1)                     # three κ1-byte seeds
(s1, s2) := ExpandS(rnd)   in S_{η1}^ℓ × S_{η2}^k   # Alg. 28 / RejEta1, RejEta5
Â := ExpandA(ρ)  in R_q^{k×ℓ}                  # Alg. 23, Parse = rejection on 22-bit words
t  := NTT^{-1}(Â o NTT(s1)) + s2                # t = A s1 + s2
(t1, t0) := Power2Round_q(t, d)                 # Alg. 1, t = t1·2^d + t0
pk := pkPack(ρ, t1)                             # Alg. 16
tr := CRH(pk)  in B^κ2
sk := skPack(ρ, K, tr, s1, s2, t0)              # Alg. 18
return (pk, sk)
```

### Sign（规范算法 30，§5.5；方案描述 §3.2）
```
(ρ, K, tr, s1, s2, t0) := skUnpack(sk);  Â := ExpandA(ρ)
µ := CRH(tr || M)   in B^κ2 ;   N := 0 ;   (z,h) := ⊥
while (z,h) = ⊥:
    y := ExpandMask(K, µ, N)  in S̄_{γ1}^ℓ ;  N := N + ℓ
    w := NTT^{-1}(Â o NTT(y))                       # w = A y
    (w1, w0) := Decompose_q(w, 2γ2)                 # Alg. 2
    c~ := H(µ, w1) ;  c := SampleInBall(c~) in B_τ  # Alg. 24, Fisher-Yates
    z  := y + c·s1 ;  r0 := w0 − c·s2
    if z ∉ S̄_{γ1−β1}^ℓ  or  r0 ∉ S̄_{γ2−β2−η1}^k : (z,h) := ⊥ ; continue
    v := r0 + c·t0
    h := MakeHint_q(v, w1, 2γ2)                     # Alg. 3
    if v ∉ S̄_{γ3}^k  or  h ∉ B_{64,15,ω} : (z,h) := ⊥
(σ, siglen) := sigPack(z, c~, h)                    # Alg. 20
return (σ, siglen)
```

### Verify（规范算法 31，§5.5）
```
(ρ, t1) := pkUnpack(pk) ;  (z, c~, h) := sigUnpack(σ)
c := SampleInBall(c~) ;  Â := ExpandA(ρ)
µ  := CRH(CRH(pk) || M)
u  := NTT^{-1}(Â o NTT(z)) − c·t1·2^d               # u = A z − c t1 2^d
w1' := UseHint_q(h, u, 2γ2)                          # Alg. 4
c~' := H(µ, w1')
return 1 iff  z ∈ S̄_{γ1−β1}^ℓ  and  c~' = c~
          and u − w1'·2γ2 ∈ S̄_{γ3}^k  and  h ∈ B_{64,15,ω}
```

### 签名编码（规范算法 20/21 + 14/15，§5.3）：缺陷所在
```
sigPack(z, c~, h):
  σ := || _{i<ℓ} Encode_{bitlen(2γ1)}(z[i], γ1, n)      # ℓ · n·SZBITS/8 bytes, fixed
  σ := σ || c~                                          # κ1 bytes, fixed
  (b, hlen) := HintPack(h) ; σ := σ || b                 # VARIABLE length
  siglen := n·ℓ·bitlen(2γ1)/8 + κ1 + hlen

HintPack(h):                       # u := n/64 = 8 blocks per polynomial
  y[]  := positions (0..63) of the set hint bits, in order         (index of them)
  t[iu+j] := number of set bits in block j of h[i]                 (4 bits each)
  max  := 1 + index of the LAST non-zero block   (0 if h = 0)
  b := IntegerToBytes(max,1) || Encode_4(t, 0, max) || Encode_6(y, 0, index)
  hlen := 1 + ⌈max/2⌉ + ⌈6·index/8⌉

HintUnpack(b):
  max := b[0]                                # 1 byte, ATTACKER-CONTROLLED, UNBOUNDED
  t   := Decode_4(b[1 : max+1], 0, max)      # max nibbles
  index := Σ t[i]
  y   := Decode_6(b[max+2 : ...], 0, index)  # NOTE: spec offset max+2, code uses 1+⌈max/2⌉
  set h[z/u][64·(z mod u) + y[r]] := 1 for each block z < max, t[z] entries
```
合法范围为 `max ≤ k·n/64`（16、32、64）及 `index ≤ ω`；**规范的 HintUnpack 与实现均未执行这两项边界检查**，也没有根据解码后的提示重新推导 `hlen` 并与传入的签名长度比较。

### 哈希
`H(M, d)`、`CRH(M)`、`XOF1/XOF2(M, d)` 按表 3，在标称等级下采用 XOF-128/256/512 与 SHA3-256/512；`Parse` 对小于 q 的 22 位字进行拒绝采样，`RejEta1` 将 4 进制数字 {0,1,2} 映射到 {1,0,−1}，`SampleInBall` 则利用挤出流在 n = 512 个位置上执行 Fisher–Yates。

## 实现与规范对照

已对照构建源码检查（Makefile：`Implementations/Implementations/Reference_Implementation/Aigis-Sig+-{I,II,III}`，`-DPARAMS={1,2,3} -DUSE_ICCS`）：`sign.c`（KeyGen/Sign/Verify = 算法 29–31）、`packing.c`（算法 14–21）、`poly.c`/`polyvec.c`（算法 1–4、22–28、`challenge`）、`ntt.c`、`pspm.c`（§5.1 PSPM）、`rounding.c`、`hashkdf.c`/`auxfunc.c`（表 3）。

一致项：抽查规范表 1 的全部常量，与 `src/Aigis-sig1/params.h` 完全一致：`PARAM_N 512`、`PARAM_Q 4171777`、`(PARAM_K,PARAM_L)` = (2,2)/(4,4)/(8,7)、`PARAM_D` 15/15/13、`PARAM_C` 24/44/118、`GAMMA1` 16384/65536/524288、`GAMMA2` 347648/347648/521472（= (q−1)/12、(q−1)/8）、`GAMMA3` 504000/575000/612000、`OMEGA` 72/176/102、`(ETA1,ETA2)` (1,5)/(1,1)/(1,1)、`(SEEDBYTES,CRHBYTES)` = (32,48)/(32,48)/(64,96)。六项派生大小（`PK_/SK_/SIG_MAX_SIZE_PACKED`）均精确等于实测值。种子链（`msig_keygen` `sign.c:37-40` = XOF2(ξ,3κ1)）、`tr = CRH(pk)`（`sign.c:61`）、`µ = CRH(tr‖M)`（`sign.c:98`）、`ExpandMask(K,µ,N)`（`polyvec.c:199-213` 吸收完整的 `K‖µ` = SEEDBYTES+CRHBYTES 及一个 2 字节 nonce）以及 `c~ = H(µ‖w1)`（`polyvec.c:35-45`、`polyvec.c:104-114`）均符合算法 29/30。算法 30 的三项拒绝条件均存在（`sign.c:122,127,132`），提示重量中止条件 `n > OMEGA` 位于 `sign.c:138`。

差异：

1. **(b/c) 哈希实例化不同于表 3。** 构建定义了 `-DUSE_ICCS`，因此 `hashkdf.c:8-45` 将所有单次 XOF/CRH 调用转到 `pseudoXOF()`，并将所有 `hash256/512/1024` 转到 `auxfunc.c` 中的 `sm3hash()`/`pseudohash()`（ICCS SM3/HMAC-SM3 竞赛辅助函数）；`Parse`、`RejEta`、`SampleInBall` 的吸收/挤出流通过 `kdf_init`/`kdf_squeezeblocks`（`hashkdf.c:82-89`）进入 ICCS DRBG（`init_random_number`/`get_random_number`，sign-01-7），而非规范表 3 指定的 SHA3-256/512 和 XOF-128/256/512。这是竞赛要求的通用原语替换，不是编码错误，但规范没有记载；交付的 KAT 与 ICCS 构建一致（关于第二套旧格式 `*_iccs.txt` KAT，见 `RESULTS.md`）。

2. **(a) Verify 遗漏算法 31 第 9 行的 `h ∈ B_{64,15,ω}` 检查。** `msig_verf`（`sign.c:147-205`）检查 `‖z‖∞`、`c~' = c~` 与 `γ3` 范数，却从不检查提示的每 64 系数块重量（≤15）或总重量（≤ω）；`unpack_h`（`packing.c:303-336`）只是设置编码指定的位。结合规范自身的可变长度 `HintPack`，编码不具规范唯一性：`max` 可多声明末尾全零块，`t`/`y` 可指定重复位置，最后一个 `Encode_4` 字节未使用的高半字节以及至 `SIG_MAX_SIZE_PACKED` 的所有尾随字节均不受约束。这对应已记录的 SUF-CMA 违反（`security_findings.md` LH-SIGN-01-001/002/003，三个实例均接受最后一个签名字节上的 `sig-signature-flip`）以及 `sig-append` 观察；`sign.c:159` 仅检查 `smlen` 位于 `SIG_MIN_SIZE_PACKED` 与 `SIG_MAX_SIZE_PACKED` 之间，从未根据解码提示重新推导 `hlen`。

3. **(a) `unpack_h` 栈溢出：已记录。** `packing.c:307`（`int t[PARAM_K * PARAM_N / SEC]`，即 16/32/64 个元素）与 `packing.c:311`（`int max = sm[0]`）允许攻击者控制的字节（最大 255）驱动 `unpack4bits(t, sm, max)`（`packing.c:318-319`）越过 `t` 的末尾，随后 `k = Σ t[i]`（最大 255·15）越过 `pos[OMEGA]` 的末尾（`packing.c:325`），最后 `i = k/(PARAM_N/SEC)` 越过 `h->vec[PARAM_K]`（`packing.c:330-334`）。已在 Aigis-sig1 的签名位处复现 SIGABRT：
15617。规范算法 15 同样没有边界限制，因此根因是规范缺漏，而不只是编码失误。

4. **(b) 次要问题：`HintUnpack` 偏移。** 规范算法 15 第 13 行从 `b[max+2 : ...]` 读取 `y`，这仅在 `max` 为偶数时正确；实现采用 `unpack4bits` 返回的一致步进量 `1 + ⌈max/2⌉`（`packing.c:319`）。实现正确，规范文本偏差为 `⌈max/2⌉ − max`，属于规范笔误而非实现偏离。

5. **（非安全问题）`msig_verf` 泄漏 `buf`**：`malloc` 之后的两个失败返回（`sign.c:194`、`sign.c:201`）没有释放；只有成功路径到达 `sign.c:203` 的 `free(buf)`。

6. **(a) `SampleInBall` 符号：已记录为 sign-01-5。** 在 `unpack_c` 的 `PARAM_C <= 64` 分支（参数集 I、II）中，循环在首个系数后执行 `signs = 0` 而非移位（`polyvec.c:98-99`），因此后续所有非零系数都为 +1；算法 24 为每个系数指定独立符号位。

7. **(a) `ExpandMask` 额外解包：已记录为 sign-01-4。** `polyvecl_uniform_gamma1` 在循环结束后以 `i == PARAM_L` 再调用一次 `polyz_unpack(v->vec + i, outbuf)`（`polyvec.c:214`）。

8. **(a) 哈希输入长度：已记录为 sign-01-9。** `kdf128/256/512` 接收 `int inlen`，并将 `inlen * 8` 传给 `pseudoXOF`（`hashkdf.c:8-45`）；签名和验证传入 `CRHBYTES + mlen`（`sign.c:98,174`）。

未验证：NTT/PSPM 常量及 `Parse` 的逐字节输出（此处唯一证据是三个实例均 KAT 通过）；未重新计算规范表 2 的具体 AMLWE/AMSIS 安全性估计；未检查 AVX2/NEON 实现（未构建）。
