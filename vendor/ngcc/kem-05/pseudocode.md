# kem-05 BIKE_MLThre：算法概述

[English](pseudocode-en.md)

基于编码的 KEM：在 R = F_2[X]/(X^r - 1) 上使用准循环中等密度校验
（QC-MDPC）码，困难性来自 QC 伴随式译码／QC 码字搜索。KEM
外层是标准 BIKE（FO 风格变换，通过秘密回退值 σ 实现隐式拒绝）。
提交方案的唯一创新位于解封装内部：BGF 比特翻转解码器每轮阈值由
*参考仿射阈值加上学习到的残差修正*构成，修正由小型神经网络产生
（因此命名为“MLThre”）。

规范：`kem-05-spec.pdf`（37 页，英文，由 python-docx 生成，
数学表达式渲染为纯文本，若干公式丢失花括号／圆括号）。
§1.2 参数，§1.3 KEM 算法，§1.4 学习辅助解码器，§1.5 离线
训练，§4.3 表 9 尺寸。

## 参数

| 参数 | BIKE_MLThre_128 | BIKE_MLThre_256 | BIKE_MLThre_512 | 含义 |
|---|---|---|---|---|
| r | 12,323 | 40,973 | 150,001 | QC 块长度，R = F_2[X]/(X^r-1) |
| w | 142 | 274 | 546 | 私有校验权重，\|h_0\|=\|h_1\|=w/2 |
| d_v = w/2 | 71 | 137 | 273 | 每块的列权重 |
| t | 134 | 264 | 524 | 错误权重，\|e_0\|+\|e_1\| = t |
| ℓ（共享秘密） | 256 比特 | 256 比特 | 512 比特 | KDF 输出 |
| μ（种子） | 256 比特 | 256 比特 | 512 比特 | m 和 c_1 的长度（由以下式子隐含：\|c\|=r+μ) |
| NbIter | —（规范：“规定次数”） | — | — | 规范未给出数值；实现：5 |
| τ（灰色余量） | —（规范未提及） | — | — | 实现：3 |
| 目标 DFR | 2^-128 | 2^-256 | 2^-512 | 规范表 1 |
| 声称的安全性 | 128 | 256 | 512 | 比特数（规范自身声明） |

尺寸（字节）：规范与构建出的参考库对照：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss 规范值 | ss 实现值 | 是否一致 |
|---|---|---|---|---|---|---|---|---|---|
| BIKE_MLThre_128 | 1541 (12,323 b) | 1541 | **280.5** (2,244 b) | 3114 | 1573 (12,579 b) | 1573 | 32 | 32 | pk/ct/ss 一致，**sk 不一致** |
| BIKE_MLThre_256 | 5122 (40,973 b) | 5122 | **580** (4,640 b) | 10276 | 5154 (41,229 b) | 5154 | 32 | 32 | pk/ct/ss 一致，**sk 不一致** |
| BIKE_MLThre_512 | 18751 (150,001 b) | 18751 | **1292.5** (10,340 b) | 37566 | 18815 (150,513 b) | 18815 | 64 | 64 | pk/ct/ss 一致，**sk 不一致** |

规范表 9 以*紧凑稀疏*表示给出私钥尺寸
（2·(w/2)·⌈log2 r⌉ + μ 比特：128 级别精确为 2·71·14 + 256 = 2244）。
实现将 h_0、h_1 存储为**稠密** r 比特多项式：2·⌈r/8⌉ + μ/8 字节 =
3114 / 10276 / 37566，可精确复现观测值。这是表示方式的选择，
而非协议变化，但规范的存储表并未描述交付的密钥格式。

## 伪代码

### KeyGen（规范 §1.3，“密钥生成”）

```
KeyGen_λ():
  1. (h0, h1) <-$ H_w   = {(h0,h1) in R^2 : |h0| = |h1| = w/2}
  2. if h0 not invertible in R_r: resample (h0, h1)
  3. h := h1 * h0^{-1}  in R_r
  4. sigma <-$ {0,1}^mu                       # secret implicit-rejection fallback
  5. return sk = (h0, h1, sigma),  pk = h
```

### Encaps（规范 §1.3，“封装”）

