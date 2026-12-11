# RVA23 优化性能

[English](README-en.md)

[完整 CSV](comparison.csv) · [三平台 Overview](../overview.md) · [候选索引](../../vendor/CANDIDATES.md)

当前采用实现覆盖 104 个候选、489 个参数、1940 行操作统计。
CSV 为当前采用性能的唯一完整数据表，保留各操作和完整流程的均值、中位数、P95、标准差、范围及样本数。
同一候选、参数和接口存在多次采用测量时，选择有效完整流程均值较低的整组结果，并同步对应源码与证据。
各操作保留同一采用实现的统计；具体收益以 CSV 和 Overview 为准。
[evidence](evidence/) 各页收益表中的数字一律以本 CSV 为唯一口径同步（参考侧取 `benchmarks/ngcc/rva23/comparison.csv`，
比值为两侧分量均值之和的精确比值）；页面正文保留历轮探索值时均标注样本数，便于区分。
两块 K3 测量板同型号、同 `userspace` 调频器钉在 2.2 GHz、同内核与工具链，按同一平台基础合并；
参考侧重建实测与已发布参考值一致（sign-05 tight/loose 差 0.2% 以内、sign-13 GreatWall512s 差 0.07%）。

实测平台为 SpacemiT K3，RVA23U64 子集、VLEN=256，cpu2 绑核、记录频率 2.2 GHz，
kernel 6.18.3，Bianbu GCC 15.2.0，单线程使用 CLOCK_MONOTONIC_RAW。
各参数的实际采样数量见 CSV；配对测量、API/KAT 验证和具体优化方法见 [evidence](evidence/) 中对应候选说明。
本目录的性能统计本身不扩大各候选已记录的正确性验证范围。

源码接入见 [RVA23 优化目录](../../vendor/ngcc-opt-rva23/)，参考 API 数据见 [同平台参考目录](../ngcc/rva23/)。
ISA 证据须记录 RVA23U64 子集、实际 ISA 字符串及缺失扩展，优化内核不得依赖缺失扩展。
当前 K3 参考条件缺 Zacas/Zabha/Zicclsm。

原始样本、构建和运行记录、源码与二进制快照保存在工作区外缓存。
每候选 evidence 目录最多 100,000 字节；检查命令为 `python3 tools/check_evidence_size.py`。

## 内存与尺寸数据

**[合并大表](memory/comparison.csv)** 在每个配置行列出参考与优化的内存、尺寸、状态及差值。
[memory 目录](memory/README.md) 保存优化模块与操作数据、两侧尺寸明细、状态、汇总和可重建样本。
[参考内存目录](../ngcc/memory/rva23/README.md) 提供参考侧数据；方法见 [内存采集](../../docs/zh/memory-collection.md)。
内存采集在 Linux/glibc 上进行，与 AArch64 的 macOS/Apple 分配器数据不可直接比较绝对字节数。
