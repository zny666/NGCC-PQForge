# UVW 签名（NICCS 第 1 轮“sign-32”）：从解码角度进行设计层面的评估

[English](decoding_analysis-en.md)

日期：2026-10-09。范围：UVW 这一 Wave 型三元哈希后签名方案的设计安全，
使用我们自己的有限尺寸成本公式评估。已有审计的四项实现发现
（sign-32-1 接受所有输入的验证器、sign-32-2 全零输入崩溃、
sign-32-3 配对相关签名、sign-32-4 DRBG 重置）仅作引用，不重新推导。
本轮规则下未编译或执行提交压缩包中的任何内容，未运行 Feussner 的包，
小尺寸实验使用自有生成器。每个数字标为“给定”（stated，来自规范或审计）、
“引用”（cited，来自论文）或“计算”（computed，来自自有脚本
`decoding/{cost.py,keyatk.py,toy.py}`，输出在 `decoding/out_*.txt`）。
`cost.py` 与 `keyatk.py` 使用 Python 标准库；`toy.py` 需要 NumPy。
更大规模估算器运行结果记录在输出文件中。

## 0. 参数

UVW128/256/512 的 (q, n, k, k1, k2, w) 分别为
(3, 9700, 4850, 3250, 1600, 8633)、(3, 19200, 9600, 6433, 3167, 17088)、
(3, 39000, 19500, 13066, 6434, 34710)（给定，规范表 1）。
三者均为 R = 1/2、W = w/n = 0.8900（计算）。规范声明经典 Msg/Key
安全性为 133.7/304.5、257.7/603.1、517.4/1226.1 位（给定，表 2），
同一文档第 1.6 节却称“经典安全强度为 160、256、512 位”（给定）：
Level 1 的标题声明比其自身表 2 的伪造数值高 26 位。
重量 w 的解的期望数量为 2^8626、2^17080、2^34699（计算）：
UVW 伪造位于极端多解区间。

## 1. 伪造（消息攻击）

### 1.1 规范评估的内容

第 3.3.2 节引用 Loyer 定理 7（引用，ePrint 2023/1263）：

    T_msg = max{ (3^l / 2^{(k+l)/2^{a-1}})^{1/(a-2)} ,  3^{n-k-l} / (2^{w-p} C(n-k-l, w-p)) }

第一项为 Bricout-Chailloux-Debris-Alazard-Lequesne 平滑 Wagner 算法的
列表大小 2^lambda（BCDL19 命题 4，引用：
lambda = l log2(3)/(a-2) - (k+l)/((a-2) 2^{a-1})，
对满足 3^{l/(a-1)} < 2^{(k+l)/2^{a-1}} 的最大整数 a 有效，a >= 3）；
第二项为 BCDL19 命题 2 中取 p = k+l 的 1/P_{p,l}
（所有信息集坐标均非零）。Loyer 自己的版本有 2^a - 1 个搜索叶子，
因为其中一个叶子保存 DOOM 校验子；规范使用不含 DOOM 的指数 2^{a-1}。
两者均忽略多项式因子。

### 1.2 我们的有限尺寸评估（计算，cost.py）

所有成本均为 log2，对整数 a、l 优化；始终取 p = k+l。

| 模型 | UVW128 | UVW256 | UVW512 | Wave I | Wave III | Wave V |
|---|---|---|---|---|---|---|
| 按原文写出的规范公式，整数 a（BCDL19 约束） | 132.7 (a=6,l=439) | 258.9 (6,859) | 521.6 (6,1734) | 133.7 | 198.6 | 263.4 |
| 同上，使用 Loyer 的 2^a-1 个 DOOM 叶子 | 132.5 | 258.5 | 520.6 | 133.5 | 198.3 | 263.0 |
| Sendrier 2023 式 (12)，实数 a，GBA-DOOM | 131.5 (a=5.37) | 256.5 | 516.8 | 132.7 | 197.2 | 261.7 |
| 同上，不含 DOOM | 131.9 | 257.2 | 518.2 | 133.2 | 197.9 | 262.7 |
| BCDL19 定理 1，普通 Wagner，不平滑 | 135.1 (a=5) | 263.9 | 532.0 | 134.7 | 200.0 | 265.0 |
| Narisada 等 2026 定理 1 树模型，在分裂/表示模式中取最优 | 133.5（全部分裂，a=6） | 260.8 (a=6) | 526.7 (a=6) | 135.7 | 199.5 | 264.6 |
| Narisada 等 2026 命题 5 位成本（全部分裂，对数内存因子） | 157.4（a=6，内存 2^146 位） | 287.8 | 554.3 | 158.3 | 225.7 | 292.3 |
| 规范表 2（给定） | 133.7 | 257.7 | 517.4 | - | - | - |
| Narisada 表 2（引用） | - | - | - | 158 | 226 | 290 |
| Loyer 表 1 平滑 Wagner（引用） | - | - | - | 129 | 194 | 258 |

