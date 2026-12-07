# Pavelor（hash-22）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-22/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- **硬件 AES 单轮**（zvkned）：Pavelor 的 paff 置换为 20 块状态 × 24 轮，每轮 19 次 `aesenc`（SubBytes→ShiftRows→MixColumns→AddRoundKey）+ 块 7 注入轮常数。参考用 256 项 S 盒 + 逐字节 GF 乘标量实现单轮；overlay 将每次 `aesenc` 替换为 `pqf_pavelor_aesenc`（`asm/pavelor.S`）：`vsetivli 4,e32,mf2` 载入 msg/key 各 16 字节，`vaesem.vs` 单指令完成中间轮，存回。
- 19 aesenc × 24 轮 = 456 次单轮/置换，硬件单指令替代数十条标量查表/乘加，收益显著（9.5–11.9×）。
- 字表 AES 回退保留于 `_shared/aes/`（无 zvkned 硬件时保底）。
- 差分：3 参数 × 非字节对齐位长逐位一致；完整 KAT 通过。

汇编入口：[asm/pavelor.S](../../../../vendor/ngcc-opt-rva23/hash-22/asm/pavelor.S)。

配置声明的 ISA 要求：`v`、`zvkned`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Pavelor-512<br>Pavelor-768<br>Pavelor-1024 | [pavelor_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-22/pavelor_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Pavelor-1024 | 11.77× | 90 |
| Pavelor-512 | 9.70× | 90 |
| Pavelor-768 | 9.57× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
