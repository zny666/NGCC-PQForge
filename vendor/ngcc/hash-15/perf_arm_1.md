# hash-15 Litchi：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-15` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101538083238924288.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：Litchi
- 测量的实现版本：参考实现
- 参数集：`litchi_512`, `litchi_768`, `litchi_1024`, `litchi_xof`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-15/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `litchi_512` | guide | PASS |
| `litchi_768` | guide | PASS |
| `litchi_1024` | guide | PASS |
| `litchi_xof` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `litchi_512` | 32 B | 3061 | 95.7 | 1.14 µs | 28.1 | 100000 (5 × 20000) |
| `litchi_512` | 128 B | 6084 | 47.5 | 2.26 µs | 56.6 | 100000 (5 × 20000) |
| `litchi_512` | 512 B | 15.4 k | 30.0 | 5.71 µs | 89.7 | 100000 (5 × 20000) |
| `litchi_512` | 1024 B | 27.3 k | 26.7 | 10.1 µs | 100.9 | 100000 (5 × 20000) |
| `litchi_512` | 4096 B | 100.1 k | 24.4 | 37.1 µs | 110.3 | 82195 (5 × 16439) |
| `litchi_512` | 8192 B | 196.9 k | 24.0 | 73.1 µs | 112.1 | 42330 (5 × 8466) |
| `litchi_512` | 16384 B | 400.6 k | 24.4 | 149 µs | 110.2 | 21980 (5 × 4396) |
| `litchi_512` | 65536 B | 1.55 M | 23.7 | 576 µs | 113.8 | 5450 (5 × 1090) |
| `litchi_768` | 32 B | 3067 | 95.9 | 1.14 µs | 28.1 | 100000 (5 × 20000) |
| `litchi_768` | 128 B | 6078 | 47.5 | 2.26 µs | 56.7 | 100000 (5 × 20000) |
| `litchi_768` | 512 B | 18.2 k | 35.5 | 6.74 µs | 75.9 | 100000 (5 × 20000) |
| `litchi_768` | 1024 B | 33.3 k | 32.5 | 12.4 µs | 82.9 | 100000 (5 × 20000) |
| `litchi_768` | 4096 B | 129.7 k | 31.7 | 48.1 µs | 85.1 | 64780 (5 × 12956) |
| `litchi_768` | 8192 B | 259.1 k | 31.6 | 96.1 µs | 85.2 | 32415 (5 × 6483) |
| `litchi_768` | 16384 B | 515.4 k | 31.5 | 191 µs | 85.7 | 8535 (5 × 1707) |
| `litchi_768` | 65536 B | 2.06 M | 31.5 | 765 µs | 85.7 | 4210 (5 × 842) |
| `litchi_1024` | 32 B | 3042 | 95.1 | 1.13 µs | 28.3 | 100000 (5 × 20000) |
| `litchi_1024` | 128 B | 8959 | 70.0 | 3.33 µs | 38.5 | 100000 (5 × 20000) |
| `litchi_1024` | 512 B | 27.0 k | 52.7 | 10 µs | 51.1 | 100000 (5 × 20000) |
| `litchi_1024` | 1024 B | 50.5 k | 49.3 | 18.7 µs | 54.6 | 100000 (5 × 20000) |
| `litchi_1024` | 4096 B | 194.6 k | 47.5 | 72.2 µs | 56.7 | 43600 (5 × 8720) |
| `litchi_1024` | 8192 B | 381.9 k | 46.6 | 142 µs | 57.8 | 22320 (5 × 4464) |
| `litchi_1024` | 16384 B | 777.2 k | 47.4 | 288 µs | 56.8 | 11115 (5 × 2223) |
| `litchi_1024` | 65536 B | 3.06 M | 46.6 | 1.13 ms | 57.8 | 2815 (5 × 563) |
| `litchi_xof` | 32 B | 3054 | 95.5 | 1.14 µs | 28.2 | 100000 (5 × 20000) |
| `litchi_xof` | 128 B | 6029 | 47.1 | 2.24 µs | 57.2 | 100000 (5 × 20000) |
| `litchi_xof` | 512 B | 24.2 k | 47.3 | 8.99 µs | 57.0 | 100000 (5 × 20000) |
| `litchi_xof` | 1024 B | 45.2 k | 44.2 | 16.8 µs | 61.0 | 100000 (5 × 20000) |
| `litchi_xof` | 4096 B | 172.4 k | 42.1 | 64 µs | 64.0 | 48585 (5 × 9717) |
| `litchi_xof` | 8192 B | 341.4 k | 41.7 | 127 µs | 64.7 | 25080 (5 × 5016) |
| `litchi_xof` | 16384 B | 689.8 k | 42.1 | 256 µs | 64.0 | 12680 (5 × 2536) |
| `litchi_xof` | 65536 B | 2.75 M | 42.0 | 1.02 ms | 64.2 | 2685 (5 × 537) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `litchi_512` | hash_32 | 16648 | 1404 KiB | 1468 KiB |
| `litchi_512` | hash_128 | 16648 | 1404 KiB | 1468 KiB |
| `litchi_512` | hash_512 | 16648 | 1404 KiB | 1468 KiB |
| `litchi_512` | hash_1024 | 16648 | 1408 KiB | 1472 KiB |
| `litchi_512` | hash_4096 | 16648 | 1408 KiB | 1472 KiB |
| `litchi_512` | hash_8192 | 16648 | 1412 KiB | 1476 KiB |
| `litchi_512` | hash_16384 | 16648 | 1420 KiB | 1484 KiB |
| `litchi_512` | hash_65536 | 16648 | 1468 KiB | 1532 KiB |
| `litchi_768` | hash_32 | 15580 | 1400 KiB | 1464 KiB |
| `litchi_768` | hash_128 | 15580 | 1404 KiB | 1468 KiB |
| `litchi_768` | hash_512 | 15580 | 1404 KiB | 1468 KiB |
| `litchi_768` | hash_1024 | 15580 | 1408 KiB | 1472 KiB |
| `litchi_768` | hash_4096 | 15580 | 1408 KiB | 1472 KiB |
| `litchi_768` | hash_8192 | 15580 | 1412 KiB | 1476 KiB |
| `litchi_768` | hash_16384 | 15580 | 1420 KiB | 1484 KiB |
| `litchi_768` | hash_65536 | 15580 | 1468 KiB | 1532 KiB |
| `litchi_1024` | hash_32 | 16152 | 1404 KiB | 1468 KiB |
| `litchi_1024` | hash_128 | 16152 | 1400 KiB | 1464 KiB |
| `litchi_1024` | hash_512 | 16152 | 3440 KiB | 3504 KiB |
| `litchi_1024` | hash_1024 | 16152 | 1404 KiB | 1468 KiB |
| `litchi_1024` | hash_4096 | 16152 | 1408 KiB | 1472 KiB |
| `litchi_1024` | hash_8192 | 16152 | 1412 KiB | 1476 KiB |
| `litchi_1024` | hash_16384 | 16152 | 1420 KiB | 1484 KiB |
| `litchi_1024` | hash_65536 | 16152 | 1468 KiB | 1532 KiB |
| `litchi_xof` | hash_32 | 13116 | 1400 KiB | 1464 KiB |
| `litchi_xof` | hash_128 | 13116 | 1400 KiB | 1464 KiB |
| `litchi_xof` | hash_512 | 13116 | 1396 KiB | 1460 KiB |
| `litchi_xof` | hash_1024 | 13116 | 1404 KiB | 1468 KiB |
| `litchi_xof` | hash_4096 | 13116 | 1404 KiB | 1468 KiB |
| `litchi_xof` | hash_8192 | 13116 | 1408 KiB | 1472 KiB |
| `litchi_xof` | hash_16384 | 13116 | 3448 KiB | 3512 KiB |
| `litchi_xof` | hash_65536 | 13116 | 1464 KiB | 1528 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `litchi_512` | KAT 日志（sha256 `c5bd8caeb1f991d0…`） | `kat/hash-15/litchi_512.log` |
| `litchi_512` | 计时 hash_1024 | `records/hash-15/litchi_512__hash_1024.json` |
| `litchi_512` | 计时 hash_128 | `records/hash-15/litchi_512__hash_128.json` |
| `litchi_512` | 计时 hash_16384 | `records/hash-15/litchi_512__hash_16384.json` |
| `litchi_512` | 计时 hash_32 | `records/hash-15/litchi_512__hash_32.json` |
| `litchi_512` | 计时 hash_4096 | `records/hash-15/litchi_512__hash_4096.json` |
| `litchi_512` | 计时 hash_512 | `records/hash-15/litchi_512__hash_512.json` |
| `litchi_512` | 计时 hash_65536 | `records/hash-15/litchi_512__hash_65536.json` |
| `litchi_512` | 计时 hash_8192 | `records/hash-15/litchi_512__hash_8192.json` |
| `litchi_768` | KAT 日志（sha256 `3cc212c30f16bbcd…`） | `kat/hash-15/litchi_768.log` |
| `litchi_768` | 计时 hash_1024 | `records/hash-15/litchi_768__hash_1024.json` |
| `litchi_768` | 计时 hash_128 | `records/hash-15/litchi_768__hash_128.json` |
| `litchi_768` | 计时 hash_16384 | `records/hash-15/litchi_768__hash_16384.json` |
| `litchi_768` | 计时 hash_32 | `records/hash-15/litchi_768__hash_32.json` |
| `litchi_768` | 计时 hash_4096 | `records/hash-15/litchi_768__hash_4096.json` |
| `litchi_768` | 计时 hash_512 | `records/hash-15/litchi_768__hash_512.json` |
| `litchi_768` | 计时 hash_65536 | `records/hash-15/litchi_768__hash_65536.json` |
| `litchi_768` | 计时 hash_8192 | `records/hash-15/litchi_768__hash_8192.json` |
| `litchi_1024` | KAT 日志（sha256 `28667c9a4b2ca22d…`） | `kat/hash-15/litchi_1024.log` |
| `litchi_1024` | 计时 hash_1024 | `records/hash-15/litchi_1024__hash_1024.json` |
| `litchi_1024` | 计时 hash_128 | `records/hash-15/litchi_1024__hash_128.json` |
| `litchi_1024` | 计时 hash_16384 | `records/hash-15/litchi_1024__hash_16384.json` |
| `litchi_1024` | 计时 hash_32 | `records/hash-15/litchi_1024__hash_32.json` |
| `litchi_1024` | 计时 hash_4096 | `records/hash-15/litchi_1024__hash_4096.json` |
| `litchi_1024` | 计时 hash_512 | `records/hash-15/litchi_1024__hash_512.json` |
| `litchi_1024` | 计时 hash_65536 | `records/hash-15/litchi_1024__hash_65536.json` |
| `litchi_1024` | 计时 hash_8192 | `records/hash-15/litchi_1024__hash_8192.json` |
| `litchi_xof` | KAT 日志（sha256 `2747759c349e881a…`） | `kat/hash-15/litchi_xof.log` |
| `litchi_xof` | 计时 hash_1024 | `records/hash-15/litchi_xof__hash_1024.json` |
| `litchi_xof` | 计时 hash_128 | `records/hash-15/litchi_xof__hash_128.json` |
| `litchi_xof` | 计时 hash_16384 | `records/hash-15/litchi_xof__hash_16384.json` |
| `litchi_xof` | 计时 hash_32 | `records/hash-15/litchi_xof__hash_32.json` |
| `litchi_xof` | 计时 hash_4096 | `records/hash-15/litchi_xof__hash_4096.json` |
| `litchi_xof` | 计时 hash_512 | `records/hash-15/litchi_xof__hash_512.json` |
| `litchi_xof` | 计时 hash_65536 | `records/hash-15/litchi_xof__hash_65536.json` |
| `litchi_xof` | 计时 hash_8192 | `records/hash-15/litchi_xof__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
