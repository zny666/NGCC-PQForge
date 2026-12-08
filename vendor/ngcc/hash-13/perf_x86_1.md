# hash-13 JuziHash：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `hash-13` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101538489901862912.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：JuziHash
- 测量的实现版本：参考实现
- 参数集：`JuziHash-512`, `JuziHash-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-13/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `JuziHash-512` | guide | PASS |
| `JuziHash-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `JuziHash-512` | 32 B | 132.9 k | 4152.1 | 63.5 µs | 0.5 | 68640 (5 × 13728) |
| `JuziHash-512` | 128 B | 133.4 k | 1042.1 | 63.7 µs | 2.0 | 69125 (5 × 13825) |
| `JuziHash-512` | 512 B | 266.2 k | 520.0 | 127 µs | 4.0 | 34450 (5 × 6890) |
| `JuziHash-512` | 1024 B | 443.3 k | 432.9 | 212 µs | 4.8 | 22525 (5 × 4505) |
| `JuziHash-512` | 4096 B | 1.51 M | 368.4 | 721 µs | 5.7 | 6820 (5 × 1364) |
| `JuziHash-512` | 8192 B | 2.93 M | 358.1 | 1.4 ms | 5.8 | 3520 (5 × 704) |
| `JuziHash-512` | 16384 B | 5.77 M | 352.2 | 2.76 ms | 5.9 | 1815 (5 × 363) |
| `JuziHash-512` | 65536 B | 22.84 M | 348.6 | 10.9 ms | 6.0 | 455 (5 × 91) |
| `JuziHash-1024` | 32 B | 133.4 k | 4169.4 | 63.7 µs | 0.5 | 68795 (5 × 13759) |
| `JuziHash-1024` | 128 B | 133.7 k | 1044.3 | 63.9 µs | 2.0 | 69810 (5 × 13962) |
| `JuziHash-1024` | 512 B | 266.4 k | 520.4 | 127 µs | 4.0 | 36565 (5 × 7313) |
| `JuziHash-1024` | 1024 B | 443.1 k | 432.8 | 212 µs | 4.8 | 22555 (5 × 4511) |
| `JuziHash-1024` | 4096 B | 1.51 M | 368.1 | 720 µs | 5.7 | 6795 (5 × 1359) |
| `JuziHash-1024` | 8192 B | 2.93 M | 357.2 | 1.4 ms | 5.9 | 3520 (5 × 704) |
| `JuziHash-1024` | 16384 B | 5.77 M | 352.0 | 2.75 ms | 5.9 | 1795 (5 × 359) |
| `JuziHash-1024` | 65536 B | 22.81 M | 348.1 | 10.9 ms | 6.0 | 455 (5 × 91) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `JuziHash-512` | hash_32 | 12513 | 1692 KiB | 1776 KiB |
| `JuziHash-512` | hash_128 | 12513 | 1660 KiB | 1756 KiB |
| `JuziHash-512` | hash_512 | 12513 | 1688 KiB | 1776 KiB |
| `JuziHash-512` | hash_1024 | 12513 | 1652 KiB | 1776 KiB |
| `JuziHash-512` | hash_4096 | 12513 | 1692 KiB | 1756 KiB |
| `JuziHash-512` | hash_8192 | 12513 | 1700 KiB | 1764 KiB |
| `JuziHash-512` | hash_16384 | 12513 | 1680 KiB | 1744 KiB |
| `JuziHash-512` | hash_65536 | 12513 | 1736 KiB | 1836 KiB |
| `JuziHash-1024` | hash_32 | 12849 | 1664 KiB | 1768 KiB |
| `JuziHash-1024` | hash_128 | 12849 | 1692 KiB | 1780 KiB |
| `JuziHash-1024` | hash_512 | 12849 | 1688 KiB | 1760 KiB |
| `JuziHash-1024` | hash_1024 | 12849 | 1664 KiB | 1776 KiB |
| `JuziHash-1024` | hash_4096 | 12849 | 1676 KiB | 1776 KiB |
| `JuziHash-1024` | hash_8192 | 12849 | 1676 KiB | 1788 KiB |
| `JuziHash-1024` | hash_16384 | 12849 | 1708 KiB | 1784 KiB |
| `JuziHash-1024` | hash_65536 | 12849 | 1732 KiB | 1796 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `JuziHash-512` | KAT 日志（sha256 `030e646888072c36…`） | `kat/hash-13/JuziHash-512.log` |
| `JuziHash-512` | 计时 hash_1024 | `records/hash-13/JuziHash-512__hash_1024.json` |
| `JuziHash-512` | 计时 hash_128 | `records/hash-13/JuziHash-512__hash_128.json` |
| `JuziHash-512` | 计时 hash_16384 | `records/hash-13/JuziHash-512__hash_16384.json` |
| `JuziHash-512` | 计时 hash_32 | `records/hash-13/JuziHash-512__hash_32.json` |
| `JuziHash-512` | 计时 hash_4096 | `records/hash-13/JuziHash-512__hash_4096.json` |
| `JuziHash-512` | 计时 hash_512 | `records/hash-13/JuziHash-512__hash_512.json` |
| `JuziHash-512` | 计时 hash_65536 | `records/hash-13/JuziHash-512__hash_65536.json` |
| `JuziHash-512` | 计时 hash_8192 | `records/hash-13/JuziHash-512__hash_8192.json` |
| `JuziHash-1024` | KAT 日志（sha256 `f70de1f51b6f0958…`） | `kat/hash-13/JuziHash-1024.log` |
| `JuziHash-1024` | 计时 hash_1024 | `records/hash-13/JuziHash-1024__hash_1024.json` |
| `JuziHash-1024` | 计时 hash_128 | `records/hash-13/JuziHash-1024__hash_128.json` |
| `JuziHash-1024` | 计时 hash_16384 | `records/hash-13/JuziHash-1024__hash_16384.json` |
| `JuziHash-1024` | 计时 hash_32 | `records/hash-13/JuziHash-1024__hash_32.json` |
| `JuziHash-1024` | 计时 hash_4096 | `records/hash-13/JuziHash-1024__hash_4096.json` |
| `JuziHash-1024` | 计时 hash_512 | `records/hash-13/JuziHash-1024__hash_512.json` |
| `JuziHash-1024` | 计时 hash_65536 | `records/hash-13/JuziHash-1024__hash_65536.json` |
| `JuziHash-1024` | 计时 hash_8192 | `records/hash-13/JuziHash-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
