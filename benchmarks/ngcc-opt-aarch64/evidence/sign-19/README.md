# Phoenix（sign-19）优化说明

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-19/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

SHAKE 路径为固定节点长度的 PRF 与 thash 提供专用 Keccak 入口，向量吸收完整块并精确读取尾部；不同参数通过桥接选择固定长度核心。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-19/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Phoenix-SHAKE-128f | [asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S)<br>[glue/Phoenix-SHAKE-128f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-128f/auxfunc.c)<br>[glue/Phoenix-SHAKE-128f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-128f/drng.c)<br>[glue/phoenix-shake/fips202.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/fips202.c)<br>[glue/phoenix-shake/hash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/hash.c)<br>[glue/phoenix-shake/thash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/thash.c) |
| Phoenix-SHAKE-128s | [asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S)<br>[glue/Phoenix-SHAKE-128s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-128s/auxfunc.c)<br>[glue/Phoenix-SHAKE-128s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-128s/drng.c)<br>[glue/phoenix-shake/fips202.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/fips202.c)<br>[glue/phoenix-shake/hash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/hash.c)<br>[glue/phoenix-shake/thash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/thash.c) |
| Phoenix-SHAKE-192f | [asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S)<br>[glue/Phoenix-SHAKE-192f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-192f/auxfunc.c)<br>[glue/Phoenix-SHAKE-192f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-192f/drng.c)<br>[glue/phoenix-shake/fips202.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/fips202.c)<br>[glue/phoenix-shake/hash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/hash.c)<br>[glue/phoenix-shake/thash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/thash.c) |
| Phoenix-SHAKE-192s | [asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S)<br>[glue/Phoenix-SHAKE-192s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-192s/auxfunc.c)<br>[glue/Phoenix-SHAKE-192s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-192s/drng.c)<br>[glue/phoenix-shake/fips202.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/fips202.c)<br>[glue/phoenix-shake/hash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/hash.c)<br>[glue/phoenix-shake/thash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/thash.c) |
| Phoenix-SHAKE-256f | [asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S)<br>[glue/Phoenix-SHAKE-256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-256f/auxfunc.c)<br>[glue/Phoenix-SHAKE-256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-256f/drng.c)<br>[glue/phoenix-shake/fips202.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/fips202.c)<br>[glue/phoenix-shake/hash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/hash.c)<br>[glue/phoenix-shake/thash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/thash.c) |
| Phoenix-SHAKE-256s | [asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S)<br>[glue/Phoenix-SHAKE-256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-256s/auxfunc.c)<br>[glue/Phoenix-SHAKE-256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-256s/drng.c)<br>[glue/phoenix-shake/fips202.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/fips202.c)<br>[glue/phoenix-shake/hash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/hash.c)<br>[glue/phoenix-shake/thash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/thash.c) |
| Phoenix-SHAKE-384f | [asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S)<br>[glue/Phoenix-SHAKE-384f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-384f/auxfunc.c)<br>[glue/Phoenix-SHAKE-384f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-384f/drng.c)<br>[glue/phoenix-shake/fips202.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/fips202.c)<br>[glue/phoenix-shake/hash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/hash.c)<br>[glue/phoenix-shake/thash.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/phoenix-shake/thash.c) |
| Phoenix-SHAKE-384s | [glue/Phoenix-SHAKE-384s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-384s/auxfunc.c)<br>[glue/Phoenix-SHAKE-384s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-384s/drng.c) |
| Phoenix-SHAKE-512f | [glue/Phoenix-SHAKE-512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-512f/auxfunc.c)<br>[glue/Phoenix-SHAKE-512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-512f/drng.c) |
| Phoenix-SHAKE-512s | [glue/Phoenix-SHAKE-512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-512s/auxfunc.c)<br>[glue/Phoenix-SHAKE-512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SHAKE-512s/drng.c) |
| Phoenix-SM3-128f | [glue/Phoenix-SM3-128f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-128f/auxfunc.c)<br>[glue/Phoenix-SM3-128f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-128f/drng.c)<br>[glue/Phoenix-SM3-128f/sm3_drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-128f/sm3_drng.c) |
| Phoenix-SM3-128s | [glue/Phoenix-SM3-128s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-128s/auxfunc.c)<br>[glue/Phoenix-SM3-128s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-128s/drng.c) |
| Phoenix-SM3-192f | [glue/Phoenix-SM3-192f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-192f/auxfunc.c)<br>[glue/Phoenix-SM3-192f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-192f/drng.c) |
| Phoenix-SM3-192s | [glue/Phoenix-SM3-192s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-192s/auxfunc.c)<br>[glue/Phoenix-SM3-192s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-192s/drng.c) |
| Phoenix-SM3-256f | [glue/Phoenix-SM3-256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-256f/auxfunc.c)<br>[glue/Phoenix-SM3-256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-256f/drng.c) |
| Phoenix-SM3-256s | [glue/Phoenix-SM3-256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-256s/auxfunc.c)<br>[glue/Phoenix-SM3-256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-256s/drng.c) |
| Phoenix-SM3-384f | [glue/Phoenix-SM3-384f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-384f/auxfunc.c)<br>[glue/Phoenix-SM3-384f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-384f/drng.c) |
| Phoenix-SM3-384s | [glue/Phoenix-SM3-384s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-384s/auxfunc.c)<br>[glue/Phoenix-SM3-384s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-384s/drng.c) |
| Phoenix-SM3-512f | [glue/Phoenix-SM3-512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-512f/auxfunc.c)<br>[glue/Phoenix-SM3-512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-512f/drng.c) |
| Phoenix-SM3-512s | [glue/Phoenix-SM3-512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-512s/auxfunc.c)<br>[glue/Phoenix-SM3-512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-512s/drng.c) |
| Phoenix-SM3-384f-PQForge-Wide-v1 | [glue/Phoenix-SM3-384f-PQForge-Wide-v1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-384f-PQForge-Wide-v1/auxfunc.c)<br>[glue/Phoenix-SM3-384f-PQForge-Wide-v1/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-384f-PQForge-Wide-v1/drng.c) |
| Phoenix-SM3-384s-PQForge-Wide-v1 | [glue/Phoenix-SM3-384s-PQForge-Wide-v1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-384s-PQForge-Wide-v1/auxfunc.c)<br>[glue/Phoenix-SM3-384s-PQForge-Wide-v1/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-384s-PQForge-Wide-v1/drng.c) |
| Phoenix-SM3-512f-PQForge-Wide-v1 | [glue/Phoenix-SM3-512f-PQForge-Wide-v1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-512f-PQForge-Wide-v1/auxfunc.c)<br>[glue/Phoenix-SM3-512f-PQForge-Wide-v1/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-512f-PQForge-Wide-v1/drng.c) |
| Phoenix-SM3-512s-PQForge-Wide-v1 | [glue/Phoenix-SM3-512s-PQForge-Wide-v1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-512s-PQForge-Wide-v1/auxfunc.c)<br>[glue/Phoenix-SM3-512s-PQForge-Wide-v1/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-512s-PQForge-Wide-v1/drng.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
