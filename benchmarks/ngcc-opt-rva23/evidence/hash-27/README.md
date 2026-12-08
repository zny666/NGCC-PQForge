# Vedak（hash-27）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-27/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Vedak 为 40 字（u64，320 字节）状态的 SPN 置换海绵哈希，40 轮，每轮 apply_S/apply_L/apply_P/apply_AC。三参数共用同一置换，仅速率/容量不同。
- **三层向量化**（`asm/gen_vedak.py → asm/vedak.S`）：
  - apply_S：S 盒为 nibble-wise（高低 nibble 各经同一 4 位置换 P4v），16 项 vrgather 替代逐字节 256 项查表（e8 条带化 320 字节）；
  - apply_L：每列 10×10 GF(2) 异或矩阵，状态行恰为连续 4 字 e64 m1 向量，10 行 vxor 子集一次处理 4 列；
  - apply_P：行内字置换 PI（e64 vrgather）+ ALPHA 条件 swap32（掩码 vror64 by 32）+ RHO×4 的 rotr32 半字（e32 vror，zvbb）。
- **消除定长标量开销**：逐比特 MSB-first 填充循环改 memcpy + 末字节掩码（位等价）；load64_be/store64_be 改 memcpy+bswap64。此项将加速由 ~2.5× 提升至 ~2.9×。
- **整轮寄存器常驻融合**（`asm/vedak.S` `pqf_vedak_p40`，perf 复查 S/L/P 三内核各占 ~30% 且每轮各自 load/store 320 字节状态）：把 40 字状态常驻 v1–v10（10 个 e64m1，各 4 字），**40 轮全程不落地**，S（e8 nibble LUT，每组 32 字节）/L（10 行 vxor 网络）/P（PI gather + ALPHA 掩码 vror + RHO e32 vror）/AC（v1 lane0 掩码 vxor）依次在寄存器内完成，仅首轮载入、末轮存储。消除每轮 3 次 320 字节 load/store 往返，加速由 ~2.9× 提升至 **~5.5×（3/3 target）**。
- **K3 quirk**：`vsetvli zero, zero, e8, m1`（rs1=x0 设 vl=VLMAX 形式）在 K3 触发 SIGILL，须用 `li t0,32; vsetvli zero,t0,e8,m1` 显式寄存器设 vl。
- 差分：3 参数 × 300 次（含非字节对齐位长与随机消息）900 次逐位一致；融合内核另经 100 组随机状态对比原 S/L/P 内核逐字一致，并校验输出缓冲无越界。

汇编入口：[asm/vedak.S](../../../../vendor/ngcc-opt-rva23/hash-27/asm/vedak.S)。

配置声明的 ISA 要求：`v`、`zvbb`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Vedak-512<br>Vedak-768<br>Vedak-1024 | [vedak_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-27/vedak_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Vedak-1024 | 5.52× | 90 |
| Vedak-512 | 5.51× | 90 |
| Vedak-768 | 5.50× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
