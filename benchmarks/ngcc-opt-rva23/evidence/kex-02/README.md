# AFS-KEX（kex-02）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-02/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- AFS-KEX 基于 BW-KEM（Kyber 型），perf 剖面（AFS_KEX_C128 参考）：**sm3_bit_compress ~46%**、bwkem128_poly_cbd_eta1 18.86%、montgomery_reduce 4.82%、rej_uniform 4.30%。
- **SM3 硬件化**（`asm/sm3.S` 共享 `pqf_sm3_hw_compress`，zvksh）：auxfunc.c 与 drng.c 的 sm3_bit_compress 均桥接硬件 SM3（blocks≥1 守卫）。SM3 占比由 ~46% 降至 ~10%。
- **剩余热点（未纳入）**：CBD 采样（eta1=6/eta2=5，逐比特 get_bit 累加）优化后占 ~26%。曾试 bit-reservoir + `__builtin_popcount`（cpop）替换逐比特循环，全 65536 差分等价，但**实测 cbd_eta 反而由 26% 升至 54%**（reservoir 数据依赖 while 循环分支预测失败），C128 端到端 1.76×→1.06× 回退，已撤销。CBD 需无分支字级提取或 RVV 向量化，本轮未落地。montgomery_reduce/barrett_reduce（Kyber NTT）为串行 carry 链，K3 RVV 收益有限。
- 完整 KAT 通过（3 参数）。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kex-02/asm/sm3.S)。配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| AFS_KEX_C128<br>AFS_KEX_C256<br>AFS_KEX_C512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-02/auxfunc_rvv.c) · [drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-02/drng_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| AFS_KEX_C512 | 2.40× | 30 |
| AFS_KEX_C256 | 2.12× | 30 |
| AFS_KEX_C128 | 1.75× | 30 |

均为 below_target（CBD/NTT 剩余热点 K3 收益有限）。验证口径与测量条件见[性能入口说明](../../README.md)。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