```
Encaps_λ(pk = h):
  1. m  <-$ {0,1}^mu
  2. (e0, e1) := H_err(m)                     # constant-weight sampler, |e0|+|e1| = t
  3. c0 := e0 + e1 * h   in R_r
  4. c1 := m XOR L(e0, e1)                    # L : E_t -> {0,1}^mu
  5. K  := KDF(m, c0, c1)   in {0,1}^ell
  6. return c = (c0, c1), K
```

### Decaps（规范 §1.3，“解封装”）

```
Decaps_λ(sk = (h0,h1,sigma), c = (c0,c1)):
  1. s  := c0 * h0   in R_r                   # decoding syndrome
  2. e' := BIKE_MLThre.Decoder_theta(s, h0, h1, lambda)
     if decoding fails: e' := (0, 0)
  3. m' := c1 XOR L(e')
  4. e* := H_err(m')
  5. b  := 1 if e' = e*  else 0
  6. K  := KDF(m', c0, c1)   if b = 1
           KDF(sigma, c0, c1) if b = 0        # implicit rejection
     "shall be implemented without secret-dependent timing or branching"
  7. return K in {0,1}^ell
```

### 创新部分：自适应阈值解码器（规范 §1.4）

```
BIKE_MLThre.Decoder_theta(s, h0, h1, lambda):
  1. e := 0;  s_1 := s;  i := 1;  S_init := wt(s)
  2. repeat for the prescribed number of iterations:
     a. compute all UPC counters ctr_j from s_i and the sparse parity structure
     b. S_i := wt(s_i)
     c. x_i := (level, i, S_init, S_prev,i, S_i, dS_i, z0_i, z1_i, T_var,i, T_lb, T_base,i)
            dS_i := max(S_prev,i - S_i, 0)
            z1_i := |supp(s_i) INTERSECT supp(s_{i-1})|      # persistent unsatisfied checks
            z0_i := |supp(s_i) \ supp(s_{i-1})|              # newly unsatisfied checks
     d. z_i := f_theta(x_i)                   # trained residual threshold selector
     e. dT_i := D_sec[ argmax_k z_{i,k} ]     # residual correction from the action set
     f. T_i := clip(T_base,i + dT_i, T_min, T_max)
     g. apply the BGF flipping rule with threshold T_i; update e and s_i
  3. e' := e;  return e' if wt(s_final) = 0, else the failure symbol ⊥
```

**严格按规范所述的阈值规则。***参考*（基线）阈值
是伴随式权重 S 的仿射函数，见规范表 2：

```
  T(S) = max( 0.0069722 * S + 13.530  , 36 )    # BIKE_MLThre-128
  T(S) = max( 0.0052650 * S + 15.2588 , 52 )    # BIKE_MLThre-256
  T(S) = max( 0.0001734 * S + 136.5610, 138 )   # BIKE_MLThre-512
```

有效阈值为 `T_i = clip(T_base,i + ΔT_i, T_min, T_max)`，其中 ΔT_i
从表 4 各类别对应的动作集中取值：
`D_128 = {-7..0}`（8）、`D_256 = {-10..0}`（11）、`D_512 = {-2,-1,0,1,2}`（5）。
规范 §1.4 规定 f_theta 为“小型**量化**多层感知机，具有 11 个
输入特征、**一个宽度为 16 的隐藏层**及 |D_sec| 个输出类别”，要求“使用
**固定尺寸整数运算**和固定执行调度实现”，
并提供*可选*的置信度门控：低于 τ_conf 时强制 ΔT_i = 0。T_min、T_max、τ_conf、
量化格式和归一化常数均被声明为算法实例的一部分，但**规范任何位置
都未给出其数值**。

与标准 BIKE 的差异：标准 BIKE（第 3 轮）只使用仿射阈值，
没有学习项；残差 ΔT_i、11 特征状态向量及动作集
是 BIKE_MLThre 增加的内容。

## 实现与规范的对照

已检查：由 `kem-05/Makefile` 配置的 `Implementations/reference/`
（`-DBIKE_SECURITY_{128,256,512} -DBIKE_MLTHRE_ENABLED=1 -DNIST_RAND=1`）。`kem.c` =
KeyGen/Encaps/Decaps；`decode_ml.c:270-378` = 解码器循环；`mlthre_policy.c` =
T_base 和 ΔT 选择；`mlthre_model.c` = f_theta；`threshold.c` =
`compute_threshold`；`defs.h:82-190` = 参数；`sampling.c` = H_err；
`hash_wrapper.c` = functionH/functionL/functionK。

