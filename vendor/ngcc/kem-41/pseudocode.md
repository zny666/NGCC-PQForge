# kem-41 ZEN — 算法概要

[English](pseudocode-en.md)

二的幂分圆环 R_{n,q} = Z_q[x]/(x^n+1) 上的 NTRU KEM，q = 769，
公钥关系 h ≡ g·f^{-1}，采用带隐式拒绝的 ML-KEM 型 FO 变换达到 IND-CCA。
ZEN 源自 DAWN；特色是用消息的**零因子（双重）编码**替代常规整数编码
（见下文），使一个 n 次密文环元素只携带 n/4 位消息，
却能容忍每四系数组中的一次“q 环绕”错误。

规范：`kem-41-spec.pdf`（38 页），§2（编码/打包）、§3（算法 1–8）、
§3.3（正确性/SimpleDecoding 分析）、§6.1 表 3（参数）。英文。

## 零因子编码（方案特色）

消息空间 M = {0,1}^{n/4}。编码器将 m 作*规范提升*：

```
Lift(m) = (q+1)/2 · (1 + x^{n/4} + x^{n/2} + x^{3n/4}) · m        (in R_{n,q})
```

每个消息位在 r、r+n/4、r+n/2、r+3n/4 四个位置复制，
幅度为 (q+1)/2 ≈ q/2，而非映射到单个系数。
乘子 (1 + x^{n/4} + x^{n/2} + x^{3n/4}) =
(x^{n/2}+1)(x^{n/4}+1)，是 F_2[x]/(x^n+1) 中两个**零因子**的乘积，
第二个整除第一个。解密通过两个二元层剥离它们：

1. **第一个零因子 x^{n/2}+1**：解密在模 2 约减前乘以 (x^{n/2}+1)，
   使噪声项 ε_wrap = (x^{n/2}+1)(gs + fe + f·e_compress)
   含因子 x^{n/2}+1，因此模 ⟨2, x^{n/2}+1⟩ 时*消失*。
   剩下 m′ ≡ (x^{n/4}+1)m + e_wrap·f_inv (mod ⟨2, x^{n/2}+1⟩)，
   e_wrap = ⌊z_wrap/q⌋ 为*整数环绕*次数，并非小加性错误。
   待纠正的“错误”只有每系数 q 环绕指示量，即二元向量。
2. **第二个零因子 x^{n/4}+1**：模 ⟨2, x^{n/4}+1⟩ 时，
   一组 G_r = {r, r+ν, r+2ν, r+3ν}（ν = n/4）的四个位置被识别为同一位置，
   因而*消息*项 (x^{n/4}+1)m 消失，约减得到纯环绕校验子
   W_r = B_{r,0} ⊕ B_{r,1} ⊕ B_{r,2} ⊕ B_{r,3}，
   B_{r,j} = (e_wrap)[r+jν] mod 2。
3. **SimpleDecoding** 将校验子转为纠正值。恢复在模 ⟨2, x^{n/2}+1⟩ 下进行，
   每组分为两个半周期，目标位为 T_{r,0} = B_{r,0} ⊕ B_{r,2}、
   T_{r,1} = B_{r,1} ⊕ B_{r,3}，W_r = T_{r,0} ⊕ T_{r,1}。
   W_r = 0 时两者设为 0；W_r = 1 时恰有一个半周期环绕，
   解码器通过*软*比较判断 a 的中心化 q 级剩余离环绕边界 q/2 的距离：
   S_{r,0} = min(||a[r]| − q/2|, ||a[r+2ν]| − q/2|)，
   S_{r,1} = min(||a[r+ν]| − q/2|, ||a[r+3ν]| − q/2|)；
   S_{r,0} < S_{r,1} ⟹ (T̂_{r,0}, T̂_{r,1}) = (1,0)，否则 (0,1)。
   因此**每组四个系数恰能容忍一次环绕**；一组中两次或更多环绕
   （或距离相等）就是 DFR 计入的解码失败。
4. 从 m′ 减去 η·f_inv 并截断到次数 < n/4
   （即“mod ⟨2, x^{n/4}⟩”，保留四个副本的第一个），得到 m。

规范 §4 给出的设计收益与代价：第一个零因子消除噪声放大，
代价是消息空间减半；第二个消除消息项以定位环绕，再减半，
所以 M = {0,1}^{n/4}。

## 参数

