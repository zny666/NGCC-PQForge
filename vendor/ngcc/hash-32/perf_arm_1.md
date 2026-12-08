# hash-32 The ZC-EDMC Hash Function：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-32` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101534201922277376.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：The ZC-EDMC Hash Function
- 测量的实现版本：参考实现
- 参数集：`ZC-EDMC-1280-512`, `ZC-EDMC-1280-768`, `ZC-EDMC-1280-1024`, `ZC-EDMC-1536-512`, `ZC-EDMC-1536-768`, `ZC-EDMC-1536-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-32/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `ZC-EDMC-1280-512` | guide | PASS |
| `ZC-EDMC-1280-768` | guide | PASS |
| `ZC-EDMC-1280-1024` | guide | PASS |
| `ZC-EDMC-1536-512` | guide | PASS |
| `ZC-EDMC-1536-768` | guide | PASS |
| `ZC-EDMC-1536-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `ZC-EDMC-1280-512` | 32 B | 513 | 16.0 | 191 ns | 167.3 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-512` | 128 B | 965 | 7.5 | 360 ns | 355.1 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-512` | 512 B | 2792 | 5.5 | 1.04 µs | 493.0 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-512` | 1024 B | 5535 | 5.4 | 2.06 µs | 497.9 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-512` | 4096 B | 21.5 k | 5.2 | 7.98 µs | 513.4 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-512` | 8192 B | 43.0 k | 5.3 | 16 µs | 513.1 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-512` | 16384 B | 85.5 k | 5.2 | 31.8 µs | 515.7 | 94490 (5 × 18898) |
| `ZC-EDMC-1280-512` | 65536 B | 340.4 k | 5.2 | 126 µs | 518.7 | 24630 (5 × 4926) |
| `ZC-EDMC-1280-768` | 32 B | 913 | 28.5 | 340 ns | 94.1 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-768` | 128 B | 1828 | 14.3 | 680 ns | 188.2 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-768` | 512 B | 5053 | 9.9 | 1.88 µs | 272.8 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-768` | 1024 B | 9203 | 9.0 | 3.42 µs | 299.7 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-768` | 4096 B | 34.6 k | 8.5 | 12.9 µs | 318.7 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-768` | 8192 B | 68.2 k | 8.3 | 25.3 µs | 323.8 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-768` | 16384 B | 178.9 k | 10.9 | 66.4 µs | 246.8 | 51785 (5 × 10357) |
| `ZC-EDMC-1280-768` | 65536 B | 539.7 k | 8.2 | 200 µs | 327.2 | 15110 (5 × 3022) |
| `ZC-EDMC-1280-1024` | 32 B | 3891 | 121.6 | 1.45 µs | 22.1 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-1024` | 128 B | 4821 | 37.7 | 1.79 µs | 71.4 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-1024` | 512 B | 16.4 k | 32.0 | 6.08 µs | 84.2 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-1024` | 1024 B | 21.9 k | 21.4 | 8.13 µs | 126.0 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-1024` | 4096 B | 81.2 k | 19.8 | 30.2 µs | 135.8 | 100000 (5 × 20000) |
| `ZC-EDMC-1280-1024` | 8192 B | 160.0 k | 19.5 | 59.4 µs | 137.9 | 52575 (5 × 10515) |
| `ZC-EDMC-1280-1024` | 16384 B | 394.3 k | 24.1 | 146 µs | 112.0 | 26190 (5 × 5238) |
| `ZC-EDMC-1280-1024` | 65536 B | 1.26 M | 19.2 | 468 µs | 140.1 | 6775 (5 × 1355) |
| `ZC-EDMC-1536-512` | 32 B | 946 | 29.6 | 353 ns | 90.7 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-512` | 128 B | 1798 | 14.0 | 669 ns | 191.2 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-512` | 512 B | 4374 | 8.5 | 1.63 µs | 315.0 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-512` | 1024 B | 7811 | 7.6 | 2.9 µs | 353.0 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-512` | 4096 B | 30.2 k | 7.4 | 11.2 µs | 365.7 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-512` | 8192 B | 59.3 k | 7.2 | 22 µs | 372.0 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-512` | 16384 B | 195.8 k | 12.0 | 72.7 µs | 225.3 | 68575 (5 × 13715) |
| `ZC-EDMC-1536-512` | 65536 B | 474.1 k | 7.2 | 176 µs | 372.1 | 18020 (5 × 3604) |
| `ZC-EDMC-1536-768` | 32 B | 2379 | 74.3 | 885 ns | 36.2 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-768` | 128 B | 2642 | 20.6 | 983 ns | 130.3 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-768` | 512 B | 6103 | 11.9 | 2.27 µs | 225.8 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-768` | 1024 B | 19.1 k | 18.6 | 7.09 µs | 144.4 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-768` | 4096 B | 41.2 k | 10.1 | 15.3 µs | 267.6 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-768` | 8192 B | 108.8 k | 13.3 | 40.4 µs | 202.8 | 96390 (5 × 19278) |
| `ZC-EDMC-1536-768` | 16384 B | 161.0 k | 9.8 | 59.8 µs | 274.0 | 50055 (5 × 10011) |
| `ZC-EDMC-1536-768` | 65536 B | 1.10 M | 16.8 | 410 µs | 160.0 | 13380 (5 × 2676) |
| `ZC-EDMC-1536-1024` | 32 B | 2662 | 83.2 | 990 ns | 32.3 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-1024` | 128 B | 4368 | 34.1 | 1.62 µs | 78.9 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-1024` | 512 B | 10.4 k | 20.2 | 3.84 µs | 133.2 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-1024` | 1024 B | 18.0 k | 17.6 | 6.69 µs | 153.0 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-1024` | 4096 B | 65.0 k | 15.9 | 24.1 µs | 170.0 | 100000 (5 × 20000) |
| `ZC-EDMC-1536-1024` | 8192 B | 127.4 k | 15.5 | 47.3 µs | 173.2 | 62585 (5 × 12517) |
| `ZC-EDMC-1536-1024` | 16384 B | 251.6 k | 15.4 | 93.3 µs | 175.5 | 33130 (5 × 6626) |
| `ZC-EDMC-1536-1024` | 65536 B | 1.76 M | 26.8 | 653 µs | 100.4 | 8505 (5 × 1701) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `ZC-EDMC-1280-512` | hash_32 | 12680 | 1400 KiB | 1464 KiB |
| `ZC-EDMC-1280-512` | hash_128 | 12680 | 1400 KiB | 1464 KiB |
| `ZC-EDMC-1280-512` | hash_512 | 12680 | 1400 KiB | 1464 KiB |
| `ZC-EDMC-1280-512` | hash_1024 | 12680 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1280-512` | hash_4096 | 12680 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1280-512` | hash_8192 | 12680 | 1408 KiB | 1472 KiB |
| `ZC-EDMC-1280-512` | hash_16384 | 12680 | 1416 KiB | 1480 KiB |
| `ZC-EDMC-1280-512` | hash_65536 | 12680 | 1464 KiB | 1528 KiB |
| `ZC-EDMC-1280-768` | hash_32 | 12680 | 1400 KiB | 1464 KiB |
| `ZC-EDMC-1280-768` | hash_128 | 12680 | 1400 KiB | 1464 KiB |
| `ZC-EDMC-1280-768` | hash_512 | 12680 | 1400 KiB | 1464 KiB |
| `ZC-EDMC-1280-768` | hash_1024 | 12680 | 1400 KiB | 1464 KiB |
| `ZC-EDMC-1280-768` | hash_4096 | 12680 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1280-768` | hash_8192 | 12680 | 1408 KiB | 1472 KiB |
| `ZC-EDMC-1280-768` | hash_16384 | 12680 | 1416 KiB | 1480 KiB |
| `ZC-EDMC-1280-768` | hash_65536 | 12680 | 1464 KiB | 1528 KiB |
| `ZC-EDMC-1280-1024` | hash_32 | 12680 | 1400 KiB | 1464 KiB |
| `ZC-EDMC-1280-1024` | hash_128 | 12680 | 1400 KiB | 1464 KiB |
| `ZC-EDMC-1280-1024` | hash_512 | 12680 | 1400 KiB | 1464 KiB |
| `ZC-EDMC-1280-1024` | hash_1024 | 12680 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1280-1024` | hash_4096 | 12680 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1280-1024` | hash_8192 | 12680 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1280-1024` | hash_16384 | 12680 | 1416 KiB | 1480 KiB |
| `ZC-EDMC-1280-1024` | hash_65536 | 12680 | 1464 KiB | 1528 KiB |
| `ZC-EDMC-1536-512` | hash_32 | 16704 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1536-512` | hash_128 | 16704 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1536-512` | hash_512 | 16704 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1536-512` | hash_1024 | 16704 | 1408 KiB | 1472 KiB |
| `ZC-EDMC-1536-512` | hash_4096 | 16704 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1536-512` | hash_8192 | 16704 | 1412 KiB | 1476 KiB |
| `ZC-EDMC-1536-512` | hash_16384 | 16704 | 1420 KiB | 1484 KiB |
| `ZC-EDMC-1536-512` | hash_65536 | 16704 | 1468 KiB | 1532 KiB |
| `ZC-EDMC-1536-768` | hash_32 | 16704 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1536-768` | hash_128 | 16704 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1536-768` | hash_512 | 16704 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1536-768` | hash_1024 | 16704 | 1408 KiB | 1472 KiB |
| `ZC-EDMC-1536-768` | hash_4096 | 16704 | 1408 KiB | 1472 KiB |
| `ZC-EDMC-1536-768` | hash_8192 | 16704 | 1412 KiB | 1476 KiB |
| `ZC-EDMC-1536-768` | hash_16384 | 16704 | 1420 KiB | 1484 KiB |
| `ZC-EDMC-1536-768` | hash_65536 | 16704 | 3476 KiB | 3540 KiB |
| `ZC-EDMC-1536-1024` | hash_32 | 16704 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1536-1024` | hash_128 | 16704 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1536-1024` | hash_512 | 16704 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1536-1024` | hash_1024 | 16704 | 1404 KiB | 1468 KiB |
| `ZC-EDMC-1536-1024` | hash_4096 | 16704 | 3436 KiB | 3500 KiB |
| `ZC-EDMC-1536-1024` | hash_8192 | 16704 | 1412 KiB | 1476 KiB |
| `ZC-EDMC-1536-1024` | hash_16384 | 16704 | 1420 KiB | 1484 KiB |
| `ZC-EDMC-1536-1024` | hash_65536 | 16704 | 1468 KiB | 1532 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `ZC-EDMC-1280-512` | KAT 日志（sha256 `fd0e6077f885c07b…`） | `kat/hash-32/ZC-EDMC-1280-512.log` |
| `ZC-EDMC-1280-512` | 计时 hash_1024 | `records/hash-32/ZC-EDMC-1280-512__hash_1024.json` |
| `ZC-EDMC-1280-512` | 计时 hash_128 | `records/hash-32/ZC-EDMC-1280-512__hash_128.json` |
| `ZC-EDMC-1280-512` | 计时 hash_16384 | `records/hash-32/ZC-EDMC-1280-512__hash_16384.json` |
| `ZC-EDMC-1280-512` | 计时 hash_32 | `records/hash-32/ZC-EDMC-1280-512__hash_32.json` |
| `ZC-EDMC-1280-512` | 计时 hash_4096 | `records/hash-32/ZC-EDMC-1280-512__hash_4096.json` |
| `ZC-EDMC-1280-512` | 计时 hash_512 | `records/hash-32/ZC-EDMC-1280-512__hash_512.json` |
| `ZC-EDMC-1280-512` | 计时 hash_65536 | `records/hash-32/ZC-EDMC-1280-512__hash_65536.json` |
| `ZC-EDMC-1280-512` | 计时 hash_8192 | `records/hash-32/ZC-EDMC-1280-512__hash_8192.json` |
| `ZC-EDMC-1280-768` | KAT 日志（sha256 `a93bee8c2b50618b…`） | `kat/hash-32/ZC-EDMC-1280-768.log` |
| `ZC-EDMC-1280-768` | 计时 hash_1024 | `records/hash-32/ZC-EDMC-1280-768__hash_1024.json` |
| `ZC-EDMC-1280-768` | 计时 hash_128 | `records/hash-32/ZC-EDMC-1280-768__hash_128.json` |
| `ZC-EDMC-1280-768` | 计时 hash_16384 | `records/hash-32/ZC-EDMC-1280-768__hash_16384.json` |
| `ZC-EDMC-1280-768` | 计时 hash_32 | `records/hash-32/ZC-EDMC-1280-768__hash_32.json` |
| `ZC-EDMC-1280-768` | 计时 hash_4096 | `records/hash-32/ZC-EDMC-1280-768__hash_4096.json` |
| `ZC-EDMC-1280-768` | 计时 hash_512 | `records/hash-32/ZC-EDMC-1280-768__hash_512.json` |
| `ZC-EDMC-1280-768` | 计时 hash_65536 | `records/hash-32/ZC-EDMC-1280-768__hash_65536.json` |
| `ZC-EDMC-1280-768` | 计时 hash_8192 | `records/hash-32/ZC-EDMC-1280-768__hash_8192.json` |
| `ZC-EDMC-1280-1024` | KAT 日志（sha256 `18371e21e166ef2d…`） | `kat/hash-32/ZC-EDMC-1280-1024.log` |
| `ZC-EDMC-1280-1024` | 计时 hash_1024 | `records/hash-32/ZC-EDMC-1280-1024__hash_1024.json` |
| `ZC-EDMC-1280-1024` | 计时 hash_128 | `records/hash-32/ZC-EDMC-1280-1024__hash_128.json` |
| `ZC-EDMC-1280-1024` | 计时 hash_16384 | `records/hash-32/ZC-EDMC-1280-1024__hash_16384.json` |
| `ZC-EDMC-1280-1024` | 计时 hash_32 | `records/hash-32/ZC-EDMC-1280-1024__hash_32.json` |
| `ZC-EDMC-1280-1024` | 计时 hash_4096 | `records/hash-32/ZC-EDMC-1280-1024__hash_4096.json` |
| `ZC-EDMC-1280-1024` | 计时 hash_512 | `records/hash-32/ZC-EDMC-1280-1024__hash_512.json` |
| `ZC-EDMC-1280-1024` | 计时 hash_65536 | `records/hash-32/ZC-EDMC-1280-1024__hash_65536.json` |
| `ZC-EDMC-1280-1024` | 计时 hash_8192 | `records/hash-32/ZC-EDMC-1280-1024__hash_8192.json` |
| `ZC-EDMC-1536-512` | KAT 日志（sha256 `06ccca8fce871ce4…`） | `kat/hash-32/ZC-EDMC-1536-512.log` |
| `ZC-EDMC-1536-512` | 计时 hash_1024 | `records/hash-32/ZC-EDMC-1536-512__hash_1024.json` |
| `ZC-EDMC-1536-512` | 计时 hash_128 | `records/hash-32/ZC-EDMC-1536-512__hash_128.json` |
| `ZC-EDMC-1536-512` | 计时 hash_16384 | `records/hash-32/ZC-EDMC-1536-512__hash_16384.json` |
| `ZC-EDMC-1536-512` | 计时 hash_32 | `records/hash-32/ZC-EDMC-1536-512__hash_32.json` |
| `ZC-EDMC-1536-512` | 计时 hash_4096 | `records/hash-32/ZC-EDMC-1536-512__hash_4096.json` |
| `ZC-EDMC-1536-512` | 计时 hash_512 | `records/hash-32/ZC-EDMC-1536-512__hash_512.json` |
| `ZC-EDMC-1536-512` | 计时 hash_65536 | `records/hash-32/ZC-EDMC-1536-512__hash_65536.json` |
| `ZC-EDMC-1536-512` | 计时 hash_8192 | `records/hash-32/ZC-EDMC-1536-512__hash_8192.json` |
| `ZC-EDMC-1536-768` | KAT 日志（sha256 `91a7f06e7ba69db3…`） | `kat/hash-32/ZC-EDMC-1536-768.log` |
| `ZC-EDMC-1536-768` | 计时 hash_1024 | `records/hash-32/ZC-EDMC-1536-768__hash_1024.json` |
| `ZC-EDMC-1536-768` | 计时 hash_128 | `records/hash-32/ZC-EDMC-1536-768__hash_128.json` |
| `ZC-EDMC-1536-768` | 计时 hash_16384 | `records/hash-32/ZC-EDMC-1536-768__hash_16384.json` |
| `ZC-EDMC-1536-768` | 计时 hash_32 | `records/hash-32/ZC-EDMC-1536-768__hash_32.json` |
| `ZC-EDMC-1536-768` | 计时 hash_4096 | `records/hash-32/ZC-EDMC-1536-768__hash_4096.json` |
| `ZC-EDMC-1536-768` | 计时 hash_512 | `records/hash-32/ZC-EDMC-1536-768__hash_512.json` |
| `ZC-EDMC-1536-768` | 计时 hash_65536 | `records/hash-32/ZC-EDMC-1536-768__hash_65536.json` |
| `ZC-EDMC-1536-768` | 计时 hash_8192 | `records/hash-32/ZC-EDMC-1536-768__hash_8192.json` |
| `ZC-EDMC-1536-1024` | KAT 日志（sha256 `c1b8b5b4cd603e41…`） | `kat/hash-32/ZC-EDMC-1536-1024.log` |
| `ZC-EDMC-1536-1024` | 计时 hash_1024 | `records/hash-32/ZC-EDMC-1536-1024__hash_1024.json` |
| `ZC-EDMC-1536-1024` | 计时 hash_128 | `records/hash-32/ZC-EDMC-1536-1024__hash_128.json` |
| `ZC-EDMC-1536-1024` | 计时 hash_16384 | `records/hash-32/ZC-EDMC-1536-1024__hash_16384.json` |
| `ZC-EDMC-1536-1024` | 计时 hash_32 | `records/hash-32/ZC-EDMC-1536-1024__hash_32.json` |
| `ZC-EDMC-1536-1024` | 计时 hash_4096 | `records/hash-32/ZC-EDMC-1536-1024__hash_4096.json` |
| `ZC-EDMC-1536-1024` | 计时 hash_512 | `records/hash-32/ZC-EDMC-1536-1024__hash_512.json` |
| `ZC-EDMC-1536-1024` | 计时 hash_65536 | `records/hash-32/ZC-EDMC-1536-1024__hash_65536.json` |
| `ZC-EDMC-1536-1024` | 计时 hash_8192 | `records/hash-32/ZC-EDMC-1536-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