一致之处：
- 从 `defs.h` 抽查的参数常数在全部三个级别都与规范表 1 一致：
  `R_BITS` 12323/40973/150001、`DV`（= w/2）71/137/273、`T1`（= t）
  134/264/524，以及与 ℓ 一致的 `ELL_BITS` 256/256/512（`defs.h:44-51`）。
  （每个实例抽查 6 个常数；也检查了 r=24659 的块，见差异 1。）
- pk、ct 和 ss 字节数与观测值精确一致。
- `crypto_kem_dec`（`kem.c:212-298`）依次实现 Decaps 步骤 1-6，且
  **隐式拒绝分支可达且正确**：`safe_cmp`（`utilities.h:31-43`，
  遍历完整 N_SIZE 后进行累积比较）设置 `failed`；仅在*之后*
  才写入 `l_ss->raw`，来源为 σ（`kem.c:283`）或 m'（`kem.c:289`）。
  与 kem-01 不同，回退密钥确实到达输出。
- 解码器循环结构（UPC 计数器、黑色／灰色集合、具有 τ 余量的灰色阈值
  `T - tau`、第 1 轮额外执行的两轮掩码迭代）与所描述的 BGF 一致。
- `mlthre_select_delta` 构造的特征向量是规范中的 11 元组，顺序也与规范一致。

### 差异 1：库计算的阈值函数并非规范表 2 的函数（实际偏离）

在 `BIKE_MLTHRE_ENABLED=1`（构建设置）时，`decode_ml.c:321` 从
`mlthre_compute_base_threshold` 获取基线阈值，**而不是** `VAR_TH_FCT`。
`defs.h` 中的 `VAR_TH_FCT` 宏是规范表 2 系数出现的唯一位置，
只有在 `decode_ml.c:325` 不可达的 `#else` 分支上才能访问。
实际使用的系数位于 `mlthre_policy.c:27-46`：

| 级别 | 规范表 2 | 实现（`mlthre_var_threshold`） |
|---|---|---|
| 128 | max(0.0069722·S + 13.530, 36) | 0.006254868353074983·S + 11.101432337243956 |
| 256 | max(0.0052650·S + 15.2588, 52) | 0.0036083738659016262·S + 15.430866686308178 |
| 512 | max(0.0001734·S + 136.5610, 138) | **完全不是仿射函数**，见差异 2 |

此外，实现施加逐轮*下界*
（`mlthre_lower_bound`，`mlthre_policy.c:48-105`：第 1/2/3 轮分别为 `t0 + c`、`t0 + c - x`、`t0 + c - 2x`，
之后为 `(d_v+1)/2 + c`，c 按级别取 3/5/6，且
x = (t0 - (d_v+1)/2)/3），规范任何位置都没有提及这一规则。

另一个问题是，规范表 2 的 **256 比特行**（`0.005265·S + 15.2588`，下限 52）实际
是 `defs.h:168` 中 `BIKE_SECURITY_192` 块所使用的系数对
（r = 24,659、d_v = 103、t = 199），源码自身将该块标注为“旧中间
参数集”。构建的 256 比特实例为 r = 40,973，其 `VAR_TH_FCT` 是
`max(17.8785 + 0.00402312·S, 69)`（`defs.h:153`）。因此规范的 256 比特阈值行
属于一个与规范自身表 1 的 256 比特行不同的参数集。

### 差异 2：512 比特实例没有规定的阈值，也没有 ML 修正（实际偏离）

- `BIKE_512_TH_A`、`TH_B`、`TH_MIN` 均默认为 `0.0`/`0`（`defs.h:103-123`），
  因此 512 构建中的 `VAR_TH_FCT` 恒为 `max(0, 0)` = 0。规范表 2 的
  512 比特仿射函数在源码中完全缺失。
- 对于 `model_security_level == 7`（512 构建），`mlthre_compute_base_threshold`
  转而进入 `mlthre_dynamic_threshold`（`mlthre_policy.c:21-25`），后者调用
  `threshold.c` 中的 `compute_threshold()`，即 BIKE *较早的概率型*阈值
  （UPC 计数器上的二项分布 PMF，使用 `lgamma`/`exp`）。该规则完全不在规范中。
- `mlthre_select_delta`（`mlthre_policy.c:136-143`）对于级别 7 无条件返回 0，
  除非设置 `BIKE_MLTHRE_512_MODEL_ENABLED`；其默认为 0（`defs.h:69-71`），
  Makefile 未设置它。**因此，核心 ML 阈值特性在构建的
  512 比特实例中不起作用**，该实例使用普通的、非规范的概率型
  阈值译码。

