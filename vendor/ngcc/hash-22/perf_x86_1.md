# hash-22 Pavelor: A Highly Secure Hash Algorithm for Software Implementation：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `hash-22` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101536571221692416.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：Pavelor: A Highly Secure Hash Algorithm for Software Implementation
- 测量的实现版本：参考实现
- 参数集：`Pavelor-512`, `Pavelor-768`, `Pavelor-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-22/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `Pavelor-512` | guide | PASS |
| `Pavelor-768` | guide | PASS |
| `Pavelor-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `Pavelor-512` | 32 B | 37.8 k | 1180.9 | 18.1 µs | 1.8 | 100000 (5 × 20000) |
| `Pavelor-512` | 128 B | 40.6 k | 317.0 | 19.4 µs | 6.6 | 100000 (5 × 20000) |
| `Pavelor-512` | 512 B | 114.5 k | 223.6 | 54.7 µs | 9.4 | 72135 (5 × 14427) |
| `Pavelor-512` | 1024 B | 224.0 k | 218.8 | 107 µs | 9.6 | 42575 (5 × 8515) |
| `Pavelor-512` | 4096 B | 816.4 k | 199.3 | 390 µs | 10.5 | 12530 (5 × 2506) |
| `Pavelor-512` | 8192 B | 1.60 M | 194.9 | 763 µs | 10.7 | 6445 (5 × 1289) |
| `Pavelor-512` | 16384 B | 3.19 M | 194.5 | 1.52 ms | 10.8 | 3260 (5 × 652) |
| `Pavelor-512` | 65536 B | 12.64 M | 192.9 | 6.04 ms | 10.9 | 830 (5 × 166) |
| `Pavelor-768` | 32 B | 37.9 k | 1183.4 | 18.1 µs | 1.8 | 100000 (5 × 20000) |
| `Pavelor-768` | 128 B | 73.8 k | 576.3 | 35.2 µs | 3.6 | 100000 (5 × 20000) |
| `Pavelor-768` | 512 B | 184.4 k | 360.2 | 88.1 µs | 5.8 | 52450 (5 × 10490) |
| `Pavelor-768` | 1024 B | 332.7 k | 324.9 | 159 µs | 6.4 | 30195 (5 × 6039) |
| `Pavelor-768` | 4096 B | 1.22 M | 297.9 | 583 µs | 7.0 | 8500 (5 × 1700) |
| `Pavelor-768` | 8192 B | 2.40 M | 293.5 | 1.15 ms | 7.1 | 4330 (5 × 866) |
| `Pavelor-768` | 16384 B | 4.76 M | 290.5 | 2.28 ms | 7.2 | 2195 (5 × 439) |
| `Pavelor-768` | 65536 B | 19.02 M | 290.2 | 9.08 ms | 7.2 | 550 (5 × 110) |
| `Pavelor-1024` | 32 B | 74.5 k | 2329.1 | 35.6 µs | 0.9 | 100000 (5 × 20000) |
| `Pavelor-1024` | 128 B | 147.3 k | 1150.7 | 70.7 µs | 1.8 | 64550 (5 × 12910) |
| `Pavelor-1024` | 512 B | 369.3 k | 721.2 | 176 µs | 2.9 | 27355 (5 × 5471) |
| `Pavelor-1024` | 1024 B | 662.8 k | 647.2 | 317 µs | 3.2 | 15480 (5 × 3096) |
| `Pavelor-1024` | 4096 B | 2.44 M | 594.7 | 1.16 ms | 3.5 | 4260 (5 × 852) |
| `Pavelor-1024` | 8192 B | 4.80 M | 585.7 | 2.29 ms | 3.6 | 2175 (5 × 435) |
| `Pavelor-1024` | 16384 B | 9.50 M | 579.8 | 4.54 ms | 3.6 | 1090 (5 × 218) |
| `Pavelor-1024` | 65536 B | 37.78 M | 576.5 | 18 ms | 3.6 | 280 (5 × 56) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Pavelor-512` | hash_32 | 15905 | 1664 KiB | 1772 KiB |
| `Pavelor-512` | hash_128 | 15905 | 1676 KiB | 1772 KiB |
| `Pavelor-512` | hash_512 | 15905 | 1668 KiB | 1776 KiB |
| `Pavelor-512` | hash_1024 | 15905 | 1680 KiB | 1760 KiB |
| `Pavelor-512` | hash_4096 | 15905 | 1680 KiB | 1744 KiB |
| `Pavelor-512` | hash_8192 | 15905 | 1692 KiB | 1756 KiB |
| `Pavelor-512` | hash_16384 | 15905 | 1704 KiB | 1796 KiB |
| `Pavelor-512` | hash_65536 | 15905 | 1756 KiB | 1824 KiB |
| `Pavelor-768` | hash_32 | 15905 | 1696 KiB | 1784 KiB |
| `Pavelor-768` | hash_128 | 15905 | 1668 KiB | 1780 KiB |
| `Pavelor-768` | hash_512 | 15905 | 1636 KiB | 1764 KiB |
| `Pavelor-768` | hash_1024 | 15905 | 1688 KiB | 1772 KiB |
| `Pavelor-768` | hash_4096 | 15905 | 1672 KiB | 1788 KiB |
| `Pavelor-768` | hash_8192 | 15905 | 1676 KiB | 1792 KiB |
| `Pavelor-768` | hash_16384 | 15905 | 1692 KiB | 1776 KiB |
| `Pavelor-768` | hash_65536 | 15905 | 1756 KiB | 1828 KiB |
| `Pavelor-1024` | hash_32 | 15913 | 1684 KiB | 1772 KiB |
| `Pavelor-1024` | hash_128 | 15913 | 1676 KiB | 1780 KiB |
| `Pavelor-1024` | hash_512 | 15913 | 1688 KiB | 1772 KiB |
| `Pavelor-1024` | hash_1024 | 15913 | 1684 KiB | 1776 KiB |
| `Pavelor-1024` | hash_4096 | 15913 | 1688 KiB | 1764 KiB |
| `Pavelor-1024` | hash_8192 | 15913 | 1700 KiB | 1788 KiB |
| `Pavelor-1024` | hash_16384 | 15913 | 1704 KiB | 1796 KiB |
| `Pavelor-1024` | hash_65536 | 15913 | 1760 KiB | 1824 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Pavelor-512` | KAT 日志（sha256 `f46ede9cb33dfcdf…`） | `kat/hash-22/Pavelor-512.log` |
| `Pavelor-512` | 计时 hash_1024 | `records/hash-22/Pavelor-512__hash_1024.json` |
| `Pavelor-512` | 计时 hash_128 | `records/hash-22/Pavelor-512__hash_128.json` |
| `Pavelor-512` | 计时 hash_16384 | `records/hash-22/Pavelor-512__hash_16384.json` |
| `Pavelor-512` | 计时 hash_32 | `records/hash-22/Pavelor-512__hash_32.json` |
| `Pavelor-512` | 计时 hash_4096 | `records/hash-22/Pavelor-512__hash_4096.json` |
| `Pavelor-512` | 计时 hash_512 | `records/hash-22/Pavelor-512__hash_512.json` |
| `Pavelor-512` | 计时 hash_65536 | `records/hash-22/Pavelor-512__hash_65536.json` |
| `Pavelor-512` | 计时 hash_8192 | `records/hash-22/Pavelor-512__hash_8192.json` |
| `Pavelor-768` | KAT 日志（sha256 `d559880c10a414aa…`） | `kat/hash-22/Pavelor-768.log` |
| `Pavelor-768` | 计时 hash_1024 | `records/hash-22/Pavelor-768__hash_1024.json` |
| `Pavelor-768` | 计时 hash_128 | `records/hash-22/Pavelor-768__hash_128.json` |
| `Pavelor-768` | 计时 hash_16384 | `records/hash-22/Pavelor-768__hash_16384.json` |
| `Pavelor-768` | 计时 hash_32 | `records/hash-22/Pavelor-768__hash_32.json` |
| `Pavelor-768` | 计时 hash_4096 | `records/hash-22/Pavelor-768__hash_4096.json` |
| `Pavelor-768` | 计时 hash_512 | `records/hash-22/Pavelor-768__hash_512.json` |
| `Pavelor-768` | 计时 hash_65536 | `records/hash-22/Pavelor-768__hash_65536.json` |
| `Pavelor-768` | 计时 hash_8192 | `records/hash-22/Pavelor-768__hash_8192.json` |
| `Pavelor-1024` | KAT 日志（sha256 `46333481da8603e0…`） | `kat/hash-22/Pavelor-1024.log` |
| `Pavelor-1024` | 计时 hash_1024 | `records/hash-22/Pavelor-1024__hash_1024.json` |
| `Pavelor-1024` | 计时 hash_128 | `records/hash-22/Pavelor-1024__hash_128.json` |
| `Pavelor-1024` | 计时 hash_16384 | `records/hash-22/Pavelor-1024__hash_16384.json` |
| `Pavelor-1024` | 计时 hash_32 | `records/hash-22/Pavelor-1024__hash_32.json` |
| `Pavelor-1024` | 计时 hash_4096 | `records/hash-22/Pavelor-1024__hash_4096.json` |
| `Pavelor-1024` | 计时 hash_512 | `records/hash-22/Pavelor-1024__hash_512.json` |
| `Pavelor-1024` | 计时 hash_65536 | `records/hash-22/Pavelor-1024__hash_65536.json` |
| `Pavelor-1024` | 计时 hash_8192 | `records/hash-22/Pavelor-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
