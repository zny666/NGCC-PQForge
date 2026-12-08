# DKEX（kex-04）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-04/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- DKEX（Ding Key Exchange）基于 Dilithium/ML-DSA，perf 剖面（DKEX-128 参考）：montgomery_reduce 18.49%、KeccakF1600_StatePermute 12.85%、sm3_bit_compress 10.88%、invntt_tomont 7.36%、ntt 5.98%。
- **SM3 硬件化**（`asm/sm3.S` 共享 `pqf_sm3_hw_compress`，zvksh）：auxfunc.c 与 drng.c 的 sm3_bit_compress 桥接硬件 SM3（blocks≥1 守卫）。
- **收益受限原因**：SM3 仅占 ~11%，主热点为 Dilithium NTT（montgomery_reduce + ntt/invntt ~32%，串行 carry 链 K3 RVV 收益有限）与 Keccak-f[1600]（12.85%，每 lane 变量旋转 K3 不友好）。故仅 below_target。
- 完整 KAT 通过（3 参数）。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kex-04/asm/sm3.S)。配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| DKEX-128<br>DKEX-256<br>DKEX-512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/auxfunc_rvv.c) · [drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/drng_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| DKEX-512 | 1.49× | 15 |
| DKEX-256 | 1.14× | 15 |
| DKEX-128 | 1.14× | 15 |

均为 below_target（NTT/Keccak 主热点 K3 收益有限）。验证口径与测量条件见[性能入口说明](../../README.md)。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
