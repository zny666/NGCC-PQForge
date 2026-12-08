# hash-01 AFS-TrEDM：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `hash-01` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101541113569038336.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：AFS-TrEDM
- 测量的实现版本：参考实现
- 参数集：`AFS-TrEDM-512`, `AFS-TrEDM-768`, `AFS-TrEDM-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-01/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `AFS-TrEDM-512` | guide | PASS |
| `AFS-TrEDM-768` | guide | PASS |
| `AFS-TrEDM-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `AFS-TrEDM-512` | 32 B | 23.7 k | 741.2 | 11.3 µs | 2.8 | 100000 (5 × 20000) |
| `AFS-TrEDM-512` | 128 B | 47.1 k | 368.0 | 22.5 µs | 5.7 | 100000 (5 × 20000) |
| `AFS-TrEDM-512` | 512 B | 117.8 k | 230.1 | 56.3 µs | 9.1 | 75050 (5 × 15010) |
| `AFS-TrEDM-512` | 1024 B | 212.3 k | 207.4 | 101 µs | 10.1 | 44730 (5 × 8946) |
| `AFS-TrEDM-512` | 4096 B | 777.0 k | 189.7 | 371 µs | 11.0 | 13130 (5 × 2626) |
| `AFS-TrEDM-512` | 8192 B | 1.53 M | 186.6 | 730 µs | 11.2 | 6745 (5 × 1349) |
| `AFS-TrEDM-512` | 16384 B | 3.04 M | 185.6 | 1.45 ms | 11.3 | 3430 (5 × 686) |
| `AFS-TrEDM-512` | 65536 B | 12.08 M | 184.4 | 5.77 ms | 11.4 | 855 (5 × 171) |
| `AFS-TrEDM-768` | 32 B | 39.4 k | 1232.1 | 18.8 µs | 1.7 | 100000 (5 × 20000) |
| `AFS-TrEDM-768` | 128 B | 78.3 k | 612.1 | 37.4 µs | 3.4 | 100000 (5 × 20000) |
| `AFS-TrEDM-768` | 512 B | 235.4 k | 459.7 | 112 µs | 4.6 | 40750 (5 × 8150) |
| `AFS-TrEDM-768` | 1024 B | 431.7 k | 421.6 | 206 µs | 5.0 | 22990 (5 × 4598) |
| `AFS-TrEDM-768` | 4096 B | 1.69 M | 411.4 | 805 µs | 5.1 | 6140 (5 × 1228) |
| `AFS-TrEDM-768` | 8192 B | 3.37 M | 411.5 | 1.61 ms | 5.1 | 3085 (5 × 617) |
| `AFS-TrEDM-768` | 16384 B | 6.69 M | 408.3 | 3.2 ms | 5.1 | 1565 (5 × 313) |
| `AFS-TrEDM-768` | 65536 B | 26.80 M | 408.9 | 12.8 ms | 5.1 | 395 (5 × 79) |
| `AFS-TrEDM-1024` | 32 B | 46.9 k | 1465.3 | 22.4 µs | 1.4 | 100000 (5 × 20000) |
| `AFS-TrEDM-1024` | 128 B | 140.5 k | 1097.5 | 67.1 µs | 1.9 | 65095 (5 × 13019) |
| `AFS-TrEDM-1024` | 512 B | 420.9 k | 822.0 | 201 µs | 2.5 | 23680 (5 × 4736) |
| `AFS-TrEDM-1024` | 1024 B | 795.5 k | 776.8 | 380 µs | 2.7 | 12910 (5 × 2582) |
| `AFS-TrEDM-1024` | 4096 B | 3.03 M | 740.6 | 1.45 ms | 2.8 | 3425 (5 × 685) |
| `AFS-TrEDM-1024` | 8192 B | 6.04 M | 737.3 | 2.89 ms | 2.8 | 1725 (5 × 345) |
| `AFS-TrEDM-1024` | 16384 B | 12.03 M | 734.0 | 5.74 ms | 2.9 | 870 (5 × 174) |
| `AFS-TrEDM-1024` | 65536 B | 48.01 M | 732.6 | 22.9 ms | 2.9 | 220 (5 × 44) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `AFS-TrEDM-512` | hash_32 | 15729 | 1660 KiB | 1784 KiB |
| `AFS-TrEDM-512` | hash_128 | 15729 | 1644 KiB | 1772 KiB |
| `AFS-TrEDM-512` | hash_512 | 15729 | 1696 KiB | 1760 KiB |
| `AFS-TrEDM-512` | hash_1024 | 15729 | 1692 KiB | 1756 KiB |
| `AFS-TrEDM-512` | hash_4096 | 15729 | 1692 KiB | 1764 KiB |
| `AFS-TrEDM-512` | hash_8192 | 15729 | 1704 KiB | 1784 KiB |
| `AFS-TrEDM-512` | hash_16384 | 15729 | 1700 KiB | 1796 KiB |
| `AFS-TrEDM-512` | hash_65536 | 15729 | 1756 KiB | 1844 KiB |
| `AFS-TrEDM-768` | hash_32 | 15729 | 1668 KiB | 1760 KiB |
| `AFS-TrEDM-768` | hash_128 | 15729 | 1664 KiB | 1780 KiB |
| `AFS-TrEDM-768` | hash_512 | 15729 | 1668 KiB | 1732 KiB |
| `AFS-TrEDM-768` | hash_1024 | 15729 | 1696 KiB | 1764 KiB |
| `AFS-TrEDM-768` | hash_4096 | 15729 | 1680 KiB | 1784 KiB |
| `AFS-TrEDM-768` | hash_8192 | 15729 | 1696 KiB | 1760 KiB |
| `AFS-TrEDM-768` | hash_16384 | 15729 | 1688 KiB | 1776 KiB |
| `AFS-TrEDM-768` | hash_65536 | 15729 | 1744 KiB | 1808 KiB |
| `AFS-TrEDM-1024` | hash_32 | 15793 | 1668 KiB | 1732 KiB |
| `AFS-TrEDM-1024` | hash_128 | 15793 | 1672 KiB | 1736 KiB |
| `AFS-TrEDM-1024` | hash_512 | 15793 | 1676 KiB | 1784 KiB |
| `AFS-TrEDM-1024` | hash_1024 | 15793 | 1600 KiB | 1728 KiB |
| `AFS-TrEDM-1024` | hash_4096 | 15793 | 1696 KiB | 1768 KiB |
| `AFS-TrEDM-1024` | hash_8192 | 15793 | 1640 KiB | 1768 KiB |
| `AFS-TrEDM-1024` | hash_16384 | 15793 | 1696 KiB | 1800 KiB |
| `AFS-TrEDM-1024` | hash_65536 | 15793 | 1740 KiB | 1804 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `AFS-TrEDM-512` | KAT 日志（sha256 `fc40f689e72722fa…`） | `kat/hash-01/AFS-TrEDM-512.log` |
| `AFS-TrEDM-512` | 计时 hash_1024 | `records/hash-01/AFS-TrEDM-512__hash_1024.json` |
| `AFS-TrEDM-512` | 计时 hash_128 | `records/hash-01/AFS-TrEDM-512__hash_128.json` |
| `AFS-TrEDM-512` | 计时 hash_16384 | `records/hash-01/AFS-TrEDM-512__hash_16384.json` |
| `AFS-TrEDM-512` | 计时 hash_32 | `records/hash-01/AFS-TrEDM-512__hash_32.json` |
| `AFS-TrEDM-512` | 计时 hash_4096 | `records/hash-01/AFS-TrEDM-512__hash_4096.json` |
| `AFS-TrEDM-512` | 计时 hash_512 | `records/hash-01/AFS-TrEDM-512__hash_512.json` |
| `AFS-TrEDM-512` | 计时 hash_65536 | `records/hash-01/AFS-TrEDM-512__hash_65536.json` |
| `AFS-TrEDM-512` | 计时 hash_8192 | `records/hash-01/AFS-TrEDM-512__hash_8192.json` |
| `AFS-TrEDM-768` | KAT 日志（sha256 `d1715c767bbf5dd5…`） | `kat/hash-01/AFS-TrEDM-768.log` |
| `AFS-TrEDM-768` | 计时 hash_1024 | `records/hash-01/AFS-TrEDM-768__hash_1024.json` |
| `AFS-TrEDM-768` | 计时 hash_128 | `records/hash-01/AFS-TrEDM-768__hash_128.json` |
| `AFS-TrEDM-768` | 计时 hash_16384 | `records/hash-01/AFS-TrEDM-768__hash_16384.json` |
| `AFS-TrEDM-768` | 计时 hash_32 | `records/hash-01/AFS-TrEDM-768__hash_32.json` |
| `AFS-TrEDM-768` | 计时 hash_4096 | `records/hash-01/AFS-TrEDM-768__hash_4096.json` |
| `AFS-TrEDM-768` | 计时 hash_512 | `records/hash-01/AFS-TrEDM-768__hash_512.json` |
| `AFS-TrEDM-768` | 计时 hash_65536 | `records/hash-01/AFS-TrEDM-768__hash_65536.json` |
| `AFS-TrEDM-768` | 计时 hash_8192 | `records/hash-01/AFS-TrEDM-768__hash_8192.json` |
| `AFS-TrEDM-1024` | KAT 日志（sha256 `cfb8e25e7cdf0f49…`） | `kat/hash-01/AFS-TrEDM-1024.log` |
| `AFS-TrEDM-1024` | 计时 hash_1024 | `records/hash-01/AFS-TrEDM-1024__hash_1024.json` |
| `AFS-TrEDM-1024` | 计时 hash_128 | `records/hash-01/AFS-TrEDM-1024__hash_128.json` |
| `AFS-TrEDM-1024` | 计时 hash_16384 | `records/hash-01/AFS-TrEDM-1024__hash_16384.json` |
| `AFS-TrEDM-1024` | 计时 hash_32 | `records/hash-01/AFS-TrEDM-1024__hash_32.json` |
| `AFS-TrEDM-1024` | 计时 hash_4096 | `records/hash-01/AFS-TrEDM-1024__hash_4096.json` |
| `AFS-TrEDM-1024` | 计时 hash_512 | `records/hash-01/AFS-TrEDM-1024__hash_512.json` |
| `AFS-TrEDM-1024` | 计时 hash_65536 | `records/hash-01/AFS-TrEDM-1024__hash_65536.json` |
| `AFS-TrEDM-1024` | 计时 hash_8192 | `records/hash-01/AFS-TrEDM-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
