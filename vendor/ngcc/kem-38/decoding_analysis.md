# UVW-KEM（NICCS 第 1 轮“kem-38”）：不借助解码器预言机的结构性密钥恢复

[English](decoding_analysis-en.md)

> **修正，2026-10-26。** 下文关于“没有公开统计量能将 UVW 公开码与随机码区分开”的结论有误。该结论适用于此处测试的 Schur 平方、缩短、删余和配对统计量，但在缩短后的公开码上进行 2 阶三次 jet 计数，能够在完整尺寸下、使用冻结密钥生成流程产生的公钥区分两者。见 UVW 报告的 kem-38-8。

评估日期为 2026-10-09。脚本与日志位于 `decoding/`
（`uvwlin.py`、`exp1_squares.py`、`exp2_pairs.py`、`exp3_counting.py`、
`exp4_fp_scan.py`、`exp5_dfr.py`、`*.log`）。所有测试密钥均在 Python 中根据
`kem-38/pseudocode.md` 使用自行生成的随机数产生；未编译或运行参考实现。
数字标记为“给定”（stated，来自规范或审计发现）、“计算”（computed，本文计算）
或“引用”（cited，来自文献）。有限尺寸实验需要 Python 和 NumPy；
`exp3_counting.py` 与 `exp4_fp_scan.py` 还需要 `cryptographic_estimators`。
从 `decoding/` 运行脚本；附带日志保留了较大规模实验的输出。

## 1. 设置

