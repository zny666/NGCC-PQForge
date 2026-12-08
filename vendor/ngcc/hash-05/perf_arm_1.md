# hash-05 Cryptographic Hash Algorithm uHash：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-05` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101540182026702848.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：Cryptographic Hash Algorithm uHash
- 测量的实现版本：参考实现
- 参数集：`uHash-512`, `uHash-768`, `uHash-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-05/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `uHash-512` | guide | PASS |
| `uHash-768` | guide | PASS |
| `uHash-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `uHash-512` | 32 B | 61.6 k | 1924.1 | 22.8 µs | 1.4 | 100000 (5 × 20000) |
| `uHash-512` | 128 B | 123.1 k | 961.8 | 45.7 µs | 2.8 | 63245 (5 × 12649) |
| `uHash-512` | 512 B | 366.4 k | 715.6 | 136 µs | 3.8 | 21930 (5 × 4386) |
| `uHash-512` | 1024 B | 671.7 k | 656.0 | 249 µs | 4.1 | 12665 (5 × 2533) |
| `uHash-512` | 4096 B | 2.63 M | 641.0 | 974 µs | 4.2 | 3210 (5 × 642) |
| `uHash-512` | 8192 B | 5.26 M | 641.9 | 1.95 ms | 4.2 | 1515 (5 × 303) |
| `uHash-512` | 16384 B | 10.43 M | 636.4 | 3.87 ms | 4.2 | 810 (5 × 162) |
| `uHash-512` | 65536 B | 41.79 M | 637.7 | 15.5 ms | 4.2 | 205 (5 × 41) |
| `uHash-768` | 32 B | 92.5 k | 2891.4 | 34.3 µs | 0.9 | 81220 (5 × 16244) |
| `uHash-768` | 128 B | 277.1 k | 2164.6 | 103 µs | 1.2 | 30135 (5 × 6027) |
| `uHash-768` | 512 B | 823.1 k | 1607.6 | 305 µs | 1.7 | 10265 (5 × 2053) |
| `uHash-768` | 1024 B | 1.55 M | 1516.4 | 576 µs | 1.8 | 5435 (5 × 1087) |
| `uHash-768` | 4096 B | 6.02 M | 1470.3 | 2.23 ms | 1.8 | 1445 (5 × 289) |
| `uHash-768` | 8192 B | 11.79 M | 1439.8 | 4.37 ms | 1.9 | 725 (5 × 145) |
| `uHash-768` | 16384 B | 23.48 M | 1433.3 | 8.71 ms | 1.9 | 365 (5 × 73) |
| `uHash-768` | 65536 B | 93.75 M | 1430.5 | 34.8 ms | 1.9 | 100 (5 × 20) |
| `uHash-1024` | 32 B | 244.5 k | 7640.6 | 90.7 µs | 0.4 | 32765 (5 × 6553) |
| `uHash-1024` | 128 B | 609.8 k | 4764.1 | 226 µs | 0.6 | 13510 (5 × 2702) |
| `uHash-1024` | 512 B | 2.07 M | 4047.2 | 769 µs | 0.7 | 4120 (5 × 824) |
| `uHash-1024` | 1024 B | 4.07 M | 3971.0 | 1.51 ms | 0.7 | 2090 (5 × 418) |
| `uHash-1024` | 4096 B | 15.84 M | 3866.4 | 5.88 ms | 0.7 | 540 (5 × 108) |
| `uHash-1024` | 8192 B | 32.27 M | 3939.3 | 12 ms | 0.7 | 275 (5 × 55) |
| `uHash-1024` | 16384 B | 62.58 M | 3819.8 | 23.2 ms | 0.7 | 140 (5 × 28) |
| `uHash-1024` | 65536 B | 253.45 M | 3867.4 | 94 ms | 0.7 | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `uHash-512` | hash_32 | 16756 | 1404 KiB | 1472 KiB |
| `uHash-512` | hash_128 | 16756 | 1404 KiB | 1472 KiB |
| `uHash-512` | hash_512 | 16756 | 1404 KiB | 1472 KiB |
| `uHash-512` | hash_1024 | 16756 | 1408 KiB | 1476 KiB |
| `uHash-512` | hash_4096 | 16756 | 1408 KiB | 1480 KiB |
| `uHash-512` | hash_8192 | 16756 | 1412 KiB | 1488 KiB |
| `uHash-512` | hash_16384 | 16756 | 1420 KiB | 1504 KiB |
| `uHash-512` | hash_65536 | 16756 | 1468 KiB | 1600 KiB |
| `uHash-768` | hash_32 | 16756 | 1404 KiB | 1472 KiB |
| `uHash-768` | hash_128 | 16756 | 1404 KiB | 1472 KiB |
| `uHash-768` | hash_512 | 16756 | 1404 KiB | 1472 KiB |
| `uHash-768` | hash_1024 | 16756 | 1408 KiB | 1476 KiB |
| `uHash-768` | hash_4096 | 16756 | 1408 KiB | 1480 KiB |
| `uHash-768` | hash_8192 | 16756 | 1412 KiB | 1488 KiB |
| `uHash-768` | hash_16384 | 16756 | 1420 KiB | 1504 KiB |
| `uHash-768` | hash_65536 | 16756 | 1468 KiB | 1600 KiB |
| `uHash-1024` | hash_32 | 16756 | 1404 KiB | 1472 KiB |
| `uHash-1024` | hash_128 | 16756 | 1404 KiB | 3516 KiB |
| `uHash-1024` | hash_512 | 16756 | 1404 KiB | 1476 KiB |
| `uHash-1024` | hash_1024 | 16756 | 1408 KiB | 1476 KiB |
| `uHash-1024` | hash_4096 | 16756 | 1408 KiB | 1480 KiB |
| `uHash-1024` | hash_8192 | 16756 | 1412 KiB | 1488 KiB |
| `uHash-1024` | hash_16384 | 16756 | 1416 KiB | 1500 KiB |
| `uHash-1024` | hash_65536 | 16756 | 1468 KiB | 1600 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `uHash-512` | KAT 日志（sha256 `b7d4c4787e42e33e…`） | `kat/hash-05/uHash-512.log` |
| `uHash-512` | 计时 hash_1024 | `records/hash-05/uHash-512__hash_1024.json` |
| `uHash-512` | 计时 hash_128 | `records/hash-05/uHash-512__hash_128.json` |
| `uHash-512` | 计时 hash_16384 | `records/hash-05/uHash-512__hash_16384.json` |
| `uHash-512` | 计时 hash_32 | `records/hash-05/uHash-512__hash_32.json` |
| `uHash-512` | 计时 hash_4096 | `records/hash-05/uHash-512__hash_4096.json` |
| `uHash-512` | 计时 hash_512 | `records/hash-05/uHash-512__hash_512.json` |
| `uHash-512` | 计时 hash_65536 | `records/hash-05/uHash-512__hash_65536.json` |
| `uHash-512` | 计时 hash_8192 | `records/hash-05/uHash-512__hash_8192.json` |
| `uHash-768` | KAT 日志（sha256 `9114a640daf9778b…`） | `kat/hash-05/uHash-768.log` |
| `uHash-768` | 计时 hash_1024 | `records/hash-05/uHash-768__hash_1024.json` |
| `uHash-768` | 计时 hash_128 | `records/hash-05/uHash-768__hash_128.json` |
| `uHash-768` | 计时 hash_16384 | `records/hash-05/uHash-768__hash_16384.json` |
| `uHash-768` | 计时 hash_32 | `records/hash-05/uHash-768__hash_32.json` |
| `uHash-768` | 计时 hash_4096 | `records/hash-05/uHash-768__hash_4096.json` |
| `uHash-768` | 计时 hash_512 | `records/hash-05/uHash-768__hash_512.json` |
| `uHash-768` | 计时 hash_65536 | `records/hash-05/uHash-768__hash_65536.json` |
| `uHash-768` | 计时 hash_8192 | `records/hash-05/uHash-768__hash_8192.json` |
| `uHash-1024` | KAT 日志（sha256 `17d5df0c84cc5f4e…`） | `kat/hash-05/uHash-1024.log` |
| `uHash-1024` | 计时 hash_1024 | `records/hash-05/uHash-1024__hash_1024.json` |
| `uHash-1024` | 计时 hash_128 | `records/hash-05/uHash-1024__hash_128.json` |
| `uHash-1024` | 计时 hash_16384 | `records/hash-05/uHash-1024__hash_16384.json` |
| `uHash-1024` | 计时 hash_32 | `records/hash-05/uHash-1024__hash_32.json` |
| `uHash-1024` | 计时 hash_4096 | `records/hash-05/uHash-1024__hash_4096.json` |
| `uHash-1024` | 计时 hash_512 | `records/hash-05/uHash-1024__hash_512.json` |
| `uHash-1024` | 计时 hash_65536 | `records/hash-05/uHash-1024__hash_65536.json` |
| `uHash-1024` | 计时 hash_8192 | `records/hash-05/uHash-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