| 参数 | ZEN_128 | ZEN_256 | ZEN_512 | 含义 |
|---|---|---|---|---|
| n | 512 | 1024 | 2048 | 环次数（二的幂 2） |
| q | 769 | 769 | 769 | 素数模数（所有行） |
| M | {0,1}^128 | {0,1}^256 | {0,1}^512 | 消息空间 {0,1}^{n/4} |
| D_g | B1 + S_{1/8} | S_{3/16} | S_{3/32} | g 分布 |
| D_f | B1 | S_{1/8} | S_{3/32} | f 分布 |
| D_s | B1 + S_{3/32} | B1 | S_{1/8} | s 分布 |
| D_e | B2 | B1 | S_{1/8} | e 分布 |
| 压缩 M_c | 769 → 256 | 769 → 256 | 769 → 256 | 密文系数范围 |
| CoreSVP | 128 | 257 | 519 | bits (规范表 3) |
| log2 DFR_est | −128 | −175 | −179 | 规范表 3 |

（B_η 为宽度 η 的中心二项分布；S_d 为三元分布，Pr[+1] = Pr[−1] = d。
表 3 还列出三个**未提供实现**的行：ZEN-light（n = 512，CT 448），
以及 M_c = q = 769 的两个未压缩“-backup”行。）

尺寸（字节），规范与已构建参考库比较：

| 实例 | 规范 pk | 实现 pk | 规范 sk | 实现 sk | 规范 ct | 实现 ct | 规范 ss | 实现 ss | 一致 |
|---|---|---|---|---|---|---|---|---|---|
| ZEN_128 | 615 | 615 | （未给出） | 1303 | 512 | 512 | 16 | 16 | 是 |
| ZEN_256 | 1229 | 1229 | （未给出） | 2605 | 1024 | 1024 | 32 | 32 | 是 |
| ZEN_512 | 2458 | 2458 | （未给出） | 5210 | 2048 | 2048 | 64 | 64 | 是 |

规范未给 sk 尺寸。实现布局（params.h）为：
sk = f̂（每系数 10 位，即 10n/8 字节）‖ f_inv（n/4 位，即 n/32 字节）‖ pk ‖ h_pk
（ZEN_SYM_LEN_BYTES）‖ κ′（ZEN_SHAREDKEY_LEN_BYTES）=
640+16+615+16+16 = 1303，其他参数组同理。
ss = n/4 位，与 PKE 消息等长；它是 H_m(m ‖ h_pk) 的前导字节
（`KEM_AlgorithmInstance.c:128`），并非 m 本身。

## 伪代码

### FastInversion(f, d) — F_2[x]/(x^d+1) 中的逆（算法 1）

```
if f ≡ 0 (mod ⟨x+1, 2⟩): return ⊥        # x^n+1 ≡ (x+1)^n mod 2, so this is the only obstruction
l ← log2(d);  k ← (f+1)/(x+1);  f_inv ← 1
for i = 0 .. l-1:
    b ← k·f_inv        (mod ⟨x^{2^i}+1, 2⟩)
    k ← k + f·b        (mod ⟨x^n+1, 2⟩)
    k ← k / (x^{2^i}+1)
    f_inv ← f_inv + (x^{2^i}+1)·b        # Newton-style doubling of the modulus
return f_inv
```

### SimpleDecoding(a, m′, f_inv)（算法 2）

```
δ ← a (mod ⟨2, x^{n/4}+1⟩)               # the wrap syndrome W
η ← 0
for i = 0 .. n/4-1:
    v0 ← min(| |a[i]|      − q/2 |, | |a[i+n/2]|   − q/2 |)
    v1 ← min(| |a[i+n/4]|  − q/2 |, | |a[i+3n/4]| − q/2 |)
    η ← η + (v0 < v1 ? x^i : x^{i+n/4})·δ[i]
m ← ( m′ + η·f_inv (mod ⟨2, x^{n/2}+1⟩) ) (mod ⟨2, x^{n/4}⟩)
return m
```

### ZEN.PKE.KeyGen(ρ_g, ρ_f)（算法 3）

```
N ← 0
repeat  g ← Sample(D_g^n, PRF(ρ_g, N));  ĝ ← NTT(g);  N++   until  ∏ ĝ[i] ≠ 0
repeat  f ← Sample(D_f^n, PRF(ρ_g, N));  f_inv ← FastInversion(f, n/2);
        f̂ ← NTT(f);  N++                                     until  ∏ f̂[i] ≠ 0 and f_inv ≠ ⊥
ĥ ← ĝ ⊙ f̂^{-1} (mod ⟨q, x^n+1⟩)
pk ← Pack_q(ĥ);   sk_PKE ← (f̂, f_inv)
```

