# kem-22 Mithril：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-22` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560862650748928.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Mithril
- 实测实现版本：参考实现
- 参数集：`Mithril-128`, `Mithril-256`, `Mithril-512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-22/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Mithril-128` | 指南 | PASS |
| `Mithril-256` | 指南 | PASS |
| `Mithril-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `Mithril-128` | 密钥生成 | 271.6 k | 101 µs | 9.92e+03 | 101 µs | 29060 (5 × 5812) |
| `Mithril-128` | 封装 | 294.6 k | 109 µs | 9.15e+03 | 109 µs | 28575 (5 × 5715) |
| `Mithril-128` | 解封装 | 317.1 k | 118 µs | 8.5e+03 | 117 µs | 24810 (5 × 4962) |
| `Mithril-256` | 密钥生成 | 647.1 k | 240 µs | 4.16e+03 | 240 µs | 12365 (5 × 2473) |
| `Mithril-256` | 封装 | 736.9 k | 273 µs | 3.66e+03 | 273 µs | 11550 (5 × 2310) |
| `Mithril-256` | 解封装 | 828.5 k | 307 µs | 3.25e+03 | 307 µs | 10185 (5 × 2037) |
| `Mithril-512` | 密钥生成 | 1.95 M | 724 µs | 1.38e+03 | 727 µs | 4305 (5 × 861) |
| `Mithril-512` | 封装 | 2.28 M | 846 µs | 1.18e+03 | 843 µs | 3725 (5 × 745) |
| `Mithril-512` | 解封装 | 2.66 M | 988 µs | 1.01e+03 | 991 µs | 3245 (5 × 649) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Mithril-128` | 密钥生成 | 27924 | 1420 KiB | 1488 KiB |
| `Mithril-128` | 封装 | 27924 | 1424 KiB | 1488 KiB |
| `Mithril-128` | 解封装 | 27924 | 1428 KiB | 1492 KiB |
| `Mithril-256` | 密钥生成 | 28412 | 1424 KiB | 1496 KiB |
| `Mithril-256` | 封装 | 28412 | 1436 KiB | 1500 KiB |
| `Mithril-256` | 解封装 | 28412 | 1440 KiB | 1504 KiB |
| `Mithril-512` | 密钥生成 | 28404 | 1428 KiB | 1512 KiB |
| `Mithril-512` | 封装 | 28404 | 3464 KiB | 3528 KiB |
| `Mithril-512` | 解封装 | 28404 | 1464 KiB | 1528 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `Mithril-128` | 944 | 1136 | 928 | 16 |
| `Mithril-256` | 1648 | 2000 | 1680 | 32 |
| `Mithril-512` | 3056 | 3728 | 3504 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `Mithril-128` | 密钥生成 | 48% | 5.7% | drng 3, pseudoXOF 7 |
| `Mithril-128` | 封装 | 47% | 1.5% | drng 1, pseudoXOF 8 |
| `Mithril-128` | 解封装 | 43% | 0.0% | pseudoXOF 8 |
| `Mithril-256` | 密钥生成 | 36% | 2.4% | drng 3, pseudoXOF 11 |
| `Mithril-256` | 封装 | 32% | 0.6% | drng 1, pseudoXOF 12 |
| `Mithril-256` | 解封装 | 29% | 0.0% | pseudoXOF 12 |
| `Mithril-512` | 密钥生成 | 26% | 0.9% | drng 3, pseudoXOF 19 |
| `Mithril-512` | 封装 | 22% | 0.2% | drng 1, pseudoXOF 20 |
| `Mithril-512` | 解封装 | 20% | 0.0% | pseudoXOF 20 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Mithril-128` | KAT 日志（sha256 `1f2624beb63c59a5…`） | `kat/kem-22/Mithril-128.log` |
| `Mithril-128` | 解封装计时 | `records/kem-22/Mithril-128__dec.json` |
| `Mithril-128` | 封装计时 | `records/kem-22/Mithril-128__enc.json` |
| `Mithril-128` | 密钥生成计时 | `records/kem-22/Mithril-128__keygen.json` |
| `Mithril-128` | 解封装哈希剖析 | `profile/kem-22/Mithril-128__dec.json` |
| `Mithril-128` | 封装哈希剖析 | `profile/kem-22/Mithril-128__enc.json` |
| `Mithril-128` | 密钥生成哈希剖析 | `profile/kem-22/Mithril-128__keygen.json` |
| `Mithril-256` | KAT 日志（sha256 `e2262a019cf345bc…`） | `kat/kem-22/Mithril-256.log` |
| `Mithril-256` | 解封装计时 | `records/kem-22/Mithril-256__dec.json` |
| `Mithril-256` | 封装计时 | `records/kem-22/Mithril-256__enc.json` |
| `Mithril-256` | 密钥生成计时 | `records/kem-22/Mithril-256__keygen.json` |
| `Mithril-256` | 解封装哈希剖析 | `profile/kem-22/Mithril-256__dec.json` |
| `Mithril-256` | 封装哈希剖析 | `profile/kem-22/Mithril-256__enc.json` |
| `Mithril-256` | 密钥生成哈希剖析 | `profile/kem-22/Mithril-256__keygen.json` |
| `Mithril-512` | KAT 日志（sha256 `733eb706f528fc3a…`） | `kat/kem-22/Mithril-512.log` |
| `Mithril-512` | 解封装计时 | `records/kem-22/Mithril-512__dec.json` |
| `Mithril-512` | 封装计时 | `records/kem-22/Mithril-512__enc.json` |
| `Mithril-512` | 密钥生成计时 | `records/kem-22/Mithril-512__keygen.json` |
| `Mithril-512` | 解封装哈希剖析 | `profile/kem-22/Mithril-512__dec.json` |
| `Mithril-512` | 封装哈希剖析 | `profile/kem-22/Mithril-512__enc.json` |
| `Mithril-512` | 密钥生成哈希剖析 | `profile/kem-22/Mithril-512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
