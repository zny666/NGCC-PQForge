# 候选配置

[English](README-en.md)

- [ngcc/candidates.json](ngcc/candidates.json)：119 个候选的统一清单，供构建、打包、报告及性能表生成工具读取。
- [ngcc/performance-policy.json](ngcc/performance-policy.json)：性能采集例外，供 `tools/benchmark_all.py` 和 `tools/performance.py` 读取。候选默认纳入采集；这里只记录 UVW 与两个 TRINE-512 模块的排除规则。

源码来源与授权说明保存在 [vendor/](../vendor/README.md)，逐文件迁移记录见 [vendor/source-layout.json](../vendor/source-layout.json)。功能验证与交付证据见 [tests/results/](../tests/results/README.md)，性能数据见 [benchmarks/](../benchmarks/README.md)。

本目录不保存阶段快照、优化排队状态或本机运行日志。
