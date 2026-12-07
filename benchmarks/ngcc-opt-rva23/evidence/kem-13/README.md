# DKEM（kem-13）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-13/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- **硬件 SM3（主要收益）**：端到端 ~65% 为软件 SM3（auxfunc.c/drng.c static sm3_bit_compress，NGCC 变体）→ 共享 K3 硬件 SM3（5.6×）。
- **Ding NTT**：Montgomery 借位技巧 + Barrett 逆 NTT；DKEM-512（q=7681）前向 len=64/8 层后额外全数组 Barrett（`_br` 变体）。NTT 单独仅 ~1.05×（SM3 主导）。
- 差分：2 模式 × 300 × 2 变换逐位一致。
- **128/256 below_target**：硬件 SM3 + NTT 后剩余为 poly 加减/约简、采样、打包等分散开销（basemul 仅 ~2%），无单一可压缩热点，如实记录。

汇编入口：[asm/ntt.S](../../../../vendor/ngcc-opt-rva23/kem-13/asm/ntt.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-13/asm/sm3.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| DKEM-128<br>DKEM-256<br>DKEM-512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-13/auxfunc_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-13/drng_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-13/ntt_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| DKEM-128 | 2.18× | 90 |
| DKEM-256 | 2.26× | 90 |
| DKEM-512 | 3.00× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
