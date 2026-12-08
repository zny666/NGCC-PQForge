# hash-34 WChain Hash Function：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `hash-34` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101533578757754880.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：WChain Hash Function
- 测量的实现版本：参考实现
- 参数集：`WChain-V1-512`, `WChain-V2-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-34/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `WChain-V1-512` | guide | PASS |
| `WChain-V2-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `WChain-V1-512` | 32 B | 2099 | 65.6 | 1 µs | 31.9 | 100000 (5 × 20000) |
| `WChain-V1-512` | 128 B | 2060 | 16.1 | 987 ns | 129.7 | 100000 (5 × 20000) |
| `WChain-V1-512` | 512 B | 5015 | 9.8 | 2.4 µs | 213.5 | 100000 (5 × 20000) |
| `WChain-V1-512` | 1024 B | 8844 | 8.6 | 4.23 µs | 242.1 | 100000 (5 × 20000) |
| `WChain-V1-512` | 4096 B | 29.2 k | 7.1 | 13.9 µs | 293.6 | 100000 (5 × 20000) |
| `WChain-V1-512` | 8192 B | 56.1 k | 6.8 | 26.8 µs | 305.9 | 100000 (5 × 20000) |
| `WChain-V1-512` | 16384 B | 110.3 k | 6.7 | 52.7 µs | 310.8 | 87225 (5 × 17445) |
| `WChain-V1-512` | 65536 B | 433.6 k | 6.6 | 207 µs | 316.4 | 21485 (5 × 4297) |
| `WChain-V2-1024` | 32 B | 6691 | 209.1 | 3.2 µs | 10.0 | 100000 (5 × 20000) |
| `WChain-V2-1024` | 128 B | 6696 | 52.3 | 3.2 µs | 40.0 | 100000 (5 × 20000) |
| `WChain-V2-1024` | 512 B | 9967 | 19.5 | 4.76 µs | 107.5 | 100000 (5 × 20000) |
| `WChain-V2-1024` | 1024 B | 16.5 k | 16.1 | 7.89 µs | 129.9 | 100000 (5 × 20000) |
| `WChain-V2-1024` | 4096 B | 52.3 k | 12.8 | 25 µs | 164.1 | 100000 (5 × 20000) |
| `WChain-V2-1024` | 8192 B | 97.7 k | 11.9 | 46.7 µs | 175.5 | 91665 (5 × 18333) |
| `WChain-V2-1024` | 16384 B | 188.8 k | 11.5 | 90.2 µs | 181.6 | 51015 (5 × 10203) |
| `WChain-V2-1024` | 65536 B | 746.0 k | 11.4 | 356 µs | 183.9 | 13720 (5 × 2744) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `WChain-V1-512` | hash_32 | 21173 | 1688 KiB | 1788 KiB |
| `WChain-V1-512` | hash_128 | 21173 | 1700 KiB | 1764 KiB |
| `WChain-V1-512` | hash_512 | 21173 | 1676 KiB | 1784 KiB |
| `WChain-V1-512` | hash_1024 | 21173 | 1704 KiB | 1788 KiB |
| `WChain-V1-512` | hash_4096 | 21173 | 1692 KiB | 1756 KiB |
| `WChain-V1-512` | hash_8192 | 21173 | 1704 KiB | 1792 KiB |
| `WChain-V1-512` | hash_16384 | 21173 | 1716 KiB | 1788 KiB |
| `WChain-V1-512` | hash_65536 | 21173 | 1752 KiB | 1832 KiB |
| `WChain-V2-1024` | hash_32 | 21173 | 1696 KiB | 1784 KiB |
| `WChain-V2-1024` | hash_128 | 21173 | 1684 KiB | 1748 KiB |
| `WChain-V2-1024` | hash_512 | 21173 | 1676 KiB | 1768 KiB |
| `WChain-V2-1024` | hash_1024 | 21173 | 1688 KiB | 1784 KiB |
| `WChain-V2-1024` | hash_4096 | 21173 | 1668 KiB | 1792 KiB |
| `WChain-V2-1024` | hash_8192 | 21173 | 1684 KiB | 1784 KiB |
| `WChain-V2-1024` | hash_16384 | 21173 | 1704 KiB | 1796 KiB |
| `WChain-V2-1024` | hash_65536 | 21173 | 1736 KiB | 1804 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `WChain-V1-512` | KAT 日志（sha256 `e97e84bbe8988f52…`） | `kat/hash-34/WChain-V1-512.log` |
| `WChain-V1-512` | 计时 hash_1024 | `records/hash-34/WChain-V1-512__hash_1024.json` |
| `WChain-V1-512` | 计时 hash_128 | `records/hash-34/WChain-V1-512__hash_128.json` |
| `WChain-V1-512` | 计时 hash_16384 | `records/hash-34/WChain-V1-512__hash_16384.json` |
| `WChain-V1-512` | 计时 hash_32 | `records/hash-34/WChain-V1-512__hash_32.json` |
| `WChain-V1-512` | 计时 hash_4096 | `records/hash-34/WChain-V1-512__hash_4096.json` |
| `WChain-V1-512` | 计时 hash_512 | `records/hash-34/WChain-V1-512__hash_512.json` |
| `WChain-V1-512` | 计时 hash_65536 | `records/hash-34/WChain-V1-512__hash_65536.json` |
| `WChain-V1-512` | 计时 hash_8192 | `records/hash-34/WChain-V1-512__hash_8192.json` |
| `WChain-V2-1024` | KAT 日志（sha256 `234d85c56e56e60a…`） | `kat/hash-34/WChain-V2-1024.log` |
| `WChain-V2-1024` | 计时 hash_1024 | `records/hash-34/WChain-V2-1024__hash_1024.json` |
| `WChain-V2-1024` | 计时 hash_128 | `records/hash-34/WChain-V2-1024__hash_128.json` |
| `WChain-V2-1024` | 计时 hash_16384 | `records/hash-34/WChain-V2-1024__hash_16384.json` |
| `WChain-V2-1024` | 计时 hash_32 | `records/hash-34/WChain-V2-1024__hash_32.json` |
| `WChain-V2-1024` | 计时 hash_4096 | `records/hash-34/WChain-V2-1024__hash_4096.json` |
| `WChain-V2-1024` | 计时 hash_512 | `records/hash-34/WChain-V2-1024__hash_512.json` |
| `WChain-V2-1024` | 计时 hash_65536 | `records/hash-34/WChain-V2-1024__hash_65536.json` |
| `WChain-V2-1024` | 计时 hash_8192 | `records/hash-34/WChain-V2-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