校准：我们的命题 5 实现对 Wave I/III/V 得到 158.3/225.7/292.3，
复现 Narisada 的 158/226/290；按原文写出的规范公式复现其表 2 三个值，
差距为 -1.0、+1.2、+4.2 位。因此规范数值对应 a = 6、l 约 0.045 n、
p = k+l 的平滑 Wagner（BCDL19/Loyer）有限尺寸公式，未计多项式因子，
未计 DOOM 叶子；剩余差异来自网格与舍入。

表示：在 q = 3 时，Narisada 框架归结为移位二元向量，没有非零重叠表示
（alpha-bar = 0），因此“rep”层为 MMT 型单侧分裂。我们对最高 a = 7
的全部 2^(a-1) 模式优化，对每组参数均选择全部分裂；
BCDL19 第 4.5 节对 R = 0.5 也给出相同结论
（“使用表示得到的收益相对较小”），Narisada 的优化器对 Wave 点选择
全部分裂 a = 6（引用）。在最困难实例上获胜的深度 2/3 表示树
（BCDL19 第 6 节，指数 0.247；Narisada 全部表示 a = 3，0.243）
在这里落败。a = 5-6 时 DOOM 的收益不到一位
（表第 3-4 行；Sendrier 2023 和 Narisada 脚注也一致，引用）。

### 1.3 为什么 133.7 低于 0.0151 n

0.0151 n = 146.5 / 289.9 / 588.9 位（计算），是 Wave 在
W = 0.894 点的指数（Narisada 表 1，在 (3, 0.500, 0.894) 处
tau = 0.0151，引用；Sendrier 表在 W = 0.89412 处 c = 0.0150016，引用）。
R = 1/2 时伪造指数随 W 增大而增加，直到 W = 1
（BCDL19 图 8，引用；Sendrier 表在 W = 0.89193 处 c = 0.01399，
W = 0.89665 处 c = 0.01622，引用）。UVW 采用 W = 0.8900，
低于 Wave 的所有候选点；相同 GBA-DOOM 模型在这里给出
0.01356 / 0.01336 / 0.01325（计算，有限 n 评估；
Wave I 的有限 n 值为 0.01548，对应 Sendrier 渐近值 0.01500，
差异来自二项式多项式因子）。所以声明数值与 UVW 自身 W 对应的渐近
模型一致；0.0151 数值不适用于 W = 0.89。UVW128（n = 9700）
与 Wave I（n = 8576）的伪造成本最终相差不到一位：
UVW 以增加 13% 长度补偿较低重量。

### 1.4 伪造结论

在规范自身成本模型中，通用伪造达到所声明的表 2 等级
（三组均相差 1-4 位）。在带对数内存成本的门/位计数模型
（Narisada 命题 5）中，比表 2 高约 24-33 位，为 157 / 288 / 554。
对于第 1.6 节标题中的“160 位经典安全”，即使在较宽裕的位模型中，
UVW128 仍差 2.6 位，在规范自身模型中差 27 位；
UVW256/512 仅在位模型中超过 256/512。已知方法均未低于表 2 值：
普通 Wagner、平滑 Wagner、表示树和 DOOM 的结果彼此相差不超过
2 位。a = 6 树的 2^146 位内存是这些数值通常附带的限制。

## 2. 密钥恢复与区分

### 2.1 陷门（规范第 2.2.1 节，算法 4-7）

秘密为 H_X、H_Y in F3^{(m-k1) x m}，H_Z in F3^{(m-k2) x m}，
m = n/2，以及单项矩阵 D（置换乘以取值 {1,2} 的对角矩阵）。
H_sk = [[H_X, H_Y], [-H_Z, H_Z]] D；
公钥为 H_sk 的系统形式 (I | R)（给定）。
将 D 变换前的码字写为 (y1, y2)，有 H_Z (y2 - y1) = 0、
(H_X + H_Y) y1 = -H_Y (y2 - y1)，所以码为

    C = { (u + v_z, u + v_z + z) D : u in U = ker(H_X + H_Y) (dim k1), z in Z = ker H_Z (dim k2) }

