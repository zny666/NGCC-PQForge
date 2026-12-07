# NSS-HQC（kem-26）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-26/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- **环乘法**：参考 `ring_mul_by_sparse` 逐 (i,j) 位对 O(N²) 位运算 → 对 sparse 每个置位 XOR dense 的一次循环旋转（同一 GF(2)[x]/(x^N-1) 卷积，O(weight·N/64) 字运算）。`pqf_ring_rot_xor` RVV e64 漏斗移位-XOR；sh==0 单独路径（RVV 移位按 log2(SEW) 掩码，64 位左移会混叠为 0）。N=29443/54493/122579/217901。
- **Reed-Muller 译码**：参考 `rm_decode_symbol` 对 256 符号 ×128 点 ×MULT 重复 → 折叠 MULT 重复为 128 点软向量 + 快速 Walsh-Hadamard 变换（O(128·7)）一次得到全部 256 个 RM(1,7) 符号相关。`pqf_fht128`：len=1,2,4 标量蝶形，len=8,16,32,64 RVV e32 vadd/vsub。符号=(i<<1)|(h[i]<0)，平局取最低符号与参考严格 > 一致；可靠度=max|h|。
- **热点随参数变化**：HQC-128 以 RM 译码为主（FHT 前 ring_mul 优化仅 2×，加 FHT 后 22×）；HQC-512 以 O(N²) 环乘法为主（58.8×）。
- 差分验证：环乘法 60 次（权重 66/100/全随机）+ RM 译码 2000 次随机码字（符号+可靠度）逐位一致。

汇编入口：[asm/ring.S](../../../../vendor/ngcc-opt-rva23/kem-26/asm/ring.S)、[asm/fht.S](../../../../vendor/ngcc-opt-rva23/kem-26/asm/fht.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| HQC-128<br>HQC-256<br>HQC-384<br>HQC-512 | [code_layer_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-26/code_layer_rvv.c)<br>[nss_hqc_core_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-26/nss_hqc_core_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| HQC-128 | 22.05× | 90 |
| HQC-256 | 30.22× | 90 |
| HQC-384 | 44.21× | 90 |
| HQC-512 | 58.74× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
