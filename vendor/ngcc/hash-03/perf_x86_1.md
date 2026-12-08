# hash-03 C Hash：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `hash-03` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101540728942972928.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：C Hash
- 测量的实现版本：参考实现
- 参数集：`CHash_512`, `CHash_1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-03/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `CHash_512` | guide | PASS |
| `CHash_1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `CHash_512` | 32 B | 190.3 k | 5948.3 | 90.9 µs | 0.4 | 50315 (5 × 10063) |
| `CHash_512` | 128 B | 190.3 k | 1487.0 | 90.9 µs | 1.4 | 50420 (5 × 10084) |
| `CHash_512` | 512 B | 760.9 k | 1486.1 | 363 µs | 1.4 | 13490 (5 × 2698) |
| `CHash_512` | 1024 B | 1.33 M | 1300.7 | 636 µs | 1.6 | 7630 (5 × 1526) |
| `CHash_512` | 4096 B | 4.47 M | 1092.0 | 2.14 ms | 1.9 | 2275 (5 × 455) |
| `CHash_512` | 8192 B | 8.75 M | 1068.4 | 4.18 ms | 2.0 | 1190 (5 × 238) |
| `CHash_512` | 16384 B | 17.22 M | 1050.9 | 8.23 ms | 2.0 | 600 (5 × 120) |
| `CHash_512` | 65536 B | 67.98 M | 1037.2 | 32.5 ms | 2.0 | 155 (5 × 31) |
| `CHash_1024` | 32 B | 190.4 k | 5948.9 | 90.9 µs | 0.4 | 50355 (5 × 10071) |
| `CHash_1024` | 128 B | 190.3 k | 1486.8 | 90.9 µs | 1.4 | 50515 (5 × 10103) |
| `CHash_1024` | 512 B | 762.8 k | 1489.9 | 364 µs | 1.4 | 13380 (5 × 2676) |
| `CHash_1024` | 1024 B | 1.33 M | 1303.7 | 638 µs | 1.6 | 7695 (5 × 1539) |
| `CHash_1024` | 4096 B | 4.48 M | 1094.0 | 2.14 ms | 1.9 | 2325 (5 × 465) |
| `CHash_1024` | 8192 B | 8.77 M | 1070.8 | 4.19 ms | 2.0 | 1185 (5 × 237) |
| `CHash_1024` | 16384 B | 17.26 M | 1053.3 | 8.24 ms | 2.0 | 600 (5 × 120) |
| `CHash_1024` | 65536 B | 68.14 M | 1039.8 | 32.5 ms | 2.0 | 155 (5 × 31) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CHash_512` | hash_32 | 17281 | 1676 KiB | 1772 KiB |
| `CHash_512` | hash_128 | 17281 | 1696 KiB | 1764 KiB |
| `CHash_512` | hash_512 | 17281 | 1676 KiB | 1764 KiB |
| `CHash_512` | hash_1024 | 17281 | 1632 KiB | 1764 KiB |
| `CHash_512` | hash_4096 | 17281 | 1688 KiB | 1772 KiB |
| `CHash_512` | hash_8192 | 17281 | 1692 KiB | 1788 KiB |
| `CHash_512` | hash_16384 | 17281 | 1708 KiB | 1808 KiB |
| `CHash_512` | hash_65536 | 17281 | 1740 KiB | 1908 KiB |
| `CHash_1024` | hash_32 | 17281 | 1696 KiB | 1760 KiB |
| `CHash_1024` | hash_128 | 17281 | 1672 KiB | 1736 KiB |
| `CHash_1024` | hash_512 | 17281 | 1672 KiB | 1736 KiB |
| `CHash_1024` | hash_1024 | 17281 | 1632 KiB | 1764 KiB |
| `CHash_1024` | hash_4096 | 17281 | 1692 KiB | 1760 KiB |
| `CHash_1024` | hash_8192 | 17281 | 1684 KiB | 1776 KiB |
| `CHash_1024` | hash_16384 | 17281 | 1708 KiB | 1788 KiB |
| `CHash_1024` | hash_65536 | 17281 | 1728 KiB | 1912 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CHash_512` | KAT 日志（sha256 `0b6ad2a61e56cc4a…`） | `kat/hash-03/CHash_512.log` |
| `CHash_512` | 计时 hash_1024 | `records/hash-03/CHash_512__hash_1024.json` |
| `CHash_512` | 计时 hash_128 | `records/hash-03/CHash_512__hash_128.json` |
| `CHash_512` | 计时 hash_16384 | `records/hash-03/CHash_512__hash_16384.json` |
| `CHash_512` | 计时 hash_32 | `records/hash-03/CHash_512__hash_32.json` |
| `CHash_512` | 计时 hash_4096 | `records/hash-03/CHash_512__hash_4096.json` |
| `CHash_512` | 计时 hash_512 | `records/hash-03/CHash_512__hash_512.json` |
| `CHash_512` | 计时 hash_65536 | `records/hash-03/CHash_512__hash_65536.json` |
| `CHash_512` | 计时 hash_8192 | `records/hash-03/CHash_512__hash_8192.json` |
| `CHash_1024` | KAT 日志（sha256 `9ec6ff5572945684…`） | `kat/hash-03/CHash_1024.log` |
| `CHash_1024` | 计时 hash_1024 | `records/hash-03/CHash_1024__hash_1024.json` |
| `CHash_1024` | 计时 hash_128 | `records/hash-03/CHash_1024__hash_128.json` |
| `CHash_1024` | 计时 hash_16384 | `records/hash-03/CHash_1024__hash_16384.json` |
| `CHash_1024` | 计时 hash_32 | `records/hash-03/CHash_1024__hash_32.json` |
| `CHash_1024` | 计时 hash_4096 | `records/hash-03/CHash_1024__hash_4096.json` |
| `CHash_1024` | 计时 hash_512 | `records/hash-03/CHash_1024__hash_512.json` |
| `CHash_1024` | 计时 hash_65536 | `records/hash-03/CHash_1024__hash_65536.json` |
| `CHash_1024` | 计时 hash_8192 | `records/hash-03/CHash_1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
