# 性能数据

本目录保存正式性能结果及其复现说明。数据区分算法参数、实际后端和 native/EVP 接口，保留操作范围、样本数、CPU、计时器、源码与二进制摘要，以及是否绑核。

现有 Scloud+/Frost 对照：

- `results/20261202-arm64-native.json` / `.csv`
- `results/20261202-arm64-evp.json` / `.csv`

本机采集已完成，共处理 619 个状态条目：610 项通过样本校验、5 项按范围排除、4 项为 Phoenix 官方受限参数。成功结果含 16,165 个有效样本和 1,788 行逐操作统计。原定测量范围为 118 个候选的 584 个参考模块及 30 个集成后端/接口组合；受限参数单列，不产生成功性能记录。

正式结果：

- [性能统计 CSV](results/20261202-macos-reference/performance.csv)
- [原始样本与来源证据 JSON](results/20261202-macos-reference/performance.json)
- [逐参数状态 CSV](results/20261202-macos-reference/statuses.csv)

UVW 签名三参数、TRINE-512 的 Balanced 和 ShortSig 两组参数保留源码与功能验证，性能状态为 `excluded`。测量使用 Apple M4 Pro/macOS、单线程、未硬绑核；合盖影响的 NIIKE-lv256 样本已作废并重测。具体口径见 [性能采集说明](../docs/performance-collection.md)。

逐次运行目录、日志、进程恢复记录及失效测量不纳入 Git；它们保存在本地缓存。正式数据中的原始样本用于核对统计结果，来源摘要用于确认测量对象。

针对四个异常波动项目的[复测结果](results/20261203-macos-recheck/README.md)已完成：三批重复采样及固定输入对照共 450 个样本，包含成对的操作耗时与进程 CPU 时间。原基线保留，复测结论单独记录。