其中 v_z 为固定线性提升（计算推导）。这是 Wave 的广义 (U | U+V) 码
{(a*u + b*v, c*u + d*v)}（DST19 命题 1，引用），U 部分只受单项矩阵
(a_i, c_i) = (d_pi(i), d_pi(i+m)) 缩放，V 部分则替换为来自一个
k2 维空间的两个不同向量 (v_z, v_z + z)；名称中的“W”为 V + Z。
规范第 2.2.2 节说明 Wave 是 D = diag(c) + I、H_Z = H_V、
H_Y = -b*H_U、H_X = (c+b)*H_U 的特例（给定）。推论：
(i) 码包含配对子码 {(u, u) D}，维数 k1，重量 t 的码字数为
N_(u,u)(t) = C(m, t/2) 2^{t/2} / 3^{m-k1}
（规范命题 6，给定；与 Wave 的 U 型计数相同，引用）；
(ii) 对偶码包含配对子码 {(-h, h) D : h in rowspace H_Z}，
维数 m - k2 = k1，因为 k = m；(iii) V 型码字 (v_z, v_z + z)
没有配对，所以 UVW 的低重量异常比 Wave 的 V 型码字更少。

解码：Dec_Z 通过一个 Prange 步骤求解 e2 H_Z^T = s2，
信息集含 t ~ D2 个非零坐标（代码中 D2 在 [0, k2] 上均匀分布；
规范未固定它，pseudocode.md 中给定）。Dec_XY 取 H_X + H_Y 的
大小为 k1 的信息集 I，强制每个 i in I 上 e1(i) != 0 且
e1(i) + e2(i) != 0（在 F3 上意味着只要 e2(i) != 0，
就有 e1(i) = e2(i)），线性求解其余部分，并重复直到
|(e1, e1+e2)| 恰等于 w（给定，算法 5）。
预期输出重量为 2k1 + (2/3)(n - 2k1)（给定），因此
k1 = (3/2) w - n + g，其中 g 为间隙；UVW128 的 g = 0.5，
即 Wave 的“零间隙”设置（计算；Sendrier 2023 第 4.3 节称
g = 0 “需要额外的启发式假设”，引用）。所以规范图 9 展示的
k1/k = 0.67 并非可自由选择的安全余量，而是由 W = 0.89、g = 0 强制决定。

### 2.2 密钥恢复成本

规范：Loyer 定理 5 / Sendrier 的 U 型搜索
（用 Dumer ISD 搜索 N_(u,u)(t) 个配对码字之一，对 t 优化），
为 304.5 / 603.1 / 1226.1 位（给定）。
我们的 Dumer 模型迭代成本为 max(L, L^2/3^l)，
L = C((k+l)/2, p/2) 2^{p/2}，每轮成功率为
N_U(t) C(k+l,p) C(n-k-l,t-p) / C(n,t)，对 t、p、l 优化
（计算，keyatk.py）：308.2（t = 0.210 n，p = 72，l = 192）、
608.7、1288（达到 p 网格边界，为上界），Wave I 为 146.1，
对应 Loyer/Sendrier 使用 MMT 的 138（引用）。
最优 t/n = 0.21 符合 Sendrier 的备注（0.209，引用），
远高于首个 (u,u) 码字出现时的重量 t0 = 0.089 n（计算）和
公开码的 Gilbert-Varshamov 距离 0.160 n（计算）。
因为 k = n/2，码与对偶码成本相同。Loyer 备注 2 指出 Wagner
在这里不胜过 Dumer（引用）。CryptographicEstimators 的 SDFq
不能刻画结构性多重性，且拒绝 w > n-k，因此仅用作唯一解检查点：
在 (9700, 4850, 862) 处 Stern 为 913 位（计算），
与迭代模型的指数一致。密钥恢复指数约为伪造的 2.3x：
参数受伪造限制；规范图 9 的 k1/k = 0.696 交点是
Sendrier 对 Wave 的平衡点（R = 1/2 时 kU/k = 0.692，引用），
UVW 刻意未采用该点。

### 2.3 低成本结构不变量（小尺寸实验，计算，toy.py）

使用自有 numpy 代码依照算法 6 生成密钥（随机 H_X、H_Y、H_Z，
随机单项矩阵 D），与随机 F3 码比较，每类三个密钥：

| n, k, k1, k2 | hull 维数 UVW / 随机 | C 与 C^perp 的 Schur 平方 | 缩短码平方 |
|---|---|---|---|
| 48, 24, 16, 8 | 0,0,0 / 1,0,1 | 两者均为 48（满维） | 两者均等于 min(n-s, k'(k'+1)/2) |
| 80, 40, 27, 13 | 0,0,2 / 0,0,0 | 两者均为 80（满维） | 相同 |
| 120, 60, 40, 20 | 0,0,1 / 0,1,2 | 两者均为 120（满维） | 相同 |

