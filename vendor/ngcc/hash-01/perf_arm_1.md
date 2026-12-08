# hash-01 AFS-TrEDM：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-01` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101541113569038336.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：AFS-TrEDM
- 测量的实现版本：参考实现
- 参数集：`AFS-TrEDM-512`, `AFS-TrEDM-768`, `AFS-TrEDM-1024`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 频率 | 固定 2.71 GHz（调速器为 performance，最低 = 最高），关闭 boost，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake version 4.2.3 |
| 测量活动开始 / 结束（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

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
| `AFS-TrEDM-512` | 32 B | 14.0 k | 436.1 | 5.18 µs | 6.2 | 100000 (5 × 20000) |
| `AFS-TrEDM-512` | 128 B | 27.4 k | 213.7 | 10.2 µs | 12.6 | 100000 (5 × 20000) |
| `AFS-TrEDM-512` | 512 B | 71.3 k | 139.3 | 26.5 µs | 19.3 | 100000 (5 × 20000) |
| `AFS-TrEDM-512` | 1024 B | 125.0 k | 122.1 | 46.4 µs | 22.1 | 62995 (5 × 12599) |
| `AFS-TrEDM-512` | 4096 B | 450.3 k | 109.9 | 167 µs | 24.5 | 18455 (5 × 3691) |
| `AFS-TrEDM-512` | 8192 B | 886.2 k | 108.2 | 329 µs | 24.9 | 8845 (5 × 1769) |
| `AFS-TrEDM-512` | 16384 B | 1.77 M | 108.0 | 657 µs | 24.9 | 4810 (5 × 962) |
| `AFS-TrEDM-512` | 65536 B | 7.01 M | 106.9 | 2.6 ms | 25.2 | 1210 (5 × 242) |
| `AFS-TrEDM-768` | 32 B | 23.0 k | 718.7 | 8.54 µs | 3.7 | 100000 (5 × 20000) |
| `AFS-TrEDM-768` | 128 B | 45.4 k | 354.6 | 16.8 µs | 7.6 | 100000 (5 × 20000) |
| `AFS-TrEDM-768` | 512 B | 136.1 k | 265.9 | 50.5 µs | 10.1 | 58255 (5 × 11651) |
| `AFS-TrEDM-768` | 1024 B | 249.3 k | 243.5 | 92.5 µs | 11.1 | 33405 (5 × 6681) |
| `AFS-TrEDM-768` | 4096 B | 982.0 k | 239.7 | 364 µs | 11.2 | 8725 (5 × 1745) |
| `AFS-TrEDM-768` | 8192 B | 1.98 M | 242.0 | 735 µs | 11.1 | 4295 (5 × 859) |
| `AFS-TrEDM-768` | 16384 B | 3.94 M | 240.5 | 1.46 ms | 11.2 | 2205 (5 × 441) |
| `AFS-TrEDM-768` | 65536 B | 15.48 M | 236.1 | 5.74 ms | 11.4 | 540 (5 × 108) |
| `AFS-TrEDM-1024` | 32 B | 27.8 k | 868.9 | 10.3 µs | 3.1 | 100000 (5 × 20000) |
| `AFS-TrEDM-1024` | 128 B | 82.8 k | 646.8 | 30.7 µs | 4.2 | 88565 (5 × 17713) |
| `AFS-TrEDM-1024` | 512 B | 249.9 k | 488.1 | 92.7 µs | 5.5 | 33520 (5 × 6704) |
| `AFS-TrEDM-1024` | 1024 B | 463.5 k | 452.7 | 172 µs | 6.0 | 18060 (5 × 3612) |
| `AFS-TrEDM-1024` | 4096 B | 1.80 M | 440.0 | 669 µs | 6.1 | 4835 (5 × 967) |
| `AFS-TrEDM-1024` | 8192 B | 3.56 M | 435.2 | 1.32 ms | 6.2 | 2230 (5 × 446) |
| `AFS-TrEDM-1024` | 16384 B | 7.00 M | 427.3 | 2.6 ms | 6.3 | 1180 (5 × 236) |
| `AFS-TrEDM-1024` | 65536 B | 27.94 M | 426.4 | 10.4 ms | 6.3 | 305 (5 × 61) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `AFS-TrEDM-512` | hash_32 | 14356 | 1404 KiB | 1468 KiB |
| `AFS-TrEDM-512` | hash_128 | 14356 | 1404 KiB | 1468 KiB |
| `AFS-TrEDM-512` | hash_512 | 14356 | 1404 KiB | 1468 KiB |
| `AFS-TrEDM-512` | hash_1024 | 14356 | 1408 KiB | 1472 KiB |
| `AFS-TrEDM-512` | hash_4096 | 14356 | 1408 KiB | 1472 KiB |
| `AFS-TrEDM-512` | hash_8192 | 14356 | 1412 KiB | 1476 KiB |
| `AFS-TrEDM-512` | hash_16384 | 14356 | 1420 KiB | 1484 KiB |
| `AFS-TrEDM-512` | hash_65536 | 14356 | 1468 KiB | 1532 KiB |
| `AFS-TrEDM-768` | hash_32 | 14356 | 1404 KiB | 1468 KiB |
| `AFS-TrEDM-768` | hash_128 | 14356 | 1400 KiB | 1464 KiB |
| `AFS-TrEDM-768` | hash_512 | 14356 | 1404 KiB | 1468 KiB |
| `AFS-TrEDM-768` | hash_1024 | 14356 | 1404 KiB | 1468 KiB |
| `AFS-TrEDM-768` | hash_4096 | 14356 | 1408 KiB | 1472 KiB |
| `AFS-TrEDM-768` | hash_8192 | 14356 | 1412 KiB | 1476 KiB |
| `AFS-TrEDM-768` | hash_16384 | 14356 | 1420 KiB | 1484 KiB |
| `AFS-TrEDM-768` | hash_65536 | 14356 | 1468 KiB | 1532 KiB |
| `AFS-TrEDM-1024` | hash_32 | 14420 | 1404 KiB | 1468 KiB |
| `AFS-TrEDM-1024` | hash_128 | 14420 | 1404 KiB | 1468 KiB |
| `AFS-TrEDM-1024` | hash_512 | 14420 | 1404 KiB | 1468 KiB |
| `AFS-TrEDM-1024` | hash_1024 | 14420 | 1408 KiB | 1472 KiB |
| `AFS-TrEDM-1024` | hash_4096 | 14420 | 1404 KiB | 1468 KiB |
| `AFS-TrEDM-1024` | hash_8192 | 14420 | 1412 KiB | 1476 KiB |
| `AFS-TrEDM-1024` | hash_16384 | 14420 | 1420 KiB | 1484 KiB |
| `AFS-TrEDM-1024` | hash_65536 | 14420 | 1468 KiB | 1532 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `AFS-TrEDM-512` | KAT 日志（sha256 `a139505b25242730…`） | `kat/hash-01/AFS-TrEDM-512.log` |
| `AFS-TrEDM-512` | 计时 hash_1024 | `records/hash-01/AFS-TrEDM-512__hash_1024.json` |
| `AFS-TrEDM-512` | 计时 hash_128 | `records/hash-01/AFS-TrEDM-512__hash_128.json` |
| `AFS-TrEDM-512` | 计时 hash_16384 | `records/hash-01/AFS-TrEDM-512__hash_16384.json` |
| `AFS-TrEDM-512` | 计时 hash_32 | `records/hash-01/AFS-TrEDM-512__hash_32.json` |
| `AFS-TrEDM-512` | 计时 hash_4096 | `records/hash-01/AFS-TrEDM-512__hash_4096.json` |
| `AFS-TrEDM-512` | 计时 hash_512 | `records/hash-01/AFS-TrEDM-512__hash_512.json` |
| `AFS-TrEDM-512` | 计时 hash_65536 | `records/hash-01/AFS-TrEDM-512__hash_65536.json` |
| `AFS-TrEDM-512` | 计时 hash_8192 | `records/hash-01/AFS-TrEDM-512__hash_8192.json` |
| `AFS-TrEDM-768` | KAT 日志（sha256 `a9e3e08821613236…`） | `kat/hash-01/AFS-TrEDM-768.log` |
| `AFS-TrEDM-768` | 计时 hash_1024 | `records/hash-01/AFS-TrEDM-768__hash_1024.json` |
| `AFS-TrEDM-768` | 计时 hash_128 | `records/hash-01/AFS-TrEDM-768__hash_128.json` |
| `AFS-TrEDM-768` | 计时 hash_16384 | `records/hash-01/AFS-TrEDM-768__hash_16384.json` |
| `AFS-TrEDM-768` | 计时 hash_32 | `records/hash-01/AFS-TrEDM-768__hash_32.json` |
| `AFS-TrEDM-768` | 计时 hash_4096 | `records/hash-01/AFS-TrEDM-768__hash_4096.json` |
| `AFS-TrEDM-768` | 计时 hash_512 | `records/hash-01/AFS-TrEDM-768__hash_512.json` |
| `AFS-TrEDM-768` | 计时 hash_65536 | `records/hash-01/AFS-TrEDM-768__hash_65536.json` |
| `AFS-TrEDM-768` | 计时 hash_8192 | `records/hash-01/AFS-TrEDM-768__hash_8192.json` |
| `AFS-TrEDM-1024` | KAT 日志（sha256 `6f126b5de12b8144…`） | `kat/hash-01/AFS-TrEDM-1024.log` |
| `AFS-TrEDM-1024` | 计时 hash_1024 | `records/hash-01/AFS-TrEDM-1024__hash_1024.json` |
| `AFS-TrEDM-1024` | 计时 hash_128 | `records/hash-01/AFS-TrEDM-1024__hash_128.json` |
| `AFS-TrEDM-1024` | 计时 hash_16384 | `records/hash-01/AFS-TrEDM-1024__hash_16384.json` |
| `AFS-TrEDM-1024` | 计时 hash_32 | `records/hash-01/AFS-TrEDM-1024__hash_32.json` |
| `AFS-TrEDM-1024` | 计时 hash_4096 | `records/hash-01/AFS-TrEDM-1024__hash_4096.json` |
| `AFS-TrEDM-1024` | 计时 hash_512 | `records/hash-01/AFS-TrEDM-1024__hash_512.json` |
| `AFS-TrEDM-1024` | 计时 hash_65536 | `records/hash-01/AFS-TrEDM-1024__hash_65536.json` |
| `AFS-TrEDM-1024` | 计时 hash_8192 | `records/hash-01/AFS-TrEDM-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
