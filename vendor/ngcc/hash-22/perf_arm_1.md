# hash-22 Pavelor: A Highly Secure Hash Algorithm for Software Implementation：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-22` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101536571221692416.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：Pavelor: A Highly Secure Hash Algorithm for Software Implementation
- 测量的实现版本：参考实现
- 参数集：`Pavelor-512`, `Pavelor-768`, `Pavelor-1024`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 频率 | 固定 2.71 GHz（调速器为 performance，最低 = 最高），关闭 boost，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake version 4.2.3 |
| 测量活动开始 / 结束（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-22/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `Pavelor-512` | guide | PASS |
| `Pavelor-768` | guide | PASS |
| `Pavelor-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `Pavelor-512` | 32 B | 36.9 k | 1151.6 | 13.7 µs | 2.3 | 100000 (5 × 20000) |
| `Pavelor-512` | 128 B | 39.4 k | 307.6 | 14.6 µs | 8.8 | 100000 (5 × 20000) |
| `Pavelor-512` | 512 B | 111.2 k | 217.2 | 41.3 µs | 12.4 | 68185 (5 × 13637) |
| `Pavelor-512` | 1024 B | 217.9 k | 212.8 | 80.8 µs | 12.7 | 37040 (5 × 7408) |
| `Pavelor-512` | 4096 B | 795.9 k | 194.3 | 295 µs | 13.9 | 10610 (5 × 2122) |
| `Pavelor-512` | 8192 B | 1.55 M | 189.6 | 576 µs | 14.2 | 4805 (5 × 961) |
| `Pavelor-512` | 16384 B | 3.09 M | 188.7 | 1.15 ms | 14.3 | 2740 (5 × 548) |
| `Pavelor-512` | 65536 B | 12.29 M | 187.5 | 4.56 ms | 14.4 | 680 (5 × 136) |
| `Pavelor-768` | 32 B | 36.7 k | 1147.9 | 13.6 µs | 2.3 | 100000 (5 × 20000) |
| `Pavelor-768` | 128 B | 72.2 k | 564.4 | 26.8 µs | 4.8 | 100000 (5 × 20000) |
| `Pavelor-768` | 512 B | 179.8 k | 351.2 | 66.7 µs | 7.7 | 45455 (5 × 9091) |
| `Pavelor-768` | 1024 B | 323.6 k | 316.0 | 120 µs | 8.5 | 25975 (5 × 5195) |
| `Pavelor-768` | 4096 B | 1.18 M | 288.8 | 439 µs | 9.3 | 7150 (5 × 1430) |
| `Pavelor-768` | 8192 B | 2.34 M | 285.1 | 867 µs | 9.5 | 3640 (5 × 728) |
| `Pavelor-768` | 16384 B | 4.65 M | 283.7 | 1.72 ms | 9.5 | 1820 (5 × 364) |
| `Pavelor-768` | 65536 B | 18.39 M | 280.6 | 6.82 ms | 9.6 | 465 (5 × 93) |
| `Pavelor-1024` | 32 B | 72.6 k | 2269.0 | 26.9 µs | 1.2 | 100000 (5 × 20000) |
| `Pavelor-1024` | 128 B | 143.0 k | 1117.4 | 53.1 µs | 2.4 | 57010 (5 × 11402) |
| `Pavelor-1024` | 512 B | 357.5 k | 698.3 | 133 µs | 3.9 | 23015 (5 × 4603) |
| `Pavelor-1024` | 1024 B | 643.8 k | 628.7 | 239 µs | 4.3 | 12695 (5 × 2539) |
| `Pavelor-1024` | 4096 B | 2.38 M | 580.1 | 882 µs | 4.6 | 3565 (5 × 713) |
| `Pavelor-1024` | 8192 B | 4.66 M | 569.4 | 1.73 ms | 4.7 | 1815 (5 × 363) |
| `Pavelor-1024` | 16384 B | 9.29 M | 566.9 | 3.45 ms | 4.8 | 915 (5 × 183) |
| `Pavelor-1024` | 65536 B | 36.92 M | 563.3 | 13.7 ms | 4.8 | 230 (5 × 46) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Pavelor-512` | hash_32 | 13692 | 1400 KiB | 1464 KiB |
| `Pavelor-512` | hash_128 | 13692 | 1400 KiB | 1464 KiB |
| `Pavelor-512` | hash_512 | 13692 | 1400 KiB | 1464 KiB |
| `Pavelor-512` | hash_1024 | 13692 | 1404 KiB | 1468 KiB |
| `Pavelor-512` | hash_4096 | 13692 | 1400 KiB | 1464 KiB |
| `Pavelor-512` | hash_8192 | 13692 | 1408 KiB | 1472 KiB |
| `Pavelor-512` | hash_16384 | 13692 | 1416 KiB | 1480 KiB |
| `Pavelor-512` | hash_65536 | 13692 | 1464 KiB | 1528 KiB |
| `Pavelor-768` | hash_32 | 13692 | 1400 KiB | 1464 KiB |
| `Pavelor-768` | hash_128 | 13692 | 1400 KiB | 1464 KiB |
| `Pavelor-768` | hash_512 | 13692 | 1400 KiB | 1464 KiB |
| `Pavelor-768` | hash_1024 | 13692 | 1404 KiB | 1468 KiB |
| `Pavelor-768` | hash_4096 | 13692 | 1404 KiB | 1468 KiB |
| `Pavelor-768` | hash_8192 | 13692 | 1408 KiB | 1472 KiB |
| `Pavelor-768` | hash_16384 | 13692 | 1416 KiB | 1480 KiB |
| `Pavelor-768` | hash_65536 | 13692 | 1464 KiB | 1528 KiB |
| `Pavelor-1024` | hash_32 | 13692 | 1400 KiB | 1464 KiB |
| `Pavelor-1024` | hash_128 | 13692 | 1400 KiB | 1464 KiB |
| `Pavelor-1024` | hash_512 | 13692 | 1400 KiB | 1464 KiB |
| `Pavelor-1024` | hash_1024 | 13692 | 1404 KiB | 1468 KiB |
| `Pavelor-1024` | hash_4096 | 13692 | 1404 KiB | 1468 KiB |
| `Pavelor-1024` | hash_8192 | 13692 | 1408 KiB | 1472 KiB |
| `Pavelor-1024` | hash_16384 | 13692 | 1416 KiB | 1480 KiB |
| `Pavelor-1024` | hash_65536 | 13692 | 1464 KiB | 1528 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Pavelor-512` | KAT 日志（sha256 `f8a4c5b36f24ca8f…`） | `kat/hash-22/Pavelor-512.log` |
| `Pavelor-512` | 计时 hash_1024 | `records/hash-22/Pavelor-512__hash_1024.json` |
| `Pavelor-512` | 计时 hash_128 | `records/hash-22/Pavelor-512__hash_128.json` |
| `Pavelor-512` | 计时 hash_16384 | `records/hash-22/Pavelor-512__hash_16384.json` |
| `Pavelor-512` | 计时 hash_32 | `records/hash-22/Pavelor-512__hash_32.json` |
| `Pavelor-512` | 计时 hash_4096 | `records/hash-22/Pavelor-512__hash_4096.json` |
| `Pavelor-512` | 计时 hash_512 | `records/hash-22/Pavelor-512__hash_512.json` |
| `Pavelor-512` | 计时 hash_65536 | `records/hash-22/Pavelor-512__hash_65536.json` |
| `Pavelor-512` | 计时 hash_8192 | `records/hash-22/Pavelor-512__hash_8192.json` |
| `Pavelor-768` | KAT 日志（sha256 `41ed86f622b25874…`） | `kat/hash-22/Pavelor-768.log` |
| `Pavelor-768` | 计时 hash_1024 | `records/hash-22/Pavelor-768__hash_1024.json` |
| `Pavelor-768` | 计时 hash_128 | `records/hash-22/Pavelor-768__hash_128.json` |
| `Pavelor-768` | 计时 hash_16384 | `records/hash-22/Pavelor-768__hash_16384.json` |
| `Pavelor-768` | 计时 hash_32 | `records/hash-22/Pavelor-768__hash_32.json` |
| `Pavelor-768` | 计时 hash_4096 | `records/hash-22/Pavelor-768__hash_4096.json` |
| `Pavelor-768` | 计时 hash_512 | `records/hash-22/Pavelor-768__hash_512.json` |
| `Pavelor-768` | 计时 hash_65536 | `records/hash-22/Pavelor-768__hash_65536.json` |
| `Pavelor-768` | 计时 hash_8192 | `records/hash-22/Pavelor-768__hash_8192.json` |
| `Pavelor-1024` | KAT 日志（sha256 `15a80bb7712bb206…`） | `kat/hash-22/Pavelor-1024.log` |
| `Pavelor-1024` | 计时 hash_1024 | `records/hash-22/Pavelor-1024__hash_1024.json` |
| `Pavelor-1024` | 计时 hash_128 | `records/hash-22/Pavelor-1024__hash_128.json` |
| `Pavelor-1024` | 计时 hash_16384 | `records/hash-22/Pavelor-1024__hash_16384.json` |
| `Pavelor-1024` | 计时 hash_32 | `records/hash-22/Pavelor-1024__hash_32.json` |
| `Pavelor-1024` | 计时 hash_4096 | `records/hash-22/Pavelor-1024__hash_4096.json` |
| `Pavelor-1024` | 计时 hash_512 | `records/hash-22/Pavelor-1024__hash_512.json` |
| `Pavelor-1024` | 计时 hash_65536 | `records/hash-22/Pavelor-1024__hash_65536.json` |
| `Pavelor-1024` | 计时 hash_8192 | `records/hash-22/Pavelor-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
