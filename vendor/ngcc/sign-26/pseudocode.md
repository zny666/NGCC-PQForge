# sign-26 SQIsign2d-push1/2：算法概要

[English](pseudocode-en.md)

基于同源的签名，定义在特征 p = c·2^e1·3^e2 − 1 的超奇异椭圆曲线上，基于三步 Σ 协议，困难性依赖 Deuring 对应（寻找 E0 与 Epk 之间的秘密同源/理想）。通过**带中止 Fiat–Shamir（FSwA）与带提示 Fiat–Shamir（FSwH）结合**实现非交互性，签名可能输出 ⊥ 并重启。响应计算为椭圆曲线乘积间的 (2,2) 同源（“2 维表示”）。它是 SQIsign2d-push [NO25] 的改进变体。

规范：`sign-26-spec.pdf`（59 页），§4（方案）、§5（参数）、§6（安全性）、§8.1（大小）。算法 24–28 是方案主体。

## 参数

| 参数 | Level-1 | Level-2 | Level-3 | Level-4 | 含义 |
|---|---|---|---|---|---|
| λ | 128 | 160 | 256 | 512 | 安全参数 |
| p | 2^131·3^78 − 1 | 2^191·3^118 − 1 | 2^263·3^156 − 1 | 2^527·3^324 − 1 | 域特征（§5.2） |
| e1 | 131 | 191 | 263 | 527 | 2 进赋值指数，E0[2^e1] 的基 ⟨P0,Q0⟩ |
| e2 | 78 | 118 | 156 | 324 | 3 进赋值指数，E0[3^e2] 的基 ⟨U0,V0⟩ |
| L（p−1 余因子） | 5·53·173·863 | 5·7·59·937 | 11·17·59·947 | 401·691·2153 | 要求 L ≥ (log p)² |
| D_chl | 3^e2 | ← | ← | ← | 挑战同源次数 |
| D_com | 3^{2e2} | ← | ← | ← | 承诺同源次数 |
| D_rsp | 2^ersp, ersp ≤ e1−1 | ← | ← | ← | 响应界（§4.2） |
| E0 | y² = x³ + x | ← | ← | ← | 起始曲线 |
| 声称的安全性 | 128 经典 | 80 量子 | 256 经典 / 128 量子 | 512 经典 / 256 量子 | 规范自身声明（§5.2） |

大小（字节），规范（§8.1 表 1）与已构建参考库对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| SQIsign2D-lvl1 | 64 | 64 | **518** | **456** | 150 | 150 | sk 不匹配 |
| SQIsign2D-lvl2 | 96 | 96 | **768** | **676** | 218 | 218 | sk 不匹配 |
| SQIsign2D-lvl3 | 128 | 128 | **1024** | **900** | 293 | 293 | sk 不匹配 |
| SQIsign2D-lvl4 | 262 | 262 | **2096** | **1838** | 593 | 593 | sk 不匹配 |

各等级 pk 和 sig 均一致。**全部私钥大小均与规范不同。**

## 伪代码

### KeyGen：算法 25（§4.3）
```
(Epk, γ, Isk1, Isk2, Ppk, Qpk, Upk, Vpk) <- DoublePath(0)      // Alg. 24
   // γ ∈ O0 of norm 2^{2e1}·3^{2e2}; two equivalent isogenies
   // φsk1: E0 -> Epk of degree 2^{2e1} and φsk2: E0 -> Epk of degree 3^{2e2},
   // with Isk1·Isk2 = γO0
(Ũpk, Ṽpk) <- TorsionofBasis(Epk, 3, e2)                       // deterministic basis
Msk1 <- ChangeofBasis(Ũpk, Ṽpk, Upk, Vpk, 3, e2)
sk <- (Epk, Ppk, Qpk, γ, Isk1, Msk1)        // §4.3 bullet list: 6 components
pk <- Epk
return (sk, pk)
```
规范规定的私钥（§4.3，逐项原文列表）：曲线 Epk；两个点 Ppk = φsk2(P0)、Qpk = φsk2(Q0)；理想 Isk1；范数为 2^{2e1}3^{2e2} 的四元数 γ ∈ O0；以及换基矩阵 Msk1，满足 (Ũpk,Ṽpk) = (Upk,Vpk)·Msk1。按 5 个 Fp2 元素（Epk、Ppk、Qpk）加矩阵条目计数得到 §8.1 数值，见“实现与规范对比”。

