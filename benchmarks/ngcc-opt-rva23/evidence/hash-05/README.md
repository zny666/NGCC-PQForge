# uHash（hash-05）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-05/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- uHash 为 nibble SPN 分组密码（32 字节状态 = X[16]‖Y[16]，52 轮）构成的海绵哈希。三参数共用同一 RoundFunction/KeySchedule，仅分支数 A 与 IV 不同。
- **整轮向量化**（`asm/gen_uhash.py → asm/uhash.S`，e8 m1，32 字节状态恰合 VLEN=256 单向量）：
  - S 盒为 nibble -wise（高低 nibble 各经同一 4 位置换 P4），用 16 项 vrgather 替代 256 项查表；
  - ROL32_4/8/20 化为 4 字节组内 vrgather（IDX8/IDX16/IDX3）+ nibble 移位；
  - NibblePermuitation 用 hi‖lo 展开 + 两条复合索引（IE/IO）vrgather 一次完成 32-nibble 置换与打包。
- **消除定长堆分配**：参考 BlockCipher 每次调用 malloc/free 54 个轮密钥块（uHash-1024 每哈希 8 次 = 432 对），顶层亦 malloc 18 个 32/128 字节缓冲。改为栈数组后，仅变长消息 M 保留 malloc；并利用 RoundFunction 先载 P 后存 C 的别名安全性改为原地迭代，省去每轮 32 字节回拷。此项将加速由 ~2.7× 提升至 ~4.7–4.9×（malloc 为 Amdahl 固定开销）。
- 差分：3 参数 × 300 次（含非字节对齐位长与随机消息）900 次逐位一致，并校验输出缓冲无越界。

汇编入口：[asm/uhash.S](../../../../vendor/ngcc-opt-rva23/hash-05/asm/uhash.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| uHash-512<br>uHash-768<br>uHash-1024 | [uhash_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-05/uhash_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| uHash-1024 | 5.05× | 90 |
| uHash-512 | 4.68× | 90 |
| uHash-768 | 4.54× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
