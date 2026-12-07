# TSUOV（sign-31）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-31/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- TSUOV 为 UOV 变体（q=31），核心为 GF(31) 矩阵/向量乘法 + ICCS SM3 transcript 哈希。
- **墙钟剖面（pcprof）**：参考 SM3 compress 占 **65.6%**，矩阵乘 dot 积占次要。
- **硬件 SM3**（`asm/sm3.S` → `_shared/sm3/hw_compress.S` `pqf_sm3_hw_compress`，zvksh 草案 vsm3c/vsm3me 编码，K3 可执行）：替代逐轮标量 SM3 compress，与 BAG/Loong 共用已验证内核。
- **dot4 向量化**（`asm/dot4.S` `pqf_tsuov_dot4`）：4 路 uint8 点积用 `vwmulu.vv`（e8→u16）+ `vredsum.vs` 归约。短点积标量本就高效，dot4 收益有限；主要收益来自硬件 SM3。
- 差分：dot4 对 2000 组随机输入逐位一致；完整 KAT 通过（3 参数）。
- 512 参数 SM3 占比最高，故收益最大（2.62× pass）；128/256 矩阵乘占比相对更高，端到端 2.0–2.2×（below_target，诚实归档）。

汇编入口：[asm/dot4.S](../../../../vendor/ngcc-opt-rva23/sign-31/asm/dot4.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-31/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvbc`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| TSUOV_128<br>TSUOV_256<br>TSUOV_512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-31/auxfunc_rvv.c)<br>[tsuov_core_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-31/tsuov_core_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| TSUOV_128 | 2.02× | 24 |
| TSUOV_256 | 2.24× | 24 |
| TSUOV_512 | 2.62× | 24 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
