# Garnet（hash-11）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-11/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Garnet 为 AES 型 SPN 海绵：每轮 subword（16 个独立 AES 单轮）→ mix_column → add_constant → mix_diagonal，状态 16×128bit。
- **墙钟剖面（pcprof）**：参考 `permutation_p_4x4`（含内联 subword/mix_column）占 **70.2%**、`mix_diag_quad` 占 **12.8%**。
- **subword 硬件 AES**（`asm/garnet.S` `pqf_garnet_subword`，zvkned）：参考 T-table `aesround` 恰为标准 AES 中间轮，16 个标量轮（256 次 T-table 查表）折叠为单条 `vaesem.vs`（e32 m8，16 块，轮密钥 .vs 广播）。单独贡献 1.43×。
- **mix_column 向量化**（`pqf_garnet_mixcol`）：GF(2^128) 循环矩阵 [2,3,1,1]，4 列并行（连续 64 字节块），128bit xtime 用 e64 m2 + `vslideup/vslidedown` 处理 lo→hi 进位与掩码归约（poly 0x87）。subword+mix_column 合计 1.72×。
- **mix_diagonal 向量化已测试但回退**：对角四元组需 6 次 `vrgather` 旋转 + 掩码 xtime，开销超过 K3 标量核（~3.75 IPC）对 4 元组 GF128 混合的效率，实测由 1.72× 降至 1.32×，故保留标量 `mix_diag_quad`。
- 结论：Garnet 的 AES 轮适合 zvkned，但小状态 GF(2^128) 混合在 K3 上标量更高效，端到端 1.72×（below_target，诚实归档）。

汇编入口：[asm/garnet.S](../../../../vendor/ngcc-opt-rva23/hash-11/asm/garnet.S)。

配置声明的 ISA 要求：`v`、`zvkned`。

## 覆盖扩展:七个参数集

原先只覆盖 `Garnet_512_Cap1024`。本轮补齐其余 7 个:四个容量变体 `Garnet_512_Cap512/640/768/896`,以及 `Garnet_768`、`Garnet_1024`、`Garnet_1024_DM4x4`。

**关键:不能只扩参数列表。** `CryptHash_Garnet.c` 按 `digest_len_bits` 分派到 `CryptHash_512/768/1024`,所以替换 `/Garnet_512.c` 对 `Garnet_768`/`Garnet_1024` 实例**完全无效**;四个容量变体也各自编译 `Garnet_512_512.c`/`_640`/`_768`/`_896`。每个实例必须替换它自己那份源文件。

**复用现有 asm 内核前逐项核实**(7 个源文件全部一致):

| 核实项 | 结果 |
|---|---|
| `STATE_4x4` | 全为 16 |
| u128 布局 | `garnet_u128_t` 与 `struct garnet_u128_t` 都是 `{uint64_t v[2]}`,同一 16 字节连续布局 |
| `reduction_table_1_MC4` | 全为 `{0x0, 0x87}`(x^128+x^7+x^2+x+1) |
| subword | 全是 16 × `aesround(out, state[i], round_key)` |
| mix_column 索引 | 全为 `col, col+4, col+8, col+12` |
| 乘子 | 全为 `gf128_mul_alpha_aa_MC4`,循环矩阵 [2,3,1,1] |

因此 `pqf_garnet_subword` 与 `pqf_garnet_mixcol` 可直接复用,由 [gen_garnet.py](../../../../vendor/ngcc-opt-rva23/hash-11/gen_garnet.py) 生成 6 份胶水(替换各自的 subword/mix_column 函数体)。**`mix_diagonal` 不动**:它用另一多项式 x^128+x^29+x^15+x^2+1(MD4 乘子),`pqf_garnet_mixcol` 不适用;且此前已实测向量化 mix_diagonal 会由 1.72× 降到 1.32×。

**结果**:8/8 完整 KAT 通过。四个容量变体 **2.72–2.77×,全部 `pass`**;`Garnet_768` 2.22×、`Garnet_1024` 1.88×、`Garnet_1024_DM4x4` 1.89×(below_target,真实增量);`Garnet_512_Cap1024` 1.97×。

`Garnet_1024_DM4x4` 的 KAT 通过——Makefile 提到其作者向量从 512 消息位起与实现不符、原始期望保留在 alignment ledger,本轮实测未出现失败。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Garnet_1024<br>Garnet_1024_DM4x4 | [garnet_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet_1024_rvv.c) |
| Garnet_512_Cap1024 | [garnet512cap1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet512cap1024_rvv.c) |
| Garnet_512_Cap512 | [garnet_512_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet_512_512_rvv.c) |
| Garnet_512_Cap640 | [garnet_512_640_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet_512_640_rvv.c) |
| Garnet_512_Cap768 | [garnet_512_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet_512_768_rvv.c) |
| Garnet_512_Cap896 | [garnet_512_896_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet_512_896_rvv.c) |
| Garnet_768 | [garnet_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet_768_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Garnet_1024 | 1.89× | 90 |
| Garnet_1024_DM4x4 | 1.88× | 90 |
| Garnet_512_Cap1024 | 2.07× | 90 |
| Garnet_512_Cap512 | 2.90× | 90 |
| Garnet_512_Cap640 | 2.86× | 90 |
| Garnet_512_Cap768 | 2.88× | 90 |
| Garnet_512_Cap896 | 2.87× | 90 |
| Garnet_768 | 2.40× | 90 |
验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