### Sign：算法 27（§4.4）
```
do
  // Commitment (§4.4.1): random φcom: E0 -> Ecom of degree D_com = 3^{2e2}
  (K0, Km, Em, Pm, Qm, Pcom, Qcom, Icom) <- DoublePath(1)
  // Challenge (§4.4.2)
  chl <- HASH(pk || j(Ecom) || msg)              // chl ∈ Z_{D_chl}
  // Response (§4.4.3)
  I'chl <- KerToIdeal(a0, a1)   where (a0,b0) = Msk1·(1,chl)^T mod D_chl
  Ichl  <- [Isk1]_* I'chl
  I     <- Icom · Isk1 · Ichl · γ̄ / n(Isk1)
  (found, Irsp) <- RandomEquivalentIdeal3(I)     // Alg. 18; fail prob < 2^-18
while (not found)                                // <- FS with ABORTS
Mᾱ  such that ε(ᾱrsp)(P0,Q0) = (P0,Q0)·Mᾱ
drsp <- n(Irsp);  nrsp <- v2(drsp);  qrsp <- drsp / 2^nrsp
qaux <- 2^ersp − qrsp;  v <- (qaux ≡ 0 mod 3) ? 1 : 0;  e'rsp <- ersp + v
qaux <- 2^{e'rsp} − qrsp
Echl, Pchl, Qchl <- ThreeIsogenyChain(Epk, Ũpk + [chl]Ṽpk, {Ppk,Qpk})
(Prsp, Qrsp) <- ([3^{-3e2}]Pchl, [3^{-3e2}]Qchl) · Mᾱ
Eaux, Paux, Qaux <- GenerateAuxiliaryIsogeny(K0,Km,P0,Q0,Em,Pm,Qm,Ecom,qaux,e'rsp)  // Alg. 26
P̃aux,Q̃aux <- TorsionofBasis(Eaux,2,e1);  P̃chl,Q̃chl <- TorsionofBasis(Echl,2,e1)
Maux <- ChangeofBasis(P̃aux,Q̃aux,Paux,Qaux,2,e1)
Mchl <- ChangeofBasis(Prsp,Qrsp,P̃chl,Q̃chl,2,e1)
Mrsp <- Mchl · Maux mod 2^e1
return sig = (Eaux, Mrsp, chl, nrsp, v)
```

### Verify：算法 28（§4.5）
```
parse sig = (Eaux, Mrsp, chl, nrsp, v);  e'rsp <- ersp + v;  n1 <- e1 − e'rsp
(Ũpk,Ṽpk) <- TorsionofBasis(Epk, 3, e2)
Echl <- ThreeIsogenyChain(Epk, Ũpk + [chl]Ṽpk, ∅)
(P̃aux,Q̃aux) <- TorsionofBasis(Eaux,2,e1); (P̃chl,Q̃chl) <- TorsionofBasis(Echl,2,e1)
(Pchl,Qchl) <- (P̃chl,Q̃chl) · Mrsp
K3 <- generator of Echl[3] ∩ ker(φ̂chl)
if nrsp != 0:  strip the even part with TwoIsogenyChainSmall(...,nrsp) -> E'chl,K3',P'chl,Q'chl
else:          E'chl <- Echl, K3' <- K3, ...
(P'aux,Q'aux) <- [2^{nrsp+n1}](P̃aux,Q̃aux);  (P̃'chl,Q̃'chl) <- [−2^{n1}](P̃chl,Q̃chl)
E1, E2, {K3'} <- 2X2IsogenyChain( (P'aux,P'chl), (Q'aux,Q'chl), e'rsp − nrsp, {(K3',O)} )
   // the (2^{e'rsp−nrsp}, 2^{e'rsp−nrsp})-isogeny Φ: Eaux × E'chl -> E'com × F'
chl' <- HASH(pk || j(E1) || msg)
return (chl' = chl) AND (K3' != O_Ecom)      // second test = condition (a), §4.5
```
条件 (a)：ker(φ̂rsp ∘ φchl) 不得包含 Epk[3]，等价于 φ̂rsp(K3) ≠ O_Ecom；它提供特殊可靠性（§6.2）。

### 哈希
`HASH(pk || j(Ecom) || msg) -> Z_{D_chl}` 是唯一 Fiat–Shamir 哈希（算法 27 第 5 行、算法 28 第 21 行）。规范固定输入顺序，但**未**给出字节级编码、域分隔符或 XOF 名称；ICCS 构建用 `src/iccs/xof_iccs.c`（基于 `auxfunc.c` 的伪 XOF）替代 SHAKE。这是规范缺口，而非实现偏差。

## 实现与规范对照

已检查内容。Makefile 构建 `Implementations/sqisign2d_lvlN`（同一 CMake 项目的四份逐字节相同副本，通过 `-DSQISIGN_VARIANT=lvlN` 选择等级），因此全部四个实例共用 C 源码，仅 `src/precomp/ref/lvlN/*` 不同。已检查 `src/SQIsign2D-lvl3/src/sqisign.c`（密钥/签名编码、`sqisign_keypair`、`sqisign_sign`、`sqisign_open`）、`src/sqisigndim2/ref/sqisigndim2x/{keygen,sign,
doublepath}.c`，以及 `src/precomp/ref/lvlN/include/{encoded_sizes.h,torsion_constants.h}` 中各等级常量。