### 差异 3：f_theta 的结构、量化和动作集均不符合规定（实际偏离）

`mlthre_model.c` / `mlthre_model.h`:
- 两个隐藏层，宽度为 32 和 16（`MLTHRE_MODEL_HIDDEN1_DIM 32`、
  `HIDDEN2_DIM 16`），而 §1.4 规定**一个**宽度为 16 的隐藏层。
- 全部权重、偏置、特征均值／标准差和运算均采用 IEEE `float`
  （`mlthre_model.c:1313-1361`）。§1.4 要求使用**量化**模型并通过
  **固定尺寸整数运算**实现；`mlthre_policy.c` 还在解封装内部使用 `double`、
  `ceil`，以及通过 `threshold.c` 使用 `exp`/`lgamma`。拒绝路径中的浮点
  运算也存在常数时间风险，而 §1.3 明确禁止这种风险。
- 一个 13 类共享输出头，其
  `output_labels = {-12,…,-1,0}`（`mlthre_model.c:31-33`），替代了表 4 的三个
  分类动作集（尺寸 8 / 11 / 5）。尤其是
  `D_512 = {-2,-1,0,1,2}` 包含该标签集无法表达的**正**修正，
  而 128/256 级别可能收到低至 -12 的修正，超出其
  规定集合。
- 未实现置信度门控／τ_conf（规范称其为可选，因此属于
  (b)，即允许的省略，但 τ_conf 仍被列为实例的一部分）。

### 差异 4：修正仅用于前两轮迭代（实际偏离）

`mlthre_policy.c:145-148`：`if (state->iteration > 2U) return 0;`。规范 §1.4 步骤 2
要求在**每一轮**译码迭代执行步骤 (d)-(f)。在 `NbIter = 5`
（`defs.h:157/173/188/133`）时，五轮中的三轮以 ΔT_i = 0 运行。

### 差异 5：裁剪边界和 NbIter 未规定（规范歧义）

规范从未给出 T_min、T_max 或迭代次数。实现裁剪
两次，一次在 `mlthre_compute_base_threshold` 内部，另一次在 `decode_ml.c:347-354`，
均裁剪至 `[(d_v+1)/2, d_v]`，并使用 `NbIter = 5`。这些选择有合理依据，
但无法对照文档核验。

### 差异 6：省略 Decaps 步骤 2 的失败处理（轻微，等价）

`kem.c:260` 捕获 `rc = BGF_decoder(...)` 后不再使用它；规范步骤 2 要求
“若译码失败，设置 e' ← (0,0)”。由于译码失败时 e' ≠ e*，`safe_cmp`
仍会强制走 σ 分支，因此行为等价，但没有执行规范要求的显式
清零。此外，b = 1 / b = 0 的选择使用
C `if/else`（`kem.c:281-292`），而不是 §1.3 要求的常数时间选择
（`functionK` 输入不同，代码路径结构相同，因此泄漏较小，但仍是
基于秘密派生比特的分支）。

### 差异 7：库中编译进了写文件遥测路径（观察）

`mlthre_runtime_sampling.c` 打开文件（`fopen`，第 95-96 行），并使用 `fprintf`
写出每轮的解码器状态和错误向量；`decode_ml.c:368,372` 和 `kem.c:186`
在每次封装／解封装时调用它。它在本构建中不起作用：
交付目录中没有 `mlthre_runtime_sampling_init` 的调用方，因此 `g_sampling.enabled`
保持 0；但记录解码器内部状态和明文错误向量的训练数据采集路径
不应出现在生产环境的解封装
例程中。这不是规范偏离；已标记供进一步分诊。

### 未验证的内容

- 除维数和标签数组外，未审计 `mlthre_model.c` 中 1300+ 行权重表。
- 未将 128/256 级别所用的仿射系数追溯到 `model/` 中的任何训练
  产物；是否对应真实训练的基线未知。
- 未重新推导声明的目标 DFR（2^-128 / 2^-256 / 2^-512），也未测量 DFR。
  鉴于差异 1-4，DFR 声明依赖于与规定解码器不同的实现，
  因此规范的 DFR 分析不适用于本
  构建。
- 仅略读规范第 2/3 节（安全归约、侧信道讨论）。
