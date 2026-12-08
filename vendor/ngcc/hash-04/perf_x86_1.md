# hash-04 CHAMP：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `hash-04` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101540375996485632.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：CHAMP
- 测量的实现版本：参考实现
- 参数集：`CHAMP-512`, `CHAMP-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-04/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `CHAMP-512` | guide | PASS |
| `CHAMP-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `CHAMP-512` | 32 B | 66.9 k | 2091.7 | 32 µs | 1.0 | 10440 (5 × 2088) |
| `CHAMP-512` | 128 B | 106.4 k | 831.3 | 50.9 µs | 2.5 | 10000 (5 × 2000) |
| `CHAMP-512` | 512 B | 294.6 k | 575.3 | 141 µs | 3.6 | 8420 (5 × 1684) |
| `CHAMP-512` | 1024 B | 564.1 k | 550.8 | 269 µs | 3.8 | 6875 (5 × 1375) |
| `CHAMP-512` | 4096 B | 2.15 M | 523.8 | 1.02 ms | 4.0 | 3355 (5 × 671) |
| `CHAMP-512` | 8192 B | 4.26 M | 519.7 | 2.03 ms | 4.0 | 2010 (5 × 402) |
| `CHAMP-512` | 16384 B | 8.49 M | 518.1 | 4.06 ms | 4.0 | 1105 (5 × 221) |
| `CHAMP-512` | 65536 B | 33.76 M | 515.1 | 16.1 ms | 4.1 | 300 (5 × 60) |
| `CHAMP-1024` | 32 B | 369.9 k | 11559.2 | 177 µs | 0.2 | 3240 (5 × 648) |
| `CHAMP-1024` | 128 B | 506.0 k | 3953.2 | 242 µs | 0.5 | 3100 (5 × 620) |
| `CHAMP-1024` | 512 B | 1.06 M | 2060.7 | 504 µs | 1.0 | 2680 (5 × 536) |
| `CHAMP-1024` | 1024 B | 1.78 M | 1742.0 | 852 µs | 1.2 | 2250 (5 × 450) |
| `CHAMP-1024` | 4096 B | 6.16 M | 1503.1 | 2.94 ms | 1.4 | 1160 (5 × 232) |
| `CHAMP-1024` | 8192 B | 11.99 M | 1463.5 | 5.73 ms | 1.4 | 705 (5 × 141) |
| `CHAMP-1024` | 16384 B | 23.65 M | 1443.3 | 11.3 ms | 1.5 | 395 (5 × 79) |
| `CHAMP-1024` | 65536 B | 93.70 M | 1429.8 | 44.8 ms | 1.5 | 110 (5 × 22) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CHAMP-512` | hash_32 | 29609 | 1692 KiB | 1772 KiB |
| `CHAMP-512` | hash_128 | 29609 | 1672 KiB | 1772 KiB |
| `CHAMP-512` | hash_512 | 29609 | 1672 KiB | 1792 KiB |
| `CHAMP-512` | hash_1024 | 29609 | 1692 KiB | 1792 KiB |
| `CHAMP-512` | hash_4096 | 29609 | 1692 KiB | 1796 KiB |
| `CHAMP-512` | hash_8192 | 29609 | 1684 KiB | 1792 KiB |
| `CHAMP-512` | hash_16384 | 29609 | 1708 KiB | 1808 KiB |
| `CHAMP-512` | hash_65536 | 29609 | 1744 KiB | 1848 KiB |
| `CHAMP-1024` | hash_32 | 47729 | 1676 KiB | 1772 KiB |
| `CHAMP-1024` | hash_128 | 47729 | 1684 KiB | 1780 KiB |
| `CHAMP-1024` | hash_512 | 47729 | 1676 KiB | 1816 KiB |
| `CHAMP-1024` | hash_1024 | 47729 | 1592 KiB | 1752 KiB |
| `CHAMP-1024` | hash_4096 | 47729 | 1696 KiB | 1792 KiB |
| `CHAMP-1024` | hash_8192 | 47729 | 1696 KiB | 1800 KiB |
| `CHAMP-1024` | hash_16384 | 47729 | 1680 KiB | 1824 KiB |
| `CHAMP-1024` | hash_65536 | 47729 | 1752 KiB | 1876 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CHAMP-512` | KAT 日志（sha256 `532066ce93f9ccfa…`） | `kat/hash-04/CHAMP-512.log` |
| `CHAMP-512` | 计时 hash_1024 | `records/hash-04/CHAMP-512__hash_1024.json` |
| `CHAMP-512` | 计时 hash_128 | `records/hash-04/CHAMP-512__hash_128.json` |
| `CHAMP-512` | 计时 hash_16384 | `records/hash-04/CHAMP-512__hash_16384.json` |
| `CHAMP-512` | 计时 hash_32 | `records/hash-04/CHAMP-512__hash_32.json` |
| `CHAMP-512` | 计时 hash_4096 | `records/hash-04/CHAMP-512__hash_4096.json` |
| `CHAMP-512` | 计时 hash_512 | `records/hash-04/CHAMP-512__hash_512.json` |
| `CHAMP-512` | 计时 hash_65536 | `records/hash-04/CHAMP-512__hash_65536.json` |
| `CHAMP-512` | 计时 hash_8192 | `records/hash-04/CHAMP-512__hash_8192.json` |
| `CHAMP-1024` | KAT 日志（sha256 `500c8b60b0fd9ccc…`） | `kat/hash-04/CHAMP-1024.log` |
| `CHAMP-1024` | 计时 hash_1024 | `records/hash-04/CHAMP-1024__hash_1024.json` |
| `CHAMP-1024` | 计时 hash_128 | `records/hash-04/CHAMP-1024__hash_128.json` |
| `CHAMP-1024` | 计时 hash_16384 | `records/hash-04/CHAMP-1024__hash_16384.json` |
| `CHAMP-1024` | 计时 hash_32 | `records/hash-04/CHAMP-1024__hash_32.json` |
| `CHAMP-1024` | 计时 hash_4096 | `records/hash-04/CHAMP-1024__hash_4096.json` |
| `CHAMP-1024` | 计时 hash_512 | `records/hash-04/CHAMP-1024__hash_512.json` |
| `CHAMP-1024` | 计时 hash_65536 | `records/hash-04/CHAMP-1024__hash_65536.json` |
| `CHAMP-1024` | 计时 hash_8192 | `records/hash-04/CHAMP-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
