# hash-13 JuziHash：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-13` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101538489901862912.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：JuziHash
- 测量的实现版本：参考实现
- 参数集：`JuziHash-512`, `JuziHash-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-13/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `JuziHash-512` | guide | PASS |
| `JuziHash-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `JuziHash-512` | 32 B | 133.3 k | 4165.2 | 49.4 µs | 0.6 | 54485 (5 × 10897) |
| `JuziHash-512` | 128 B | 132.8 k | 1037.8 | 49.3 µs | 2.6 | 60915 (5 × 12183) |
| `JuziHash-512` | 512 B | 267.1 k | 521.7 | 99.1 µs | 5.2 | 30250 (5 × 6050) |
| `JuziHash-512` | 1024 B | 445.3 k | 434.9 | 165 µs | 6.2 | 18895 (5 × 3779) |
| `JuziHash-512` | 4096 B | 1.50 M | 367.4 | 558 µs | 7.3 | 5535 (5 × 1107) |
| `JuziHash-512` | 8192 B | 2.92 M | 356.4 | 1.08 ms | 7.6 | 2810 (5 × 562) |
| `JuziHash-512` | 16384 B | 5.75 M | 351.2 | 2.13 ms | 7.7 | 1470 (5 × 294) |
| `JuziHash-512` | 65536 B | 22.74 M | 347.0 | 8.44 ms | 7.8 | 375 (5 × 75) |
| `JuziHash-1024` | 32 B | 132.8 k | 4149.2 | 49.3 µs | 0.6 | 59045 (5 × 11809) |
| `JuziHash-1024` | 128 B | 132.8 k | 1037.2 | 49.3 µs | 2.6 | 61150 (5 × 12230) |
| `JuziHash-1024` | 512 B | 265.4 k | 518.4 | 98.5 µs | 5.2 | 30790 (5 × 6158) |
| `JuziHash-1024` | 1024 B | 443.9 k | 433.5 | 165 µs | 6.2 | 18870 (5 × 3774) |
| `JuziHash-1024` | 4096 B | 1.51 M | 368.6 | 560 µs | 7.3 | 5530 (5 × 1106) |
| `JuziHash-1024` | 8192 B | 2.92 M | 356.7 | 1.08 ms | 7.6 | 2895 (5 × 579) |
| `JuziHash-1024` | 16384 B | 5.75 M | 351.2 | 2.13 ms | 7.7 | 1385 (5 × 277) |
| `JuziHash-1024` | 65536 B | 22.77 M | 347.4 | 8.45 ms | 7.8 | 370 (5 × 74) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `JuziHash-512` | hash_32 | 11444 | 1400 KiB | 1464 KiB |
| `JuziHash-512` | hash_128 | 11444 | 1400 KiB | 1464 KiB |
| `JuziHash-512` | hash_512 | 11444 | 1400 KiB | 1464 KiB |
| `JuziHash-512` | hash_1024 | 11444 | 1404 KiB | 1468 KiB |
| `JuziHash-512` | hash_4096 | 11444 | 1404 KiB | 1468 KiB |
| `JuziHash-512` | hash_8192 | 11444 | 1404 KiB | 1468 KiB |
| `JuziHash-512` | hash_16384 | 11444 | 1416 KiB | 1480 KiB |
| `JuziHash-512` | hash_65536 | 11444 | 1464 KiB | 1528 KiB |
| `JuziHash-1024` | hash_32 | 11684 | 1400 KiB | 1464 KiB |
| `JuziHash-1024` | hash_128 | 11684 | 1400 KiB | 1464 KiB |
| `JuziHash-1024` | hash_512 | 11684 | 1400 KiB | 1464 KiB |
| `JuziHash-1024` | hash_1024 | 11684 | 1404 KiB | 1468 KiB |
| `JuziHash-1024` | hash_4096 | 11684 | 1404 KiB | 1468 KiB |
| `JuziHash-1024` | hash_8192 | 11684 | 1408 KiB | 1472 KiB |
| `JuziHash-1024` | hash_16384 | 11684 | 1416 KiB | 1480 KiB |
| `JuziHash-1024` | hash_65536 | 11684 | 1464 KiB | 1528 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `JuziHash-512` | KAT 日志（sha256 `adbcde90ac764a37…`） | `kat/hash-13/JuziHash-512.log` |
| `JuziHash-512` | 计时 hash_1024 | `records/hash-13/JuziHash-512__hash_1024.json` |
| `JuziHash-512` | 计时 hash_128 | `records/hash-13/JuziHash-512__hash_128.json` |
| `JuziHash-512` | 计时 hash_16384 | `records/hash-13/JuziHash-512__hash_16384.json` |
| `JuziHash-512` | 计时 hash_32 | `records/hash-13/JuziHash-512__hash_32.json` |
| `JuziHash-512` | 计时 hash_4096 | `records/hash-13/JuziHash-512__hash_4096.json` |
| `JuziHash-512` | 计时 hash_512 | `records/hash-13/JuziHash-512__hash_512.json` |
| `JuziHash-512` | 计时 hash_65536 | `records/hash-13/JuziHash-512__hash_65536.json` |
| `JuziHash-512` | 计时 hash_8192 | `records/hash-13/JuziHash-512__hash_8192.json` |
| `JuziHash-1024` | KAT 日志（sha256 `3c5899608dbd0b4b…`） | `kat/hash-13/JuziHash-1024.log` |
| `JuziHash-1024` | 计时 hash_1024 | `records/hash-13/JuziHash-1024__hash_1024.json` |
| `JuziHash-1024` | 计时 hash_128 | `records/hash-13/JuziHash-1024__hash_128.json` |
| `JuziHash-1024` | 计时 hash_16384 | `records/hash-13/JuziHash-1024__hash_16384.json` |
| `JuziHash-1024` | 计时 hash_32 | `records/hash-13/JuziHash-1024__hash_32.json` |
| `JuziHash-1024` | 计时 hash_4096 | `records/hash-13/JuziHash-1024__hash_4096.json` |
| `JuziHash-1024` | 计时 hash_512 | `records/hash-13/JuziHash-1024__hash_512.json` |
| `JuziHash-1024` | 计时 hash_65536 | `records/hash-13/JuziHash-1024__hash_65536.json` |
| `JuziHash-1024` | 计时 hash_8192 | `records/hash-13/JuziHash-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
