# MAMBA-Viper（kem-21）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-21/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

本候选自带软件 SM3 压缩 `sm3_bit_compress`，用于辅助哈希与 DRNG。改为调用仓库已验证的 **K3 硬件 SM3 压缩内核** [`_shared/sm3/hw_compress.S`](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S)（`pqf_sm3_hw_compress`，zvksh 的 `vsm3c.vi`/`vsm3me.vv` **草案编码**——binutils 正式编码在本板 SIGILL，编码序列取自 Bianbu OpenSSL 3.5.5 libcrypto，Apache-2.0）。

**兼容性逐项核对**：本候选的 SM3 与共享内核所差分校验的 NGCC 参考完全同构——
- IV 相同（`0x7380166F, 0x4914B2B9, 0x172442D7, 0xDA8A0600, 0xA96F30BC, 0x163138AA, 0xE38DEE4D, 0xB0FB0E4E`）
- 变体常量相同（轮 0–15 用 `0x79cc4519`，轮 16–63 用 `0x7a879d8a`）
- 消息大端装载、链式语义相同（`dgst[i] ^= A..H`）
- 函数签名相同：`(unsigned int dgst[8], const unsigned char *msg, unsigned long long blocks)`

因此**只替换 `sm3_bit_compress` 的函数体**为一次内核调用；`sm3_bit_init`、填充、`sm3_bit` 与全部调用方逐字保留。同一候选各参数共用同一份 `auxfunc.c`，故一份替换覆盖全部参数。

该内核在 kem-01 上已记录比参考软件 SM3 快 5.6×；本候选的端到端收益取决于 SM3 在其总耗时中的占比。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-21/asm/sm3.S)（`#include` 共享内核）。配置声明的 ISA 要求：`v`、`zvksh`。接入由 [`tools/wire_shared_sm3.py`](../../../../tools/wire_shared_sm3.py) 生成，写入前断言 IV 与变体常量匹配。

## 第二轮：移植 Toom-Cook 算术核（主要收益）

第一轮只接了 SM3，端到端仅 1.25–1.28×，因为本候选的主体是多项式/矩阵算术而非哈希。aarch64 侧的 overlay 除 SM3 外还替换了整个 `viper_arith.c`（NEON Toom 核），rva23 侧此前漏搬。

参考 `toom_cook_4way` 的结构与 kex-06 MAMBA-NIKE **完全一致**：`N_SB = VIPER_N/4 = 64`，求值点顺序 `inf, 2, 1, -1, 1/2, -1/2, 0`（1/2 点缩放 8 倍），模 2^16 奇逆元同样是 `3^-1=43691、9^-1=36409、15^-1=61167`。因此 [asm/nike.S](../../../../vendor/ngcc-opt-rva23/kem-21/asm/nike.S) 与 kex-06 的同名文件**逐字节相同**（md5 一致），直接复用那份已对精确整数 schoolbook 与参考 Toom-4 差分验证过的内核，取 `k=64`：每个点积恰好是一个 64×64 块，`pqf_nike_conv64` 直接适用。

[glue/viper_arith.c](../../../../vendor/ngcc-opt-rva23/kem-21/glue/viper_arith.c) 移植 aarch64 的平台中立桥接层：
- 秘密向量的七点评估**按行缓存**，`matvec`/`matTvec` 的 K 次乘法复用同一份评估；
- 因 q 整除 2^16，**掩码推迟到整行求和之后**只做一次；
- 完整保留参考的**重叠语义**：`out` 与 `A` 或 `s` 重叠时走逐次乘法 + 立即掩码的回退路径（缓存评估与延迟掩码要求输出不相交）。

参考的 `karatsuba_simple` 递归基例被 64×64 的 e16 m4 `vmul.vx`/`vadd.vv` 块卷积取代，插值用 e16 m2 直线代码，`/12`、`/18`、`/15` 全部化为右移加奇逆元乘。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| MAMBA-Viper-128 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-21/glue/auxfunc.c) + [glue/viper_arith.c](../../../../vendor/ngcc-opt-rva23/kem-21/glue/viper_arith.c) |
| MAMBA-Viper-192 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-21/glue/auxfunc.c) + [glue/viper_arith.c](../../../../vendor/ngcc-opt-rva23/kem-21/glue/viper_arith.c) |
| MAMBA-Viper-256 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-21/glue/auxfunc.c) + [glue/viper_arith.c](../../../../vendor/ngcc-opt-rva23/kem-21/glue/viper_arith.c) |
| MAMBA-Viper-384 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-21/glue/auxfunc.c) + [glue/viper_arith.c](../../../../vendor/ngcc-opt-rva23/kem-21/glue/viper_arith.c) |
| MAMBA-Viper-512 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/kem-21/glue/auxfunc.c) + [glue/viper_arith.c](../../../../vendor/ngcc-opt-rva23/kem-21/glue/viper_arith.c) |

## 验证

- 完整 KAT 通过（5 参数）；配对测量含逐样本正确性与确定性公开输出校验。
- 共享内核此前已对 NGCC 参考 `sm3_bit_compress` 做过差分校验（含变体常量）。
- [tests/verify_arith.c](../../../../vendor/ngcc-opt-rva23/kem-21/tests/verify_arith.c) + [tests/run_verify.sh](../../../../vendor/ngcc-opt-rva23/kem-21/tests/run_verify.sh)：算术核差分，5 个参数集（K=2/3/4/7/9，q=4096/8192）各 1680 例，覆盖 `poly_mul`/`matvec`/`matTvec`/`dot` 的不相交与全部重叠别名路径（out 别名 a、b、s、A[0]），共 8400 例全部 `ALL OK`。测试对参考侧施加同样的别名，因为参考会先 `memset(out[i])` 再读 `A[i][j]`。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs。

| 参数 | 端到端均值提升 | 状态 | N |
| --- | ---: | --- | ---: |
| MAMBA-Viper-128 | 4.147× | target | 90 |
| MAMBA-Viper-192 | 3.773× | target | 90 |
| MAMBA-Viper-256 | 4.061× | target | 90 |
| MAMBA-Viper-384 | 4.278× | target | 90 |
| MAMBA-Viper-512 | 4.478× | target | 90 |

确认运行 `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT 5/5 通过，每侧 90 个样本。**5/5 参数达 `target`（≥3.5×）**，端到端 3.773–4.478×。第一轮仅接 SM3 时为 1.247–1.275×（below_target），第二轮的 Toom 算术核带来约 3.0–3.6× 的增量。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
