# hash-06 Cuishen：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-06` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101539989910802432.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：Cuishen
- 测量的实现版本：参考实现
- 参数集：`Cuishen-512`, `Cuishen-768`, `Cuishen-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-06/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `Cuishen-512` | guide | PASS |
| `Cuishen-768` | guide | PASS |
| `Cuishen-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `Cuishen-512` | 32 B | 1358 | 42.4 | 506 ns | 63.3 | 100000 (5 × 20000) |
| `Cuishen-512` | 128 B | 2685 | 21.0 | 998 ns | 128.3 | 100000 (5 × 20000) |
| `Cuishen-512` | 512 B | 6639 | 13.0 | 2.47 µs | 207.7 | 100000 (5 × 20000) |
| `Cuishen-512` | 1024 B | 12.0 k | 11.7 | 4.44 µs | 230.6 | 100000 (5 × 20000) |
| `Cuishen-512` | 4096 B | 43.9 k | 10.7 | 16.3 µs | 251.5 | 100000 (5 × 20000) |
| `Cuishen-512` | 8192 B | 86.6 k | 10.6 | 32.1 µs | 255.1 | 87595 (5 × 17519) |
| `Cuishen-512` | 16384 B | 172.8 k | 10.5 | 64.1 µs | 255.5 | 47810 (5 × 9562) |
| `Cuishen-512` | 65536 B | 679.2 k | 10.4 | 252 µs | 260.0 | 12255 (5 × 2451) |
| `Cuishen-768` | 32 B | 1780 | 55.6 | 662 ns | 48.3 | 100000 (5 × 20000) |
| `Cuishen-768` | 128 B | 3537 | 27.6 | 1.31 µs | 97.4 | 100000 (5 × 20000) |
| `Cuishen-768` | 512 B | 8809 | 17.2 | 3.27 µs | 156.5 | 100000 (5 × 20000) |
| `Cuishen-768` | 1024 B | 15.9 k | 15.5 | 5.89 µs | 174.0 | 100000 (5 × 20000) |
| `Cuishen-768` | 4096 B | 58.3 k | 14.2 | 21.6 µs | 189.4 | 100000 (5 × 20000) |
| `Cuishen-768` | 8192 B | 114.3 k | 13.9 | 42.4 µs | 193.2 | 67040 (5 × 13408) |
| `Cuishen-768` | 16384 B | 228.5 k | 13.9 | 84.8 µs | 193.2 | 35795 (5 × 7159) |
| `Cuishen-768` | 65536 B | 909.9 k | 13.9 | 338 µs | 194.1 | 9330 (5 × 1866) |
| `Cuishen-1024` | 32 B | 1823 | 57.0 | 678 ns | 47.2 | 100000 (5 × 20000) |
| `Cuishen-1024` | 128 B | 3539 | 27.6 | 1.31 µs | 97.4 | 100000 (5 × 20000) |
| `Cuishen-1024` | 512 B | 8869 | 17.3 | 3.29 µs | 155.5 | 100000 (5 × 20000) |
| `Cuishen-1024` | 1024 B | 15.9 k | 15.5 | 5.89 µs | 173.9 | 100000 (5 × 20000) |
| `Cuishen-1024` | 4096 B | 58.0 k | 14.2 | 21.5 µs | 190.4 | 100000 (5 × 20000) |
| `Cuishen-1024` | 8192 B | 115.0 k | 14.0 | 42.7 µs | 192.1 | 68280 (5 × 13656) |
| `Cuishen-1024` | 16384 B | 227.0 k | 13.9 | 84.2 µs | 194.5 | 35245 (5 × 7049) |
| `Cuishen-1024` | 65536 B | 904.2 k | 13.8 | 336 µs | 195.3 | 7225 (5 × 1445) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Cuishen-512` | hash_32 | 11924 | 1400 KiB | 1464 KiB |
| `Cuishen-512` | hash_128 | 11924 | 1400 KiB | 1464 KiB |
| `Cuishen-512` | hash_512 | 11924 | 1400 KiB | 1464 KiB |
| `Cuishen-512` | hash_1024 | 11924 | 1404 KiB | 1468 KiB |
| `Cuishen-512` | hash_4096 | 11924 | 1404 KiB | 1468 KiB |
| `Cuishen-512` | hash_8192 | 11924 | 1408 KiB | 1472 KiB |
| `Cuishen-512` | hash_16384 | 11924 | 1416 KiB | 1480 KiB |
| `Cuishen-512` | hash_65536 | 11924 | 3488 KiB | 3552 KiB |
| `Cuishen-768` | hash_32 | 12316 | 1400 KiB | 1464 KiB |
| `Cuishen-768` | hash_128 | 12316 | 1400 KiB | 1464 KiB |
| `Cuishen-768` | hash_512 | 12316 | 1400 KiB | 1464 KiB |
| `Cuishen-768` | hash_1024 | 12316 | 1400 KiB | 1468 KiB |
| `Cuishen-768` | hash_4096 | 12316 | 1404 KiB | 1472 KiB |
| `Cuishen-768` | hash_8192 | 12316 | 1408 KiB | 1472 KiB |
| `Cuishen-768` | hash_16384 | 12316 | 1416 KiB | 1480 KiB |
| `Cuishen-768` | hash_65536 | 12316 | 1464 KiB | 1532 KiB |
| `Cuishen-1024` | hash_32 | 13060 | 1400 KiB | 1464 KiB |
| `Cuishen-1024` | hash_128 | 13060 | 1400 KiB | 1464 KiB |
| `Cuishen-1024` | hash_512 | 13060 | 1400 KiB | 1468 KiB |
| `Cuishen-1024` | hash_1024 | 13060 | 1404 KiB | 1468 KiB |
| `Cuishen-1024` | hash_4096 | 13060 | 1404 KiB | 1468 KiB |
| `Cuishen-1024` | hash_8192 | 13060 | 1408 KiB | 1476 KiB |
| `Cuishen-1024` | hash_16384 | 13060 | 1412 KiB | 1480 KiB |
| `Cuishen-1024` | hash_65536 | 13060 | 3460 KiB | 3528 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Cuishen-512` | KAT 日志（sha256 `448d543dc1c5c7cb…`） | `kat/hash-06/Cuishen-512.log` |
| `Cuishen-512` | 计时 hash_1024 | `records/hash-06/Cuishen-512__hash_1024.json` |
| `Cuishen-512` | 计时 hash_128 | `records/hash-06/Cuishen-512__hash_128.json` |
| `Cuishen-512` | 计时 hash_16384 | `records/hash-06/Cuishen-512__hash_16384.json` |
| `Cuishen-512` | 计时 hash_32 | `records/hash-06/Cuishen-512__hash_32.json` |
| `Cuishen-512` | 计时 hash_4096 | `records/hash-06/Cuishen-512__hash_4096.json` |
| `Cuishen-512` | 计时 hash_512 | `records/hash-06/Cuishen-512__hash_512.json` |
| `Cuishen-512` | 计时 hash_65536 | `records/hash-06/Cuishen-512__hash_65536.json` |
| `Cuishen-512` | 计时 hash_8192 | `records/hash-06/Cuishen-512__hash_8192.json` |
| `Cuishen-768` | KAT 日志（sha256 `043bd47c642bb574…`） | `kat/hash-06/Cuishen-768.log` |
| `Cuishen-768` | 计时 hash_1024 | `records/hash-06/Cuishen-768__hash_1024.json` |
| `Cuishen-768` | 计时 hash_128 | `records/hash-06/Cuishen-768__hash_128.json` |
| `Cuishen-768` | 计时 hash_16384 | `records/hash-06/Cuishen-768__hash_16384.json` |
| `Cuishen-768` | 计时 hash_32 | `records/hash-06/Cuishen-768__hash_32.json` |
| `Cuishen-768` | 计时 hash_4096 | `records/hash-06/Cuishen-768__hash_4096.json` |
| `Cuishen-768` | 计时 hash_512 | `records/hash-06/Cuishen-768__hash_512.json` |
| `Cuishen-768` | 计时 hash_65536 | `records/hash-06/Cuishen-768__hash_65536.json` |
| `Cuishen-768` | 计时 hash_8192 | `records/hash-06/Cuishen-768__hash_8192.json` |
| `Cuishen-1024` | KAT 日志（sha256 `eab5dc799b3b17ea…`） | `kat/hash-06/Cuishen-1024.log` |
| `Cuishen-1024` | 计时 hash_1024 | `records/hash-06/Cuishen-1024__hash_1024.json` |
| `Cuishen-1024` | 计时 hash_128 | `records/hash-06/Cuishen-1024__hash_128.json` |
| `Cuishen-1024` | 计时 hash_16384 | `records/hash-06/Cuishen-1024__hash_16384.json` |
| `Cuishen-1024` | 计时 hash_32 | `records/hash-06/Cuishen-1024__hash_32.json` |
| `Cuishen-1024` | 计时 hash_4096 | `records/hash-06/Cuishen-1024__hash_4096.json` |
| `Cuishen-1024` | 计时 hash_512 | `records/hash-06/Cuishen-1024__hash_512.json` |
| `Cuishen-1024` | 计时 hash_65536 | `records/hash-06/Cuishen-1024__hash_65536.json` |
| `Cuishen-1024` | 计时 hash_8192 | `records/hash-06/Cuishen-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
