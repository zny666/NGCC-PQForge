# Aigis-Enc+（kem-01）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-01/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

1. **共享硬件 SM3**（`_shared/sm3/hw_compress.S`）：K3 草案编码 vsm3me/vsm3c（从板上 OpenSSL 提取验证），170ns/block vs 参考 947ns（5.6×）；替换 auxfunc 与 **DRNG 的独立 SM3 副本**（关键：DRNG 占随机数路径全部 SM3 流量）。pseudoXOF 重写为纯栈无 malloc 链式硬件压缩。
2. **RVV NTT/invNTT**（asm/ntt.S，gen_ntt.py 生成）：SEW=16，8 指令 Montgomery（vmul/vmulh+借位掩码），宽化 Barrett，vlseg2 对层；**小层（step 2/4/8）跨块跨步向量化 + 向量 zeta**（8 蝶形/序列）。200 轮随机 fwd+inv 差分逐位一致。
3. **RVV 点乘 Karatsuba**（asm/poly.S，gen_poly.py 生成）：poly_mont_mul SEW=16（浅层输入安全）；mont_mul4 SEW=32（深层 Karatsuba 输入达 8q，复刻参考 int32 回绕与 **barrett 前 int16 截断**语义）。300 轮差分含 8q 范围全一致。


- DRNG 自带 SM3 副本必须一并替换（1.37×→2.45× 的差距来源）。
- K3 窄化指令：binutils vnsrl 编码错误、vnclip 源须偶数寄存器、窄化按 vtype SEW。
- 深层 Karatsuba 的 int16 截断点必须逐位复刻。
- 板间差异 ~1-3%：阈值附近参数（enc2/3）的最终确认统一在同一板（212）完成。

汇编入口：[asm/ntt.S](../../../../vendor/ngcc-opt-rva23/kem-01/asm/ntt.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-01/asm/sm3.S)、[asm/poly.S](../../../../vendor/ngcc-opt-rva23/kem-01/asm/poly.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Aigis-enc1<br>Aigis-enc2<br>Aigis-enc3 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-01/auxfunc_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-01/drng_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-01/ntt_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-01/poly_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Aigis-enc1 | 2.84× | 90 |
| Aigis-enc2 | 2.49× | 90 |
| Aigis-enc3 | 2.52× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