一致项。
- 参数抽查（6 个常量，level-3）：`FP_ENCODED_BYTES 64` 对应 p ≈ 2^{263}·3^{156} 的 ⌈263/8⌉；`TORSION_2POWER_BYTES 33` = e1=263 时的 ⌈263/8⌉；`TORSION_3POWER_BYTES 31` = e2=156 时的 ⌈156·log2(3)/8⌉；`PUBLICKEY_BYTES
  (2*FP_ENCODED_BYTES)` = 128 = 实测值。Makefile 各等级域文件 `fp_13178.c / fp_191118.c / fp_263156.c / fp_527324.c` 准确编码 §5.2 的 (e1,e2) 对 (131,78)、(191,118)、(263,156)、(527,324)。
- `SIGNATURE_LEN (2*FP_ENCODED_BYTES + 4*TORSION_2POWER_BYTES +
  TORSION_3POWER_BYTES + 2)`，即 Eaux ‖ Mrsp(2×2 mod 2^e1) ‖ chl ‖ nrsp ‖ v，复现 150 / 218 / 293 / 593，与各等级 §8.1 表 1 一致。签名布局准确对应算法 27 返回元组。
- 实现包含算法 27 第 1–11 行的 FSwA 中止循环；验证执行 §4.5 两项检查（哈希相等及 K3' ≠ O）。

**偏差 1（实际偏差，全部四个等级）：私钥编码。** `src/SQIsign2D-lvl3/src/precomp/ref/lvl3/include/encoded_sizes.h:15-16` 内容如下：
```
//#define SECRETKEY_BYTES (10 * FP_ENCODED_BYTES + 6 * TORSION_2POWER_BYTES + 6 * TORSION_3POWER_BYTES)
#define SECRETKEY_BYTES 900
```
**被注释掉的**公式是规范编码：对等级 1–4 得到 518 / 768 / 1024 / 2096，与 §8.1 表 1 完全相同。它对应同样被注释掉的 `secret_key_encode()`，位于 `src/SQIsign2D-lvl3/src/sqisign.c:380-401`（5 个 fp2 元素加 2 幂与 3 幂分量），即 §4.3 的分量列表。**实际使用的** `secret_key_encode()` 位于 `src/SQIsign2D-lvl3/src/sqisign.c:408-464`，写入另一结构：`public_key_to_bytes`（2·FP）‖ norm_exp（2 B）‖ 四元数理想生成元，4 坐标 × FP ‖ transporter_denom（2 B）‖ `two_to_three_transporter`，4 坐标 × FP ‖ `mat_BAcan_to_BA0_two` 4 × T2 ‖ `mat_BAcan_to_BA0_three` 4 × T3。即 `2·FP + 2 + 4·FP + 2 + 4·FP + 4·T2 + 4·T3` = 456 / 676 / 900 / 1838，为实测大小。因此提交的密钥格式采用*不同于*规范的序列化（有意省略分母的四元数生成元，见 sqisign.c:428 注释“跳过分母编码，因为它不会改变生成的理想”，再加两个换基矩阵，而非 §4.3 元组）。分类：(a) 实际偏差。文档从未更新为提交格式。

**偏差 2（实际，已知）：level-3 KAT 内部不一致。** `Test_Vectors/KAT_SIG_SQIsign2D-lvl3.txt` 包含 12 条私钥记录：十条 `SK_Len = 676`，两条 `SK_Len = 900`，全部十二条均为 `PK_Len = 128`（level-3），且 `Count = 8` 出现三次。676 是 *level-2* 私钥长度。因此该文件是部分重新生成的 level-2 与 level-3 材料拼接，导致已构建库的 level-3 KAT 哈希与清单不匹配（见 `security_findings.md`）。等级 1/2/4 的 KAT 内部一致（456 / 676 / 1838）且通过。这是测试向量缺陷，不是 level-3 代码路径的编码错误；level-3 编码器在 900 字节上自洽。

**已知，未重新推导。** 规范明确否认 SUF-CMA，仅声称 EUF-CMA（§6.4.3，PDF 实际第 42 页）：由于 2 维表示不唯一，可通过操纵辅助同源将有效签名变成第二个有效签名。实测同消息可塑性处于该声明边界内。

未验证。未逐行对照 C 代码检查 `GenerateAuxiliaryIsogeny`（算法 26）或 `2X2IsogenyChain`（§7），这些涉及数千行 theta 坐标算术，超出时间预算。未运行任何代码。由于规范未指定 XOF，未将哈希实例化（`xof_iccs.c`）与指定 XOF 对比。