### ZEN.PKE.Encrypt(pk, m, ρ)（算法 4）

```
ĥ ← Unpack_q(pk)
s ← Sample(D_s^n, PRF(ρ, 0));   e ← Sample(D_e^n, PRF(ρ, 1))
u ← INTT(ĥ ⊙ NTT(s)) + e                       (mod ⟨q, x^n+1⟩)
c ← u + (q+1)/2 · (1 + x^{n/4} + x^{n/2} + x^{3n/4})·m        # zero-divisor lift
ct ← Pack_{M_c}(Compress_{q,M_c}(c))
```

### ZEN.PKE.Decrypt(sk_PKE, ct)（算法 5）

```
(f̂, f_inv) ← sk_PKE
c† ← Decompress_{q,M_c}(Unpack_{M_c}(ct))
a  ← (x^{n/2}+1)·INTT(NTT(c†) ⊙ f̂)             (mod ⟨q, x^n+1⟩)
m′ ← a·f_inv                                    (mod ⟨2, x^{n/2}+1⟩)
m  ← SimpleDecoding(a, m′, f_inv)
```

### ZEN.KEM（算法 6、7、8）

```
KeyGen:  (pk, sk_PKE) ← PKE.KeyGen;  κ′ ←$ {0,1}^{n/4};  h_pk ← H_pk(pk)
         sk_KEM ← (sk_PKE, pk, h_pk, κ′)
Encaps:  m ←$ {0,1}^{n/4};  (K, ρ) ← H_m(m, H_pk(pk));  ct ← PKE.Encrypt(pk, m, ρ)
Decaps:  m ← PKE.Decrypt(sk_PKE, ct);  (K, ρ) ← H_m(m, h_pk);  K′ ← H_K(κ′, ct)
         ct′ ← PKE.Encrypt(pk, m, ρ);  return ct′ = ct ? K : K′     # implicit rejection
```

哈希实例化（规范 §3.2）：H_m、H_pk、H_K 为“经过域分离的 SM3 型哈希函数”。
打包（§2）：模 769 系数每五个组成 48 位、6 字节块（NEV/DAWN 打包）；
二的幂范围使用直接位拼接。

## 实现与规范比较

已检查 Makefile 构建的文件（`Implementations/Reference_Implementation/ZEN_{128,256,512}`）：
`params.h`、`pke.c`（算法 3/4/5）、`poly.c`
（FastInversion、打包/解包、压缩、NTT 衔接）、`sample.c`（四种分布）、
`symmetric.c`、`KEM_AlgorithmInstance.c`（算法 6/7/8）、
`../api/auxfunc.c`（SM3、pseudohash、pseudoXOF，与提供的副本字节相同）。

一致项：

- 三实例 (n, q, M) 与表 3 精确相符（`params.h`：
  ZEN_N 512/1024/2048，ZEN_Q 769，msg = n/4 位）。
- **三行的四种分布均符合表 3**，这是最容易出错的部分：
  ZEN_128 g = `cbd1 + tenary1_8`（B1+S_{1/8}），f = `cbd1`（B1），
  s = `cbd1 + tenary3_32`（B1+S_{3/32}），e = `cbd2`（B2）；
  ZEN_256 g = `tenary3_16`，f = `tenary1_8`，s = e = `cbd1`；
  ZEN_512 g = f = `tenary3_32`，s = e = `tenary1_8`。
  `tenary1_8` 对均匀位计算 (a−b)·c，Pr[±1] 各为 1/8；
  `tenary3_32` 计算 ((a∧b) − (c∧d))·e，Pr[±1] 各为 3/32，
  符合 S_d 记法。
- 零因子提升精确对应算法 4 第 6 行（`pke.c:96-99`，
  在 i、i+n/4、i+n/2、i+3n/4 放置以 (q+1)/2 缩放的四副本）。
  `pke_dec` 精确对应算法 5 + 算法 2，包括 S_{r,0} 与 S_{r,1}
  测试的无分支 min/比较形式（`pke.c:160-186`），但有两个差异：
  比较结果选择存储地址 `t2[idx]`（`pke.c:185-186`）；
  代码测试 `c0 <= c1`，算法 2 第 6 行测试 `v0 < v1`，
  相等时代码选择 x^i，规范选择 x^{i+n/4}。
- FO 层实现算法 6–8，密文比较及 K、K′ 选择均为常数时间
  （`KEM_AlgorithmInstance.c:165-172`）；拒绝时不提前返回。
