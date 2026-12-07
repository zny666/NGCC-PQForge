# AXIS（hash-02）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-02/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- AXIS 为比特串行布尔寄存器机哈希。墙钟剖面（pcprof，68 模块内采样）：`axis_reupfull_constant_seq32` 占 **61.8%**、`axis_soa_hash1024_byte_aligned` 26.5%。
- 热点 `axis_reupfull_constant_seq32` 是**逐位提取循环**：32 beat × 8 寄存器 = 256 次 `axis_get_bit`，从公开固定的 1536 位初始化常量流（k_axis_init_words[8][3]）按 stride 8 取位组装 message_seq。
- **关键洞察**：message_seq[j] = 常量流第 (position+k*8+j) mod 1536 位（k=0..31），仅是 position=(padded_bits+beat*8)%1536 的**纯函数**，常量公开固定 → 可离线预计算全部 1536 个 position 的结果。
- **RVV 落地**（`asm/axis.S` `pqf_axis_reupfull`）：离线生成 table[1536][8] uint32（已对照参考循环逐位验证 0 误差）嵌入 .rodata；运行时算 position + 32 字节查表拷贝，替代 256 次逐位 get_bit + 进位分支。
- 与 TRIKE 位平面解码器同属"公开输入/常量 → 预计算消除逐位 gather"的算法级重构，映射到 K3 收益显著（3/3 pass）。
- 完整 KAT 通过（3 参数），逐样本输出校验一致。

汇编入口：[asm/axis.S](../../../../vendor/ngcc-opt-rva23/hash-02/asm/axis.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| AXIS-512 | [axis_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-02/axis_512_rvv.c) |
| AXIS-768 | [axis_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-02/axis_768_rvv.c) |
| AXIS-1024 | [axis_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-02/axis_1024_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| AXIS-1024 | 3.06× | 90 |
| AXIS-512 | 3.43× | 90 |
| AXIS-768 | 2.76× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
