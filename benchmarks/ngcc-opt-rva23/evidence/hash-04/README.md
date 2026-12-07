# CHAMP（hash-04）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-04/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- CHAMP 为 GL(2,F_p) Cayley 图游走哈希：每字节乘预计算 2×2 矩阵（8 mulmod + 4 addmod），末尾对 4 个状态分量求模逆后拼接。p 为伪梅森素数（512: 2^128−15449；1024: 2^256−36113）。
- **融合 mulmod 汇编**（`asm/gen_champ.py → asm/champ.S`，纯标量 mul/mulhu）：竖式乘法 + 伪梅森折叠归约全部寄存器化，无中间内存往返。
- **二叉扩展欧几里得求逆**（替代 Fermat 加法链）：CHAMP 是**公开输入哈希**，求逆输入无秘密，可用变时二叉 Euclid（~256/512 次移位/减法）替代定时 Fermat（~162/300 次完整 mulmod）。实测 invmod：512 由 3732ns→1277ns（2.9×），1024 由 ~61µs 级大幅下降。
- **组件剖面核实（clock_gettime 微基准，非运算计数估算）**：参考 CHAMP-1024 求逆占 **82.5%**（4×invmod/CryptHash）、吸收 18.9%；优化后 CHAMP-512 求逆占 59.3%、吸收 41.1%（mulmod128 占 93%）。此前 "~80%/~59%" 为按 mulmod 次数估算，现经实测剖面证实并修正口径。
- 求逆改用二叉 Euclid 后，CHAMP-512 由 2.41× below_target 提升至 3.03× pass，CHAMP-1024 由 3.11× pass 提升至 3.63× target。
- 差分：2 参数 × 500 次（含非字节对齐位长、随机消息、越界守卫）逐位一致；完整 KAT 通过。

汇编入口：[asm/champ.S](../../../../vendor/ngcc-opt-rva23/hash-04/asm/champ.S)。

配置声明的 ISA 要求：基线 RV64GC。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| CHAMP-512 | [champ512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-04/champ512_rvv.c) |
| CHAMP-1024 | [champ_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-04/champ_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| CHAMP-1024 | 3.63× | 90 |
| CHAMP-512 | 3.01× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
