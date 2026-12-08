# hash-35 Wish Hash Function：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `hash-35` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101533368094642176.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：Wish Hash Function
- 测量的实现版本：参考实现
- 参数集：`Wish512`, `Wish1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-35/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `Wish512` | guide | PASS |
| `Wish1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `Wish512` | 32 B | 245.8 k | 7680.8 | 117 µs | 0.3 | 32295 (5 × 6459) |
| `Wish512` | 128 B | 890.3 k | 6955.2 | 425 µs | 0.3 | 11020 (5 × 2204) |
| `Wish512` | 512 B | 2.71 M | 5300.6 | 1.3 ms | 0.4 | 3750 (5 × 750) |
| `Wish512` | 1024 B | 5.14 M | 5020.5 | 2.46 ms | 0.4 | 2005 (5 × 401) |
| `Wish512` | 4096 B | 19.73 M | 4815.9 | 9.42 ms | 0.4 | 525 (5 × 105) |
| `Wish512` | 8192 B | 39.17 M | 4781.1 | 18.7 ms | 0.4 | 270 (5 × 54) |
| `Wish512` | 16384 B | 78.09 M | 4766.3 | 37.3 ms | 0.4 | 135 (5 × 27) |
| `Wish512` | 65536 B | 311.51 M | 4753.3 | 149 ms | 0.4 | 100 (5 × 20) |
| `Wish1024` | 32 B | 763.8 k | 23868.4 | 365 µs | 0.1 | 12785 (5 × 2557) |
| `Wish1024` | 128 B | 1.59 M | 12460.2 | 762 µs | 0.2 | 6360 (5 × 1272) |
| `Wish1024` | 512 B | 4.02 M | 7847.5 | 1.92 ms | 0.3 | 2545 (5 × 509) |
| `Wish1024` | 1024 B | 7.24 M | 7070.7 | 3.46 ms | 0.3 | 1415 (5 × 283) |
| `Wish1024` | 4096 B | 26.59 M | 6491.3 | 12.7 ms | 0.3 | 390 (5 × 78) |
| `Wish1024` | 8192 B | 52.47 M | 6404.7 | 25.1 ms | 0.3 | 200 (5 × 40) |
| `Wish1024` | 16384 B | 104.17 M | 6358.2 | 49.8 ms | 0.3 | 105 (5 × 21) |
| `Wish1024` | 65536 B | 414.04 M | 6317.8 | 198 ms | 0.3 | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Wish512` | hash_32 | 14249 | 1684 KiB | 1768 KiB |
| `Wish512` | hash_128 | 14249 | 1660 KiB | 1780 KiB |
| `Wish512` | hash_512 | 14249 | 1692 KiB | 1756 KiB |
| `Wish512` | hash_1024 | 14249 | 1692 KiB | 1784 KiB |
| `Wish512` | hash_4096 | 14249 | 1676 KiB | 1784 KiB |
| `Wish512` | hash_8192 | 14249 | 1684 KiB | 1784 KiB |
| `Wish512` | hash_16384 | 14249 | 1684 KiB | 1788 KiB |
| `Wish512` | hash_65536 | 14249 | 1736 KiB | 1864 KiB |
| `Wish1024` | hash_32 | 14249 | 1668 KiB | 1732 KiB |
| `Wish1024` | hash_128 | 14249 | 1656 KiB | 1780 KiB |
| `Wish1024` | hash_512 | 14249 | 1692 KiB | 1760 KiB |
| `Wish1024` | hash_1024 | 14249 | 1672 KiB | 1740 KiB |
| `Wish1024` | hash_4096 | 14249 | 1684 KiB | 1788 KiB |
| `Wish1024` | hash_8192 | 14249 | 1696 KiB | 1772 KiB |
| `Wish1024` | hash_16384 | 14249 | 1668 KiB | 1808 KiB |
| `Wish1024` | hash_65536 | 14249 | 1736 KiB | 1864 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Wish512` | KAT 日志（sha256 `7f476a6ec1b4f8a8…`） | `kat/hash-35/Wish512.log` |
| `Wish512` | 计时 hash_1024 | `records/hash-35/Wish512__hash_1024.json` |
| `Wish512` | 计时 hash_128 | `records/hash-35/Wish512__hash_128.json` |
| `Wish512` | 计时 hash_16384 | `records/hash-35/Wish512__hash_16384.json` |
| `Wish512` | 计时 hash_32 | `records/hash-35/Wish512__hash_32.json` |
| `Wish512` | 计时 hash_4096 | `records/hash-35/Wish512__hash_4096.json` |
| `Wish512` | 计时 hash_512 | `records/hash-35/Wish512__hash_512.json` |
| `Wish512` | 计时 hash_65536 | `records/hash-35/Wish512__hash_65536.json` |
| `Wish512` | 计时 hash_8192 | `records/hash-35/Wish512__hash_8192.json` |
| `Wish1024` | KAT 日志（sha256 `63ed769bd79a42ee…`） | `kat/hash-35/Wish1024.log` |
| `Wish1024` | 计时 hash_1024 | `records/hash-35/Wish1024__hash_1024.json` |
| `Wish1024` | 计时 hash_128 | `records/hash-35/Wish1024__hash_128.json` |
| `Wish1024` | 计时 hash_16384 | `records/hash-35/Wish1024__hash_16384.json` |
| `Wish1024` | 计时 hash_32 | `records/hash-35/Wish1024__hash_32.json` |
| `Wish1024` | 计时 hash_4096 | `records/hash-35/Wish1024__hash_4096.json` |
| `Wish1024` | 计时 hash_512 | `records/hash-35/Wish1024__hash_512.json` |
| `Wish1024` | 计时 hash_65536 | `records/hash-35/Wish1024__hash_65536.json` |
| `Wish1024` | 计时 hash_8192 | `records/hash-35/Wish1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
