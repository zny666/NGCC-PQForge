# 异常波动复测

复测四个项目：SQIsign2D-lvl2 签名、CTL-3329-2048 密钥生成、Origami-256 签名、Scloud+128 scalar/EVP 解封装。每项目 3 批，每批 30 次；另有 90 次固定输入解封装对照。

原始操作耗时与进程 CPU 时间成对保存在 `performance.json`；`performance.csv` 是逐批统计，`statuses.csv` 是流程校验状态。NGCC 各批使用相同种子序列，并记录公开输出的 FNV-1a64 校验值；此校验值用于核对重复案例，不作密码学安全用途。EVP 常规采样每次生成新随机密钥，固定输入对照在同一进程内复用密钥、密文和上下文。

操作耗时使用 CLOCK_MONOTONIC_RAW，CPU 时间使用 CLOCK_PROCESS_CPUTIME_ID；CPU 计时间隔包围操作计时间隔，包含两次操作时钟读取。测量仍为单线程、未硬绑核；其他 PQForge 计算任务在测量期间暂停并已恢复。跨睡眠运行被丢弃后重试；运行日志、进程记录和失效样本保留在本地缓存。

全部 13 组流程校验通过，保留 450 个样本。测量程序直接链接原基线的算法库；三个 NGCC 模块摘要与原基线一致。三个项目各批公开输出校验值完全一致，三批采用的是相同的 30 个种子案例，共 90 次测量，不能将其视为 90 个独立随机输入。

| 项目 | 三批中位操作耗时范围 | 代表性慢样本耗时 | 同一样本 CPU 时间 |
|---|---:|---:|---:|
| SQIsign2D-lvl2 签名 | 82.66–89.19 ms | 2,166.30 ms | 2,122.93 ms |
| CTL-3329-2048 密钥生成 | 333.88–338.73 ms | 6,119.90 ms | 6,103.37 ms |
| Origami-256 签名 | 199.87–206.98 ms | 4,626.96 ms | 4,557.55 ms |
| Scloud+128 scalar/EVP 解封装 | 2.60–2.70 ms | 固定输入对照：7.12 ms | 2.95 ms |

前三行慢样本取各项目首批最慢值；最后一行取 90 次固定输入对照的最慢值。SQIsign2D 的种子索引 10、17、21 在三批中均超过 500 ms；CTL 的索引 19 均超过 2 秒；Origami 的索引 0、1、11、14、18 均超过 2 秒。索引从 0 开始。慢样本的 CPU 时间也同步增长，长尾主要表现为计算成本，而不是单纯的系统挂起；具体计算路径仍需单独定位。原始慢样本继续保留，中位数和尾延迟分别反映典型与慢路径耗时。

Scloud+ 常规采样的 90 次解封装均未重现原先约 22 ms 的峰值。固定输入对照中，最慢样本耗时 7.124875 ms、CPU 时间 2.946 ms，差约 4.179 ms，说明这次峰值存在明显非 CPU 执行时间。不能据此追溯认定原先 22 ms 样本的具体原因，原基线保持不变。

CPU 时钟分辨率为 1 µs，且两种时钟的采样边界不同；微小负差值按原样保留，不解释为负等待时间。统计字段保留逐批结果，原基线中的样本数、均值和 P95 不被此次复测覆盖。

本轮实际采集器源码对应 Git 提交 `feb4337`，其文件 SHA-256 与数据中的 `collector_sha256` 一致。后续同文件中的 `publish` 子命令用于校验已完成运行并导出数据。

本机构建后可直接执行成对计时；`speed-cpu` 沿用参考接口的种子序列，`--cpu-time 1` 为 native/EVP 开启 CPU 计时：

```sh
build/pqforge-ngcc speed-cpu <模块绝对路径> 30 /tmp/recheck.json 56
build/pqforge speed --algorithm scloudplus-ngcc2026-128-aes \
  --backend scalar --api evp --provider-path build/ossl-modules \
  --samples 30 --cpu-time 1 --environment local-recheck
```

EVP 追加 `--fixed-decaps-input 1` 可启用固定输入对照。完整四项批量复测由 `tools/benchmark_recheck.py` 执行；输入需包含同机基线、冻结模块包、测量二进制及构建摘要收据。正式导出使用 `python3 tools/benchmark_recheck.py publish --source <运行目录> --output <新结果目录>`。
