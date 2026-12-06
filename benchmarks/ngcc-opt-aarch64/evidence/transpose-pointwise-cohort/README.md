# Scloud+ 与 PolarLAC 优化交付

十个 Scloud+ AES/SHAKE 参数采用成对矩阵转置，两个 PolarLAC 参数采用八块并行点乘。
完整性能表采用独立复测的最终数据；首轮原始样本及前序结果保留在各参数证据中。
完整 API、整数模型、随机数状态、ABI、二次构建、编译依赖及实际主树验证通过。
Scloud+ 完整提交 KAT 通过。PolarLAC 五侧完整生成 KAT 一致，
参考实现原有作者向量不匹配仍存在，KAT 命令返回 2。

全表覆盖 119 个候选、589 个参考参数；552 个优化参数均有同参数对照。
完整数据、状态计数和逐包验证结果见 full-table-audit.json。
UVW 与 UVW-KEM 不参与后续测试。原生执行统一限制为四并行，构建及采样均单线程。

COMPASS-KEM 预解码和 PolarLAC 译码局部优化未通过最终完整 KEM 门槛；
完整未采用记录分别保存在相邻的 compass-predecode-attempt 与 polarlac-minsum-attempt。
