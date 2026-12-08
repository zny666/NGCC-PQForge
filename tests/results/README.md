# 功能验证与交付证据

[English](README-en.md)

- [ngcc/verification.json](ngcc/verification.json) 与 [ngcc/verification.tsv](ngcc/verification.tsv)：当前逐候选、逐参数功能与 KAT 证据，保留受限及待完成状态。
- [source-delivery.json](source-delivery.json)：首次源码交付的编译、加载、安装及消费程序验收摘要。
- [source-layout-validation.json](source-layout-validation.json)：源码目录整理后的验收摘要。

这些记录分别描述其验证范围；源码交付通过不代表全部参数的完整 KAT 已完成。性能测量保存在 `benchmarks/`。

`tools/complete_ngcc_stage4.py` 将后续汇总写入 `ngcc/` 的固定文件名：`integration.json`、`verification.json`、`verification.tsv`、`completion.json`、`source-promotion.json`、`deployment.json` 和 `uvw.json`。原始日志与阶段快照留在外部缓存。
