# kem-21 MAMBA-Viper：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-21` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560854052425728.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：MAMBA-Viper
- 测量的实现版本：参考实现
- 参数集：`MAMBA-Viper-128`, `MAMBA-Viper-192`, `MAMBA-Viper-256`, `MAMBA-Viper-384`, `MAMBA-Viper-512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 频率 | 固定 2.71 GHz（调速器为 performance，最低 = 最高），关闭 boost，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 测量活动开始 / 结束（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-21/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `MAMBA-Viper-128` | 指南 | PASS |
| `MAMBA-Viper-192` | 指南 | PASS |
| `MAMBA-Viper-256` | 指南 | PASS |
| `MAMBA-Viper-384` | 指南 | PASS |
| `MAMBA-Viper-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `MAMBA-Viper-128` | keygen | 174.9 k | 64.9 µs | 1.54e+04 | 64.9 µs | 41380 (5 × 8276) |
| `MAMBA-Viper-128` | enc | 271.4 k | 101 µs | 9.93e+03 | 101 µs | 30890 (5 × 6178) |
| `MAMBA-Viper-128` | dec | 319.1 k | 118 µs | 8.45e+03 | 118 µs | 24595 (5 × 4919) |
| `MAMBA-Viper-192` | keygen | 375.1 k | 139 µs | 7.18e+03 | 139 µs | 19090 (5 × 3818) |
| `MAMBA-Viper-192` | enc | 506.2 k | 188 µs | 5.32e+03 | 188 µs | 16430 (5 × 3286) |
| `MAMBA-Viper-192` | dec | 568.6 k | 211 µs | 4.74e+03 | 211 µs | 14535 (5 × 2907) |
| `MAMBA-Viper-256` | keygen | 625.2 k | 232 µs | 4.31e+03 | 231 µs | 12965 (5 × 2593) |
| `MAMBA-Viper-256` | enc | 781.4 k | 290 µs | 3.45e+03 | 290 µs | 10615 (5 × 2123) |
| `MAMBA-Viper-256` | dec | 862.3 k | 320 µs | 3.13e+03 | 316 µs | 9805 (5 × 1961) |
| `MAMBA-Viper-384` | keygen | 1.83 M | 678 µs | 1.48e+03 | 677 µs | 4355 (5 × 871) |
| `MAMBA-Viper-384` | enc | 2.10 M | 780 µs | 1.28e+03 | 779 µs | 4065 (5 × 813) |
| `MAMBA-Viper-384` | dec | 2.23 M | 826 µs | 1.21e+03 | 823 µs | 3800 (5 × 760) |
| `MAMBA-Viper-512` | keygen | 2.94 M | 1.09 ms | 915 | 1.09 ms | 2585 (5 × 517) |
| `MAMBA-Viper-512` | enc | 3.29 M | 1.22 ms | 818 | 1.22 ms | 2565 (5 × 513) |
| `MAMBA-Viper-512` | dec | 3.43 M | 1.27 ms | 786 | 1.27 ms | 2470 (5 × 494) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `MAMBA-Viper-128` | keygen | 36344 | 1428 KiB | 1504 KiB |
| `MAMBA-Viper-128` | enc | 36344 | 1440 KiB | 1504 KiB |
| `MAMBA-Viper-128` | dec | 36344 | 1444 KiB | 1508 KiB |
| `MAMBA-Viper-192` | keygen | 36432 | 1428 KiB | 1508 KiB |
| `MAMBA-Viper-192` | enc | 36432 | 1448 KiB | 1516 KiB |
| `MAMBA-Viper-192` | dec | 36432 | 1448 KiB | 1516 KiB |
| `MAMBA-Viper-256` | keygen | 35984 | 1432 KiB | 1520 KiB |
| `MAMBA-Viper-256` | enc | 35984 | 1456 KiB | 1524 KiB |
| `MAMBA-Viper-256` | dec | 35984 | 1456 KiB | 1524 KiB |
| `MAMBA-Viper-384` | keygen | 36192 | 1436 KiB | 1556 KiB |
| `MAMBA-Viper-384` | enc | 36192 | 1496 KiB | 1568 KiB |
| `MAMBA-Viper-384` | dec | 36192 | 1496 KiB | 1568 KiB |
| `MAMBA-Viper-512` | keygen | 36376 | 1440 KiB | 1592 KiB |
| `MAMBA-Viper-512` | enc | 36376 | 1536 KiB | 1608 KiB |
| `MAMBA-Viper-512` | dec | 36376 | 1536 KiB | 1608 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `MAMBA-Viper-128` | 608 | 1424 | 736 | 16 |
| `MAMBA-Viper-192` | 992 | 2200 | 1088 | 24 |
| `MAMBA-Viper-256` | 1312 | 2912 | 1472 | 32 |
| `MAMBA-Viper-384` | 2496 | 5488 | 2656 | 48 |
| `MAMBA-Viper-512` | 3200 | 7040 | 3456 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only** — `shake*` 名称对应 pseudoXOF 的包装函数

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `MAMBA-Viper-128` | keygen | 55% | 7.3% | drng 3, pseudoXOF 8 |
| `MAMBA-Viper-128` | enc | 59% | 1.6% | drng 1, pseudoXOF 14 |
| `MAMBA-Viper-128` | dec | 57% | 0.0% | pseudoXOF 12 |
| `MAMBA-Viper-192` | keygen | 57% | 3.4% | drng 3, pseudoXOF 14 |
| `MAMBA-Viper-192` | enc | 57% | 0.8% | drng 1, pseudoXOF 20 |
| `MAMBA-Viper-192` | dec | 54% | 0.0% | pseudoXOF 18 |
| `MAMBA-Viper-256` | keygen | 56% | 2.0% | drng 3, pseudoXOF 22 |
| `MAMBA-Viper-256` | enc | 55% | 0.5% | drng 1, pseudoXOF 28 |
| `MAMBA-Viper-256` | dec | 52% | 0.0% | pseudoXOF 26 |
| `MAMBA-Viper-384` | keygen | 57% | 0.8% | drng 3, pseudoXOF 58 |
| `MAMBA-Viper-384` | enc | 56% | 0.3% | drng 1, pseudoXOF 64 |
| `MAMBA-Viper-384` | dec | 53% | 0.0% | pseudoXOF 62 |
| `MAMBA-Viper-512` | keygen | 56% | 0.5% | drng 3, pseudoXOF 92 |
| `MAMBA-Viper-512` | enc | 55% | 0.2% | drng 1, pseudoXOF 98 |
| `MAMBA-Viper-512` | dec | 53% | 0.0% | pseudoXOF 96 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `MAMBA-Viper-128` | KAT 日志（sha256 `3d04b7000fb8fbd8…`） | `kat/kem-21/MAMBA-Viper-128.log` |
| `MAMBA-Viper-128` | 解封装计时 | `records/kem-21/MAMBA-Viper-128__dec.json` |
| `MAMBA-Viper-128` | 封装计时 | `records/kem-21/MAMBA-Viper-128__enc.json` |
| `MAMBA-Viper-128` | 密钥生成计时 | `records/kem-21/MAMBA-Viper-128__keygen.json` |
| `MAMBA-Viper-128` | 解封装哈希剖析 | `profile/kem-21/MAMBA-Viper-128__dec.json` |
| `MAMBA-Viper-128` | 封装哈希剖析 | `profile/kem-21/MAMBA-Viper-128__enc.json` |
| `MAMBA-Viper-128` | 密钥生成哈希剖析 | `profile/kem-21/MAMBA-Viper-128__keygen.json` |
| `MAMBA-Viper-192` | KAT 日志（sha256 `a449fd93f0139985…`） | `kat/kem-21/MAMBA-Viper-192.log` |
| `MAMBA-Viper-192` | 解封装计时 | `records/kem-21/MAMBA-Viper-192__dec.json` |
| `MAMBA-Viper-192` | 封装计时 | `records/kem-21/MAMBA-Viper-192__enc.json` |
| `MAMBA-Viper-192` | 密钥生成计时 | `records/kem-21/MAMBA-Viper-192__keygen.json` |
| `MAMBA-Viper-192` | 解封装哈希剖析 | `profile/kem-21/MAMBA-Viper-192__dec.json` |
| `MAMBA-Viper-192` | 封装哈希剖析 | `profile/kem-21/MAMBA-Viper-192__enc.json` |
| `MAMBA-Viper-192` | 密钥生成哈希剖析 | `profile/kem-21/MAMBA-Viper-192__keygen.json` |
| `MAMBA-Viper-256` | KAT 日志（sha256 `38cc69f4ca95b0f0…`） | `kat/kem-21/MAMBA-Viper-256.log` |
| `MAMBA-Viper-256` | 解封装计时 | `records/kem-21/MAMBA-Viper-256__dec.json` |
| `MAMBA-Viper-256` | 封装计时 | `records/kem-21/MAMBA-Viper-256__enc.json` |
| `MAMBA-Viper-256` | 密钥生成计时 | `records/kem-21/MAMBA-Viper-256__keygen.json` |
| `MAMBA-Viper-256` | 解封装哈希剖析 | `profile/kem-21/MAMBA-Viper-256__dec.json` |
| `MAMBA-Viper-256` | 封装哈希剖析 | `profile/kem-21/MAMBA-Viper-256__enc.json` |
| `MAMBA-Viper-256` | 密钥生成哈希剖析 | `profile/kem-21/MAMBA-Viper-256__keygen.json` |
| `MAMBA-Viper-384` | KAT 日志（sha256 `1b41d53bacd29e46…`） | `kat/kem-21/MAMBA-Viper-384.log` |
| `MAMBA-Viper-384` | 解封装计时 | `records/kem-21/MAMBA-Viper-384__dec.json` |
| `MAMBA-Viper-384` | 封装计时 | `records/kem-21/MAMBA-Viper-384__enc.json` |
| `MAMBA-Viper-384` | 密钥生成计时 | `records/kem-21/MAMBA-Viper-384__keygen.json` |
| `MAMBA-Viper-384` | 解封装哈希剖析 | `profile/kem-21/MAMBA-Viper-384__dec.json` |
| `MAMBA-Viper-384` | 封装哈希剖析 | `profile/kem-21/MAMBA-Viper-384__enc.json` |
| `MAMBA-Viper-384` | 密钥生成哈希剖析 | `profile/kem-21/MAMBA-Viper-384__keygen.json` |
| `MAMBA-Viper-512` | KAT 日志（sha256 `cce2cbae77f855c5…`） | `kat/kem-21/MAMBA-Viper-512.log` |
| `MAMBA-Viper-512` | 解封装计时 | `records/kem-21/MAMBA-Viper-512__dec.json` |
| `MAMBA-Viper-512` | 封装计时 | `records/kem-21/MAMBA-Viper-512__enc.json` |
| `MAMBA-Viper-512` | 密钥生成计时 | `records/kem-21/MAMBA-Viper-512__keygen.json` |
| `MAMBA-Viper-512` | 解封装哈希剖析 | `profile/kem-21/MAMBA-Viper-512__dec.json` |
| `MAMBA-Viper-512` | 封装哈希剖析 | `profile/kem-21/MAMBA-Viper-512__enc.json` |
| `MAMBA-Viper-512` | 密钥生成哈希剖析 | `profile/kem-21/MAMBA-Viper-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
