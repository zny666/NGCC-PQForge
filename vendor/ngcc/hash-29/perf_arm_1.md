# hash-29 The XRH-2 Hash Function：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-29` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101534893223268352.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：The XRH-2 Hash Function
- 测量的实现版本：参考实现
- 参数集：`XRH-2-512`, `XRH-2-768`, `XRH-2-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-29/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `XRH-2-512` | guide | PASS |
| `XRH-2-768` | guide | PASS |
| `XRH-2-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `XRH-2-512` | 32 B | 1310 | 40.9 | 487 ns | 65.6 | 100000 (5 × 20000) |
| `XRH-2-512` | 128 B | 2597 | 20.3 | 965 ns | 132.6 | 100000 (5 × 20000) |
| `XRH-2-512` | 512 B | 7719 | 15.1 | 2.87 µs | 178.6 | 100000 (5 × 20000) |
| `XRH-2-512` | 1024 B | 15.4 k | 15.0 | 5.71 µs | 179.3 | 100000 (5 × 20000) |
| `XRH-2-512` | 4096 B | 60.1 k | 14.7 | 22.3 µs | 183.7 | 100000 (5 × 20000) |
| `XRH-2-512` | 8192 B | 120.1 k | 14.7 | 44.6 µs | 183.8 | 68970 (5 × 13794) |
| `XRH-2-512` | 16384 B | 255.4 k | 15.6 | 94.8 µs | 172.9 | 23845 (5 × 4769) |
| `XRH-2-512` | 65536 B | 951.7 k | 14.5 | 353 µs | 185.6 | 8705 (5 × 1741) |
| `XRH-2-768` | 32 B | 2556 | 79.9 | 950 ns | 33.7 | 100000 (5 × 20000) |
| `XRH-2-768` | 128 B | 5110 | 39.9 | 1.9 µs | 67.4 | 100000 (5 × 20000) |
| `XRH-2-768` | 512 B | 14.1 k | 27.5 | 5.23 µs | 97.8 | 100000 (5 × 20000) |
| `XRH-2-768` | 1024 B | 25.7 k | 25.1 | 9.55 µs | 107.2 | 100000 (5 × 20000) |
| `XRH-2-768` | 4096 B | 96.1 k | 23.5 | 35.7 µs | 114.9 | 84810 (5 × 16962) |
| `XRH-2-768` | 8192 B | 189.6 k | 23.1 | 70.4 µs | 116.4 | 43920 (5 × 8784) |
| `XRH-2-768` | 16384 B | 376.6 k | 23.0 | 140 µs | 117.2 | 22330 (5 × 4466) |
| `XRH-2-768` | 65536 B | 1.60 M | 24.5 | 595 µs | 110.1 | 5675 (5 × 1135) |
| `XRH-2-1024` | 32 B | 8842 | 276.3 | 3.28 µs | 9.7 | 100000 (5 × 20000) |
| `XRH-2-1024` | 128 B | 13.9 k | 108.9 | 5.17 µs | 24.7 | 100000 (5 × 20000) |
| `XRH-2-1024` | 512 B | 34.4 k | 67.2 | 12.8 µs | 40.1 | 100000 (5 × 20000) |
| `XRH-2-1024` | 1024 B | 61.2 k | 59.8 | 22.7 µs | 45.1 | 100000 (5 × 20000) |
| `XRH-2-1024` | 4096 B | 224.8 k | 54.9 | 83.4 µs | 49.1 | 37300 (5 × 7460) |
| `XRH-2-1024` | 8192 B | 443.3 k | 54.1 | 165 µs | 49.8 | 18630 (5 × 3726) |
| `XRH-2-1024` | 16384 B | 879.1 k | 53.7 | 326 µs | 50.2 | 9675 (5 × 1935) |
| `XRH-2-1024` | 65536 B | 3.50 M | 53.4 | 1.3 ms | 50.5 | 2290 (5 × 458) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `XRH-2-512` | hash_32 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-2-512` | hash_128 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-2-512` | hash_512 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-2-512` | hash_1024 | 13156 | 1404 KiB | 1468 KiB |
| `XRH-2-512` | hash_4096 | 13156 | 3428 KiB | 3492 KiB |
| `XRH-2-512` | hash_8192 | 13156 | 1408 KiB | 1472 KiB |
| `XRH-2-512` | hash_16384 | 13156 | 1416 KiB | 1480 KiB |
| `XRH-2-512` | hash_65536 | 13156 | 1464 KiB | 1528 KiB |
| `XRH-2-768` | hash_32 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-2-768` | hash_128 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-2-768` | hash_512 | 13156 | 1400 KiB | 1464 KiB |
| `XRH-2-768` | hash_1024 | 13156 | 1404 KiB | 1468 KiB |
| `XRH-2-768` | hash_4096 | 13156 | 1404 KiB | 1468 KiB |
| `XRH-2-768` | hash_8192 | 13156 | 1408 KiB | 1472 KiB |
| `XRH-2-768` | hash_16384 | 13156 | 1416 KiB | 1480 KiB |
| `XRH-2-768` | hash_65536 | 13156 | 1464 KiB | 1528 KiB |
| `XRH-2-1024` | hash_32 | 13124 | 1400 KiB | 1464 KiB |
| `XRH-2-1024` | hash_128 | 13124 | 1400 KiB | 1464 KiB |
| `XRH-2-1024` | hash_512 | 13124 | 1396 KiB | 1460 KiB |
| `XRH-2-1024` | hash_1024 | 13124 | 1404 KiB | 1468 KiB |
| `XRH-2-1024` | hash_4096 | 13124 | 1400 KiB | 1464 KiB |
| `XRH-2-1024` | hash_8192 | 13124 | 1408 KiB | 1472 KiB |
| `XRH-2-1024` | hash_16384 | 13124 | 1416 KiB | 1480 KiB |
| `XRH-2-1024` | hash_65536 | 13124 | 1464 KiB | 1528 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `XRH-2-512` | KAT 日志（sha256 `84ab941944d54dc5…`） | `kat/hash-29/XRH-2-512.log` |
| `XRH-2-512` | 计时 hash_1024 | `records/hash-29/XRH-2-512__hash_1024.json` |
| `XRH-2-512` | 计时 hash_128 | `records/hash-29/XRH-2-512__hash_128.json` |
| `XRH-2-512` | 计时 hash_16384 | `records/hash-29/XRH-2-512__hash_16384.json` |
| `XRH-2-512` | 计时 hash_32 | `records/hash-29/XRH-2-512__hash_32.json` |
| `XRH-2-512` | 计时 hash_4096 | `records/hash-29/XRH-2-512__hash_4096.json` |
| `XRH-2-512` | 计时 hash_512 | `records/hash-29/XRH-2-512__hash_512.json` |
| `XRH-2-512` | 计时 hash_65536 | `records/hash-29/XRH-2-512__hash_65536.json` |
| `XRH-2-512` | 计时 hash_8192 | `records/hash-29/XRH-2-512__hash_8192.json` |
| `XRH-2-768` | KAT 日志（sha256 `91f4327d0b583e92…`） | `kat/hash-29/XRH-2-768.log` |
| `XRH-2-768` | 计时 hash_1024 | `records/hash-29/XRH-2-768__hash_1024.json` |
| `XRH-2-768` | 计时 hash_128 | `records/hash-29/XRH-2-768__hash_128.json` |
| `XRH-2-768` | 计时 hash_16384 | `records/hash-29/XRH-2-768__hash_16384.json` |
| `XRH-2-768` | 计时 hash_32 | `records/hash-29/XRH-2-768__hash_32.json` |
| `XRH-2-768` | 计时 hash_4096 | `records/hash-29/XRH-2-768__hash_4096.json` |
| `XRH-2-768` | 计时 hash_512 | `records/hash-29/XRH-2-768__hash_512.json` |
| `XRH-2-768` | 计时 hash_65536 | `records/hash-29/XRH-2-768__hash_65536.json` |
| `XRH-2-768` | 计时 hash_8192 | `records/hash-29/XRH-2-768__hash_8192.json` |
| `XRH-2-1024` | KAT 日志（sha256 `f49e8677b0d8cb7f…`） | `kat/hash-29/XRH-2-1024.log` |
| `XRH-2-1024` | 计时 hash_1024 | `records/hash-29/XRH-2-1024__hash_1024.json` |
| `XRH-2-1024` | 计时 hash_128 | `records/hash-29/XRH-2-1024__hash_128.json` |
| `XRH-2-1024` | 计时 hash_16384 | `records/hash-29/XRH-2-1024__hash_16384.json` |
| `XRH-2-1024` | 计时 hash_32 | `records/hash-29/XRH-2-1024__hash_32.json` |
| `XRH-2-1024` | 计时 hash_4096 | `records/hash-29/XRH-2-1024__hash_4096.json` |
| `XRH-2-1024` | 计时 hash_512 | `records/hash-29/XRH-2-1024__hash_512.json` |
| `XRH-2-1024` | 计时 hash_65536 | `records/hash-29/XRH-2-1024__hash_65536.json` |
| `XRH-2-1024` | 计时 hash_8192 | `records/hash-29/XRH-2-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
