# 国内团队候选的优化筛选

下一批优先选择 **NEV、ZEN、BiT**，随后将 NEV 算术复用到 NEV-AKE。NEV 与 ZEN 的本仓库覆盖主要集中在 SM3/XOF 和 DRNG，尚有较明确的算术覆盖缺口；BiT 已有 NTT 优化，下一步需要从签名采样和矩阵计算中定位成本。

筛选以作者公开机构信息或提交源码的作者版权头为依据。机构归属只用于识别国内团队，不推断个人国籍；官网作者名单和源码版权头属于一手单来源证据，尚未逐人交叉核验。CreTAKE 目前仅核实了嵌入组件的国内作者信息，协议提交作者保留待核验状态。

以下数据来自本仓库当前采用的 Apple M4 Pro/AArch64 单线程性能表 <a href="#source-1">[1]</a>。耗时是各参数完整流程均值范围；签名为 keygen + sign + verify，KEM 为 keygen + encaps + decaps，KEX 只取 complete_protocol。参数安全级别和协议结构不同，绝对耗时用于安排工作，不能直接评价算法优劣。

| 优先级 | 算法 / ID | 参数数 | 当前完整流程均值 µs | 相对历史参考均值倍数 | 优化切入点 |
|---|---|---:|---:|---:|---|
| 高 | NEV / kem-25 | 12 | 24.75–147.81 | 1.01–1.40× | 仅 SM3/XOF 与 DRNG 替换；优先检查 NTT/逆 NTT、基乘及求逆。统一算术可向 NEV-AKE 复用。 |
| 高 | ZEN / kem-41 | 3 | 38.64–153.69 | 1.12–1.41× | 仅 SM3/XOF 与 DRNG 替换；NTT/逆 NTT、有限域乘法、FastInversion 尚未加入本仓库算术覆盖。 |
| 高 | BiT / sign-02 | 3 | 199.63–928.89 | 0.94–0.97× | 已经替换 NTT；继续检查矩阵展开、采样、拒绝分支与打包。签名耗时受拒绝次数影响，需按相同种子比较。 |
| 中高 | NEV-AKE / kex-07 | 9 | 92.14–464.23 | 1.00–1.45× | 仅共享密码辅助函数覆盖；优先复用 NEV 算术，再检查各轮数据组织与重复计算。 |
| 中 | Aigis-Sig+ / sign-01 | 3 | 302.45–1916.79 | 1.48–2.06× | 保留 Sig2/Sig3 的四路 SM3 转置，本批进一步采用 Sig3 的稀疏累加循环展开。采样和 NTT 融合尝试未取得稳定完整流程收益。 |
| 中 | Aigis-Enc+ / kem-01 | 3 | 92.36–271.81 | 1.49–1.92× | 本批采用八路 NEON 正逆 NTT，保持精确有符号整数语义。后续检查基乘、采样和打包。 |
| 中 | PolarLAC / kem-30 | 5 | 43.52–186.38 | 1.47–2.58× | 已有全 NTT 与点乘覆盖；优先检查采样、编码和打包。本仓库参考实现存在作者 KAT 不匹配，需单独处理。 |
| 后续 | CreTAKE / kex-03 | 25 | 145.73–2370.13 | 1.22–2.34× | 协议层主要替换辅助哈希；先将底层组件的新算术覆盖接入，再完整验证 25 组协议。 |

历史参考倍数由参考表各操作均值与当前最终表均值计算，参考与采用数据采集批次不同。这些倍数不能代表本批优化收益，也不能据此预测剩余优化空间。上表切入点来自实现覆盖和源码检查，尚未测得 NEV/ZEN/BiT 下一步改动的收益。采样未固定频率、温度或绑核。

Aigis-Sig+ 的 Sig2/Sig3 四路 SM3 转置继续采用，该改动采用时端到端均值下降 9.11%/5.37%，中位数下降 5.81%/5.14%。本批 Sig3 的稀疏累加循环展开在独立最终轮中使均值进一步下降 4.21%、中位数下降 3.61%；组件降低约 29%–35%。各轮收益不能相加。最终表直接覆盖 Sig3 对应统计，每侧 30 组种子各测三轮。完整作者 KAT、46 个 API/RNG 用例、整数模型、页边界、部分重叠输入、ABI、独立构建与实际主树编译依赖通过，见 [采用证据](../benchmarks/ngcc-opt-aarch64/evidence/sign-01/results.json)。

Aigis-Enc+ 的正逆 NTT 组件分别降低约 64%–65% 和 57%–59%。同进程按种子交替测量确认 Enc1/Enc2/Enc3 完整 KEM 均值下降 4.28%/5.52%/5.05%，中位数下降 3.11%/5.71%/6.52%。每侧预热 64 次，最终采用 30 组种子各测三轮的 90 次结果。整数模型、页边界、完整作者 KAT、46 个 API/RNG 用例、ABI、独立构建与实际主树编译依赖全部通过，见 [采用证据](../benchmarks/ngcc-opt-aarch64/evidence/kem-01/results.json)。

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
