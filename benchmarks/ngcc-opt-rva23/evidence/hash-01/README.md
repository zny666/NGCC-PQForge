# AFS-TrEDM（hash-01）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-01/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- AFS-TrEDM 为 1600 位（25 lane）置换哈希，线性层 AFS-LMDS-1600-S6 含 GF(32) Cauchy MDS（mds_col）。perf 剖面：**mds_col 占 78%**（self）。
- **GF(32) MDS → 固定 XOR 网络**（`asm/mds.S` `pqf_afs_mds`，借鉴 aarch64）：参考 mds_col 用通用 `gf32_mul_const`（5 次循环 × 条件异或 + xtime 移位）逐常量乘累加。因 Cauchy 矩阵 C 固定，整个 MDS 是 GF(2) 上的固定线性映射：预计算每个输出 V[i][k] 对应的输入 U[j][m] 异或项（25 输出，各 7–13 项，共 213 次异或）。
- **寄存器驻留**：25 个 lane 一次性载入 GPR（s0–s11/a1–a6/t0–t6），输出经栈临时缓冲回写，全程无循环/分支/移位，消除 gf32_mul_const 的循环与 xtime 开销。
- 完整 KAT 通过（3 参数），3000 组随机状态差分匹配参考 mds_col。

汇编入口：[asm/mds.S](../../../../vendor/ngcc-opt-rva23/hash-01/asm/mds.S)。配置声明的 ISA 要求：`v`。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| AFS-TrEDM-512<br>AFS-TrEDM-768<br>AFS-TrEDM-1024 | [afs_lmds1600_s6_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-01/afs_lmds1600_s6_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| AFS-TrEDM-512 | 4.14× | 15 |
| AFS-TrEDM-768 | 4.35× | 15 |
| AFS-TrEDM-1024 | 4.38× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
