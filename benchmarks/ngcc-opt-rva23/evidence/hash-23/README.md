# QILIN（hash-23）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-23/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- QILIN 为 7×7 uint64 状态置换哈希，Qilinf 每轮含线性层（35 字反馈移位 + 行 gather）与比特布尔 S 盒。perf 剖面：`Qilinf` 占 **97.8%**（self）。
- **线性层反馈**（`asm/qilin.S` `pqf_qilin_linear`）：`y[j][i]=y[n1][i]^ROL64(y[n2][i],m[j])`，7 列相互独立 → e64 m2（vl=7）按列向量化；28 步反馈展开为独立指令块，预计算字节偏移（addi 立即数）与 zvbb `vror.vi` 立即旋转量，消除逐步表加载与寄存器依赖。
- **比特 S 盒**（`pqf_qilin_sbox`）：纯布尔（&、|、^、~）7 字/行，7 行相互独立 → 按行作 lane（e64 m2，vl=7），跨步加载取列向量，`vand`/`vor`/`vxor`/`vandn` 组合；输出行置换 x[(i+k)%7][k] 用预计算 vrgather 索引还原行序后跨步存储。
- **收益上限（below_target）**：线性层反馈是 **28 步串行依赖链**（y[j] 依赖先前 y 字），按列向量化后链延迟仍主导（perf 占 ~52%）；K3 向量单元约 1 op/cycle 且存在延迟停顿，缩短指令数无法突破链延迟。S 盒/gather 的跨步访存与 vrgather 置换亦为边际开销。实测 ~2.3×（3 参数 below_target），已无明显新优化点。
- 完整 KAT 通过（3 参数），内核 2000 组随机状态差分匹配参考。

汇编入口：[asm/qilin.S](../../../../vendor/ngcc-opt-rva23/hash-23/asm/qilin.S)。

配置声明的 ISA 要求：`v`、`zvbb`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。三参数 Qilinf 相同（R 由运行时 digest 长度决定），共用同一替换文件。

| 参数 | 接入源码 |
| --- | --- |
| QILIN-512<br>QILIN-768<br>QILIN-1024 | [qilin_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-23/qilin_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| QILIN-512 | 2.33× | 15 |
| QILIN-768 | 2.28× | 15 |
| QILIN-1024 | 2.31× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。