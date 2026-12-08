# hash-21 Neulaser：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-21` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101536800629149696.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：Neulaser
- 测量的实现版本：参考实现
- 参数集：`Neulaser-512`, `Neulaser-768`, `Neulaser-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-21/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `Neulaser-512` | guide | PASS |
| `Neulaser-768` | guide | PASS |
| `Neulaser-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `Neulaser-512` | 32 B | 8781 | 274.4 | 3.26 µs | 9.8 | 100000 (5 × 20000) |
| `Neulaser-512` | 128 B | 16.2 k | 126.8 | 6.03 µs | 21.2 | 100000 (5 × 20000) |
| `Neulaser-512` | 512 B | 38.7 k | 75.5 | 14.3 µs | 35.7 | 100000 (5 × 20000) |
| `Neulaser-512` | 1024 B | 68.5 k | 66.9 | 25.4 µs | 40.3 | 100000 (5 × 20000) |
| `Neulaser-512` | 4096 B | 261.9 k | 64.0 | 97.2 µs | 42.1 | 29945 (5 × 5989) |
| `Neulaser-512` | 8192 B | 557.3 k | 68.0 | 207 µs | 39.6 | 16445 (5 × 3289) |
| `Neulaser-512` | 16384 B | 1.02 M | 62.5 | 380 µs | 43.2 | 8440 (5 × 1688) |
| `Neulaser-512` | 65536 B | 4.09 M | 62.4 | 1.52 ms | 43.2 | 1905 (5 × 381) |
| `Neulaser-768` | 32 B | 11.2 k | 348.8 | 4.14 µs | 7.7 | 100000 (5 × 20000) |
| `Neulaser-768` | 128 B | 11.2 k | 87.3 | 4.15 µs | 30.9 | 100000 (5 × 20000) |
| `Neulaser-768` | 512 B | 39.6 k | 77.3 | 14.7 µs | 34.9 | 100000 (5 × 20000) |
| `Neulaser-768` | 1024 B | 71.7 k | 70.0 | 26.6 µs | 38.5 | 100000 (5 × 20000) |
| `Neulaser-768` | 4096 B | 266.3 k | 65.0 | 98.8 µs | 41.5 | 31500 (5 × 6300) |
| `Neulaser-768` | 8192 B | 511.7 k | 62.5 | 190 µs | 43.1 | 16495 (5 × 3299) |
| `Neulaser-768` | 16384 B | 1.02 M | 62.4 | 379 µs | 43.2 | 8310 (5 × 1662) |
| `Neulaser-768` | 65536 B | 4.23 M | 64.5 | 1.57 ms | 41.8 | 2075 (5 × 415) |
| `Neulaser-1024` | 32 B | 14.3 k | 447.6 | 5.32 µs | 6.0 | 100000 (5 × 20000) |
| `Neulaser-1024` | 128 B | 14.1 k | 110.3 | 5.24 µs | 24.4 | 100000 (5 × 20000) |
| `Neulaser-1024` | 512 B | 37.2 k | 72.7 | 13.8 µs | 37.0 | 100000 (5 × 20000) |
| `Neulaser-1024` | 1024 B | 75.4 k | 73.6 | 28 µs | 36.6 | 100000 (5 × 20000) |
| `Neulaser-1024` | 4096 B | 273.8 k | 66.9 | 102 µs | 40.3 | 30950 (5 × 6190) |
| `Neulaser-1024` | 8192 B | 524.3 k | 64.0 | 195 µs | 42.1 | 16165 (5 × 3233) |
| `Neulaser-1024` | 16384 B | 1.05 M | 63.8 | 388 µs | 42.2 | 7985 (5 × 1597) |
| `Neulaser-1024` | 65536 B | 4.14 M | 63.2 | 1.54 ms | 42.7 | 2045 (5 × 409) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Neulaser-512` | hash_32 | 12692 | 1400 KiB | 1464 KiB |
| `Neulaser-512` | hash_128 | 12692 | 1400 KiB | 1464 KiB |
| `Neulaser-512` | hash_512 | 12692 | 1400 KiB | 1464 KiB |
| `Neulaser-512` | hash_1024 | 12692 | 1404 KiB | 1468 KiB |
| `Neulaser-512` | hash_4096 | 12692 | 1404 KiB | 1468 KiB |
| `Neulaser-512` | hash_8192 | 12692 | 1408 KiB | 1472 KiB |
| `Neulaser-512` | hash_16384 | 12692 | 3436 KiB | 3500 KiB |
| `Neulaser-512` | hash_65536 | 12692 | 1464 KiB | 1528 KiB |
| `Neulaser-768` | hash_32 | 12724 | 1400 KiB | 1464 KiB |
| `Neulaser-768` | hash_128 | 12724 | 1400 KiB | 1464 KiB |
| `Neulaser-768` | hash_512 | 12724 | 1400 KiB | 1464 KiB |
| `Neulaser-768` | hash_1024 | 12724 | 1404 KiB | 1468 KiB |
| `Neulaser-768` | hash_4096 | 12724 | 1404 KiB | 1468 KiB |
| `Neulaser-768` | hash_8192 | 12724 | 1408 KiB | 1472 KiB |
| `Neulaser-768` | hash_16384 | 12724 | 1416 KiB | 1480 KiB |
| `Neulaser-768` | hash_65536 | 12724 | 1464 KiB | 1528 KiB |
| `Neulaser-1024` | hash_32 | 12820 | 1400 KiB | 1464 KiB |
| `Neulaser-1024` | hash_128 | 12820 | 1400 KiB | 1464 KiB |
| `Neulaser-1024` | hash_512 | 12820 | 1400 KiB | 1464 KiB |
| `Neulaser-1024` | hash_1024 | 12820 | 1404 KiB | 1468 KiB |
| `Neulaser-1024` | hash_4096 | 12820 | 1404 KiB | 1468 KiB |
| `Neulaser-1024` | hash_8192 | 12820 | 3444 KiB | 3508 KiB |
| `Neulaser-1024` | hash_16384 | 12820 | 1416 KiB | 1480 KiB |
| `Neulaser-1024` | hash_65536 | 12820 | 1464 KiB | 1528 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Neulaser-512` | KAT 日志（sha256 `981a5351552eeb9c…`） | `kat/hash-21/Neulaser-512.log` |
| `Neulaser-512` | 计时 hash_1024 | `records/hash-21/Neulaser-512__hash_1024.json` |
| `Neulaser-512` | 计时 hash_128 | `records/hash-21/Neulaser-512__hash_128.json` |
| `Neulaser-512` | 计时 hash_16384 | `records/hash-21/Neulaser-512__hash_16384.json` |
| `Neulaser-512` | 计时 hash_32 | `records/hash-21/Neulaser-512__hash_32.json` |
| `Neulaser-512` | 计时 hash_4096 | `records/hash-21/Neulaser-512__hash_4096.json` |
| `Neulaser-512` | 计时 hash_512 | `records/hash-21/Neulaser-512__hash_512.json` |
| `Neulaser-512` | 计时 hash_65536 | `records/hash-21/Neulaser-512__hash_65536.json` |
| `Neulaser-512` | 计时 hash_8192 | `records/hash-21/Neulaser-512__hash_8192.json` |
| `Neulaser-768` | KAT 日志（sha256 `09892f2364b5b3d7…`） | `kat/hash-21/Neulaser-768.log` |
| `Neulaser-768` | 计时 hash_1024 | `records/hash-21/Neulaser-768__hash_1024.json` |
| `Neulaser-768` | 计时 hash_128 | `records/hash-21/Neulaser-768__hash_128.json` |
| `Neulaser-768` | 计时 hash_16384 | `records/hash-21/Neulaser-768__hash_16384.json` |
| `Neulaser-768` | 计时 hash_32 | `records/hash-21/Neulaser-768__hash_32.json` |
| `Neulaser-768` | 计时 hash_4096 | `records/hash-21/Neulaser-768__hash_4096.json` |
| `Neulaser-768` | 计时 hash_512 | `records/hash-21/Neulaser-768__hash_512.json` |
| `Neulaser-768` | 计时 hash_65536 | `records/hash-21/Neulaser-768__hash_65536.json` |
| `Neulaser-768` | 计时 hash_8192 | `records/hash-21/Neulaser-768__hash_8192.json` |
| `Neulaser-1024` | KAT 日志（sha256 `4df66d57a8e87e06…`） | `kat/hash-21/Neulaser-1024.log` |
| `Neulaser-1024` | 计时 hash_1024 | `records/hash-21/Neulaser-1024__hash_1024.json` |
| `Neulaser-1024` | 计时 hash_128 | `records/hash-21/Neulaser-1024__hash_128.json` |
| `Neulaser-1024` | 计时 hash_16384 | `records/hash-21/Neulaser-1024__hash_16384.json` |
| `Neulaser-1024` | 计时 hash_32 | `records/hash-21/Neulaser-1024__hash_32.json` |
| `Neulaser-1024` | 计时 hash_4096 | `records/hash-21/Neulaser-1024__hash_4096.json` |
| `Neulaser-1024` | 计时 hash_512 | `records/hash-21/Neulaser-1024__hash_512.json` |
| `Neulaser-1024` | 计时 hash_65536 | `records/hash-21/Neulaser-1024__hash_65536.json` |
| `Neulaser-1024` | 计时 hash_8192 | `records/hash-21/Neulaser-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
