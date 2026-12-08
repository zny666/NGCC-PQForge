# hash-28 The XRH-1 Hash Function：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-28` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101535400742440960.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：The XRH-1 Hash Function
- 测量的实现版本：参考实现
- 参数集：`XRH-1-512`, `XRH-1-768`, `XRH-1-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-28/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `XRH-1-512` | guide | PASS |
| `XRH-1-768` | guide | PASS |
| `XRH-1-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `XRH-1-512` | 32 B | 1308 | 40.9 | 487 ns | 65.8 | 100000 (5 × 20000) |
| `XRH-1-512` | 128 B | 2588 | 20.2 | 963 ns | 133.0 | 100000 (5 × 20000) |
| `XRH-1-512` | 512 B | 7727 | 15.1 | 2.87 µs | 178.5 | 100000 (5 × 20000) |
| `XRH-1-512` | 1024 B | 15.4 k | 15.1 | 5.73 µs | 178.8 | 100000 (5 × 20000) |
| `XRH-1-512` | 4096 B | 64.5 k | 15.8 | 24 µs | 171.0 | 100000 (5 × 20000) |
| `XRH-1-512` | 8192 B | 120.3 k | 14.7 | 44.6 µs | 183.5 | 67230 (5 × 13446) |
| `XRH-1-512` | 16384 B | 239.2 k | 14.6 | 88.8 µs | 184.5 | 34960 (5 × 6992) |
| `XRH-1-512` | 65536 B | 953.0 k | 14.5 | 354 µs | 185.3 | 8920 (5 × 1784) |
| `XRH-1-768` | 32 B | 2555 | 79.9 | 950 ns | 33.7 | 100000 (5 × 20000) |
| `XRH-1-768` | 128 B | 5127 | 40.1 | 1.9 µs | 67.2 | 100000 (5 × 20000) |
| `XRH-1-768` | 512 B | 14.2 k | 27.7 | 5.27 µs | 97.2 | 100000 (5 × 20000) |
| `XRH-1-768` | 1024 B | 25.8 k | 25.2 | 9.58 µs | 106.9 | 100000 (5 × 20000) |
| `XRH-1-768` | 4096 B | 96.8 k | 23.6 | 35.9 µs | 114.0 | 81495 (5 × 16299) |
| `XRH-1-768` | 8192 B | 191.0 k | 23.3 | 70.9 µs | 115.6 | 43365 (5 × 8673) |
| `XRH-1-768` | 16384 B | 379.7 k | 23.2 | 141 µs | 116.3 | 22175 (5 × 4435) |
| `XRH-1-768` | 65536 B | 1.51 M | 23.1 | 561 µs | 116.7 | 5630 (5 × 1126) |
| `XRH-1-1024` | 32 B | 8857 | 276.8 | 3.29 µs | 9.7 | 100000 (5 × 20000) |
| `XRH-1-1024` | 128 B | 14.1 k | 109.8 | 5.22 µs | 24.5 | 100000 (5 × 20000) |
| `XRH-1-1024` | 512 B | 34.8 k | 68.1 | 12.9 µs | 39.6 | 100000 (5 × 20000) |
| `XRH-1-1024` | 1024 B | 62.1 k | 60.7 | 23.1 µs | 44.4 | 100000 (5 × 20000) |
| `XRH-1-1024` | 4096 B | 244.4 k | 59.7 | 90.7 µs | 45.2 | 36285 (5 × 7257) |
| `XRH-1-1024` | 8192 B | 450.7 k | 55.0 | 167 µs | 49.0 | 18715 (5 × 3743) |
| `XRH-1-1024` | 16384 B | 894.0 k | 54.6 | 332 µs | 49.4 | 9515 (5 × 1903) |
| `XRH-1-1024` | 65536 B | 3.56 M | 54.3 | 1.32 ms | 49.7 | 2390 (5 × 478) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `XRH-1-512` | hash_32 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-1-512` | hash_128 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-1-512` | hash_512 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-1-512` | hash_1024 | 13156 | 1404 KiB | 1468 KiB |
| `XRH-1-512` | hash_4096 | 13156 | 1404 KiB | 1468 KiB |
| `XRH-1-512` | hash_8192 | 13156 | 1404 KiB | 1468 KiB |
| `XRH-1-512` | hash_16384 | 13156 | 1416 KiB | 1480 KiB |
| `XRH-1-512` | hash_65536 | 13156 | 3504 KiB | 3568 KiB |
| `XRH-1-768` | hash_32 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-1-768` | hash_128 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-1-768` | hash_512 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-1-768` | hash_1024 | 13156 | 1404 KiB | 1468 KiB |
| `XRH-1-768` | hash_4096 | 13156 | 1404 KiB | 1468 KiB |
| `XRH-1-768` | hash_8192 | 13156 | 1408 KiB | 1472 KiB |
| `XRH-1-768` | hash_16384 | 13156 | 1416 KiB | 1480 KiB |
| `XRH-1-768` | hash_65536 | 13156 | 1464 KiB | 1528 KiB |
| `XRH-1-1024` | hash_32 | 13156 | 3436 KiB | 3500 KiB |
| `XRH-1-1024` | hash_128 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-1-1024` | hash_512 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-1-1024` | hash_1024 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-1-1024` | hash_4096 | 13156 | 1404 KiB | 1468 KiB |
| `XRH-1-1024` | hash_8192 | 13156 | 1408 KiB | 1472 KiB |
| `XRH-1-1024` | hash_16384 | 13156 | 1416 KiB | 1480 KiB |
| `XRH-1-1024` | hash_65536 | 13156 | 1464 KiB | 1528 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `XRH-1-512` | KAT 日志（sha256 `c2d321d39c32dc1f…`） | `kat/hash-28/XRH-1-512.log` |
| `XRH-1-512` | 计时 hash_1024 | `records/hash-28/XRH-1-512__hash_1024.json` |
| `XRH-1-512` | 计时 hash_128 | `records/hash-28/XRH-1-512__hash_128.json` |
| `XRH-1-512` | 计时 hash_16384 | `records/hash-28/XRH-1-512__hash_16384.json` |
| `XRH-1-512` | 计时 hash_32 | `records/hash-28/XRH-1-512__hash_32.json` |
| `XRH-1-512` | 计时 hash_4096 | `records/hash-28/XRH-1-512__hash_4096.json` |
| `XRH-1-512` | 计时 hash_512 | `records/hash-28/XRH-1-512__hash_512.json` |
| `XRH-1-512` | 计时 hash_65536 | `records/hash-28/XRH-1-512__hash_65536.json` |
| `XRH-1-512` | 计时 hash_8192 | `records/hash-28/XRH-1-512__hash_8192.json` |
| `XRH-1-768` | KAT 日志（sha256 `5726f02d2d738612…`） | `kat/hash-28/XRH-1-768.log` |
| `XRH-1-768` | 计时 hash_1024 | `records/hash-28/XRH-1-768__hash_1024.json` |
| `XRH-1-768` | 计时 hash_128 | `records/hash-28/XRH-1-768__hash_128.json` |
| `XRH-1-768` | 计时 hash_16384 | `records/hash-28/XRH-1-768__hash_16384.json` |
| `XRH-1-768` | 计时 hash_32 | `records/hash-28/XRH-1-768__hash_32.json` |
| `XRH-1-768` | 计时 hash_4096 | `records/hash-28/XRH-1-768__hash_4096.json` |
| `XRH-1-768` | 计时 hash_512 | `records/hash-28/XRH-1-768__hash_512.json` |
| `XRH-1-768` | 计时 hash_65536 | `records/hash-28/XRH-1-768__hash_65536.json` |
| `XRH-1-768` | 计时 hash_8192 | `records/hash-28/XRH-1-768__hash_8192.json` |
| `XRH-1-1024` | KAT 日志（sha256 `88fcb6eeab5eb833…`） | `kat/hash-28/XRH-1-1024.log` |
| `XRH-1-1024` | 计时 hash_1024 | `records/hash-28/XRH-1-1024__hash_1024.json` |
| `XRH-1-1024` | 计时 hash_128 | `records/hash-28/XRH-1-1024__hash_128.json` |
| `XRH-1-1024` | 计时 hash_16384 | `records/hash-28/XRH-1-1024__hash_16384.json` |
| `XRH-1-1024` | 计时 hash_32 | `records/hash-28/XRH-1-1024__hash_32.json` |
| `XRH-1-1024` | 计时 hash_4096 | `records/hash-28/XRH-1-1024__hash_4096.json` |
| `XRH-1-1024` | 计时 hash_512 | `records/hash-28/XRH-1-1024__hash_512.json` |
| `XRH-1-1024` | 计时 hash_65536 | `records/hash-28/XRH-1-1024__hash_65536.json` |
| `XRH-1-1024` | 计时 hash_8192 | `records/hash-28/XRH-1-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
