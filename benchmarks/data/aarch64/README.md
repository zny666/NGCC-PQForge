# AArch64 性能样本与证据

[English](README-en.md)

`performance.json` 是唯一的参考实现数据集，包含 589 个参数状态、580 项成功记录、15,472 个样本和 1,698 行成功操作统计。另有 5 项排除、4 项官方受限，参考 CSV 共保留 1,707 行。确认后的数据已替换对应条目，样本数和统计同步更新。

查看 [全部候选参考 baseline](../../ngcc/aarch64/COMPARISON.md)、[参考 CSV](../../ngcc/aarch64/comparison.csv) 或 [数据质量说明](data-quality.md)。全部记录统一使用 `Reference_Implementation / reference`，展示结果以均值为主，同时保留中位数、P95、标准差与样本数。

环境为 Apple M4 Pro/macOS，单线程执行、未硬绑核。实验参数及计时分辨率受限项明确标注，排除和官方受限项不生成成功耗时。完整执行日志、历史样本和验证过程保存在本地缓存。

测量指纹保留参考 runner、其源码及核心运行库摘要；投影后的指纹重新计算，并保留原测量收据的摘要标识。参考样本本身及其 `data_sha256` 保持一致。
