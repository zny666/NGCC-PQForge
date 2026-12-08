# kem-08 BW-KEM：算法概述

[English](pseudocode-en.md)

在 `R_q = Z_q[x]/(x^N+1)` 上构建的模格 KEM，困难性为判定 MLWE。
具有 ML-KEM 结构的 IND-CPA PKE（BW-PKE）通过
`FO^{≢⊥}_{ID(pk),m}` 变换变为 IND-CCA（隐式拒绝，多用户加固）。
相对于 ML-KEM，唯一结构性变化是消息层：*可扩展嵌套
Barnes-Wall 格码* `C_{n,τ}(λ)` 替代每系数 1 比特的
调制，提供真正的纠错。

规范：`kem-08-spec.pdf`（35 页）；§3 格码（算法 1-3），
§4.1 BW-PKE（图 2），§4.2 BW-KEM（图 4），§6.2 参数（表 1-2），
§7 尺寸（表 4）。

## 参数

| 参数 | c128 | c256 | c512 | 含义 |
|---|---|---|---|---|
| N | 256 | 256 | 512 | 环次数 |
| q | 3329 | 3329 | 3329 | 模数（与 ML-KEM 相同） |
| q̂ | 4096 | 4096 | 4096 | `2^⌈log2 q⌉`，译码侧缩放 |
| l | 2 | 4 | 4 | 模秩 |
| n | 8 | 32 | 32 | BW 格维数（表 1） |
| τ | 2 | 2 | 2 | 整形指数（表 1） |
| μ0 | 4 | 32 | 32 | 每个 BW 块的消息比特数（表 1） |
| (η_s, η_e, η_ct) | (6,6,5) | (3,3,3) | (2,2,2) | CBD 参数 |
| (du, dv) | (10,4) | (10,5) | (10,6) | 压缩比特数 |
| κ（表 2 的“λ”列） | 128 | 256 | 512 | 种子／共享密钥比特数 |
| DFR δ | 2^-138.1 | 2^-209.9 | 2^-232.7 | 规范声明 |
| 声明的安全性（sec.c、sec.q） | (131,119) | (267,242) | (556,504) | core-SVP 比特数 |

尺寸（字节），规范（表 4）与构建的参考库对比：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| BW_KEM_C128 | 784 | 784 | 1585 | 1585 | 768 | 768 | 16 | 16 | 是 |
| BW_KEM_C256 | 1568 | 1568 | 3169 | 3169 | 1440 | 1440 | 32 | 32 | 是 |
| BW_KEM_C512 | 3136 | 3136 | 6337 | 6337 | 2944 | 2944 | 64 | 64 | 是 |

规范还定义 c384 及八个 `-s`（低 DFR）参数集；仅 c128/c256/c512
提交了代码（§7.1）。

## 伪代码

### Barnes-Wall 消息层（§3.2，算法 1-3）

