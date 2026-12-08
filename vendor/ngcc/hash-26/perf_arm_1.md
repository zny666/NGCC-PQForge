# hash-26 The Hash Function CHIME：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-26` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101535839617634304.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：The Hash Function CHIME
- 测量的实现版本：参考实现
- 参数集：`CHIME-512`, `CHIME-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-26/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `CHIME-512` | guide | PASS |
| `CHIME-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `CHIME-512` | 32 B | 1690 | 52.8 | 629 ns | 50.9 | 100000 (5 × 20000) |
| `CHIME-512` | 128 B | 5404 | 42.2 | 2.01 µs | 63.8 | 100000 (5 × 20000) |
| `CHIME-512` | 512 B | 19.2 k | 37.4 | 7.11 µs | 72.0 | 100000 (5 × 20000) |
| `CHIME-512` | 1024 B | 32.1 k | 31.3 | 11.9 µs | 86.0 | 100000 (5 × 20000) |
| `CHIME-512` | 4096 B | 140.2 k | 34.2 | 52 µs | 78.7 | 74770 (5 × 14954) |
| `CHIME-512` | 8192 B | 247.9 k | 30.3 | 92 µs | 89.1 | 38835 (5 × 7767) |
| `CHIME-512` | 16384 B | 489.4 k | 29.9 | 182 µs | 90.2 | 17415 (5 × 3483) |
| `CHIME-512` | 65536 B | 1.96 M | 29.9 | 727 µs | 90.2 | 4255 (5 × 851) |
| `CHIME-1024` | 32 B | 2237 | 69.9 | 832 ns | 38.4 | 100000 (5 × 20000) |
| `CHIME-1024` | 128 B | 7206 | 56.3 | 2.68 µs | 47.8 | 100000 (5 × 20000) |
| `CHIME-1024` | 512 B | 23.4 k | 45.8 | 8.7 µs | 58.9 | 100000 (5 × 20000) |
| `CHIME-1024` | 1024 B | 44.7 k | 43.6 | 16.6 µs | 61.8 | 100000 (5 × 20000) |
| `CHIME-1024` | 4096 B | 171.8 k | 41.9 | 63.7 µs | 64.3 | 48835 (5 × 9767) |
| `CHIME-1024` | 8192 B | 339.5 k | 41.4 | 126 µs | 65.0 | 24540 (5 × 4908) |
| `CHIME-1024` | 16384 B | 743.7 k | 45.4 | 276 µs | 59.4 | 11880 (5 × 2376) |
| `CHIME-1024` | 65536 B | 2.67 M | 40.7 | 991 µs | 66.1 | 3200 (5 × 640) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CHIME-512` | hash_32 | 12108 | 1400 KiB | 1464 KiB |
| `CHIME-512` | hash_128 | 12108 | 1400 KiB | 1464 KiB |
| `CHIME-512` | hash_512 | 12108 | 1396 KiB | 1464 KiB |
| `CHIME-512` | hash_1024 | 12108 | 1404 KiB | 1468 KiB |
| `CHIME-512` | hash_4096 | 12108 | 1400 KiB | 1468 KiB |
| `CHIME-512` | hash_8192 | 12108 | 3420 KiB | 3484 KiB |
| `CHIME-512` | hash_16384 | 12108 | 1416 KiB | 1496 KiB |
| `CHIME-512` | hash_65536 | 12108 | 1460 KiB | 1588 KiB |
| `CHIME-1024` | hash_32 | 12404 | 1400 KiB | 1464 KiB |
| `CHIME-1024` | hash_128 | 12404 | 1400 KiB | 1464 KiB |
| `CHIME-1024` | hash_512 | 12404 | 1400 KiB | 1468 KiB |
| `CHIME-1024` | hash_1024 | 12404 | 1404 KiB | 1468 KiB |
| `CHIME-1024` | hash_4096 | 12404 | 1400 KiB | 1468 KiB |
| `CHIME-1024` | hash_8192 | 12404 | 1408 KiB | 1484 KiB |
| `CHIME-1024` | hash_16384 | 12404 | 1416 KiB | 1500 KiB |
| `CHIME-1024` | hash_65536 | 12404 | 1464 KiB | 1604 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CHIME-512` | KAT 日志（sha256 `9f5443bb43a1bce7…`） | `kat/hash-26/CHIME-512.log` |
| `CHIME-512` | 计时 hash_1024 | `records/hash-26/CHIME-512__hash_1024.json` |
| `CHIME-512` | 计时 hash_128 | `records/hash-26/CHIME-512__hash_128.json` |
| `CHIME-512` | 计时 hash_16384 | `records/hash-26/CHIME-512__hash_16384.json` |
| `CHIME-512` | 计时 hash_32 | `records/hash-26/CHIME-512__hash_32.json` |
| `CHIME-512` | 计时 hash_4096 | `records/hash-26/CHIME-512__hash_4096.json` |
| `CHIME-512` | 计时 hash_512 | `records/hash-26/CHIME-512__hash_512.json` |
| `CHIME-512` | 计时 hash_65536 | `records/hash-26/CHIME-512__hash_65536.json` |
| `CHIME-512` | 计时 hash_8192 | `records/hash-26/CHIME-512__hash_8192.json` |
| `CHIME-1024` | KAT 日志（sha256 `7f5dbe036176b9fb…`） | `kat/hash-26/CHIME-1024.log` |
| `CHIME-1024` | 计时 hash_1024 | `records/hash-26/CHIME-1024__hash_1024.json` |
| `CHIME-1024` | 计时 hash_128 | `records/hash-26/CHIME-1024__hash_128.json` |
| `CHIME-1024` | 计时 hash_16384 | `records/hash-26/CHIME-1024__hash_16384.json` |
| `CHIME-1024` | 计时 hash_32 | `records/hash-26/CHIME-1024__hash_32.json` |
| `CHIME-1024` | 计时 hash_4096 | `records/hash-26/CHIME-1024__hash_4096.json` |
| `CHIME-1024` | 计时 hash_512 | `records/hash-26/CHIME-1024__hash_512.json` |
| `CHIME-1024` | 计时 hash_65536 | `records/hash-26/CHIME-1024__hash_65536.json` |
| `CHIME-1024` | 计时 hash_8192 | `records/hash-26/CHIME-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
