# AArch64 优化结果汇总

[完整 CSV](comparison.csv) · [环境与验证说明](README.md)

当前发布覆盖 116 个候选、572 个参数、2252 行操作统计。每参数保存当前采用实现的一套最终测量结果。

本轮采用结果及相对此前优化实现的配对收益：

- [FlexTree](evidence/sign-11/README.md)：8 个参数均值提升 1.59–2.18 倍。
- [Tins](evidence/sign-29/README.md)：3 个参数均值提升 2.16–2.47 倍。
- SQIsign 系列：[square](evidence/sign-25/README.md)、[2D](evidence/sign-26/README.md)、[triangle](evidence/sign-27/README.md)记录逐参数采用结果、验证范围和实际收益。
