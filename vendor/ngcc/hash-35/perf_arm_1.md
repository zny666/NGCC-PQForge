# hash-35 Wish Hash Function：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-35` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101533368094642176.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：Wish Hash Function
- 测量的实现版本：参考实现
- 参数集：`Wish512`, `Wish1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-35/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `Wish512` | guide | PASS |
| `Wish1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `Wish512` | 32 B | 208.6 k | 6517.5 | 77.4 µs | 0.4 | 32745 (5 × 6549) |
| `Wish512` | 128 B | 707.6 k | 5528.1 | 263 µs | 0.5 | 11330 (5 × 2266) |
| `Wish512` | 512 B | 2.16 M | 4228.1 | 803 µs | 0.6 | 3870 (5 × 774) |
| `Wish512` | 1024 B | 4.10 M | 4002.9 | 1.52 ms | 0.7 | 2045 (5 × 409) |
| `Wish512` | 4096 B | 15.68 M | 3828.8 | 5.82 ms | 0.7 | 545 (5 × 109) |
| `Wish512` | 8192 B | 31.17 M | 3805.1 | 11.6 ms | 0.7 | 270 (5 × 54) |
| `Wish512` | 16384 B | 62.09 M | 3789.5 | 23 ms | 0.7 | 140 (5 × 28) |
| `Wish512` | 65536 B | 247.65 M | 3778.8 | 91.9 ms | 0.7 | 100 (5 × 20) |
| `Wish1024` | 32 B | 608.8 k | 19024.3 | 226 µs | 0.1 | 12915 (5 × 2583) |
| `Wish1024` | 128 B | 1.27 M | 9925.1 | 471 µs | 0.3 | 6420 (5 × 1284) |
| `Wish1024` | 512 B | 3.19 M | 6228.9 | 1.18 ms | 0.4 | 2630 (5 × 526) |
| `Wish1024` | 1024 B | 5.76 M | 5624.5 | 2.14 ms | 0.5 | 1435 (5 × 287) |
| `Wish1024` | 4096 B | 21.16 M | 5166.0 | 7.85 ms | 0.5 | 405 (5 × 81) |
| `Wish1024` | 8192 B | 41.88 M | 5112.4 | 15.5 ms | 0.5 | 205 (5 × 41) |
| `Wish1024` | 16384 B | 82.80 M | 5053.7 | 30.7 ms | 0.5 | 105 (5 × 21) |
| `Wish1024` | 65536 B | 329.38 M | 5025.9 | 122 ms | 0.5 | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Wish512` | hash_32 | 17624 | 1404 KiB | 1468 KiB |
| `Wish512` | hash_128 | 17624 | 1404 KiB | 1468 KiB |
| `Wish512` | hash_512 | 17624 | 1404 KiB | 1472 KiB |
| `Wish512` | hash_1024 | 17624 | 1408 KiB | 1472 KiB |
| `Wish512` | hash_4096 | 17624 | 1408 KiB | 1476 KiB |
| `Wish512` | hash_8192 | 17624 | 1412 KiB | 1484 KiB |
| `Wish512` | hash_16384 | 17624 | 3460 KiB | 3524 KiB |
| `Wish512` | hash_65536 | 17624 | 1464 KiB | 3620 KiB |
| `Wish1024` | hash_32 | 17624 | 1404 KiB | 1472 KiB |
| `Wish1024` | hash_128 | 17624 | 1404 KiB | 1472 KiB |
| `Wish1024` | hash_512 | 17624 | 1404 KiB | 1472 KiB |
| `Wish1024` | hash_1024 | 17624 | 1404 KiB | 1468 KiB |
| `Wish1024` | hash_4096 | 17624 | 1408 KiB | 1480 KiB |
| `Wish1024` | hash_8192 | 17624 | 1408 KiB | 1484 KiB |
| `Wish1024` | hash_16384 | 17624 | 1420 KiB | 1504 KiB |
| `Wish1024` | hash_65536 | 17624 | 3436 KiB | 3500 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Wish512` | KAT 日志（sha256 `92385670a4469f23…`） | `kat/hash-35/Wish512.log` |
| `Wish512` | 计时 hash_1024 | `records/hash-35/Wish512__hash_1024.json` |
| `Wish512` | 计时 hash_128 | `records/hash-35/Wish512__hash_128.json` |
| `Wish512` | 计时 hash_16384 | `records/hash-35/Wish512__hash_16384.json` |
| `Wish512` | 计时 hash_32 | `records/hash-35/Wish512__hash_32.json` |
| `Wish512` | 计时 hash_4096 | `records/hash-35/Wish512__hash_4096.json` |
| `Wish512` | 计时 hash_512 | `records/hash-35/Wish512__hash_512.json` |
| `Wish512` | 计时 hash_65536 | `records/hash-35/Wish512__hash_65536.json` |
| `Wish512` | 计时 hash_8192 | `records/hash-35/Wish512__hash_8192.json` |
| `Wish1024` | KAT 日志（sha256 `82944577edf2bb91…`） | `kat/hash-35/Wish1024.log` |
| `Wish1024` | 计时 hash_1024 | `records/hash-35/Wish1024__hash_1024.json` |
| `Wish1024` | 计时 hash_128 | `records/hash-35/Wish1024__hash_128.json` |
| `Wish1024` | 计时 hash_16384 | `records/hash-35/Wish1024__hash_16384.json` |
| `Wish1024` | 计时 hash_32 | `records/hash-35/Wish1024__hash_32.json` |
| `Wish1024` | 计时 hash_4096 | `records/hash-35/Wish1024__hash_4096.json` |
| `Wish1024` | 计时 hash_512 | `records/hash-35/Wish1024__hash_512.json` |
| `Wish1024` | 计时 hash_65536 | `records/hash-35/Wish1024__hash_65536.json` |
| `Wish1024` | 计时 hash_8192 | `records/hash-35/Wish1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
