# kem-29 Polar-KEM：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-29` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560872041795584.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Polar-KEM
- 实测实现版本：参考实现
- 参数集：`PolarKEM-128`, `PolarKEM-256`, `PolarKEM-512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 时钟 | 固定 2.71 GHz（调频策略为 performance，最低频率 = 最高频率），关闭加速，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 评测开始 / 结束时间（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-29/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `PolarKEM-128` | 指南 | PASS |
| `PolarKEM-256` | 指南 | PASS |
| `PolarKEM-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `PolarKEM-128` | 密钥生成 | 158.4 k | 58.8 µs | 1.7e+04 | 58.5 µs | 50315 (5 × 10063) |
| `PolarKEM-128` | 封装 | 495.7 k | 184 µs | 5.44e+03 | 183 µs | 16845 (5 × 3369) |
| `PolarKEM-128` | 解封装 | 985.7 k | 366 µs | 2.73e+03 | 364 µs | 8605 (5 × 1721) |
| `PolarKEM-256` | 密钥生成 | 309.4 k | 115 µs | 8.71e+03 | 115 µs | 26610 (5 × 5322) |
| `PolarKEM-256` | 封装 | 619.8 k | 230 µs | 4.35e+03 | 230 µs | 13020 (5 × 2604) |
| `PolarKEM-256` | 解封装 | 1.25 M | 464 µs | 2.16e+03 | 462 µs | 6690 (5 × 1338) |
| `PolarKEM-512` | 密钥生成 | 612.2 k | 227 µs | 4.4e+03 | 227 µs | 13635 (5 × 2727) |
| `PolarKEM-512` | 封装 | 1.23 M | 455 µs | 2.2e+03 | 452 µs | 6890 (5 × 1378) |
| `PolarKEM-512` | 解封装 | 2.46 M | 915 µs | 1.09e+03 | 912 µs | 3430 (5 × 686) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `PolarKEM-128` | 密钥生成 | 23948 | 1416 KiB | 1484 KiB |
| `PolarKEM-128` | 封装 | 23948 | 1424 KiB | 1492 KiB |
| `PolarKEM-128` | 解封装 | 23948 | 1424 KiB | 1492 KiB |
| `PolarKEM-256` | 密钥生成 | 24396 | 1420 KiB | 1488 KiB |
| `PolarKEM-256` | 封装 | 24396 | 1432 KiB | 1500 KiB |
| `PolarKEM-256` | 解封装 | 24396 | 1432 KiB | 1500 KiB |
| `PolarKEM-512` | 密钥生成 | 24844 | 1428 KiB | 1496 KiB |
| `PolarKEM-512` | 封装 | 24844 | 1444 KiB | 1512 KiB |
| `PolarKEM-512` | 解封装 | 24844 | 1448 KiB | 1516 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `PolarKEM-128` | 1024 | 2048 | 768 | 16 |
| `PolarKEM-256` | 2048 | 4096 | 1280 | 32 |
| `PolarKEM-512` | 4096 | 8192 | 2304 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `PolarKEM-128` | 密钥生成 | 94% | 5.4% | drng 2, pseudoXOF 2, sm3hash 1 |
| `PolarKEM-128` | 封装 | 94% | 0.8% | drng 1, pseudoXOF 6, sm3hash 3 |
| `PolarKEM-128` | 解封装 | 96% | 0.0% | pseudoXOF 10, sm3hash 5 |
| `PolarKEM-256` | 密钥生成 | 97% | 2.8% | drng 2, pseudoXOF 2, sm3hash 1 |
| `PolarKEM-256` | 封装 | 92% | 0.7% | drng 1, pseudoXOF 6, sm3hash 3 |
| `PolarKEM-256` | 解封装 | 94% | 0.0% | pseudoXOF 10, sm3hash 5 |
| `PolarKEM-512` | 密钥生成 | 98% | 1.4% | drng 2, pseudoXOF 2, sm3hash 1 |
| `PolarKEM-512` | 封装 | 92% | 0.5% | drng 1, pseudoXOF 7, sm3hash 3 |
| `PolarKEM-512` | 解封装 | 94% | 0.0% | pseudoXOF 12, sm3hash 5 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `PolarKEM-128` | KAT 日志（sha256 `c2502fa32beacfb5…`） | `kat/kem-29/PolarKEM-128.log` |
| `PolarKEM-128` | 解封装计时 | `records/kem-29/PolarKEM-128__dec.json` |
| `PolarKEM-128` | 封装计时 | `records/kem-29/PolarKEM-128__enc.json` |
| `PolarKEM-128` | 密钥生成计时 | `records/kem-29/PolarKEM-128__keygen.json` |
| `PolarKEM-128` | 解封装哈希剖析 | `profile/kem-29/PolarKEM-128__dec.json` |
| `PolarKEM-128` | 封装哈希剖析 | `profile/kem-29/PolarKEM-128__enc.json` |
| `PolarKEM-128` | 密钥生成哈希剖析 | `profile/kem-29/PolarKEM-128__keygen.json` |
| `PolarKEM-256` | KAT 日志（sha256 `1548f7e7f0f51ab9…`） | `kat/kem-29/PolarKEM-256.log` |
| `PolarKEM-256` | 解封装计时 | `records/kem-29/PolarKEM-256__dec.json` |
| `PolarKEM-256` | 封装计时 | `records/kem-29/PolarKEM-256__enc.json` |
| `PolarKEM-256` | 密钥生成计时 | `records/kem-29/PolarKEM-256__keygen.json` |
| `PolarKEM-256` | 解封装哈希剖析 | `profile/kem-29/PolarKEM-256__dec.json` |
| `PolarKEM-256` | 封装哈希剖析 | `profile/kem-29/PolarKEM-256__enc.json` |
| `PolarKEM-256` | 密钥生成哈希剖析 | `profile/kem-29/PolarKEM-256__keygen.json` |
| `PolarKEM-512` | KAT 日志（sha256 `6ae84953cf4f7c37…`） | `kat/kem-29/PolarKEM-512.log` |
| `PolarKEM-512` | 解封装计时 | `records/kem-29/PolarKEM-512__dec.json` |
| `PolarKEM-512` | 封装计时 | `records/kem-29/PolarKEM-512__enc.json` |
| `PolarKEM-512` | 密钥生成计时 | `records/kem-29/PolarKEM-512__keygen.json` |
| `PolarKEM-512` | 解封装哈希剖析 | `profile/kem-29/PolarKEM-512__dec.json` |
| `PolarKEM-512` | 封装哈希剖析 | `profile/kem-29/PolarKEM-512__enc.json` |
| `PolarKEM-512` | 密钥生成哈希剖析 | `profile/kem-29/PolarKEM-512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
