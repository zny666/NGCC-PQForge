# hash-34 WChain Hash Function：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-34` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101533578757754880.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：WChain Hash Function
- 测量的实现版本：参考实现
- 参数集：`WChain-V1-512`, `WChain-V2-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-34/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `WChain-V1-512` | guide | PASS |
| `WChain-V2-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `WChain-V1-512` | 32 B | 1379 | 43.1 | 513 ns | 62.3 | 100000 (5 × 20000) |
| `WChain-V1-512` | 128 B | 1367 | 10.7 | 509 ns | 251.6 | 100000 (5 × 20000) |
| `WChain-V1-512` | 512 B | 3324 | 6.5 | 1.24 µs | 414.4 | 100000 (5 × 20000) |
| `WChain-V1-512` | 1024 B | 5967 | 5.8 | 2.22 µs | 462.1 | 100000 (5 × 20000) |
| `WChain-V1-512` | 4096 B | 19.8 k | 4.8 | 7.34 µs | 558.2 | 100000 (5 × 20000) |
| `WChain-V1-512` | 8192 B | 38.2 k | 4.7 | 14.2 µs | 577.9 | 100000 (5 × 20000) |
| `WChain-V1-512` | 16384 B | 75.6 k | 4.6 | 28.1 µs | 583.7 | 100000 (5 × 20000) |
| `WChain-V1-512` | 65536 B | 300.5 k | 4.6 | 112 µs | 587.6 | 28025 (5 × 5605) |
| `WChain-V2-1024` | 32 B | 5991 | 187.2 | 2.23 µs | 14.4 | 100000 (5 × 20000) |
| `WChain-V2-1024` | 128 B | 6062 | 47.4 | 2.25 µs | 56.9 | 100000 (5 × 20000) |
| `WChain-V2-1024` | 512 B | 9011 | 17.6 | 3.35 µs | 153.0 | 100000 (5 × 20000) |
| `WChain-V2-1024` | 1024 B | 14.9 k | 14.6 | 5.53 µs | 185.1 | 100000 (5 × 20000) |
| `WChain-V2-1024` | 4096 B | 47.3 k | 11.5 | 17.5 µs | 233.5 | 100000 (5 × 20000) |
| `WChain-V2-1024` | 8192 B | 88.5 k | 10.8 | 32.8 µs | 249.6 | 91955 (5 × 18391) |
| `WChain-V2-1024` | 16384 B | 181.0 k | 11.0 | 67.2 µs | 243.9 | 48100 (5 × 9620) |
| `WChain-V2-1024` | 65536 B | 677.0 k | 10.3 | 251 µs | 260.9 | 12550 (5 × 2510) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `WChain-V1-512` | hash_32 | 22368 | 1412 KiB | 1476 KiB |
| `WChain-V1-512` | hash_128 | 22368 | 1412 KiB | 1476 KiB |
| `WChain-V1-512` | hash_512 | 22368 | 1412 KiB | 1476 KiB |
| `WChain-V1-512` | hash_1024 | 22368 | 1416 KiB | 1480 KiB |
| `WChain-V1-512` | hash_4096 | 22368 | 1416 KiB | 1480 KiB |
| `WChain-V1-512` | hash_8192 | 22368 | 1420 KiB | 1484 KiB |
| `WChain-V1-512` | hash_16384 | 22368 | 1428 KiB | 1492 KiB |
| `WChain-V1-512` | hash_65536 | 22368 | 1476 KiB | 1540 KiB |
| `WChain-V2-1024` | hash_32 | 22368 | 1412 KiB | 1476 KiB |
| `WChain-V2-1024` | hash_128 | 22368 | 1412 KiB | 1476 KiB |
| `WChain-V2-1024` | hash_512 | 22368 | 1408 KiB | 1472 KiB |
| `WChain-V2-1024` | hash_1024 | 22368 | 1416 KiB | 1480 KiB |
| `WChain-V2-1024` | hash_4096 | 22368 | 1416 KiB | 1480 KiB |
| `WChain-V2-1024` | hash_8192 | 22368 | 1420 KiB | 1484 KiB |
| `WChain-V2-1024` | hash_16384 | 22368 | 1428 KiB | 1492 KiB |
| `WChain-V2-1024` | hash_65536 | 22368 | 1476 KiB | 1540 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `WChain-V1-512` | KAT 日志（sha256 `829596117a41745c…`） | `kat/hash-34/WChain-V1-512.log` |
| `WChain-V1-512` | 计时 hash_1024 | `records/hash-34/WChain-V1-512__hash_1024.json` |
| `WChain-V1-512` | 计时 hash_128 | `records/hash-34/WChain-V1-512__hash_128.json` |
| `WChain-V1-512` | 计时 hash_16384 | `records/hash-34/WChain-V1-512__hash_16384.json` |
| `WChain-V1-512` | 计时 hash_32 | `records/hash-34/WChain-V1-512__hash_32.json` |
| `WChain-V1-512` | 计时 hash_4096 | `records/hash-34/WChain-V1-512__hash_4096.json` |
| `WChain-V1-512` | 计时 hash_512 | `records/hash-34/WChain-V1-512__hash_512.json` |
| `WChain-V1-512` | 计时 hash_65536 | `records/hash-34/WChain-V1-512__hash_65536.json` |
| `WChain-V1-512` | 计时 hash_8192 | `records/hash-34/WChain-V1-512__hash_8192.json` |
| `WChain-V2-1024` | KAT 日志（sha256 `9f8ac22a5d0ed869…`） | `kat/hash-34/WChain-V2-1024.log` |
| `WChain-V2-1024` | 计时 hash_1024 | `records/hash-34/WChain-V2-1024__hash_1024.json` |
| `WChain-V2-1024` | 计时 hash_128 | `records/hash-34/WChain-V2-1024__hash_128.json` |
| `WChain-V2-1024` | 计时 hash_16384 | `records/hash-34/WChain-V2-1024__hash_16384.json` |
| `WChain-V2-1024` | 计时 hash_32 | `records/hash-34/WChain-V2-1024__hash_32.json` |
| `WChain-V2-1024` | 计时 hash_4096 | `records/hash-34/WChain-V2-1024__hash_4096.json` |
| `WChain-V2-1024` | 计时 hash_512 | `records/hash-34/WChain-V2-1024__hash_512.json` |
| `WChain-V2-1024` | 计时 hash_65536 | `records/hash-34/WChain-V2-1024__hash_65536.json` |
| `WChain-V2-1024` | 计时 hash_8192 | `records/hash-34/WChain-V2-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