- 所有随机性来自已播种 DRNG（`pke_keygen`、`kem_enc`/`kem_keygen`
  中的 `get_random_number(&drng_algorithm, …)`），目录无 `/dev/urandom` 路径。
- 三行 pk、ct 字节尺寸均精确复现表 3。

差异与观察：

1. **(c) 有意的等价优化 — f_inv 所用环看似错误，但实际上正确。**
   算法 3 第 9 行写 `f_inv ← FastInversion(f, n/2)`，
   即 F_2[x]/(x^{n/2}+1) 中的逆（n/2 位）。
   实现先将 f 约减到 F_2[x]/(x^{n/4}+1)（`pke.c:32-35`），再求逆；
   `ZEN_F2_PACK = n/32` 字节 = n/4 位，仅存储规定密钥材料的**一半**。
   这是正确的：若 f·f_inv = 1 + (x^{n/4}+1)w，
   则在 F_2[x]/(x^{n/2}+1) 中，剩余项乘以
   (x^{n/4}+1)² = x^{n/2}+1 = 0，解码恒等式仍成立。
   规范未说明，严格按规范实现会产生更大 sk。
2. **(a) 偏离规范自身声明 — H_pk 与 H_K 没有域分离。**
   §3.2 称 FO 函数为“经过域分离的 SM3 型哈希函数”；
   ZEN_128、ZEN_256 的 H_pk、H_K 均为相同调用 `sm3hash(256, ·)`，
   无域标签：H_pk(pk) = SM3(pk)（`KEM_AlgorithmInstance.c:74`），
   H_K(κ′, ct) = SM3(κ′ ‖ ct)（`:161`）。
   仅固定且不同的输入长度分离两者。
   ZEN_512 恰好对 H_pk 使用 `pseudohash`、H_K 使用 `pseudoXOF`，
   因构造偶然实现分离，而非主动设计。
3. **(a) 偏差 — ZEN_128 的 H_pk 被截断至 128 位。**
   此处 `ZEN_SYM_LEN_BYTES` 为 16，所以存储的 h_pk 和 H_m 吸收的 h_pk
   仅为 256 位 SM3 输出的前 16 字节（`KEM_AlgorithmInstance.c:74`
   将 32 字节写入 16 字节字段，下一行用 κ′ 覆盖尾部；
   `:126` 仅吸收 MSG+SYM 字节）。多目标/公钥绑定哈希在声明
   128 位安全的参数行仅提供 64 位抗碰撞。内存仍在界内，
   但“写 32、用 16”的写法脆弱，规范也没有此截断。
4. **(b) 规范错误 — 算法 3 从未使用 ρ_f。**
   KeyGen 声明为 KeyGen(ρ_g, ρ_f)，第 3、8 行却均读 `PRF(ρ_g, N)`；
   ρ_f 未使用。实现遵循函数体而非签名：一个 64 字节种子与持续递增 nonce
   驱动 g、f 及拒绝重试（`pke.c:28-65`）。规范应修正这一点，
   因为按原文双种子 API 没有意义。
5. **(b) 规范遗漏 — 拒绝循环 nonce 规则。**
   算法 3 每次重试递增 N，未说明 g 循环与 f 循环共享 N。
   实现在两循环及两次 `poly_generate_*` 调用间共享计数器，
   所以 g、f 从不来自相同子流；这是安全解释，但规范未明确规定，
   任何在 f 循环重启 N 的重实现都会生成不同密钥。
   实现还先采样 f（`pke.c:28`，nonce 0），后采样 g（`pke.c:55`），
   与算法 3 顺序相反。
6. **(a) API 契约偏差（轻微）。**
   `KEM_AlgorithmInstance.h` 说明 `kem_dec` 解封装失败返回 −1，
   实现总返回 0，仅通过伪随机共享秘密表示失败。
   这是隐式拒绝的正确做法，但与提供头文件契约矛盾。
7. **（信息）** 表 3 六行中三行未实现：ZEN-light
   （§6.2 详细论证的 448 字节密文行）及两个未压缩 `-backup` 行。
   仅构建压缩 128/256/512 行。

未验证：已阅读 NTT/`basemul`/`montgomery_reduce` 层和
Z_769 的 5 系数→6 字节打包器，但未测试边界情形；
未重新计算表 1–3 的 CoreSVP、DFR 数值。
`poly.c` 中 `FastInversion` 是算法 1 的手动展开位切片重写
（使用实例特定的 `mul_in_R2_256/512/1024` 辅助函数），
仅检查了工作环维数，未逐步核对。
