# TRIKE（kem-36）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-36/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- TRIKE 为 GF(2)[x] 上 QC-MDPC 码 KEM。上一版仅把 gf2x 环乘 clmul 化（keygen ~9×），但 **decaps 比特翻转解码器**仍是参考的逐位 `calc_upc_block`：对 R 个位置各扫描 D 个稀疏列索引提取 1 比特（O(R·D) 位 gather），主导 decaps 耗时（此前 RESULT 已列为"剩余优化点未落地"）。
- **参考 aarch64 `kem-36/glue/decoder_opt.c` 的位平面并行计数器算法**（平台中立 C 重构）：UPC 计数 = syndrome 的 D 个循环旋转之和。不再逐位求计数，而是把 D 个旋转累加为 **8 个位平面的 ripple-carry 计数器**（64 位字宽），再用**平面借位减法**直接产生翻转掩码（count≥threshold）。
- **RVV 落地**（`asm/decoder.S`）：
  - `pqf_upc_rot`：单旋转的平面累加。预构建 sp2（syndrome 双周期 2n 字缓冲，使每个旋转的窗口为无回绕 funnel 移位），e64 m4（16 字/迭代）宽 `vsrl.vx/vsll.vx/vor` 算窗口，8 平面 `vxor`（和位）+`vand`（进位）ripple-carry。宽位运算正是 K3 向量强项（无 gather、无 vtype 切换）。
  - `pqf_flip`：平面阈值。e64 m4 宽 `vor/vand/vxor` 借位递推 borrow=(~ai&(bi|borrow))|(bi&borrow)，ge=~borrow 异或入 e。
  - C 侧（`decoder_planes_5.c`/`decoder_planes_2.c`）：整数定点 threshold（非 T2）/ double threshold（T2），sp2 构建，Hamming 权重 popcount。
- 复杂度由 O(R·D) 位提取降为 O(D·n·8) 字宽位运算（n=R/64，约 64× 更少运算）且向量化。TRIKE-2/5/7/9 由 1.58/2.93/1.33/1.94× 提升至 14.9–21.6×（target），与 aarch64（7.4–21.1×）相当或更优。
- 完整 KAT 通过（4 参数）；gf2x clmul 环乘保留。

汇编入口：[asm/gf2.S](../../../../vendor/ngcc-opt-rva23/kem-36/asm/gf2.S)、[asm/decoder.S](../../../../vendor/ngcc-opt-rva23/kem-36/asm/decoder.S)。

配置声明的 ISA 要求：`v`、`zvbc`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| TRIKE-2 | [decoder_planes_2.c](../../../../vendor/ngcc-opt-rva23/kem-36/decoder_planes_2.c)<br>[gf2x_rvv_2.c](../../../../vendor/ngcc-opt-rva23/kem-36/gf2x_rvv_2.c) |
| TRIKE-5 | [decoder_planes_5.c](../../../../vendor/ngcc-opt-rva23/kem-36/decoder_planes_5.c)<br>[gf2x_rvv_5.c](../../../../vendor/ngcc-opt-rva23/kem-36/gf2x_rvv_5.c) |
| TRIKE-7 | [decoder_planes_5.c](../../../../vendor/ngcc-opt-rva23/kem-36/decoder_planes_5.c)<br>[gf2x_rvv_7.c](../../../../vendor/ngcc-opt-rva23/kem-36/gf2x_rvv_7.c) |
| TRIKE-9 | [decoder_planes_5.c](../../../../vendor/ngcc-opt-rva23/kem-36/decoder_planes_5.c)<br>[gf2x_rvv_9.c](../../../../vendor/ngcc-opt-rva23/kem-36/gf2x_rvv_9.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| TRIKE-2 | 15.29× | 90 |
| TRIKE-5 | 15.92× | 90 |
| TRIKE-7 | 18.67× | 90 |
| TRIKE-9 | 21.22× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
