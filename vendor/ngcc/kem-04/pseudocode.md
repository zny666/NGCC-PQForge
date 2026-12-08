# kem-04 BAG-Piglet：算法概述

[English](pseudocode-en.md)

基于秩度量编码的 KEM。其 IND-CPA PKE（BAG-Piglet.PKE）建立在理想的
(3,1)/(4,2) 块秩伴随式译码／秩支撑学习假设上，使用*支撑互不相交的块错误*，
并以**增广 Gabidulin 码**作为辅助可译码码；带隐式拒绝的加盐
Fujisaki–Okamoto（SFO）变换得到 IND-CCA2 KEM（规范 §1.1、§1.3、§1.4）。

规范：`kem-04-spec.pdf`（25 页，英文；算法 1 = PKE p.5，算法 2 = KEM p.6，
解码器 §2.3 pp.10–11，参数表 1–3 pp.7）。规范**没有**提到
BAG-Loong（kem-03）；唯一声明的前身是 Piglet-1（§2.4，参考文献 [14]）。
BAG-Piglet 声称相较于该前身使用向量（而非矩阵）公钥 `h`，每次加密需要 12 次而非 18 次
域乘法，采用互不相交的块错误，且 pk+ct 为 6mn/8 而非 8mn/8。

## 参数

| 参数 | 128 | 256 | 384 | 512 | 含义 |
|---|---|---|---|---|---|
| q | 2 | 2 | 2 | 2 | 基域 |
| n | 47* | 78 | 106 | 125 | deg P(X)，环 R = F_{q^m}[X]/(P) |
| m | 43* | 79 | 103 | 131 | 域 F_{q^m}，deg f(X) |
| n' | 43 | 78 | 103 | 130 | Gabidulin 支撑长度 |
| n1 | 2 | 2 | 2 | 2 | 块数（码长 nn1） |
| k | 3 | 4 | 4 | 4 | 消息维数 |
| ε | 30 | 54 | 77 | 92 | 增广／尾部支撑维数 |
| w(x,y) | (4,4,4) | (6,6,6) | (7,7,7) | (8,8,8) | 密钥错误秩权重 |
| w(r1,R2,e) | (2,3,3,3) | (3,3,4,4) | (4,4,4,4) | (4,4,5,5) | 加密秩权重 |
| δ = ⌊(n'−k+ε)/2⌋ | 35 | 64 | 88 | 109 | 译码半径（§1.2） |
| 声称的安全性 | 128 | 256 | 384 | 512 | 经典安全比特数（量子 80/128/192/256） |
| 声明的 DFR | 2^−130 | 2^−273 | 2^−394 | 2^−520 | 表 5 |

\* 表 1 的 `n` 和 `m` 列**仅在 128 行互换**：表 2 给出
deg P = 43 和 deg f = 47，而 `parameters.h` 包含 `PARAM_N 43`、`PARAM_M 47`。
其他三行与表 2 和代码一致。尺寸不受影响（公式为 2mn）。

尺寸（字节）：规范（表 3）与构建出的参考库对照：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| bag_piglet_128 | 522 | 522 | 16 | 16 | 1011 | 1027 | 16 | 16 | ct +16 |
| bag_piglet_256 | 1573 | 1573 | 32 | 32 | 3081 | 3097 | 32 | 32 | ct +16 |
| bag_piglet_384 | 2778 | 2778 | 48 | 48 | 5459 | 5475 | 48 | 48 | ct +16 |
| bag_piglet_512 | 4158 | 4158 | 64 | 64 | 8188 | 8204 | 64 | 64 | ct +16 |

pk = ⌈2mn/8⌉ + λ/8 和 ct = ⌈2mnn1/8⌉（§1.5）均可精确复现；+16 是
128 比特的 `salt`，算法 2 将其作为*独立*输出返回，而代码将其附加到 `ct`。

## 伪代码

### PKE.KeyGen（算法 1）
```
ρ, σ ←$ {0,1}^λ
h = (h1,h2) ∈ R^2 := shake256(ρ)
(x, y=(y1,y2)) ∈ R × R^2 ← S_a^{3n}(F_{2^m}) := shake256(σ)   # disjoint block supports
s = (s1,s2) := x·h + y  mod P
pk := (ρ, s) ;  sk := x
```
### PKE.Enc(pk=(ρ,s), m ∈ F_{q^m}^k, θ)（算法 1）
```
h := shake256(ρ);  G := generator of augmented Gabidulin code G+_g(nn1, n', k, m)   # g also from ρ
(r1, e, R2) ∈ R^{n1} × R^{n1} × R^{n1×2} ← S_b^{4nn1}(F_{q^m}) := shake256(θ)
u := h·R2^T + r1
v := s·R2^T + e + Fold(m·G)
return c := (u, v)
```
### PKE.Dec(sk=x, c=(u,v))（算法 1）
```
return m := D_{G+_g}( Unfold(v − x·u) )      # over F_2, v − x·u = v + x·u
# correctness: v − x·u = Fold(mG) + y·R2^T + e − x·r1^T, and
#   wR(y·R2^T + e − x·r1^T) = Σ_i w_{yi}·w_{R2,i} + w_e + w_x·w_{r1} ≤ δ = ⌊(n'−k+ε)/2⌋
```
### 秩度量解码器 D_{G+_g}（规范 §2.3，“新的快速译码算法”）
```
input ȳ ∈ F_{q^m}^{nn1}, with c̄ = xG ∈ G+_g, w_R(ē) ≤ δ
1. split ȳ = (y | tail):  y = first n' coords, tail = last nn1−n' coords
2. by construction c̄ = (* | 0...0), so tail is exactly the last nn1−n' coords of ē
3. E2 := Supp(tail), dim E2 = ε ; V2 := unique monic q-linearized annihilator of E2
4. z_i := V2(y_i), 1 ≤ i ≤ n'                       # V2(y_i) = V2∘f(g_i) + V2(e_i)
5. (V2∘f(g_1),…,V2∘f(g_n')) is a codeword of the ordinary Gabidulin code G(g, n', k+ε),
   which has d' = n'−(k+ε)+1 and corrects up to δ−ε = ⌊(n'−k−ε)/2⌋ rank errors;
   decode z with it
6. recover f from V2∘f by left Euclidean division by V2; output its k coefficients
   complexity O(n^2) over F_{q^m} (Thm. 2.1); DFR = q^{δ(n'−nn1)}·Π… (§1.2)
```
### KEM（算法 2），G = SHA3-512，K = SHAKE256，ID(·) = 公钥熵提取
```
KeyGen: (pk',sk') ← PKE.KeyGen; ξ ←$ {0,1}^512;  pk := pk', sk := (sk', pk', ξ)
Encap(pk): m ←$ F_{q^m}^k, salt ←$ {0,1}^128
           (k,θ) ← G(ID(pk), m, salt);  ct ← PKE.Enc(pk,m,θ);  K ← K(k, ct)
           return (ct, K, salt)
Decap(sk,ct,salt): m' ← PKE.Dec(sk',ct);  (k',θ') ← G(ID(pk'), m', salt)
           ct' ← PKE.Enc(pk', m', θ')
           if ct' = ct: K' ← K(k', ct')  else: K' ← K(ξ, ct')      # implicit rejection
```

## 实现与规范的对照

已检查（由 `kem-04/Makefile` 构建的参考实现）：`src/common/ccakem.c`
（SFO 变换）、`src/scheme/bag_piglet.c`（PKE 密钥生成／加密／解密）、`src/common/augabidulin.c`
+ `gabidulin.c` + `q_polynomial.c`（解码器）、`src/scheme/parameters.h`、`lib/api_pkc/auxfunc.c`。

一致之处。对全部四个实例抽查 `PARAM_N/PARAM_M/PARAM_N_/PARAM_K/
PARAM_epsilon/PARAM_N_1` 及七个 `WEIGHT_*_VALUES`：所有数值均与表 1 一致
（除上述 128 行的 n/m 互换外）。权重预算紧凑且精确：128：
4·3+4·3+3+4·2 = 35 = δ；512：8·4+8·5+5+8·4 = 109 = δ。解码器逐步遵循 §2.3：
`augabidulin.c:69-140` 提取尾部，调用 `ffi_vec_recover_part_error_support`
（`src/ffi/ffi_vec.c:206`）求 E2 的秩为 ε 的基，插值 V2
（`q_polynomial_set_interpolate`），将 V2 作用于前 n' 个坐标，然后通过 `gabidulin_code_decode_3`
使用维数为 `PARAM_K_Gabidulin = k+ε`、半径为
`PARAM_E_Gabidulin = (n'−k−ε)/2`（= δ−ε，与引理 2.1 一致）的内部 Gabidulin 码译码。
互不相交的块支撑通过将一个秩为 `WEIGHT_TOTAL_i` 的支撑切分成
不重叠片段实现（`bag_piglet.c:82-115`、`:202-256`）。代码包含 FO 重加密、
常数时间比较和掩码回退选择（`ccakem.c:76-143`），且两个分支都从*重加密*
得到的 `ct'` 派生会话密钥，与算法 2 完全一致。

差异。
- **(a) 对称原语。** 规范指定 PRG 为 `shake256`，G = SHA3-512，
  K = SHAKE256，且 §4 声称采用 NTL/GMP/**OpenSSL SHAKE** 的 C++ 实现。
  交付代码则为纯 C，并将上述*全部*原语实例化为基于 SM3 的 KDF XOF
  `pseudoXOF`（`lib/api_pkc/auxfunc.c:482`），在 `ccakem.c:16` 和
  `bag_piglet.c:17` 中包装为 `sm3_xof`。函数名仍保留 `..._using_shake`。
  全部代码均未使用 SHA-3。
- **(a) 密文／API 结构。** `salt` 被拼接进 `ct`（`ccakem.c:112`，
  `CCAKEM_CT_SIZE = CPAPKE_CT_SIZE + PARAMS_SALT_SIZE`），因此每个级别实际观测的密文
  都是表 3 的数值 +16。算法 2 单独返回盐值；表 3 未计入它。
- **(b) 哈希输出长度。** 规范声明 G, K : {0,1}* → {0,1}^512，且 ξ ∈ {0,1}^512。
  代码使用 |G output| = 2·λ/8、|K output| = λ/8 和 |ξ| = λ/8（16/32/48/64 字节），
  即只有 512 比特实例符合声明的 512 比特。
- **(b/c) 私钥。** 规范 sk = (sk', pk', ξ)；实现只存储一个 λ/8 字节的
  主种子，重新派生 (pke_seed ‖ ξ) = XOF(sk‖0x01)，然后*在每次解封装时
  重新执行完整的 PKE 密钥生成*（`ccakem.c:117-125`）以恢复 pk' 和 x。
  功能等价，但这解释了约 ~4× 的解封装成本，且不属于规范的密钥格式。
- **(c) 域分离。** 每个 XOF 输入均附加四个域字节 0x01–0x04
  （`ccakem.c:11-14`）；规范未指定这样的标签。
- **(c) 两个种子。** 规范独立采样 ρ、σ；代码则通过 XOF 从一个 `coin`
  派生 sk_seed‖pk_seed（`bag_piglet.c:56-59`）。
- 命名差异：128 实例的 `src/scheme/api.h` 将算法命名为 `BAG-PIGLET-128`，
  其他三个实例使用 `BAG_PIGLET-<lvl>`。

未验证：表 5 的 DFR 数值、攻击成本估计（§3.2–3.3）以及
`parsing.c` 中的字节级打包。解码器不是常数时间实现；见
`constant_time.md` 和 kem-04-1。全部
四个实例均通过 KAT（`RESULTS.md:373-376`）。
