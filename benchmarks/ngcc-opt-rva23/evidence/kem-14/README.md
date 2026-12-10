# DTRU（kem-14）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-14/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

本候选自带软件 SM3 压缩 `sm3_bit_compress`，用于辅助哈希与 DRNG。改为调用仓库已验证的 **K3 硬件 SM3 压缩内核** [`_shared/sm3/hw_compress.S`](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S)（`pqf_sm3_hw_compress`，zvksh 的 `vsm3c.vi`/`vsm3me.vv` **草案编码**——binutils 正式编码在本板 SIGILL，编码序列取自 Bianbu OpenSSL 3.5.5 libcrypto，Apache-2.0）。

**兼容性逐项核对**：本候选的 SM3 与共享内核所差分校验的 NGCC 参考完全同构——
- IV 相同（`0x7380166F, 0x4914B2B9, 0x172442D7, 0xDA8A0600, 0xA96F30BC, 0x163138AA, 0xE38DEE4D, 0xB0FB0E4E`）
- 变体常量相同（轮 0–15 用 `0x79cc4519`，轮 16–63 用 `0x7a879d8a`）
- 消息大端装载、链式语义相同（`dgst[i] ^= A..H`）
- 函数签名相同：`(unsigned int dgst[8], const unsigned char *msg, unsigned long long blocks)`

因此**只替换 `sm3_bit_compress` 的函数体**为一次内核调用；`sm3_bit_init`、填充、`sm3_bit` 与全部调用方逐字保留。同一候选各参数共用同一份源文件，故一份替换覆盖全部参数。

本候选在 `auxfunc.c` 之外，`drng.c` 里还有一份**契约完全相同的第二份** `sm3_bit_compress`，且其 DRNG 被真实 API（不只是 KAT 生成器）调用，因此两份一并接入。

该内核在 kem-01 上已记录比参考软件 SM3 快 5.6×；本候选的端到端收益取决于 SM3 在其总耗时中的占比。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-14/asm/sm3.S)（`#include` 共享内核）。配置声明的 ISA 要求：`v`、`zvksh`。接入由 [`tools/wire_shared_sm3.py`](../../../../tools/wire_shared_sm3.py) 生成，写入前断言 IV 与变体常量匹配。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| DTRU-1024 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/auxfunc.c) + [glue/drng.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/drng.c) |
| DTRU-1024-PACK_PK | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/auxfunc.c) + [glue/drng.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/drng.c) |
| DTRU-1536 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/auxfunc.c) + [glue/drng.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/drng.c) |
| DTRU-1536-PACK_PK | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/auxfunc.c) + [glue/drng.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/drng.c) |
| DTRU-2048 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/auxfunc.c) + [glue/drng.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/drng.c) |
| DTRU-2048-PACK_PK | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/auxfunc.c) + [glue/drng.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/drng.c) |
| DTRU-648 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/auxfunc.c) + [glue/drng.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/drng.c) |
| DTRU-648-PACK_PK | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/auxfunc.c) + [glue/drng.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/drng.c) |
| DTRU-768 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/auxfunc.c) + [glue/drng.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/drng.c) |
| DTRU-768-PACK_PK | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/auxfunc.c) + [glue/drng.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/drng.c) |
| DTRU-Light | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/auxfunc.c) + [glue/drng.c](../../../../vendor/ngcc-opt-rva23/kem-14/glue/drng.c) |

## 验证

- 完整 KAT 通过（11 参数）；配对测量含逐样本正确性与确定性公开输出校验。
- 共享内核此前已对 NGCC 参考 `sm3_bit_compress` 做过差分校验（含变体常量）。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs。

| 参数 | 端到端均值提升 | 状态 | N |
| --- | ---: | --- | ---: |
| DTRU-1024 | 1.301× | below_target | 90 |
| DTRU-1024-PACK_PK | 1.312× | below_target | 90 |
| DTRU-1536 | 1.353× | below_target | 90 |
| DTRU-1536-PACK_PK | 1.271× | below_target | 90 |
| DTRU-2048 | 1.347× | below_target | 90 |
| DTRU-2048-PACK_PK | 1.267× | below_target | 90 |
| DTRU-648 | 1.281× | below_target | 90 |
| DTRU-648-PACK_PK | 1.284× | below_target | 90 |
| DTRU-768 | 1.367× | below_target | 90 |
| DTRU-768-PACK_PK | 1.327× | below_target | 90 |
| DTRU-Light | 1.226× | below_target | 90 |

确认运行 `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替。**诚实记为 below_target**：为真实正收益且 KAT 通过，但未达 2.5× 门槛——SM3 只占本候选总耗时的一部分，其余为 NTT/多项式或大整数运算。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
