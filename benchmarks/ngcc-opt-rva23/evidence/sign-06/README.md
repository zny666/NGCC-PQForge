# COMPASS-SIG（sign-06）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-06/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

3/4 参数达标（128/256/384：2.52–3.01×）；512=2.492× 差 0.3% 如实记录 below_target。组件：共享硬件 SM3 + RVV 32 位 NTT（q=2081281，N=256，200 轮差分逐位一致）。512 改进方向：rounding/packing 向量化。

K3 quirks 与共享内核见 `docs/rva23-optimization.md`、`vendor/ngcc-opt-rva23/_shared/`。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-06/asm/sm3.S)、[asm/ntt32.S](../../../../vendor/ngcc-opt-rva23/sign-06/asm/ntt32.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| COMPASS-SIG-128<br>COMPASS-SIG-256<br>COMPASS-SIG-384<br>COMPASS-SIG-512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-06/auxfunc_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-06/drng_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-06/ntt_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| COMPASS-SIG-128 | 2.79× | 90 |
| COMPASS-SIG-256 | 2.91× | 90 |
| COMPASS-SIG-384 | 2.43× | 90 |
| COMPASS-SIG-512 | 2.47× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
