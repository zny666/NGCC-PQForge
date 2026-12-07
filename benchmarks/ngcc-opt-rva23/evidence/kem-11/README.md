# COMPASS-KEM（kem-11）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-11/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

4/4 参数达标（2.73–3.28×，完整 KAT）。共享硬件 SM3（auxfunc+drng）单组件即达全部目标。

K3 quirks 与共享内核见 `docs/rva23-optimization.md`、`vendor/ngcc-opt-rva23/_shared/`。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-11/asm/sm3.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| COMPASS-KEM-128<br>COMPASS-KEM-256<br>COMPASS-KEM-384<br>COMPASS-KEM-512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-11/auxfunc_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-11/drng_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| COMPASS-KEM-128 | 3.21× | 90 |
| COMPASS-KEM-256 | 3.34× | 90 |
| COMPASS-KEM-384 | 2.77× | 90 |
| COMPASS-KEM-512 | 2.93× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