UVW128（给定）：q = 433，n = 860，k = 430，k1 = k2 = 215，w = 116，
`Gsk = [[GU, GU], [GV, GW]] D`，GU 和 GW 是随机 215 x 430 矩阵，
`GV = GRS + GW`，其中 GRS 是在 alpha = 1..430 上定义的 [430, 215]
Reed-Solomon 码，D 为秘密单项矩阵，pk 为系统形式。由于 k1 + k2 = n/2，
且 `[GU; GW]` 可逆，公开码可写为图形式（计算）：

    C      = { (a + a Phi,  a) D     : a in F_q^430 },
    C^perp = { (x, -x - x Phi^T) D'  : x in F_q^430 },  D' = (D^-1)^T,

其中 Phi = [GU; GW]^-1 [0; GRS] 的秩为 215，核 U = rowspace(GU)，像为 RS。
因此 C 包含维数为 k1 = 215 的 (u,u)D 子码 T = {(a, a)D : a in U}，
C^perp 包含维数为 n/2 - k2 = 215 的 S = {(x, -x)D' : x in RS^perp}，
其中 RS^perp 是 [430, 215] 广义 RS 码。两者均为带隐藏配对的 (U | U+V)
型码：C 中的配对不变部分为随机码，“V”部分为 RS；C^perp 中的配对反不变
部分为 GRS，“V”部分 U^perp 为随机码。带比值 lambda_i 的 430 对
(i, pi(i)) 构成全部秘密：c_i - lambda_i c_pi(i) 会在已知求值点上暴露
带错误的 RS 码字，随后公开的 GS 列表解码即可完成解密
（kem-38-3 与 kem-38-5 利用的正是这一点）。

## 2. 全局区分器（问题 1）

方法：使用 numpy 做精确模线性代数（float64 矩阵乘法，在 2^53 以下精确）。
当随机码字对的乘积达到秩 n 时，确认 Schur 平方为满维；秘密子码使用穷举
基向量乘积。以 F_433 上的随机 [n, n/2] 码作为对照。

| n（k = n/2） | dim C^2 | dim (C^perp)^2 | dim C * C^perp | hull | T^2（秘密） | S^2（秘密） |
|---|---|---|---|---|---|---|
| 60 | 60 / 60 | 60 / 60 | 59 / 59 | 0 / 0 | 30 (= n/2) | 29 (= n/2 - 1) |
| 100 | 100 / 100 | 100 / 100 | 99 / 99 | 0 / 0 | 50 | 49 |
| 200 | 200 / 200 | 200 / 200 | 199 / 199 | 0 / 0 | 100 | 99 |
| 400 | 400 / 400 | 400 / 400 | 399 / 399 | 0 / 0 | 200 | 199 |
| 860（UVW128 尺寸） | 860 / 860 | 860 / 860 | 859 / 859 | 0 / 0 | 430 | 429 |

表项为“结构码 / 随机码”（计算）。隐藏子码符合预测：S^2 的 GRS 维数为
2k' - 1 = 429，T^2 在 430 个配对类上满维。但这些结构受到掩蔽：在每个尺寸下，
公开平方、原码与对偶码的乘积及 hull 均与随机对照相同。对任意对偶码对，
乘积维数为 859 = n - 1，因为 c * c' 的坐标之和等于 <c, c'> = 0。
D 的对角部分在 C * C^perp 中抵消，只剩置换；该乘积仍表现为一般情形。

缩短与删余（计算，`exp1_*.log`）：在每个尺寸下，对 s 个随机位置操作，
s 从 2 到 k - 6，缩短和删余后的 C 与 C^perp 的（维数，平方维数）均与
随机对照相同，包括 k'(k'+1)/2 < n' 的范围，此时两者恰好均为 k'(k'+1)/2。
在 s 个随机位置缩短会使 S 降至约 215 - s 维，而同维数随机补空间使各乘积
饱和。阳性对照：在 p 个*真实*配对（秘密）上缩短，留下一个 430 - 2p 维码，
其中包含维数为 215 - p 的 (x,-x) 型 GRS 子码。当 p 接近 k2 时，其平方出现
维数不足：n = 400 时，100 对中取 p = 90 得到 174，对照为 210；
n = 200 时，50 对中取 p = 45 得到 49，对照为 55；完整尺寸见下文。
亏损恰好符合 S 子码界 (2(k2-p)-1) + (k2-p)^2 + (k2-p)(k2-p+1)/2。
这需要约 0.93 k2 个正确配对，因此能验证配对，却无法搜索配对。

问题 1 的结论：Schur 平方、乘积、hull、缩短或删余统计量均不能将公开码及其
对偶码与 F_433 上的随机 [860, 430] 码区分开（在 n = 60..860 下计算）。
这符合预期：GRS 分量被同维数随机分量掩蔽（215 对 215）；而 Berger-Loidreau
子码、Wieschebrink 插入列、BBCRS 低秩扰动或 RLCE 少量随机列的随机部分很小，
平方仍有维数亏损（引用：Wieschebrink 2010；Couvreur 等 2014、2015；
Couvreur-Lequesne-Tillich 2019）。过滤攻击（Couvreur-Otmani-Tillich 2014）
要求沿缩短链存在小维数平方；此处每个缩短后的公开码均表现为一般情形。

### 2.1 完整尺寸缩短（n = 860）

C^perp 的（维数，平方维数），结构码与随机对照比较
（计算，`exp1_full.log`）；C 的表现相同。

| 缩短位置 | n' | 结构码 | 随机码 | 一般界 | 结构界 |
|---|---|---|---|---|---|
| 2 个随机位置 | 858 | (428, 858) | (428, 858) | 858 | - |
| 107 个随机位置 | 753 | (323, 753) | (323, 753) | 753 | - |
| 215 个随机位置 | 645 | (215, 645) | (215, 645) | 645 | - |
| 387 个随机位置 | 473 | (43, 473) | (43, 473) | 473 | - |
| 418 个随机位置 | 442 | (12, 78) | (12, 78) | 78 | - |
| 424 个随机位置 | 436 | (6, 21) | (6, 21) | 21 | - |
| 在 2 / 215 / 428 个随机位置删余 | 858 / 645 / 432 | (430, n') | (430, n') | n' | - |
| 172 个真实配对（秘密） | 516 | (86, 516) | (86, 516) | 516 | 516 |
| 193 个真实配对 | 474 | (44, 474) | (44, 474) | 474 | 474 |
| 199 个真实配对 | 462 | (32, 423) | (32, 462) | 462 | 423 |
| 206 个真实配对 | 448 | (18, 143) | (18, 171) | 171 | 143 |

只有在 215 个配对类中至少约 199 个被正确缩短时，结构码平方才出现维数亏损，
亏损量恰好等于 S 子码的预测。

## 3. 直接寻找配对（问题 2）

对坐标 (i, j) 假设比值 lambda，比较“真实配对与真实比值”和“错误配对与
随机比值”的配对测试（计算，`exp2_200.log`、`exp2_860.log`）：

| 测试 | 真实配对 | 错误配对 | n = 860 真实 / 错误 |
|---|---|---|---|
| 在 {i, j} 缩短后的 dim C | k - 2 | k - 2 | 428 / 428 |
| 在 {i, j} 缩短后的 dim C^perp | k - 2 | k - 2 | 428 / 428 |
| 在 {i, j} 删余后的 dim C | k | k | 430 / 430 |
| dim {c in C : c_i = lambda c_j} | k - 1 | k - 1 | 429 / 429 |
| {c in C : c_i = lambda c_j} 的平方 | n | n | 859 / 859 |
| 在 {i, j} 缩短后 C、C^perp 的平方 | n - 2 | n - 2 | 858 / 858 |
| dim C ∩ J_1(C)，J_1 为带缩放的换位 (i j) | k - 1 | k - 1 | 429 / 429 |

每个单对统计量对真实与错误配对都完全相同，且严格如此：(配对，比值) 假设
对应 C 上的一个线性条件 c_i = lambda c_j，总会削去一维。对真实配对，
泛函 c_i - lambda c_j 是该配对隐藏索引处的 RS 求值，并在 T 上为零；
对错误配对则是一般泛函。区分两者意味着看出真实泛函只张成 T 的 215 维
零化子。已知 m 个真实配对再加一个候选时（计算，n = 860，k2 = 215；
n = 200、k2 = 50 时模式相同）：

    m = 1, 2, 107, 213, 214:  rank(known + true) = rank(known + false) = m + 1
    m = 215 = k2:             rank(known + true) = 215, rank(known + false) = 216
    m = 216, 220:             215 against 216

等价地，正确配对满足 dim C ∩ J_m(C) = k - min(m, k2)，否则为 k - m，
其中 J_m 交换 m 个带缩放配对。因此首个信号要求从
C(860, 2)(q - 1) = 1.6 * 10^8 个候选中同时猜对
k2 + 1 = 216 个（配对，比值）三元组（计算），阈值以下没有梯度。
扫描所有单对需约 1.6 * 10^8 次秩计算：numpy 在 n = 200 时每次 0.2 s，
n = 860 且系统有负载时每次 7 s，即约 2^30 秒，而且不会得到任何结果。

码字级统计量也无帮助：对 Q = C^perp 的两个词，乘积测试
dim(s * Q ∩ s' * Q) 对两个 S 码字为 1，对两个随机码字也为 1，
因为 s * s' 显然属于两空间（计算）。低重量对偶码字：C^perp 中的
(x,-x)D' 码字重量为 2 * wt(x)，x 属于 [430, 215] MDS 码，因此重量
不会低于 432（计算，精确 MDS 重量分布）；而 F_433 上的随机
[860, 430] 码在重量 336 处已有约 2^0.5 个码字，重量 430 处约有
2^853 个（计算）。所以结构性对偶码字并非低重量异常值，而是规范模型
计数的普通重量码字。

一旦得到少量结构码字，以下方法确实有效（计算，`exp2_860.log`、
`exp2d_860.log`）：C 的 r 个随机 (u,u)D 码字（或 C^perp 的
(x,-x)D' 码字）的坐标比值向量可以识别配对。在 n = 860 时，r = 2
给出全部 430 个真实配对和 852 个错误候选（433 元域中的比值碰撞）；
r = 3 给出 430 个真实配对和 0 个错误配对，r = 4 也相同
（对偶侧为 428-429 个真实配对，其余被首个码字的零坐标遮蔽）。
三个 (u,u)D 码字即可完整恢复密钥；难点是找到一个，这正是规范估算的
问题（第 4 节）。

问题 2 的结论：在线性代数不变量范围内，没有多项式时间配对测试；
只能从结构码字（3-4 个足够）或 216 个同时正确的猜测恢复配对，
解码器预言机攻击 kem-38-3 与 kem-38-5 是目前已知的实际可行路线。

## 4. 规范的区分模型（问题 3）

规范（给定，第 3.2.1 节）用式 (55) 计算 (u,u)D 码字 E1(t) 和其他
码字 E2(t)，令 P(t) = E1/(E1 + E2)，以 F(t)/P(t) 估算区分器成本，
F 来自 Niebuhr 等的理想化 ISD 界。UVW128 在 t = 410 处最低为
2^403.71，在 t = 336 处寻找任意码字的成本为 2^502.65。

复现（计算，`exp3.log`、`exp4.log`）：t = 430 时 E2/E1 为
2^428.8（规范约为 2^428）；两类码字在 t = 336-338 时首次达到
期望值 1（规范为 336）。CryptographicEstimators 的 q 元 Stern
（该包的 SDFq 仅含 Prange、Lee-Brickell 和 Stern，没有 q 元表示算法）
给出 F(336) = 2^516.2（规范 2^502.6），
min_t F(t)/P(t) = 2^416.9，位于 t = 412
（规范在 t = 410 为 2^403.71）。模型内部一致；13-bit 差异来自估算器
相对于规范下界公式计入的多项式开销。

对模型的评估：

1. 这是适合该结构的通用攻击，也是 Wave 使用的论证
   （引用，Debris-Alazard-Sendrier-Tillich 2019）；在不知道配对时，
   尚无办法使 ISD 偏向配对支持集。
2. 模型未刻画对偶侧 GRS 子码，但这一省略对设计者有利：
   “k1 = n/2 - k2 使 C 与 C^perp 等价”把对偶码的配对反不变部分
   当作随机 [430, 215] 码，首个码字重量为 2 * 169 = 338；
   实际上它是 MDS 码，首个码字重量为 2 * 216 = 432，此处
   P 为 2^-437.5（计算）。在计数模型中，对偶侧暴露程度严格更低。
3. 模型忽略代数区分器；第 2-3 节测试了标准区分器且未发现可用者，
   因而补足了这一缺口，并未与模型矛盾。
4. 模型只估算静态密钥。解码器的信息集步骤同样依赖配对，CD/GD 模型
   没有说明解密行为，而候选方案正是在这里失效
   （kem-38-2、-3、-5，引用）。
5. 找到一个 (u,u)D 码字尚不构成破解，三个才足够（第 3 节）；
   第二、第三个的成本不高于第一个，所以 F/P 仍可作为结构攻击成本。

## 5. 通用消息攻击：2^146.55 与 2^128.36 的差距

审计中的 SDFqEstimator 数值（引用自既有上下文：
Stern 为 2^146.55 / 2^275.95 / 2^533.31 位运算）比规范的
2^128.36 / 2^256.84 / 2^513.22（给定）高 18-20 位。
规范的命题 8 是 Niebuhr 等的公式，描述为“仅考虑必要步骤、忽略
开销与内存访问成本的理想化 ISD 变体”（给定）：该下界只对每个候选
计入 K_q = 2w，而不计每轮高斯消元
（此处约 2^30 位运算，根据估算器在大 t 处的下限计算）或列表处理；
估算器则按位运算计入完整 Stern 迭代。n^2 量级的多项式因子
（n = 860 时为 2^19.4）恰好对应下界指数与位运算计数的差距，
两者的指数项一致。该差距并未削弱消息安全声明；它意味着 2^128.36
是下限而非攻击成本，估算器数值才可与其他提交比较。没有给出 q 元
BJMM/表示算法数值：包中没有这种算法，而且表示收益随 q 增大而缩小
（引用，Peters 2010；Niebuhr 等 2017）。

## 6. 与 Wave 和 GRS 文献比较；设计含义（问题 4）

Wave（引用）使用 F_3 上经置换的 (U | U+V) 码，U、V 均随机；
其结构安全性使用相同的 (u,u)/(0,v) 计数，解码器输出（签名）则通过
有证明的拒绝采样消除密钥依赖。UVW 保留计数论证，同时令 V - W
为公开 RS 码以实现高效解码。第 2-3 节表明静态代数结构被充分掩蔽：
215 个随机维度使每个乘积饱和。因此针对 Niederreiter-GRS
（Sidelnikov-Shestakov 1992）、Berger-Loidreau 子码
（Wieschebrink 2010）、Wieschebrink 和 BBCRS 掩蔽
（Couvreur 等 2014、2015）、短 RLCE 密钥
（Couvreur-Lequesne-Tillich 2019）的攻击均不适用；它们都要求
随机部分为低秩或少量列。

代价出现在解码器中。为使用 RS 码，解密器沿隐藏配对形成 c11 - c12，
会抵消落在某配对两坐标上且满足隐藏比值的错误。这些位置在 ebar 中不可见，
进入“无错误”集合 I；只要 I1 含一个此类位置，就会破坏 r1 的信息集求解。
精确模型（计算，`exp5_dfr.py`、`exp5.log`）：重量 116 的错误平均覆盖
7.77 个隐藏配对的两坐标，每对以 1/(q - 1) 概率抵消，
P(c >= 1 cancelled) = 2^-5.8；对 I 中大小为 215 的随机 I1 命中
c 个抵消位置之一的概率求和，每次尝试失败率为 0.011877，
与规范的 1 - 0.988123（给定，定理 2）一致到六位。
实现设置 1,000 次尝试上限后，同一模型给出最终失败率 2^-43.32，
与 kem-38-5 的精确值 2^-43.317（引用）相符；c = 5 贡献
2^-43.5，c = 4 和 c = 6 各约贡献 2^-47.7。因此每次尝试和最终
DFR 有同一原因：信息集步骤无法感知隐藏配对上抵消的错误。
每次尝试以约 0.34^c 的概率成功，因此规范的无界循环耗时随 c 指数
增长（kem-38-2/-3 的计时预言机），而上限使 c >= 5 变为可见失败
（kem-38-5）。两者均无法隐藏 c，而 c 依赖秘密配对和攻击者选择的
错误。Wave 没有这种依赖秘密的失败。

kem-38-5 的设计含义：对带显式拒绝的 CCA KEM，整体 DFR 为 2^-43
不可忽略（FO 界包含 q_dec * delta，引用 HHK 2017；格和码 KEM
通常以 2^-128 或更低为目标）；且这些失败依赖密钥，每次约泄露五个
配对，1,000 次失败即可得到完整配对（引用，kem-38-5）。
提高上限只是在失败与时间间交换。与配对无关的解码器必须定位抵消
位置，即解码随机 U 分量，而这正是构造依赖的困难问题；
如果也让 U 可解码，就会恢复第 2-3 节显示目前已被掩蔽的代数结构。
该构造能抵抗本文考虑的结构攻击，却因同一原因无法使用此解码器
安全地构成 CCA KEM。

## 7. 状态

不借助解码器的结构性密钥恢复：已完成 n = 60..860 下 Schur 平方、
乘积、hull、缩短、删余、单对与多对线性测试及低重量统计量的检查
（计算）；剩余成本为寻找 (u,u)D 的 ISD，
2^416.9（计算，Stern），对应规范的 2^403.71（给定）。
暴露面是解码器（kem-38-2/-3/-5）。

## 参考文献

- 文献：NICCS round-1 archive UVW-KEM.zip: https://www.niccs.org.cn/niccs/Proposal/Public-Key%20Cryptographic%20Algorithms/Round%201%20candidates/UVW-KEM.zip
- 文献：审计记录： [公开 UVW-KEM 报告](https://ngcc.dev/reports/kem-38.html) and [测试框架伪代码](https://github.com/ngcc-dev/ngcc-harness/blob/main/kem-38/pseudocode.md).
- 文献：kem-38-3, Xie and Liu (openHiTLS), PKC Forum: https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/A6PUI23BHC7YNE5UQ3SMRO33GDBWCF2P/ and follow-up https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/XLK4PVBFDFWXQA4QXKNBPNQRKKITR5OW/
- 文献：kem-38-5/6, Xiong and Wang, PKC Forum: https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/N2M32DODRHH53N6CQRXVSY3J77PZEWEK/
- 文献：T. Debris-Alazard, N. Sendrier, J.-P. Tillich, "Wave: A New Family of Trapdoor One-Way Preimage Sampleable Functions Based on Codes", ASIACRYPT 2019. https://eprint.iacr.org/2018/996
- 文献：V. M. Sidelnikov, S. O. Shestakov, "On insecurity of cryptosystems based on generalized Reed-Solomon codes", Discrete Math. Appl. 2(4), 1992. https://doi.org/10.1515/dma.1992.2.4.439
- 文献：T. P. Berger, P. Loidreau, "How to mask the structure of codes for a cryptographic use", Des. Codes Cryptogr. 35, 2005. https://doi.org/10.1007/s10623-003-6151-2
- 文献：C. Wieschebrink, "Cryptanalysis of the Niederreiter Public Key Scheme Based on GRS Subcodes", PQCrypto 2010. https://doi.org/10.1007/978-3-642-12929-2_5
- 文献：A. Couvreur, P. Gaborit, V. Gauthier-Umaña, A. Otmani, J.-P. Tillich, "Distinguisher-based attacks on public-key cryptosystems using Reed-Solomon codes", Des. Codes Cryptogr. 73, 2014. https://arxiv.org/abs/1307.6458
- 文献：A. Couvreur, A. Otmani, J.-P. Tillich, V. Gauthier-Umaña, "A Polynomial-Time Attack on the BBCRS Scheme", PKC 2015. https://arxiv.org/abs/1501.03736
- 文献：M. Baldi, M. Bianchi, F. Chiaraluce, J. Rosenthal, D. Schipani, "Enhanced public key security for the McEliece cryptosystem", J. Cryptology 29, 2016. https://arxiv.org/abs/1108.2462
- 文献：A. Couvreur, A. Otmani, J.-P. Tillich, "Polynomial Time Attack on Wild McEliece over Quadratic Extensions", EUROCRYPT 2014 / IEEE Trans. IT 63(1), 2017. https://arxiv.org/abs/1402.3264
- 文献：A. Couvreur, M. Lequesne, J.-P. Tillich, "Recovering short secret keys of RLCE in polynomial time", PQCrypto 2019. https://arxiv.org/abs/1805.11489
- 文献：Y. Wang, "Quantum resistant random linear code based public key encryption scheme RLCE", ISIT 2016. https://eprint.iacr.org/2015/298
- 文献：C. Peters, "Information-Set Decoding for Linear Codes over F_q", PQCrypto 2010. https://eprint.iacr.org/2009/589
- 文献：R. Niebuhr, E. Persichetti, P.-L. Cayrel, S. Bulygin, J. Buchmann, "On lower bounds for information set decoding over F_q and on the effect of partial knowledge", Int. J. Inf. Coding Theory 4(1), 2017. https://doi.org/10.1504/IJICOT.2017.081458
- 文献：A. Esser, J. Verbel, F. Zweydinger, E. Bellini, "CryptographicEstimators: a Software Library for Cryptographic Hardness Estimation", 2023. https://eprint.iacr.org/2023/589 and https://github.com/Crypto-TII/CryptographicEstimators
- 文献：D. Hofheinz, K. Hövelmanns, E. Kiltz, "A Modular Analysis of the Fujisaki-Okamoto Transformation", TCC 2017. https://eprint.iacr.org/2017/604
