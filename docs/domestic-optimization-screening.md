# 国内团队候选的优化筛选

本次已发布 NEV-AKE、PolarLAC、CreTAKE、Chinith、GreatWall、TRINE、QIMEN-PIKE 和 QingLuan 的优化成果；额外 API、ABI、KAT 验证按用户要求停止，Chinith Karatsuba 与 TRINE 仅做最终构建与加载检查。

筛选以作者公开机构信息或提交源码的作者版权头为依据。机构归属只用于识别国内团队，不推断个人国籍；官网作者名单和源码版权头属于一手单来源证据，尚未逐人交叉核验。CreTAKE 目前仅核实了嵌入组件的国内作者信息，协议提交作者保留待核验状态。

以下数据来自本仓库当前采用的 Apple M4 Pro/AArch64 单线程性能表 <a href="#source-1">[1]</a>。耗时是各参数完整流程均值范围；签名为 keygen + sign + verify，KEM 为 keygen + encaps + decaps，KEX 只取 complete_protocol。参数安全级别和协议结构不同，绝对耗时用于安排工作，不能直接评价算法优劣。

| 优先级 | 算法 / ID | 参数数 | 当前完整流程均值 µs | 相对历史参考均值倍数 | 优化切入点 |
|---|---|---:|---:|---:|---|
| 已推进 | NEV / kem-25 | 12 | 19.04–116.45 | 0.91–1.69× | 已采用八路 NEON 正逆 NTT和按参数选择的四路精确 Karatsuba；继续检查组合成本。 |
| 已推进 | ZEN / kem-41 | 3 | 28.88–136.19 | 1.50–1.72× | 已推进算术优化；后续检查求逆及完整 KEM 的剩余成本。 |
| 已推进 | BiT / sign-02 | 3 | 180.70–871.34 | 1.03–1.07× | 已推进 NTT 和签名热点优化；后续按相同种子检查拒绝分支、矩阵与打包。 |
| 当前首位 | NEV-AKE / kex-07 | 9 | 85.14–409.38 | 1.00–1.76× | 已采用八路 NEON 正逆 NTT；继续检查其自身多项式语义、乘法及求逆。 |
| 中 | Aigis-Sig+ / sign-01 | 3 | 302.45–1916.79 | 1.48–2.06× | 保留 Sig2/Sig3 的四路 SM3 转置，本批进一步采用 Sig3 的稀疏累加循环展开。采样和 NTT 融合尝试未取得稳定完整流程收益。 |
| 中 | Aigis-Enc+ / kem-01 | 3 | 92.36–271.81 | 1.49–1.92× | 本批采用八路 NEON 正逆 NTT，保持精确有符号整数语义。后续检查基乘、采样和打包。 |
| 中 | PolarLAC / kem-30 | 5 | 43.52–186.38 | 1.47–2.58× | 已有全 NTT 与点乘覆盖；优先检查采样、编码和打包。本仓库参考实现存在作者 KAT 不匹配，需单独处理。 |
| 后续 | CreTAKE / kex-03 | 25 | 145.73–2370.13 | 1.22–2.34× | 协议层主要替换辅助哈希；先将底层组件的新算术覆盖接入，再完整验证 25 组协议。 |

历史参考倍数由参考表各操作均值与当前最终表均值计算，参考与采用数据采集批次不同；本批采用依据使用同输入、同参数的独立配对测量。采样未固定频率、温度或绑核。

Aigis-Sig+ 的 Sig2/Sig3 四路 SM3 转置继续采用，该改动采用时端到端均值下降 9.11%/5.37%，中位数下降 5.81%/5.14%。本批 Sig3 的稀疏累加循环展开在独立最终轮中使均值进一步下降 4.21%、中位数下降 3.61%；组件降低约 29%–35%。各轮收益不能相加。最终表直接覆盖 Sig3 对应统计，每侧 30 组种子各测三轮。完整作者 KAT、46 个 API/RNG 用例、整数模型、页边界、部分重叠输入、ABI、独立构建与实际主树编译依赖通过，见 [优化说明与采用证据](../benchmarks/ngcc-opt-aarch64/evidence/sign-01/README.md)。

