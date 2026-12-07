# RVA23 优化结果汇总

[完整 CSV](comparison.csv) · [环境与验证说明](README.md)

当前发布覆盖 44 个候选、195 个参数、769 行操作统计。每参数保存当前采用实现的一套最终测量结果，逐参数收益与验证范围见各算法 [evidence](evidence/) 说明。

本轮（Phase 12）采用结果及相对同平台参考实现的端到端收益：

- [CEDRUS+C](evidence/sign-03/README.md)：8 个参数 3.99–4.51 倍（8/8 target，硬件 SM3 zvksh）。
- [FLIT](evidence/kem-15/README.md)：3 个参数 1.43–1.84 倍（硬件 SM3 + RVV Montgomery NTT + zvbc clmul F₂ 解码）。
- [Rhyme](evidence/sign-22/README.md)：8 个参数 1.08–1.19 倍（硬件 SM3 + keygen 运行期素数 Barrett）。
- [QingLuan](evidence/sign-20/README.md)：4 个参数 1.58–2.36 倍（硬件 SM3）。
- [NEV](evidence/kem-25/README.md)：12 个参数 1.37–1.96 倍（硬件 SM3）。
- [Lore](evidence/kem-19/README.md)：SM3 变体最高 2.01 倍、SHAKE 变体约 1.0 倍（硬件 SM3 DRNG）。

除 sign-03 达 target 外，其余为诚实归档的 below_target 正收益；K3 向量约 1 op/cycle，对短 lane Montgomery 蝶形与小域矩阵乘收益有限，算法级重构（硬件 SM3、clmul 解码、运行期模 Barrett）与真实热点剖面为主杠杆。