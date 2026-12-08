# kem-24 MORNING-Scabbard：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-24` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560862906601472.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：MORNING-Scabbard
- 实测实现版本：参考实现
- 参数集：`scabbard128`, `scabbard256`, `scabbard512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-24/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `scabbard128` | 指南 | PASS |
| `scabbard256` | 指南 | PASS |
| `scabbard512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `scabbard128` | 密钥生成 | 702.7 k | 261 µs | 3.84e+03 | 261 µs | 11595 (5 × 2319) |
| `scabbard128` | 封装 | 736.4 k | 273 µs | 3.66e+03 | 273 µs | 11525 (5 × 2305) |
| `scabbard128` | 解封装 | 741.5 k | 275 µs | 3.63e+03 | 275 µs | 11455 (5 × 2291) |
| `scabbard256` | 密钥生成 | 1.69 M | 626 µs | 1.6e+03 | 626 µs | 4930 (5 × 986) |
| `scabbard256` | 封装 | 1.81 M | 671 µs | 1.49e+03 | 671 µs | 4630 (5 × 926) |
| `scabbard256` | 解封装 | 1.87 M | 692 µs | 1.44e+03 | 692 µs | 4525 (5 × 905) |
| `scabbard512` | 密钥生成 | 5.05 M | 1.87 ms | 534 | 1.87 ms | 1625 (5 × 325) |
| `scabbard512` | 封装 | 5.50 M | 2.04 ms | 490 | 2.04 ms | 1515 (5 × 303) |
| `scabbard512` | 解封装 | 5.70 M | 2.12 ms | 473 | 2.12 ms | 1490 (5 × 298) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `scabbard128` | 密钥生成 | 24264 | 1416 KiB | 1492 KiB |
| `scabbard128` | 封装 | 24264 | 1432 KiB | 1496 KiB |
| `scabbard128` | 解封装 | 24264 | 1432 KiB | 1496 KiB |
| `scabbard256` | 密钥生成 | 24656 | 1420 KiB | 1512 KiB |
| `scabbard256` | 封装 | 24656 | 1452 KiB | 1516 KiB |
| `scabbard256` | 解封装 | 24656 | 1452 KiB | 1516 KiB |
| `scabbard512` | 密钥生成 | 24448 | 1424 KiB | 1544 KiB |
| `scabbard512` | 封装 | 24448 | 1476 KiB | 1544 KiB |
| `scabbard512` | 解封装 | 24448 | 1484 KiB | 1552 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `scabbard128` | 736 | 1056 | 760 | 16 |
| `scabbard256` | 1616 | 2256 | 1648 | 32 |
| `scabbard512` | 2880 | 4032 | 3072 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `scabbard128` | 密钥生成 | 68% | 1.8% | drng 3, pseudoXOF 92 |
| `scabbard128` | 封装 | 67% | 0.6% | drng 1, pseudoXOF 95 |
| `scabbard128` | 解封装 | 65% | 0.0% | pseudoXOF 93 |
| `scabbard256` | 密钥生成 | 50% | 0.8% | drng 3, pseudoXOF 92 |
| `scabbard256` | 封装 | 49% | 0.2% | drng 1, pseudoXOF 95 |
| `scabbard256` | 解封装 | 46% | 0.0% | pseudoXOF 93 |
| `scabbard512` | 密钥生成 | 49% | 0.3% | drng 3, pseudoXOF 74 |
| `scabbard512` | 封装 | 47% | 0.1% | drng 1, pseudoXOF 77 |
| `scabbard512` | 解封装 | 44% | 0.0% | pseudoXOF 75 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `scabbard128` | KAT 日志（sha256 `7b1369e7ff52f39b…`） | `kat/kem-24/scabbard128.log` |
| `scabbard128` | 解封装计时 | `records/kem-24/scabbard128__dec.json` |
| `scabbard128` | 封装计时 | `records/kem-24/scabbard128__enc.json` |
| `scabbard128` | 密钥生成计时 | `records/kem-24/scabbard128__keygen.json` |
| `scabbard128` | 解封装哈希剖析 | `profile/kem-24/scabbard128__dec.json` |
| `scabbard128` | 封装哈希剖析 | `profile/kem-24/scabbard128__enc.json` |
| `scabbard128` | 密钥生成哈希剖析 | `profile/kem-24/scabbard128__keygen.json` |
| `scabbard256` | KAT 日志（sha256 `6699b5e754a6458d…`） | `kat/kem-24/scabbard256.log` |
| `scabbard256` | 解封装计时 | `records/kem-24/scabbard256__dec.json` |
| `scabbard256` | 封装计时 | `records/kem-24/scabbard256__enc.json` |
| `scabbard256` | 密钥生成计时 | `records/kem-24/scabbard256__keygen.json` |
| `scabbard256` | 解封装哈希剖析 | `profile/kem-24/scabbard256__dec.json` |
| `scabbard256` | 封装哈希剖析 | `profile/kem-24/scabbard256__enc.json` |
| `scabbard256` | 密钥生成哈希剖析 | `profile/kem-24/scabbard256__keygen.json` |
| `scabbard512` | KAT 日志（sha256 `df9b2c4739d687f2…`） | `kat/kem-24/scabbard512.log` |
| `scabbard512` | 解封装计时 | `records/kem-24/scabbard512__dec.json` |
| `scabbard512` | 封装计时 | `records/kem-24/scabbard512__enc.json` |
| `scabbard512` | 密钥生成计时 | `records/kem-24/scabbard512__keygen.json` |
| `scabbard512` | 解封装哈希剖析 | `profile/kem-24/scabbard512__dec.json` |
| `scabbard512` | 封装哈希剖析 | `profile/kem-24/scabbard512__enc.json` |
| `scabbard512` | 密钥生成哈希剖析 | `profile/kem-24/scabbard512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
