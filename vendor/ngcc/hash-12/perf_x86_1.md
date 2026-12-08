# hash-12 Iphe：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `hash-12` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101538722543128576.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：Iphe
- 测量的实现版本：参考实现
- 参数集：`Iphe-512`, `Iphe-768`, `Iphe-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-12/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `Iphe-512` | guide | PASS |
| `Iphe-768` | guide | PASS |
| `Iphe-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `Iphe-512` | 32 B | 18.5 k | 576.8 | 8.82 µs | 3.6 | 100000 (5 × 20000) |
| `Iphe-512` | 128 B | 19.0 k | 148.7 | 9.1 µs | 14.1 | 100000 (5 × 20000) |
| `Iphe-512` | 512 B | 49.4 k | 96.5 | 23.6 µs | 21.7 | 100000 (5 × 20000) |
| `Iphe-512` | 1024 B | 94.1 k | 91.9 | 45 µs | 22.8 | 82845 (5 × 16569) |
| `Iphe-512` | 4096 B | 351.6 k | 85.8 | 168 µs | 24.4 | 27570 (5 × 5514) |
| `Iphe-512` | 8192 B | 682.9 k | 83.4 | 326 µs | 25.1 | 14545 (5 × 2909) |
| `Iphe-512` | 16384 B | 1.37 M | 83.3 | 652 µs | 25.1 | 7500 (5 × 1500) |
| `Iphe-512` | 65536 B | 5.40 M | 82.4 | 2.61 ms | 25.1 | 1910 (5 × 382) |
| `Iphe-768` | 32 B | 17.7 k | 554.3 | 8.47 µs | 3.8 | 100000 (5 × 20000) |
| `Iphe-768` | 128 B | 18.6 k | 145.5 | 8.9 µs | 14.4 | 100000 (5 × 20000) |
| `Iphe-768` | 512 B | 62.8 k | 122.6 | 30 µs | 17.1 | 100000 (5 × 20000) |
| `Iphe-768` | 1024 B | 108.0 k | 105.5 | 51.6 µs | 19.8 | 73845 (5 × 14769) |
| `Iphe-768` | 4096 B | 407.4 k | 99.5 | 195 µs | 21.0 | 23390 (5 × 4678) |
| `Iphe-768` | 8192 B | 808.9 k | 98.7 | 386 µs | 21.2 | 12230 (5 × 2446) |
| `Iphe-768` | 16384 B | 1.62 M | 98.8 | 773 µs | 21.2 | 6240 (5 × 1248) |
| `Iphe-768` | 65536 B | 6.48 M | 98.9 | 3.13 ms | 20.9 | 1595 (5 × 319) |
| `Iphe-1024` | 32 B | 17.1 k | 535.7 | 8.19 µs | 3.9 | 100000 (5 × 20000) |
| `Iphe-1024` | 128 B | 31.4 k | 245.4 | 15 µs | 8.5 | 100000 (5 × 20000) |
| `Iphe-1024` | 512 B | 76.2 k | 148.7 | 36.4 µs | 14.1 | 100000 (5 × 20000) |
| `Iphe-1024` | 1024 B | 135.7 k | 132.5 | 64.8 µs | 15.8 | 63760 (5 × 12752) |
| `Iphe-1024` | 4096 B | 520.7 k | 127.1 | 249 µs | 16.5 | 19085 (5 × 3817) |
| `Iphe-1024` | 8192 B | 1.02 M | 124.9 | 489 µs | 16.8 | 9880 (5 × 1976) |
| `Iphe-1024` | 16384 B | 2.03 M | 123.8 | 969 µs | 16.9 | 5035 (5 × 1007) |
| `Iphe-1024` | 65536 B | 8.11 M | 123.8 | 3.9 ms | 16.8 | 1245 (5 × 249) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Iphe-512` | hash_32 | 12097 | 1692 KiB | 1760 KiB |
| `Iphe-512` | hash_128 | 12097 | 1688 KiB | 1776 KiB |
| `Iphe-512` | hash_512 | 12097 | 1672 KiB | 1772 KiB |
| `Iphe-512` | hash_1024 | 12097 | 1672 KiB | 1772 KiB |
| `Iphe-512` | hash_4096 | 12097 | 1684 KiB | 1760 KiB |
| `Iphe-512` | hash_8192 | 12097 | 1672 KiB | 1780 KiB |
| `Iphe-512` | hash_16384 | 12097 | 1700 KiB | 1792 KiB |
| `Iphe-512` | hash_65536 | 12097 | 1752 KiB | 1820 KiB |
| `Iphe-768` | hash_32 | 12161 | 1680 KiB | 1744 KiB |
| `Iphe-768` | hash_128 | 12161 | 1680 KiB | 1768 KiB |
| `Iphe-768` | hash_512 | 12161 | 1692 KiB | 1756 KiB |
| `Iphe-768` | hash_1024 | 12161 | 1688 KiB | 1760 KiB |
| `Iphe-768` | hash_4096 | 12161 | 1676 KiB | 1764 KiB |
| `Iphe-768` | hash_8192 | 12161 | 1676 KiB | 1740 KiB |
| `Iphe-768` | hash_16384 | 12161 | 1680 KiB | 1788 KiB |
| `Iphe-768` | hash_65536 | 12161 | 1752 KiB | 1816 KiB |
| `Iphe-1024` | hash_32 | 12289 | 1684 KiB | 1748 KiB |
| `Iphe-1024` | hash_128 | 12289 | 1644 KiB | 1772 KiB |
| `Iphe-1024` | hash_512 | 12289 | 1668 KiB | 1780 KiB |
| `Iphe-1024` | hash_1024 | 12289 | 1684 KiB | 1748 KiB |
| `Iphe-1024` | hash_4096 | 12289 | 1660 KiB | 1784 KiB |
| `Iphe-1024` | hash_8192 | 12289 | 1676 KiB | 1764 KiB |
| `Iphe-1024` | hash_16384 | 12289 | 1708 KiB | 1792 KiB |
| `Iphe-1024` | hash_65536 | 12289 | 1736 KiB | 1800 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Iphe-512` | KAT 日志（sha256 `f7847fcb832f9f40…`） | `kat/hash-12/Iphe-512.log` |
| `Iphe-512` | 计时 hash_1024 | `records/hash-12/Iphe-512__hash_1024.json` |
| `Iphe-512` | 计时 hash_128 | `records/hash-12/Iphe-512__hash_128.json` |
| `Iphe-512` | 计时 hash_16384 | `records/hash-12/Iphe-512__hash_16384.json` |
| `Iphe-512` | 计时 hash_32 | `records/hash-12/Iphe-512__hash_32.json` |
| `Iphe-512` | 计时 hash_4096 | `records/hash-12/Iphe-512__hash_4096.json` |
| `Iphe-512` | 计时 hash_512 | `records/hash-12/Iphe-512__hash_512.json` |
| `Iphe-512` | 计时 hash_65536 | `records/hash-12/Iphe-512__hash_65536.json` |
| `Iphe-512` | 计时 hash_8192 | `records/hash-12/Iphe-512__hash_8192.json` |
| `Iphe-768` | KAT 日志（sha256 `bc720d53190324b6…`） | `kat/hash-12/Iphe-768.log` |
| `Iphe-768` | 计时 hash_1024 | `records/hash-12/Iphe-768__hash_1024.json` |
| `Iphe-768` | 计时 hash_128 | `records/hash-12/Iphe-768__hash_128.json` |
| `Iphe-768` | 计时 hash_16384 | `records/hash-12/Iphe-768__hash_16384.json` |
| `Iphe-768` | 计时 hash_32 | `records/hash-12/Iphe-768__hash_32.json` |
| `Iphe-768` | 计时 hash_4096 | `records/hash-12/Iphe-768__hash_4096.json` |
| `Iphe-768` | 计时 hash_512 | `records/hash-12/Iphe-768__hash_512.json` |
| `Iphe-768` | 计时 hash_65536 | `records/hash-12/Iphe-768__hash_65536.json` |
| `Iphe-768` | 计时 hash_8192 | `records/hash-12/Iphe-768__hash_8192.json` |
| `Iphe-1024` | KAT 日志（sha256 `58a1e04f5511b5a4…`） | `kat/hash-12/Iphe-1024.log` |
| `Iphe-1024` | 计时 hash_1024 | `records/hash-12/Iphe-1024__hash_1024.json` |
| `Iphe-1024` | 计时 hash_128 | `records/hash-12/Iphe-1024__hash_128.json` |
| `Iphe-1024` | 计时 hash_16384 | `records/hash-12/Iphe-1024__hash_16384.json` |
| `Iphe-1024` | 计时 hash_32 | `records/hash-12/Iphe-1024__hash_32.json` |
| `Iphe-1024` | 计时 hash_4096 | `records/hash-12/Iphe-1024__hash_4096.json` |
| `Iphe-1024` | 计时 hash_512 | `records/hash-12/Iphe-1024__hash_512.json` |
| `Iphe-1024` | 计时 hash_65536 | `records/hash-12/Iphe-1024__hash_65536.json` |
| `Iphe-1024` | 计时 hash_8192 | `records/hash-12/Iphe-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