Aigis-Enc+ 的正逆 NTT 组件分别降低约 64%–65% 和 57%–59%。同进程按种子交替测量确认 Enc1/Enc2/Enc3 完整 KEM 均值下降 4.28%/5.52%/5.05%，中位数下降 3.11%/5.71%/6.52%。每侧预热 64 次，最终采用 30 组种子各测三轮的 90 次结果。整数模型、页边界、完整作者 KAT、46 个 API/RNG 用例、ABI、独立构建与实际主树编译依赖全部通过，见 [优化说明与采用证据](../benchmarks/ngcc-opt-aarch64/evidence/kem-01/README.md)。

作者与机构核验依据：

- **NEV**：State Key Laboratory of Cryptology（北京）、武大、上海交大等；作者官网明确列出国内机构 <a href="#source-2">[2]</a>。
- **ZEN**：Yu Zhang；中科院信工所、国科大；提交源码版权头明确 <a href="#source-3">[3]</a>。
- **BiT**：Hang Zhang；中科院信工所、国科大；提交源码版权头明确 <a href="#source-4">[4]</a>。
- **NEV-AKE**：State Key Laboratory of Cryptology（北京）、武大、上海交大等；作者官网明确列出国内机构 <a href="#source-5">[5]</a>。
- **Aigis-Sig+**：State Key Laboratory of Cryptology（北京）、上海交大等；作者官网 <a href="#source-6">[6]</a>。
- **Aigis-Enc+**：State Key Laboratory of Cryptology（北京）、上海交大等；作者官网 <a href="#source-7">[7]</a>。
- **PolarLAC**：Ying Liu、Yu Zhang、Ziyao Liu；中科院信工所、国科大；提交源码版权头明确 <a href="#source-8">[8]</a>。
- **CreTAKE**：嵌入的 BiT/ZEN/PolarLAC 组件有国内机构版权头；协议提交作者尚待独立核验 <a href="#source-9">[9]</a>。

验证顺序：

1. NEV：按模数与 NTT 规模固定算术输入，先做正逆 NTT、基乘差分及组件计时，再进入完整 KEM。
2. ZEN：测量 NTT 与求逆的真实占比，保留当前随机数序列；分别比较组件和完整 KEM。
3. BiT：按种子记录拒绝次数，将采样成本与矩阵乘法成本分开；采用实现保持输出与随机数状态一致。
4. NEV-AKE、CreTAKE：接入已验证组件，按完整协议计时并核对每轮输出和随机数状态。

证据来源：

<a id="source-1"></a>[1] [当前采用性能 CSV](../benchmarks/ngcc-opt-aarch64/comparison.csv)、[同平台历史参考 CSV](../benchmarks/ngcc/aarch64/comparison.csv)、[优化配置与源码](../vendor/ngcc-opt-aarch64/)。
<a id="source-2"></a>[2] [NEV 作者官网](https://aigis.team/algorithms/nev)。
<a id="source-3"></a>[3] [ZEN ntt.c 版权与机构头](../vendor/ngcc/kem-41/Implementations/Reference_Implementation/ZEN_128/ntt.c)。
<a id="source-4"></a>[4] [BiT symmetric.c 作者与机构头](../vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-128/symmetric.c)。
<a id="source-5"></a>[5] [NEV-AKE 作者官网](https://aigis.team/algorithms/nev-ake)。
<a id="source-6"></a>[6] [Aigis-Sig+ 作者官网](https://aigis.team/algorithms/aigis-sig)。
<a id="source-7"></a>[7] [Aigis-Enc+ 作者官网](https://aigis.team/algorithms/aigis-enc)。
<a id="source-8"></a>[8] [PolarLAC poly.c 作者与机构头](../vendor/ngcc/kem-30/Implementations/Reference_Implementation/x86/POLARLAC-128/poly.c)。
<a id="source-9"></a>[9] [CreTAKE 内嵌组件版权头](../vendor/ngcc/kex-03/Implementations/Reference_Implementation/Common/primitives/kem/POLARLAC-256/poly.c)；协议作者待核验。

逐参数最终数据与实际验证范围见 [本次优化结果](priority-optimization.md)。

QIMEN-PIKE 与 QingLuan 本轮各参数每侧采集 90 次，分为 3 批、每批 30 次，每批每侧预热 1 次。构建后仅通过 open/info/close 读取元数据；按用户要求停止额外 API、ABI、KAT 与模型验证。候选完整流程已经完成性能采集，本轮发布不声明完整功能验证通过。