```
Encode_{C_{n,τ}(λ)}(m ∈ {0,1}^μ):            # Alg. 1;  n = 2^k, φ = 1+i
  pad m with 0s to length τn − (n/4)(k−1)
  split into n/2 blocks m_j of 2τ − wH(j) bits      # wH = Hamming weight of j
  v_j := ξ_{2τ−wH(j)}(m_j) ∈ Z[i]           # low ⌈l/2⌉ bits → Re, rest → Im
  return w := λ · (v·W_n mod 2^τ)           # W_n = (k−1)-fold Kronecker of [[1,1],[0,φ]]

BDD_{C_{n,τ}(λ)}(x ∈ C^{n/2}):               # Alg. 2, recursive, integer-only
  if n = 2: return λ·(⌊x/λ⌉ mod 2^τ)
  (x1,x2) := halves of x;  y1 := BDD_{n/2}(x1);  y2 := BDD_{n/2}(x2)
  z1 := ½·BDD_{C_{n/2,τ}(2λ)}(2φ^{-1}(x2−y1))    # the 2λ scaling keeps arithmetic integral
  z2 := ½·BDD_{C_{n/2,τ}(2λ)}(2φ^{-1}(x1−y2))
  dis1 := ‖y1−x1‖²_{2^τλ,2} + ‖y1+φz1−x2‖²_{2^τλ,2};  dis2 := symmetric
  return (y1, y1+φz1) if dis1 < dis2 else (y2+φz2, y2)

Decode_{C_{n,τ}(λ)}(x):                      # Alg. 3
  w := BDD_{C_{n,τ}(λ)}(x);  v := (1/λ)·w·W_n^{-1};  v_j = a_j + b_j i
  for j: b'_j := b_j mod 2^{τ−⌈wH(j)/2⌉};  a'_j := a_j − (b_j−b'_j) mod 2^{τ−⌊wH(j)/2⌋}
         m_j := ξ^{-1}(a'_j + b'_j i)
  return first μ bits of (m_0‖…‖m_{n/2−1})
```
纠错半径（引理 2／定理 2）：只要
`‖x − Encode(m)‖_{2^τλ,2} < r = sqrt(n/8)·λ`，译码就成功；这是 `BW_n(λ)` 的打包半径
（`d²_min = (n/2)λ²`）。定理 3 将其转化为逐块噪声预算
`r0 = sqrt(2n)·q/2^{τ+2} − (sqrt(n)/2)(q/q̂ + 1)`。`PolyEncode` 将
`d = N/n` 个消息块分别通过 `Encode_{C_{n,τ}(q/2^τ)}` 映射；`PolyDecode`
在模数切换后使用 `Decode_{C_{n,τ}(q̂/2^τ)}`。规范将一个块的 n 个
系数放置为*相隔 d 个位置*。

### KeyGen（BW-PKE.KeyGen + BW-KEM.KeyGen，图 2 和 4）

```
ρ, σ ←$ {0,1}^κ ;  z ←$ {0,1}^κ
A ∼ R_q^{l×l} := SampleA(ρ)
(s, e) ∼ β_{η1}^l × β_{η1}^l := SampleSE_{η1}(σ)
t := A·s + e
return pk := (t, ρ),  sk := (s, pk, ID(pk), z)
```

### Encaps（图 4 + BW-PKE.Enc）

```
m ←$ M = {0,1}^{(N/n)·μ0}
(K, r) := H(ID(pk), m)
  A := SampleA(ρ); r ∼ β_{η1}^l := SampleR_{η1}(r); (e1,e2) := SampleE_{η2}(r)
  u0 := A^T r + e1 ;  v0 := t^T r + e2
  u := Compress_{q,2^du}(u0)
  v := Compress_{q,2^dv}(v0 + ⌊PolyEncode(m)⌉)
return c := (u,v), K
```

### Decaps（图 4 + BW-PKE.Dec）

```
u' := Decompress_{2^du,q}(u);  v' := Decompress_{2^dv,q}(v)
w  := ⌊(q̂/q)(v' − s^T u')⌉                    # modulus switch q → q̂
m' := PolyDecode(w mod± q̂)
(K', r') := H(ID(pk), m')
K̃  := H1(ID(pk), z, c)
if BW-PKE.Enc(pk, m'; r') ≠ c: return K̃  else return K'   # implicit rejection
```
哈希：`H`、`H1`、`SampleA`（XOF）、`SampleSE/R/E`（PRF）全部由
基于 **SM3** 的 ICCS 辅助函数实例化，而非 SHAKE（§7.1）。

## 实现与规范的对照

已检查 `src/BW_KEM_C{128,256,512}/`（符号链接指向
`Implementations/Reference_Implementation/`）：`kem.c`（FO 层）、`indcpa.c` +
`poly.c`（BW-PKE、打包／压缩、模数切换）、`BWcoding.c`（编解码器）、
`params.h`、`symmetric-iccs.c`（SM3 哈希／XOF／PRF／rkprf）。

