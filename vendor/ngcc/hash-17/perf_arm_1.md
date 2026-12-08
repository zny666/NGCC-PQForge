# hash-17 MasterCube：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-17` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101537586067099648.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：MasterCube
- 测量的实现版本：参考实现
- 参数集：`MasterCube-512`, `MasterCube-768`, `MasterCube-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-17/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `MasterCube-512` | guide | PASS |
| `MasterCube-768` | guide | PASS |
| `MasterCube-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `MasterCube-512` | 32 B | 14.8 k | 463.0 | 5.5 µs | 5.8 | 100000 (5 × 20000) |
| `MasterCube-512` | 128 B | 23.8 k | 185.9 | 8.83 µs | 14.5 | 100000 (5 × 20000) |
| `MasterCube-512` | 512 B | 44.2 k | 86.3 | 16.4 µs | 31.2 | 100000 (5 × 20000) |
| `MasterCube-512` | 1024 B | 73.4 k | 71.7 | 27.2 µs | 37.6 | 100000 (5 × 20000) |
| `MasterCube-512` | 4096 B | 263.3 k | 64.3 | 97.7 µs | 41.9 | 30535 (5 × 6107) |
| `MasterCube-512` | 8192 B | 548.8 k | 67.0 | 204 µs | 40.2 | 16390 (5 × 3278) |
| `MasterCube-512` | 16384 B | 1.08 M | 65.9 | 400 µs | 40.9 | 8365 (5 × 1673) |
| `MasterCube-512` | 65536 B | 4.00 M | 61.0 | 1.48 ms | 44.2 | 2125 (5 × 425) |
| `MasterCube-768` | 32 B | 22.1 k | 691.8 | 8.22 µs | 3.9 | 100000 (5 × 20000) |
| `MasterCube-768` | 128 B | 29.5 k | 230.8 | 11 µs | 11.7 | 100000 (5 × 20000) |
| `MasterCube-768` | 512 B | 58.8 k | 114.9 | 21.8 µs | 23.4 | 100000 (5 × 20000) |
| `MasterCube-768` | 1024 B | 102.7 k | 100.3 | 38.1 µs | 26.9 | 76560 (5 × 15312) |
| `MasterCube-768` | 4096 B | 358.1 k | 87.4 | 133 µs | 30.8 | 23430 (5 × 4686) |
| `MasterCube-768` | 8192 B | 701.0 k | 85.6 | 260 µs | 31.5 | 12075 (5 × 2415) |
| `MasterCube-768` | 16384 B | 1.38 M | 84.2 | 512 µs | 32.0 | 6150 (5 × 1230) |
| `MasterCube-768` | 65536 B | 5.45 M | 83.2 | 2.02 ms | 32.4 | 1540 (5 × 308) |
| `MasterCube-1024` | 32 B | 29.5 k | 922.0 | 11 µs | 2.9 | 100000 (5 × 20000) |
| `MasterCube-1024` | 128 B | 44.2 k | 345.6 | 16.4 µs | 7.8 | 100000 (5 × 20000) |
| `MasterCube-1024` | 512 B | 95.5 k | 186.4 | 35.4 µs | 14.5 | 84360 (5 × 16872) |
| `MasterCube-1024` | 1024 B | 161.2 k | 157.4 | 59.8 µs | 17.1 | 45200 (5 × 9040) |
| `MasterCube-1024` | 4096 B | 562.9 k | 137.4 | 209 µs | 19.6 | 14510 (5 × 2902) |
| `MasterCube-1024` | 8192 B | 1.10 M | 133.8 | 407 µs | 20.2 | 6870 (5 × 1374) |
| `MasterCube-1024` | 16384 B | 2.16 M | 131.9 | 802 µs | 20.4 | 3940 (5 × 788) |
| `MasterCube-1024` | 65536 B | 8.57 M | 130.8 | 3.18 ms | 20.6 | 965 (5 × 193) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `MasterCube-512` | hash_32 | 15244 | 1404 KiB | 1468 KiB |
| `MasterCube-512` | hash_128 | 15244 | 1400 KiB | 1464 KiB |
| `MasterCube-512` | hash_512 | 15244 | 1404 KiB | 1468 KiB |
| `MasterCube-512` | hash_1024 | 15244 | 1408 KiB | 1472 KiB |
| `MasterCube-512` | hash_4096 | 15244 | 1408 KiB | 1472 KiB |
| `MasterCube-512` | hash_8192 | 15244 | 1412 KiB | 1476 KiB |
| `MasterCube-512` | hash_16384 | 15244 | 1416 KiB | 1480 KiB |
| `MasterCube-512` | hash_65536 | 15244 | 3496 KiB | 3560 KiB |
| `MasterCube-768` | hash_32 | 15308 | 1404 KiB | 1468 KiB |
| `MasterCube-768` | hash_128 | 15308 | 1404 KiB | 1468 KiB |
| `MasterCube-768` | hash_512 | 15308 | 1404 KiB | 1468 KiB |
| `MasterCube-768` | hash_1024 | 15308 | 1408 KiB | 1472 KiB |
| `MasterCube-768` | hash_4096 | 15308 | 1408 KiB | 1472 KiB |
| `MasterCube-768` | hash_8192 | 15308 | 1412 KiB | 1476 KiB |
| `MasterCube-768` | hash_16384 | 15308 | 1420 KiB | 1484 KiB |
| `MasterCube-768` | hash_65536 | 15308 | 1468 KiB | 1532 KiB |
| `MasterCube-1024` | hash_32 | 15308 | 1404 KiB | 1468 KiB |
| `MasterCube-1024` | hash_128 | 15308 | 1404 KiB | 1468 KiB |
| `MasterCube-1024` | hash_512 | 15308 | 1404 KiB | 1468 KiB |
| `MasterCube-1024` | hash_1024 | 15308 | 3444 KiB | 3508 KiB |
| `MasterCube-1024` | hash_4096 | 15308 | 1408 KiB | 1472 KiB |
| `MasterCube-1024` | hash_8192 | 15308 | 1412 KiB | 1476 KiB |
| `MasterCube-1024` | hash_16384 | 15308 | 1420 KiB | 1484 KiB |
| `MasterCube-1024` | hash_65536 | 15308 | 1468 KiB | 1532 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `MasterCube-512` | KAT 日志（sha256 `88712a2ac590c107…`） | `kat/hash-17/MasterCube-512.log` |
| `MasterCube-512` | 计时 hash_1024 | `records/hash-17/MasterCube-512__hash_1024.json` |
| `MasterCube-512` | 计时 hash_128 | `records/hash-17/MasterCube-512__hash_128.json` |
| `MasterCube-512` | 计时 hash_16384 | `records/hash-17/MasterCube-512__hash_16384.json` |
| `MasterCube-512` | 计时 hash_32 | `records/hash-17/MasterCube-512__hash_32.json` |
| `MasterCube-512` | 计时 hash_4096 | `records/hash-17/MasterCube-512__hash_4096.json` |
| `MasterCube-512` | 计时 hash_512 | `records/hash-17/MasterCube-512__hash_512.json` |
| `MasterCube-512` | 计时 hash_65536 | `records/hash-17/MasterCube-512__hash_65536.json` |
| `MasterCube-512` | 计时 hash_8192 | `records/hash-17/MasterCube-512__hash_8192.json` |
| `MasterCube-768` | KAT 日志（sha256 `3ff090fadd703982…`） | `kat/hash-17/MasterCube-768.log` |
| `MasterCube-768` | 计时 hash_1024 | `records/hash-17/MasterCube-768__hash_1024.json` |
| `MasterCube-768` | 计时 hash_128 | `records/hash-17/MasterCube-768__hash_128.json` |
| `MasterCube-768` | 计时 hash_16384 | `records/hash-17/MasterCube-768__hash_16384.json` |
| `MasterCube-768` | 计时 hash_32 | `records/hash-17/MasterCube-768__hash_32.json` |
| `MasterCube-768` | 计时 hash_4096 | `records/hash-17/MasterCube-768__hash_4096.json` |
| `MasterCube-768` | 计时 hash_512 | `records/hash-17/MasterCube-768__hash_512.json` |
| `MasterCube-768` | 计时 hash_65536 | `records/hash-17/MasterCube-768__hash_65536.json` |
| `MasterCube-768` | 计时 hash_8192 | `records/hash-17/MasterCube-768__hash_8192.json` |
| `MasterCube-1024` | KAT 日志（sha256 `3c10275f56940ee2…`） | `kat/hash-17/MasterCube-1024.log` |
| `MasterCube-1024` | 计时 hash_1024 | `records/hash-17/MasterCube-1024__hash_1024.json` |
| `MasterCube-1024` | 计时 hash_128 | `records/hash-17/MasterCube-1024__hash_128.json` |
| `MasterCube-1024` | 计时 hash_16384 | `records/hash-17/MasterCube-1024__hash_16384.json` |
| `MasterCube-1024` | 计时 hash_32 | `records/hash-17/MasterCube-1024__hash_32.json` |
| `MasterCube-1024` | 计时 hash_4096 | `records/hash-17/MasterCube-1024__hash_4096.json` |
| `MasterCube-1024` | 计时 hash_512 | `records/hash-17/MasterCube-1024__hash_512.json` |
| `MasterCube-1024` | 计时 hash_65536 | `records/hash-17/MasterCube-1024__hash_65536.json` |
| `MasterCube-1024` | 计时 hash_8192 | `records/hash-17/MasterCube-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