没有不变量能区分两类码，符合 DST19 关于非平凡 a、b、c、d
（此处为单项矩阵）消除 hull 攻击的论证（引用）。
在 n = 20、k = 10、k1 = 7、k2 = 3 下穷举重量分布，
确实显示命题 6 的尾部：重量 4 的数量为 8、4、10（UVW），
对照为 4、2、0（随机），预测 (u,u) 额外数量为 6.7；
重量 20 的数量为 50、50、44，对照为 24、22、18，
预测为 17.8 + 37.9 = 55.7（计算）。
配对子码确实存在，但在 UVW 尺寸下，只能通过上述 300+ 位 ISD 触及。

### 2.4 推广是否削弱了安全性？

从结构上看没有：它属于 Wave 家族，使用单项矩阵替代四个系数向量，
码与对偶码含相同的 k1 维配对子码，V 部分结构更弱。
弱点来自参数和分布：g = 0（第 2.1 节），以及采样器（第 3 节）。

## 3. 签名分布泄漏（sign-32-3）

机制（审计 report.md 和 Feussner 说明，引用）：签名给出 e 的最后
k 个坐标，完整 e 通过 e' = H(m,r) - e R^T 重算。
D 变换前，e = (e1, e1 + e2)；对新信息集 I 的每个 i
（|I| = k1 = 3250），隐藏配对两成员均非零，
e2(i) = 0 时比值为 +1，否则为 -1。固定 D 在密钥整个生命周期内
保留相同的 4850 个配对及相对缩放。
我们的启发式配对统计（计算）：P(e2 coordinate = 0) = 0.388；
真实配对 P(both nonzero) = 0.823，而重量 0.89 向量随机配对为 0.792；
P(opposite | both nonzero) = 0.58，对照为 0.50，差别受固定缩放
d_i d_j 影响。300 个签名下，Barreto-Persichetti 型统计量
|#opposite - #equal| 在 4.7e7 个候选配对中给每个真实配对约
2.5 sigma 信号；Feussner 的似然评分加互为最近邻过滤得到
4,074 个候选，其中 3,992 个为真实配对。只需 1,600 个即可张成
配对和子空间 S(F3^1600 x 0)，将 9,700 个公开列对此取商，
即可精确恢复全部 4,850 个配对和缩放（引用）；
200 个签名未通过公开取商证书（引用）。
随后等价密钥 [[H~_X, H~_Y], [-H~_Z, H~_Z]]
可运行规范自身的解码器（引用）。

这是设计缺陷。规范算法 5 第 3 步要求强制配对条件
|x_I| = |(x + e2)_I| = k1，只按总重量拒绝；
第 10 页称这使输出“与纯随机大重量向量无法区分 [10]”，这一声明错误：
总重量不能控制配对统计。Wave 初稿恰有同一问题，
Barreto-Persichetti（ePrint 2018/1111）使用上述统计从几百个签名
恢复密钥；Wave 最终设计增加对 (|e_V|, m1(e)) 的二维拒绝采样，
其中 m1(e) 统计恰有一个非零成员的配对 (i, i+n/2)，并证明统计
距离界（DST19 第 5.1-5.3 节，命题 4-6、定理 1，以及第 8.4 节：
25,000 个正确采样的签名抵抗了攻击；引用）。
UVW 规范没有对应机制：第 3.2.3 节分析的是球面上已均匀分布向量
的校验子，而非解码器输出（Feussner 第 8 节，引用；我们的阅读一致）；
D2 未指定，参考代码遵循规范（均匀 D2，仅按重量拒绝；
审计 pseudocode.md，给定）。修复需要 Wave 型精心调节的
t = |e2| 分布和基于配对统计的拒绝采样，代价是拒绝率；
按 Sendrier 的分析还需 g > 0，即修改参数，无法仅靠代码补丁完成。
UVW256/512 使用相同采样器（给定）；目前仅对 UVW128 做了攻击演示（引用）。

## 4. 与我们的解码工作的关系

