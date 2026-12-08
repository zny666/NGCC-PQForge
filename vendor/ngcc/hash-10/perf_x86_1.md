# hash-10 FEILIAN：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `hash-10` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101539111250251776.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：FEILIAN
- 测量的实现版本：参考实现
- 参数集：`FEILIAN512`, `FEILIAN768`, `FEILIAN1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-10/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `FEILIAN512` | guide | PASS |
| `FEILIAN768` | guide | PASS |
| `FEILIAN1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `FEILIAN512` | 32 B | 2014 | 62.9 | 964 ns | 33.2 | 100000 (5 × 20000) |
| `FEILIAN512` | 128 B | 2014 | 15.7 | 964 ns | 132.8 | 100000 (5 × 20000) |
| `FEILIAN512` | 512 B | 7664 | 15.0 | 3.66 µs | 139.8 | 100000 (5 × 20000) |
| `FEILIAN512` | 1024 B | 15.1 k | 14.8 | 7.23 µs | 141.7 | 100000 (5 × 20000) |
| `FEILIAN512` | 4096 B | 60.0 k | 14.7 | 28.7 µs | 142.8 | 100000 (5 × 20000) |
| `FEILIAN512` | 8192 B | 119.7 k | 14.6 | 57.2 µs | 143.3 | 73620 (5 × 14724) |
| `FEILIAN512` | 16384 B | 239.1 k | 14.6 | 114 µs | 143.5 | 38920 (5 × 7784) |
| `FEILIAN512` | 65536 B | 962.6 k | 14.7 | 460 µs | 142.5 | 9925 (5 × 1985) |
| `FEILIAN768` | 32 B | 2125 | 66.4 | 1.02 µs | 31.5 | 100000 (5 × 20000) |
| `FEILIAN768` | 128 B | 2128 | 16.6 | 1.02 µs | 125.6 | 100000 (5 × 20000) |
| `FEILIAN768` | 512 B | 7767 | 15.2 | 3.71 µs | 137.9 | 100000 (5 × 20000) |
| `FEILIAN768` | 1024 B | 15.2 k | 14.9 | 7.27 µs | 140.8 | 100000 (5 × 20000) |
| `FEILIAN768` | 4096 B | 60.0 k | 14.7 | 28.7 µs | 142.8 | 100000 (5 × 20000) |
| `FEILIAN768` | 8192 B | 119.7 k | 14.6 | 57.2 µs | 143.3 | 73295 (5 × 14659) |
| `FEILIAN768` | 16384 B | 239.0 k | 14.6 | 114 µs | 143.5 | 38825 (5 × 7765) |
| `FEILIAN768` | 65536 B | 960.4 k | 14.7 | 459 µs | 142.8 | 9995 (5 × 1999) |
| `FEILIAN1024` | 32 B | 2175 | 68.0 | 1.04 µs | 30.7 | 100000 (5 × 20000) |
| `FEILIAN1024` | 128 B | 2179 | 17.0 | 1.04 µs | 122.7 | 100000 (5 × 20000) |
| `FEILIAN1024` | 512 B | 7807 | 15.2 | 3.73 µs | 137.2 | 100000 (5 × 20000) |
| `FEILIAN1024` | 1024 B | 15.3 k | 14.9 | 7.3 µs | 140.3 | 100000 (5 × 20000) |
| `FEILIAN1024` | 4096 B | 60.1 k | 14.7 | 28.7 µs | 142.6 | 100000 (5 × 20000) |
| `FEILIAN1024` | 8192 B | 119.8 k | 14.6 | 57.2 µs | 143.1 | 73070 (5 × 14614) |
| `FEILIAN1024` | 16384 B | 239.4 k | 14.6 | 114 µs | 143.3 | 38865 (5 × 7773) |
| `FEILIAN1024` | 65536 B | 961.1 k | 14.7 | 459 µs | 142.8 | 9945 (5 × 1989) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `FEILIAN512` | hash_32 | 13193 | 1684 KiB | 1768 KiB |
| `FEILIAN512` | hash_128 | 13193 | 1684 KiB | 1760 KiB |
| `FEILIAN512` | hash_512 | 13193 | 1688 KiB | 1752 KiB |
| `FEILIAN512` | hash_1024 | 13193 | 1680 KiB | 1744 KiB |
| `FEILIAN512` | hash_4096 | 13193 | 1692 KiB | 1760 KiB |
| `FEILIAN512` | hash_8192 | 13193 | 1668 KiB | 1792 KiB |
| `FEILIAN512` | hash_16384 | 13193 | 1708 KiB | 1788 KiB |
| `FEILIAN512` | hash_65536 | 13193 | 1716 KiB | 1904 KiB |
| `FEILIAN768` | hash_32 | 13065 | 1668 KiB | 1772 KiB |
| `FEILIAN768` | hash_128 | 13065 | 1688 KiB | 1776 KiB |
| `FEILIAN768` | hash_512 | 13065 | 1692 KiB | 1776 KiB |
| `FEILIAN768` | hash_1024 | 13065 | 1668 KiB | 1776 KiB |
| `FEILIAN768` | hash_4096 | 13065 | 1672 KiB | 1760 KiB |
| `FEILIAN768` | hash_8192 | 13065 | 1696 KiB | 1792 KiB |
| `FEILIAN768` | hash_16384 | 13065 | 1696 KiB | 1776 KiB |
| `FEILIAN768` | hash_65536 | 13065 | 1756 KiB | 1884 KiB |
| `FEILIAN1024` | hash_32 | 13065 | 1684 KiB | 1780 KiB |
| `FEILIAN1024` | hash_128 | 13065 | 1672 KiB | 1736 KiB |
| `FEILIAN1024` | hash_512 | 13065 | 1692 KiB | 1756 KiB |
| `FEILIAN1024` | hash_1024 | 13065 | 1688 KiB | 1772 KiB |
| `FEILIAN1024` | hash_4096 | 13065 | 1696 KiB | 1764 KiB |
| `FEILIAN1024` | hash_8192 | 13065 | 1680 KiB | 1792 KiB |
| `FEILIAN1024` | hash_16384 | 13065 | 1688 KiB | 1808 KiB |
| `FEILIAN1024` | hash_65536 | 13065 | 1728 KiB | 1904 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `FEILIAN512` | KAT 日志（sha256 `2d1d0ff1de6ea491…`） | `kat/hash-10/FEILIAN512.log` |
| `FEILIAN512` | 计时 hash_1024 | `records/hash-10/FEILIAN512__hash_1024.json` |
| `FEILIAN512` | 计时 hash_128 | `records/hash-10/FEILIAN512__hash_128.json` |
| `FEILIAN512` | 计时 hash_16384 | `records/hash-10/FEILIAN512__hash_16384.json` |
| `FEILIAN512` | 计时 hash_32 | `records/hash-10/FEILIAN512__hash_32.json` |
| `FEILIAN512` | 计时 hash_4096 | `records/hash-10/FEILIAN512__hash_4096.json` |
| `FEILIAN512` | 计时 hash_512 | `records/hash-10/FEILIAN512__hash_512.json` |
| `FEILIAN512` | 计时 hash_65536 | `records/hash-10/FEILIAN512__hash_65536.json` |
| `FEILIAN512` | 计时 hash_8192 | `records/hash-10/FEILIAN512__hash_8192.json` |
| `FEILIAN768` | KAT 日志（sha256 `1fc6b35594914855…`） | `kat/hash-10/FEILIAN768.log` |
| `FEILIAN768` | 计时 hash_1024 | `records/hash-10/FEILIAN768__hash_1024.json` |
| `FEILIAN768` | 计时 hash_128 | `records/hash-10/FEILIAN768__hash_128.json` |
| `FEILIAN768` | 计时 hash_16384 | `records/hash-10/FEILIAN768__hash_16384.json` |
| `FEILIAN768` | 计时 hash_32 | `records/hash-10/FEILIAN768__hash_32.json` |
| `FEILIAN768` | 计时 hash_4096 | `records/hash-10/FEILIAN768__hash_4096.json` |
| `FEILIAN768` | 计时 hash_512 | `records/hash-10/FEILIAN768__hash_512.json` |
| `FEILIAN768` | 计时 hash_65536 | `records/hash-10/FEILIAN768__hash_65536.json` |
| `FEILIAN768` | 计时 hash_8192 | `records/hash-10/FEILIAN768__hash_8192.json` |
| `FEILIAN1024` | KAT 日志（sha256 `a87307ec5c0da125…`） | `kat/hash-10/FEILIAN1024.log` |
| `FEILIAN1024` | 计时 hash_1024 | `records/hash-10/FEILIAN1024__hash_1024.json` |
| `FEILIAN1024` | 计时 hash_128 | `records/hash-10/FEILIAN1024__hash_128.json` |
| `FEILIAN1024` | 计时 hash_16384 | `records/hash-10/FEILIAN1024__hash_16384.json` |
| `FEILIAN1024` | 计时 hash_32 | `records/hash-10/FEILIAN1024__hash_32.json` |
| `FEILIAN1024` | 计时 hash_4096 | `records/hash-10/FEILIAN1024__hash_4096.json` |
| `FEILIAN1024` | 计时 hash_512 | `records/hash-10/FEILIAN1024__hash_512.json` |
| `FEILIAN1024` | 计时 hash_65536 | `records/hash-10/FEILIAN1024__hash_65536.json` |
| `FEILIAN1024` | 计时 hash_8192 | `records/hash-10/FEILIAN1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
