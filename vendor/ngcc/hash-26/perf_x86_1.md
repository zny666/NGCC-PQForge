# hash-26 The Hash Function CHIME：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `hash-26` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101535839617634304.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：The Hash Function CHIME
- 测量的实现版本：参考实现
- 参数集：`CHIME-512`, `CHIME-1024`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | 12th Gen Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 频率 | 最高 2.10 GHz，调速器为 performance，关闭 turbo，关闭 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake version 3.31.6 |
| 测量活动开始 / 结束（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

## 3. 功能测试（KAT）

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-26/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `CHIME-512` | guide | PASS |
| `CHIME-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `CHIME-512` | 32 B | 2248 | 70.3 | 1.08 µs | 29.7 | 100000 (5 × 20000) |
| `CHIME-512` | 128 B | 6592 | 51.5 | 3.15 µs | 40.6 | 100000 (5 × 20000) |
| `CHIME-512` | 512 B | 19.7 k | 38.4 | 9.41 µs | 54.4 | 100000 (5 × 20000) |
| `CHIME-512` | 1024 B | 37.2 k | 36.3 | 17.8 µs | 57.6 | 100000 (5 × 20000) |
| `CHIME-512` | 4096 B | 141.4 k | 34.5 | 67.6 µs | 60.6 | 65510 (5 × 13102) |
| `CHIME-512` | 8192 B | 282.7 k | 34.5 | 135 µs | 60.6 | 34380 (5 × 6876) |
| `CHIME-512` | 16384 B | 562.0 k | 34.3 | 269 µs | 61.0 | 17910 (5 × 3582) |
| `CHIME-512` | 65536 B | 2.24 M | 34.2 | 1.07 ms | 61.2 | 4435 (5 × 887) |
| `CHIME-1024` | 32 B | 3030 | 94.7 | 1.45 µs | 22.0 | 100000 (5 × 20000) |
| `CHIME-1024` | 128 B | 8849 | 69.1 | 4.23 µs | 30.3 | 100000 (5 × 20000) |
| `CHIME-1024` | 512 B | 29.2 k | 57.1 | 14 µs | 36.6 | 100000 (5 × 20000) |
| `CHIME-1024` | 1024 B | 55.7 k | 54.4 | 26.6 µs | 38.5 | 100000 (5 × 20000) |
| `CHIME-1024` | 4096 B | 216.0 k | 52.7 | 103 µs | 39.7 | 44990 (5 × 8998) |
| `CHIME-1024` | 8192 B | 429.0 k | 52.4 | 205 µs | 40.0 | 23235 (5 × 4647) |
| `CHIME-1024` | 16384 B | 851.4 k | 52.0 | 407 µs | 40.3 | 11750 (5 × 2350) |
| `CHIME-1024` | 65536 B | 3.42 M | 52.2 | 1.63 ms | 40.1 | 2885 (5 × 577) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CHIME-512` | hash_32 | 13305 | 1692 KiB | 1776 KiB |
| `CHIME-512` | hash_128 | 13305 | 1684 KiB | 1756 KiB |
| `CHIME-512` | hash_512 | 13305 | 1660 KiB | 1724 KiB |
| `CHIME-512` | hash_1024 | 13305 | 1684 KiB | 1772 KiB |
| `CHIME-512` | hash_4096 | 13305 | 1656 KiB | 1784 KiB |
| `CHIME-512` | hash_8192 | 13305 | 1636 KiB | 1772 KiB |
| `CHIME-512` | hash_16384 | 13305 | 1680 KiB | 1812 KiB |
| `CHIME-512` | hash_65536 | 13305 | 1736 KiB | 1864 KiB |
| `CHIME-1024` | hash_32 | 13889 | 1600 KiB | 1728 KiB |
| `CHIME-1024` | hash_128 | 13889 | 1660 KiB | 1784 KiB |
| `CHIME-1024` | hash_512 | 13889 | 1696 KiB | 1772 KiB |
| `CHIME-1024` | hash_1024 | 13889 | 1680 KiB | 1784 KiB |
| `CHIME-1024` | hash_4096 | 13889 | 1700 KiB | 1792 KiB |
| `CHIME-1024` | hash_8192 | 13889 | 1680 KiB | 1800 KiB |
| `CHIME-1024` | hash_16384 | 13889 | 1684 KiB | 1768 KiB |
| `CHIME-1024` | hash_65536 | 13889 | 1724 KiB | 1920 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CHIME-512` | KAT 日志（sha256 `9f75bfe327c886dd…`） | `kat/hash-26/CHIME-512.log` |
| `CHIME-512` | 计时 hash_1024 | `records/hash-26/CHIME-512__hash_1024.json` |
| `CHIME-512` | 计时 hash_128 | `records/hash-26/CHIME-512__hash_128.json` |
| `CHIME-512` | 计时 hash_16384 | `records/hash-26/CHIME-512__hash_16384.json` |
| `CHIME-512` | 计时 hash_32 | `records/hash-26/CHIME-512__hash_32.json` |
| `CHIME-512` | 计时 hash_4096 | `records/hash-26/CHIME-512__hash_4096.json` |
| `CHIME-512` | 计时 hash_512 | `records/hash-26/CHIME-512__hash_512.json` |
| `CHIME-512` | 计时 hash_65536 | `records/hash-26/CHIME-512__hash_65536.json` |
| `CHIME-512` | 计时 hash_8192 | `records/hash-26/CHIME-512__hash_8192.json` |
| `CHIME-1024` | KAT 日志（sha256 `3648493718149414…`） | `kat/hash-26/CHIME-1024.log` |
| `CHIME-1024` | 计时 hash_1024 | `records/hash-26/CHIME-1024__hash_1024.json` |
| `CHIME-1024` | 计时 hash_128 | `records/hash-26/CHIME-1024__hash_128.json` |
| `CHIME-1024` | 计时 hash_16384 | `records/hash-26/CHIME-1024__hash_16384.json` |
| `CHIME-1024` | 计时 hash_32 | `records/hash-26/CHIME-1024__hash_32.json` |
| `CHIME-1024` | 计时 hash_4096 | `records/hash-26/CHIME-1024__hash_4096.json` |
| `CHIME-1024` | 计时 hash_512 | `records/hash-26/CHIME-1024__hash_512.json` |
| `CHIME-1024` | 计时 hash_65536 | `records/hash-26/CHIME-1024__hash_65536.json` |
| `CHIME-1024` | 计时 hash_8192 | `records/hash-26/CHIME-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