**一致之处。** 表 4 的全部 12 个尺寸值都与构建的库精确一致
（无尺寸不一致）。参数抽查：每个实例从
`params.h` 抽查 8 个常数（C128 使用命名的 `BWKEM128_*` 宏，C256/C512 使用普通 `KYBER_*`）：
`Q 3329`；`N 256/256/512`；`K 2/4/4`；`ETA1/ETA2` `(6,5)/(3,3)/(2,2)`；`du`
通过 `POLYVECCOMPRESSEDBYTES = l·N·10/8` 得到各处均为 10；`dv` 通过
`POLYCOMPRESSEDBYTES` 128/160/384 得到 4/5/6；`INDCPA_MSGBYTES` 16/32/64 =
`(N/n)·μ0` 比特；`SECRETKEYBYTES = sk_cpa + pk + PREFIXHASHBYTES + κ/8`
= 1585/3169/6337。全部与表 1-2 和 4 一致。
`kem.c:crypto_kem_dec` 的 FO 结构正确：`verify()` 比较
重加密结果，随后 `rkprf()` 写入 K̃，`cmov(ss, kr, …, !fail)` 仅在
成功时覆盖它。共享秘密在比较**之后**选择，
且无分支，因此确实到达隐式拒绝。统一 API
入口 `KEM_AlgorithmInstance.c:kem_dec` 不调用 `crypto_kem_dec`；
它重复相同步骤，然后在 `fail != 0` 时返回 `KEM_API_DECAP_FAILURE`
（参考 C128 `:116-123`），而图 4 未规定这一行为
（`kem-08-3`）。

**差异。**
- (a) **块交织。** 图 2 的 `PolyEncode`/`PolyDecode` 将 BW 块的 n 个
  系数放置为相隔 `d = N/n` 个位置（第 6 / 2-3 行）；
  代码使用*连续*的 n 系数块：C128 的 `BWcoding.c:codec_encode`
  （`out + block_index*8`），以及 C256/C512 的 `poly.c:poly_tomsg`/`poly_frommsg`
  （`a->coeffs[32*i+j]`，C256 `poly.c:199-225`，C512 相同）。
  §5.1（引理 4）明确从*跨步*块分布推导 DFR，
  因此交付布局不是 DFR 声明所分析的布局。
- (c) **C128 编解码器是专门的子码。** 对于 n=8、τ=2，算法 1 允许
  μ0 ≤ 12，但表 1 固定 μ0 = 4，`BWcoding.c`（C128）将其实现为
  16 码字的二元一阶 Reed-Muller 码
  （`generator_masks {0x55,0x0f,0x3c,0xf0}`），层级为 `q/2`，通过
  在两个 `D8` 陪集中搜索最小成本译码，而不是递归
  算法 2。这是合法且更强的选择（`d²_min = q²`，相比 `BW_8(q/4)` 的 `q²/4`），
  但文字上不是算法 1/2，规范也未命名该子码。C256/C512
  确实递归实现算法 2（`BDD_2/4/8/16/32`，预先按 `2^τ` 缩放：
  `lambda = 1<<KYBER_EQ`）。
- (c) **ID(pk) 是前缀，而非哈希。** 代码设置
  `ID(pk) := pk[0 .. PREFIXHASHBYTES-1]`（打包 `t` 的前 κ/8+1 字节，
  即 17/33/65），并在
  `kem.c:crypto_kem_keypair_derand` / `crypto_kem_enc_derand` 中注释掉 `hash_h(...)`。
  规范将 `ID : PK → {0,1}^γ` 保持为抽象定义，因此允许使用前缀；但定理 5 的界
  包含 `ℓ = H∞(ID(pk))` 对应的 `2^{-ℓ}` 项，此时其依据不足。
- (b) **K̃ 省略 ID(pk)。** 规范图 4 第 3 行为 `K̃ := H1(ID(pk), z, c)`；
  `symmetric-iccs.c:kyber_iccs_rkprf` 仅哈希 `z ‖ ct`。这影响
  `FO^{≢⊥}_{ID(pk),m}` 变体旨在提供的多用户域分离，
  而非单用户 CCA。
- (b) **规范笔误／符号冲突。** `λ` 在 §3 中是格缩放因子，但
  表 2 标题为 `λ` 的列存放 128/256/512，即种子／密钥比特长度 κ
  （对应 `SYMBYTES` 16/32/64）；表 2 没有真正缩放
  因子的列。图 2 的 `PolyEncode` 第 1 行（“j 从 0 到 N−1”）应为
  `N/n − 1`。

**未验证**（受时间限制）：未逐行对照算法 2 检查 C256/C512 的 `BDD_*` 缩放代数，
也未验证 §5 的 DFR 推导。未运行构建或交付
二进制；尺寸来自预先记录的库元数据。
