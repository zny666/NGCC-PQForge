# Phoenix-SM3（sign-19）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-19/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Phoenix（SPHINCS+ 变体）SM3 系列（10 标准参数 128/192/256/384/512 f/s）。perf：crypto_hashblocks_sm3 占 88.67%（SPHINCS+ 式字节态 SM3，非 auxfunc sm3_bit_compress）。SHAKE 变体为 Keccak（K3 不友好）不纳入。
- **硬件 SM3 桥接**（`asm/sm3.S`，zvksh）：替换 sm3_drng.c 的 crypto_hashblocks_sm3——load_bigendian_32 字节态→字态 dgst[8]，调 pqf_sm3_hw_compress(dgst,in,inlen/64)，store_bigendian_32 回写。**关键**：hw 内核要求 blocks>=1（inlen<64 时跳过），返回 inlen%64 剩余字节（匹配原 SPHINCS+ 增量语义）。
- 完整 KAT 通过。采用 128/192/256 f/s 共 6 参数，端到端 3.05–3.73×（192f/s target，余 pass）；384/512 基线身份待核未纳入本次 qualify。SM3 硬件化主导。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-19/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Phoenix-SM3-128f | [sm3drng_Phoenix-SM3-128f.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-128f.c) |
| Phoenix-SM3-128s | [sm3drng_Phoenix-SM3-128s.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-128s.c) |
| Phoenix-SM3-192f | [sm3drng_Phoenix-SM3-192f.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-192f.c) |
| Phoenix-SM3-192s | [sm3drng_Phoenix-SM3-192s.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-192s.c) |
| Phoenix-SM3-256f | [sm3drng_Phoenix-SM3-256f.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-256f.c) |
| Phoenix-SM3-256s | [sm3drng_Phoenix-SM3-256s.c](../../../../vendor/ngcc-opt-rva23/sign-19/sm3drng_Phoenix-SM3-256s.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Phoenix-SM3-128f | 3.09× | 15 |
| Phoenix-SM3-128s | 3.03× | 15 |
| Phoenix-SM3-192f | 3.76× | 15 |
| Phoenix-SM3-192s | 3.63× | 15 |
| Phoenix-SM3-256f | 3.32× | 15 |
| Phoenix-SM3-256s | 3.26× | 15 |
验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。

## 参数范围更正：restricted 与 Wide-v1

配置此前声明了 `Phoenix-SM3-384f/384s/512f/512s`，但它们在 `benchmarks/data/rva23/performance.json` 中是 **`restricted`**（`instance` 为 `null`），官方受限、不可采用；测量工具因此正确地跳过，本轮 10 个声明参数只测出 6 个。已把这 4 个参数及其胶水从配置与目录中移除。

真正可采用的是同名 **`-PQForge-Wide-v1`** 变体（4 个模块，状态 `pass`，另加 `pqforge_sm3wide.c` 与 `-DALLOW_DEEP_TREES`）。它们**不能复用现有胶水**：其 `sm3_drng.c` 用的是另一套 API（`sm3_inc_init`/`sm3_inc_blocks`，状态为 32 字节数组，内部 `crypto_hashblocks_sm3`），与共享内核要求的 `sm3_bit_compress(unsigned int dgst[8], const unsigned char*, unsigned long long)` 契约不同。覆盖它们需要另写胶水，属后续工作。

本轮 6 个参数完整 KAT 通过，端到端 3.03–3.74×（192f/192s 达 `target`）。
