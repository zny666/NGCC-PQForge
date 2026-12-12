# UVW-KEM（kem-38）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-38/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- UVW-KEM 为 GF(p) 素域码基 KEM（Q=433/857/1709）。perf 剖面（UVW-KEM-128 参考）：**gf_mul 33.7% + gf_sub 29.8% + gf_add 7.6% ≈ 71% GF(p) 算术**，集中在 systematic_gaussian_elimination 与 uvw_rs_list_decode 的紧循环；这些是 extern 函数（gf_math.c 定义，跨文件调用），调用开销显著。
- **GF(p) 算术宏内联**（`KEM_AlgorithmInstance_*.c`、`list_decoding_*.c`）：在调用方 include gf_math.h 后插入 `gf_mul/gf_add/gf_sub` 宏（statement-expression 复现参考的 16-bit 下溢掩码 mod-q 语义），把域算术内联进高斯消元/译码循环，消除跨文件调用开销；`% UVW_Q` 由编译器折叠为乘移。全 Q×Q 输入差分匹配参考函数。
- **gf_vec_mat_mul 累加 RVV 化**（`asm/gf_accum.S` pqf_gf_accum32 + `gf_math_128.c`）：矩阵向量乘的 `accum[j] += scalar*row[j]` 内循环用 e16→e32 vzext + vmul.vx + vadd 向量化（m4 对齐寄存器）。500 组随机差分匹配。
- 完整 KAT 通过（UVW-KEM-128/256/512）。**UVW-KEM-256/512 已补齐（+2 模块）**：历轮以「基线单样本 ~170 s，qualify 不现实」延后，该数字对 256 高估约 10×（参考表实测流程 256 为 17.49 s、512 为 127.70 s）。本轮用 `--qualify --samples 3 --batches 1 --workers 1 --cpu 2` 测得 **1.65× / 1.81×**，均为正增量但低于 2.5× 及格线，如实记为 `below_target`；完整 KAT 3/3 通过。源码早已接入（同宏内联 + GF 行内核），未新增代码。**kem-38 不在 `performance-policy.json` 排除名单内**（被排除的是 sign-32 UVW 签名）。构建有 1 个参考自带警告：`KEM_AlgorithmInstance_256.c` 在 malloc 失败路径上 `free(I1)`，而 `I1` 是栈数组——该缺陷来自参考源码第 1315 行，overlay 逐字继承，仅在该路径触发，未擅自改动参考语义。
- **GF(p) 行运算 RVV 化（剩余热点复查）**（`asm/uvw_row.S` `pqf_uvw_row_sub_mul`/`pqf_uvw_scale_row`）：优化版 perf 仍显示 systematic_gaussian_elimination 51% + uvw_rs_list_decode 32%。把高斯消元/矩阵求逆/RS 译码的 7 处行内循环（`row_r[c]=gf_sub(row_r[c],gf_mul(factor,row_i[c]))` 与归一化 `gf_mul(row_i[c],inv)`）替换为 Barrett mod-q RVV 行内核：e16 m2（vl=16）→ e32 vzext → e64 vwmulu 乘积 → `vmul.vx` M=floor(2^32/q) + `vsrl` 32 求商 + 条件减 q，再窄化回 u16 并做下溢校正。3000 组随机行差分匹配参考宏。keygen 提升至 ~1.9×。
- 完整 KAT 通过（UVW-KEM-128/256/512）。**UVW-KEM-256/512 已补齐（+2 模块）**：历轮以「基线单样本 ~170 s，qualify 不现实」延后，该数字对 256 高估约 10×（参考表实测流程 256 为 17.49 s、512 为 127.70 s）。本轮用 `--qualify --samples 3 --batches 1 --workers 1 --cpu 2` 测得 **1.65× / 1.81×**，均为正增量但低于 2.5× 及格线，如实记为 `below_target`；完整 KAT 3/3 通过。源码早已接入（同宏内联 + GF 行内核），未新增代码。**kem-38 不在 `performance-policy.json` 排除名单内**（被排除的是 sign-32 UVW 签名）。构建有 1 个参考自带警告：`KEM_AlgorithmInstance_256.c` 在 malloc 失败路径上 `free(I1)`，而 `I1` 是栈数组——该缺陷来自参考源码第 1315 行，overlay 逐字继承，仅在该路径触发，未擅自改动参考语义。
- 剩余热点：decaps 的 rr_dfs/compute_rank 搜索结构（非 GF 行运算）仍主导，端到端 ~1.72×（below_target）；行内核主要收益在 keygen。

汇编入口：[asm/gf_accum.S](../../../../vendor/ngcc-opt-rva23/kem-38/asm/gf_accum.S) · [asm/uvw_row.S](../../../../vendor/ngcc-opt-rva23/kem-38/asm/uvw_row.S)。配置声明的 ISA 要求：`v`。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| UVW-KEM-128 | [KEM_AlgorithmInstance_128.c](../../../../vendor/ngcc-opt-rva23/kem-38/KEM_AlgorithmInstance_128.c) · [list_decoding_128.c](../../../../vendor/ngcc-opt-rva23/kem-38/list_decoding_128.c) · [gf_math_128.c](../../../../vendor/ngcc-opt-rva23/kem-38/gf_math_128.c) |
| UVW-KEM-256 | [KEM_AlgorithmInstance_256.c](../../../../vendor/ngcc-opt-rva23/kem-38/KEM_AlgorithmInstance_256.c) · [list_decoding_256.c](../../../../vendor/ngcc-opt-rva23/kem-38/list_decoding_256.c) · [gf_math_128.c](../../../../vendor/ngcc-opt-rva23/kem-38/gf_math_128.c) |
| UVW-KEM-512 | [KEM_AlgorithmInstance_512.c](../../../../vendor/ngcc-opt-rva23/kem-38/KEM_AlgorithmInstance_512.c) · [list_decoding_512.c](../../../../vendor/ngcc-opt-rva23/kem-38/list_decoding_512.c) · [gf_math_512.c](../../../../vendor/ngcc-opt-rva23/kem-38/gf_math_512.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| UVW-KEM-128 | 1.71x | 15 |
| UVW-KEM-512 | 1.81x | 3 |
| UVW-KEM-256 | 1.65x | 3 |

below_target（GF(p) 宏内联 + RVV 行运算后 keygen ~1.9×，但 decaps 的 rr_dfs 搜索结构仍主导端到端）。验证口径与测量条件见[性能入口说明](../../README.md)。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
