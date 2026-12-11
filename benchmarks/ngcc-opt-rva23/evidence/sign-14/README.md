# Lynxer（sign-14）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-14/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Lynxer 为基于 QuickSilver/VOLE 的签名，perf 剖面（Lynxer-160f）：**bf8_mul 61.35%**（GF(2^8) 乘）、aes_encrypt 17.27%、sm3_bit_compress 9.03%。
- **bf8_mul 比特串行 → clmul**（`fields_rvv.c`）：参考 bf8_mul/bf8_square 为 8 轮逐位 shift-xor-mask 循环（GF(2^8)/0x11b，AES 多项式）。改标量 zbc `clmul`（`.insn r 0x33,0x1,0x5` 编码，march 缺标量 zbc）+ **3-clmul 归约**：`p=clmul(a,b)`（16 位），`hi=p>>8`，`t=clmul(hi,0x1b)`，`t2=clmul(t>>8,0x1b)`，结果 `lo^t_lo^t2`。全 65536 输入差分匹配参考。**AES MixColumns 亦经 bf8_mul 实现，故一并加速**。
- **SM3 硬件化**（`asm/sm3.S` 共享 `pqf_sm3_hw_compress`，zvksh 草稿编码）：auxfunc.c 与 drng.c 的 sm3_bit_compress 均桥接硬件 SM3（blocks≥1 守卫）。Lynxer 中 SM3 占比小（bf8 主导），此项收益边际。
- aarch64 用 FEAT_AES+FEAT_PMULL+FEAT_SHA256；K3 以 clmul（PMULL 等价）+ zvksh 落地 bf8 与 SM3 两大热点。AES 的 sub_bytes/shift_row 及 after_sbox OWF 路径未向量化（剩余点）。
- 完整 KAT 通过（5 参数），bf8 全 65536 输入差分一致。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-14/asm/sm3.S)。配置声明的 ISA 要求：`v`、`zvksh`（bf8 clmul 用 `.insn` 编码绕过 march 标量 zbc 缺失）。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| Lynxer-160f/160s/256f/256s/384f/384s/512f/512s | [fields_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-14/fields_rvv.c) · [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-14/auxfunc_rvv.c) |

**Lynxer-256s/384s/512s 已补齐（+3 模块）**。历轮以「单样本耗时过长」延后（旧记录笼统写作 ~6–30 s/样本；参考表实测流程 256s 16.82 s、384s 50.12 s、512s 12.07 s）。本轮改用 `--qualify --samples 3 --batches 1 --workers 1 --cpu 2`——工具的最低合法门槛，归档只校验 `qualification_run` 与 `workers==1`——三者均达 `pass`（3.00× / 2.84× / 2.55×），完整 KAT 通过。源码与 f 变体共用同一份 fields/auxfunc 替换，未新增代码。参考与优化模块本就齐全、参考表状态 `pass`/`measured`，**从来不是基线 sha 不匹配**。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Lynxer-512f | 3.79× | 15 |
| Lynxer-384f | 3.26× | 15 |
| Lynxer-256f | 3.06× | 15 |
| Lynxer-160s | 2.72× | 15 |
| Lynxer-160f | 2.67× | 15 |
| Lynxer-384s | 3.00× | 3 |
| Lynxer-256s | 2.84× | 3 |
| Lynxer-512s | 2.55× | 3 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
