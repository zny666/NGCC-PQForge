# FEILIAN（hash-10）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-10/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- FEILIAN 为矩阵型置换海绵哈希，状态 state[4][4] uint64，20 轮，每轮两次 sbox_matrix + shift_rows + 常量/消息异或。perf 剖面：`sbox_matrix` 占 **86%**（self）。
- **关键区分**：sbox_matrix 逐列调用 sbox_column，4 列**相互独立**；每列内部是串行 ARX 链（a+=b; c+=d; d^=a rotr8; c+=Sigma0(d); b^=c rotr63; a+=Sigma1(b)），但列间无依赖。故按列向量化（e64 m1，vl=4）把 4 条独立链并行处理，区别于单链串行 ARX。
- **RVV 落地**（`asm/feilian.S` `pqf_feilian_sbox`）：4 列常驻 v1..v4，zvbb `vror.vi` 一条指令完成 rotr64（8/5/48/63/11/40），Sigma0=x^rotr5^rotr48、Sigma1=x^rotr11^rotr40 用 vxor 组合，单内核覆盖全部 4 列，替代标量逐列循环。
- **shift_rows 保持标量**：曾尝试 16 字 vrgather 整体置换，实测反而由 3.03× 降至 2.67×——K3 上标量寄存器搬移（~12 move）比 vrgather 更廉价，故回退。
- 完整 KAT 通过（3 参数），内核 5000 组随机状态差分匹配参考。

汇编入口：[asm/feilian.S](../../../../vendor/ngcc-opt-rva23/hash-10/asm/feilian.S)。

配置声明的 ISA 要求：`v`、`zvbb`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| FEILIAN512 | [feilian_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-10/feilian_512_rvv.c) |
| FEILIAN768 | [feilian_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-10/feilian_768_rvv.c) |
| FEILIAN1024 | [feilian_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-10/feilian_1024_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| FEILIAN512 | 3.67x | 15 |
| FEILIAN768 | 3.13x | 15 |
| FEILIAN1024 | 3.15x | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
