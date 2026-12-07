# PolarLAC（kem-30）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-30/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- **NTT/invNTT**：SEW16 Montgomery 借位技巧内核（q=257/769，N=256/512/1024，不完整变换 minlen 2/4/8），len≤8 层跨块 strided 向量化；int16 回绕语义与参考逐位一致。
- **点积/伴随**：2×2（N=256）、4×4（N=512）、8×8（N=1024）Karatsuba base_mul 全向量化；8×8 用栈 spills + 死寄存器回收为 k 累加器（按 i 分组配对序保证生存期）；伴随精确反序 + vrgather（vd≠vs2）。
- **polar SC 译码**：f（min-sum）/g（(1-2u)a+b）e64 内核，9 处 beta 循环替换；译码调度/位递归/编码/打包逐字保留。
- **SM3**：共享硬件压缩（草案编码）+ 包装字访问特化（bswap32 输出/长度字，保留参考 `(block_num>>32)<<9` 长度语义）。
- **FFT 不采用**：RVV combine 内核单独微基准 1.74×，但参考 FFT 在上下文中 gcc 代码生成更优，整体仅 1.02–1.04×；内核与验证记录存 `_shared/fft/`。
- **below_target 分析（128/256/Light）**：剩余耗时由 FFT（~34%，实测向量化仅 1.02–1.04×，K3 宽标量核上参考代码已近最优）与硬件 SM3（~12%，170ns/block 硬件极限）主导；NTT/点积/伴随/译码/矩阵路径均已向量化并差分验证。无算法级改动难以再压缩 10–15% 达到 2.5×，如实记录。
- 差分验证：5 参数 × 1600 次全 int16 域随机试验（NTT/intt/点积/伴随/拒绝分数）+ SM3 包装 900 次 + polar 译码 5×400×2（含全 int64 域 LLR）全部逐位一致。
- K3 quirks 见 `docs/rva23-optimization.md`。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-30/asm/sm3.S)、[asm/ntt.S](../../../../vendor/ngcc-opt-rva23/kem-30/asm/ntt.S)、[asm/polar.S](../../../../vendor/ngcc-opt-rva23/kem-30/asm/polar.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| POLARLAC-128<br>POLARLAC-256<br>POLARLAC-512<br>POLARLAC-512-Star<br>POLARLAC-Light | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-30/auxfunc_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-30/drng_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-30/ntt_rvv.c)<br>[polar_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-30/polar_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| POLARLAC-128 | 2.25× | 90 |
| POLARLAC-256 | 2.16× | 90 |
| POLARLAC-512 | 2.74× | 90 |
| POLARLAC-512-Star | 2.59× | 90 |
| POLARLAC-Light | 2.17× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
