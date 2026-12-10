# lwrdsa（sign-15）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-15/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- lwrdsa 为格基签名（4 参数）。perf：SM3 55% + toom4_32 39% + schoolbook_8 25%（SM3 优化后剩余 Toom 多项式乘）。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng sm3_bit_compress。
- **Toom schoolbook RVV**（`poly_*.c`）：schoolbook_8（N8=8 uint32 MAC）改 RVV vmul.vx+vadd 向量化（每 i 一次向量乘加 res[i..i+8]）。N8=8 短基例收益边际但稳定正。
- 完整 KAT 通过。端到端 128/192/256/512 约 2.0/2.36/1.62/1.48×（below_target），SM3 + Toom RVV 双重收益。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-15/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| lwrdsa128 | [auxfunc_lwrdsa128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa128_rvv.c)<br>[drng_lwrdsa128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa128_rvv.c) |
| lwrdsa192 | [auxfunc_lwrdsa192_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa192_rvv.c)<br>[drng_lwrdsa192_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa192_rvv.c) |
| lwrdsa256 | [auxfunc_lwrdsa256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa256_rvv.c)<br>[drng_lwrdsa256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa256_rvv.c) |
| lwrdsa512 | [auxfunc_lwrdsa512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa512_rvv.c)<br>[drng_lwrdsa512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa512_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| lwrdsa128 | 2.01× | 15 |
| lwrdsa192 | 2.46× | 15 |
| lwrdsa256 | 1.61× | 15 |
| lwrdsa512 | 1.78× | 15 |

## lwrdsa512：三层 Toom-Cook 的 RVV 化

lwrdsa512 此前只接了 SM3（`auxfunc.c`/`drng.c`），`poly.c` 未替换。对已采用构建做 perf 画像显示 **75.6% 的运行时落在 `schoolbook_8`/`toom4_32`/`toom4_128`/`pol_mul`**，即全部剩余热点都在乘法上。

参考是三层嵌套 Toom-Cook-4（512→128→32→8），基例为 8×8 标量 uint64 schoolbook。其评估与插值的每一步都是 uint64 的加/减/乘/移位，因此向量化是**机械的**：e64 lane 精确复现参考的模 2^64 回绕，包括模 2^32 奇逆元（2863311531、954437177、4008636143）与 `>>3`/`>>1`/`>>2`，**不重新推导任何代数**。三层合并为一个按切片长度与子乘积routine参数化的通用层（[gen_poly512.py](../../../../vendor/ngcc-opt-rva23/sign-15/gen_poly512.py) 生成 [poly_lwrdsa512.c](../../../../vendor/ngcc-opt-rva23/sign-15/poly_lwrdsa512.c)）；`pol_mul` 之后的全部函数逐字保留。

评估用 e64m4（16 lane），插值用 e64m2（8 lane，7 个 r 寄存器加 1 个临时量），8×8 基例把 b 常驻一个 e64m2 向量。

**对照实验**：gcc -O2 其实已自动向量化参考的 `toom4_32`（反汇编 78 条向量指令），而 `schoolbook_8` 没有（0 条）。因此另做了一个"只替换 schoolbook_8、Toom 层保留参考"的变体：实测 1.663×，**低于**全替换的 1.798×，故采用全替换版本。

差分：[tests/verify_mul512.c](../../../../vendor/ngcc-opt-rva23/sign-15/tests/verify_mul512.c) + [tests/run_verify512.sh](../../../../vendor/ngcc-opt-rva23/sign-15/tests/run_verify512.sh)，1200 例（400 组随机含负系数、全零、全 Q-1、全 1，以及 c 别名 a / c 别名 b 两种重叠），全部 `ALL OK`。完整 KAT 4/4 通过。

lwrdsa512 由 1.55× 提升到 **1.798×**（增量 1.16×），仍为 `below_target`：SM3 硬件化后剩余耗时分散在采样、编码与乘法之间，乘法只占其中一部分。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