我们的三元目标是 decodingchallenge.org 的 LW3SD：
R = log3(2) = 0.36907、w = floor(0.99 n)、n = 250
（挑战页面给定），位于唯一解角落；BCDL19
（第 6 节，0.247）与 Narisada（全部表示 a = 3，0.243）
将最难三元实例置于此处。纪录达到 n = 240
（Narisada 等，“Wagner 算法的一个变体”，2025-10-22，
此前 Esser-May-Zweydinger 的 MMT 变体达到 n = 200；
引用自名人堂）。UVW 伪造位于相反角落：2^8626 个解，
全部分裂 Wagner，a = 5-6，列表大小 2^133，
表示和 DOOM 收益不到两位。纪录算法及其常数无法说明 UVW 成本；
纪录验证的是 R = 0.37、W = 0.99 下的表示树，
而非 R = 0.5、W = 0.89 下的深度 6 合并树。
具体实现可以校准规范忽略多项式因子的 133 与位成本 157 之间的
24 位差距：深度 5/6 三元 Wagner 树每元素合并与内存成本，
在 n = 1500-2500 处可测，预测成本为
2^{0.0135 n + c} = 2^30-2^45（计算，外推）。
只有 UVW 完成采样器重新设计后，这种校准才有用；
在当前提交中，sign-32-1 与 sign-32-3 使伪造成本失去意义。

## 5. 总结

1. 通用伪造：132.7/258.9/521.6（我们对规范公式的评估），
   对应声明 133.7/257.7/517.4，达到声明值。位成本模型为 157/288/554。
   在本文评估的模型中，UVW128 未达到自身 160 位标题声明，
   但超过 NGCC 的 128 位目标；这一差异不作为审计发现。
2. 0.0151 n 指数属于 W = 0.894；在 UVW 的 W = 0.890 下，
   模型给出 0.0133-0.0136 n，规范数值反映的正是这一点。
3. 密钥恢复：308/609/1288 位（Dumer，t = 0.21 n），
   对应声明 304.5/603.1/1226.1；小尺寸下没有低成本 hull/平方区分器。
4. (U+V, U+W) 是带单项矩阵的 Wave 结构；
   k1/k = 0.67 是零间隙设置，并非安全余量。
5. sign-32-3 是设计缺陷：Wave 在 2018 年用拒绝采样修复的
   Barreto-Persichetti 泄漏被算法 5 第 3 步重新引入。

## 参考文献

- 文献：UVW Signature Scheme, NICCS round-1 submission archive (spec PDF sign-32-spec.pdf): https://www.niccs.org.cn/niccs/Proposal/Public-Key%20Cryptographic%20Algorithms/Round%201%20candidates/UVW%20signature.zip
- 文献：审计记录： [公开 UVW-Sign 报告](https://ngcc.dev/reports/sign-32.html) and [测试框架伪代码](https://github.com/ngcc-dev/ngcc-harness/blob/main/sign-32/pseudocode.md).
- 文献：M. Feussner, "Pairwise Signature Leakage in UVW-128", PKC Forum post 2026-09-27: https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/SDUWEI2UT7BAEIDNVKTSMJF3YYJXUDFQ/ ; note: https://github.com/martinfeussner/NGCC-Signature-Audit/blob/91f2ddf0590a24ad39afc2ce2ee4f2627ec54726/UVW/UVW_Attack_Description.pdf
- 文献：R. Bricout, A. Chailloux, T. Debris-Alazard, M. Lequesne, "Ternary Syndrome Decoding with Large Weight", SAC 2019: https://eprint.iacr.org/2019/304
- 文献：S. Narisada, H. Okada, Y. Aikawa, K. Fukushima, "A Generalized ISD Framework for Large-Weight Syndrome Decoding", 2026: https://eprint.iacr.org/2026/1947
- 文献：J. Loyer, "Quantum security analysis of Wave", IACR CiC: https://eprint.iacr.org/2023/1263
- 文献：N. Sendrier, "Wave Parameter Selection", PQCrypto 2023: https://eprint.iacr.org/2023/588
- 文献：T. Debris-Alazard, N. Sendrier, J.-P. Tillich, "Wave: A New Family of Trapdoor One-Way Preimage Sampleable Functions Based on Codes", ASIACRYPT 2019: https://eprint.iacr.org/2018/996 (text used: https://arxiv.org/abs/1810.07554)
- 文献：P. S. L. M. Barreto, E. Persichetti, "Cryptanalysis of the Wave Signature Scheme", 2018: https://eprint.iacr.org/2018/1111
- 文献：N. Sendrier, "Decoding One Out of Many", PQCrypto 2011: https://eprint.iacr.org/2011/367
- 文献：Wave NIST submission and documentation: https://wave-sign.org/
- 文献：Decoding challenge, Large Weight Ternary Syndrome Decoding: https://decodingchallenge.org/large-weight
- 文献：CryptographicEstimators (SDFq, low weight only): https://github.com/Crypto-TII/CryptographicEstimators
