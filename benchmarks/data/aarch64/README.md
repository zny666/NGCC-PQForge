# AArch64 性能样本与证据

`performance.json` 是唯一的最终数据集，包含 619 个参数/后端/接口状态、610 项成功记录、16,432 个样本和 1,788 行操作统计。确认后的数据已替换对应条目，样本数和统计同步更新。

查看 [全部候选参考 baseline](../../ngcc/aarch64/COMPARISON.md)、[参考 CSV](../../ngcc/aarch64/comparison.csv)、[AArch64 优化表](../../ngcc-opt-aarch64/COMPARISON.md) 或 [数据质量说明](data-quality.md)。参考表展示 589 个参考条目；优化表独立展示 Scloud+ NEON 与同接口 scalar 对照。展示结果以均值为主，同时保留中位数、P95、标准差与样本数。

环境为 Apple M4 Pro/macOS，单线程执行、未硬绑核。实验参数及计时分辨率受限项明确标注，排除和官方受限项不生成成功耗时。完整执行日志、历史样本和验证过程保存在本地缓存。
