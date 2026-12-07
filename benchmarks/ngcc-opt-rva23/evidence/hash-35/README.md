# Wish Hash（hash-35）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-35/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- **AES 轮层**：参考 `AESR = SubBytes+ShiftRows+MixColumns` 恰为 zvkned `vaesem.vs`（零轮密钥）。lane 布局 `lane[col*4+row]` 即 AES 列主序状态，每个 128-bit 元素组恰为一个 AES 状态。`pqf_wish_aesr` 用 e32 m8 一条 `vaesem.vs` 并行处理全部 lane（Wish512 8 lane / Wish1024 16 lane），取代参考逐 lane 的 16 次 S 盒查表 + ShiftRows + 64 次位串行 GF_Mul。
- **混合层**：参考逐字节 `memcpy(temp[b], state[mix[b]])` 改为 `vrgather.vv`（e8，uint8 索引表，vd≠vs2 遵守 K3 重叠规则）。
- 其余（padding/tweak/rcon/feedforward/squeeze）逐字保留参考语义。
- 差分验证：2 配置 × 300 次随机消息（含非字节对齐位长 0..32000）共 600 次逐位一致。
- 超越 AArch64 同候选（72×）：RVV 单指令处理全部 lane + 向量化混合层（ARM 混合层仍为标量）。

汇编入口：[asm/wish.S](../../../../vendor/ngcc-opt-rva23/hash-35/asm/wish.S)。

配置声明的 ISA 要求：`v`、`zvkned`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Wish512<br>Wish1024 | [wish_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-35/wish_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Wish1024 | 174.29× | 90 |
| Wish512 | 84.32× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
