# Garnet（hash-11）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-11/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Garnet 为 AES 型 SPN 海绵：每轮 subword（16 个独立 AES 单轮）→ mix_column → add_constant → mix_diagonal，状态 16×128bit。
- **墙钟剖面（pcprof）**：参考 `permutation_p_4x4`（含内联 subword/mix_column）占 **70.2%**、`mix_diag_quad` 占 **12.8%**。
- **subword 硬件 AES**（`asm/garnet.S` `pqf_garnet_subword`，zvkned）：参考 T-table `aesround` 恰为标准 AES 中间轮，16 个标量轮（256 次 T-table 查表）折叠为单条 `vaesem.vs`（e32 m8，16 块，轮密钥 .vs 广播）。单独贡献 1.43×。
- **mix_column 向量化**（`pqf_garnet_mixcol`）：GF(2^128) 循环矩阵 [2,3,1,1]，4 列并行（连续 64 字节块），128bit xtime 用 e64 m2 + `vslideup/vslidedown` 处理 lo→hi 进位与掩码归约（poly 0x87）。subword+mix_column 合计 1.72×。
- **mix_diagonal 向量化已测试但回退**：对角四元组需 6 次 `vrgather` 旋转 + 掩码 xtime，开销超过 K3 标量核（~3.75 IPC）对 4 元组 GF128 混合的效率，实测由 1.72× 降至 1.32×，故保留标量 `mix_diag_quad`。
- 结论：Garnet 的 AES 轮适合 zvkned，但小状态 GF(2^128) 混合在 K3 上标量更高效，端到端 1.72×（below_target，诚实归档）。

汇编入口：[asm/garnet.S](../../../../vendor/ngcc-opt-rva23/hash-11/asm/garnet.S)。

配置声明的 ISA 要求：`v`、`zvkned`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Garnet_512_Cap1024 | [garnet512cap1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet512cap1024_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Garnet_512_Cap1024 | 1.89× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
