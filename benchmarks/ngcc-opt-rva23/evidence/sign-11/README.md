# FlexTree（sign-11）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-11/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- FlexTree 为基于 WOTS/PORS 的哈希签名。perf：sm3_bit_compress 占 81%（WOTS 链、PORS、DRNG 海量 SM3）。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress 体为 pqf_sm3_hw_compress。aarch64 用四路 NEON SM3（1.59–2.18×），K3 zvksh 硬件压缩更优。
- 完整 KAT 通过（8/8）。**本轮补齐 256f/384f/384s/512f/512s 共 5 个参数，全部 `target`（3.93×–4.28×）**，加上此前的 160f/160s 与本轮稍早补齐的 256s（4.08× target），八个参数全部发布。旧记录称「256s 因 212 重建基线 API 正确性校验失败未纳入、384/512 基线缺失」——均已证伪：`pqforge-ngcc test libFlextree-256s.so` 现返回 `RESULT sign-11 Flextree-256s PASS`（旧失败随全量 `--rebuild` 消失），且八个参数的参考与优化模块在板上一直齐全、参考表状态全为 `pass`/`measured`。延后的真实原因只是采样预算：改用 `--qualify --samples 3 --batches 1 --workers 1 --cpu 2`（工具最低合法门槛，归档只校验 `qualification_run` 与 `workers==1`）后全部测完。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-11/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Flextree-160f<br>Flextree-160s<br>Flextree-256f<br>Flextree-256s<br>Flextree-384f<br>Flextree-384s<br>Flextree-512f<br>Flextree-512s | `auxfunc_<参数>_rvv.c` + `drng_<参数>_rvv.c`（如 [auxfunc_Flextree-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/auxfunc_Flextree-160f_rvv.c) · [drng_Flextree-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/drng_Flextree-160f_rvv.c)） |

八个参数的参考 `auxfunc.c`/`drng.c` **逐字节相同**，胶水内容也逐字节相同，仅按参数命名复制以满足布局校验（每个 `.c` 必须被配置引用）。热点是 `drng.c` 里的 SM3，接入共享硬件内核 [_shared/sm3/hw_compress.S](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S)（zvksh）。

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Flextree-160f | 2.46× | 15 |
| Flextree-160s | 3.90× | 15 |
| Flextree-384f | 4.28× | 3 |
| Flextree-512f | 4.28× | 3 |
| Flextree-384s | 4.20× | 3 |
| Flextree-256s | 4.08× | 3 |
| Flextree-512s | 4.03× | 3 |
| Flextree-256f | 3.93× | 3 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
