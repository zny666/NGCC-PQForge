# hash-27 The Vedak Hash Function Family：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-27` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101535609849466880.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：The Vedak Hash Function Family
- 测量的实现版本：参考实现
- 参数集：`Vedak-512`, `Vedak-768`, `Vedak-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-27/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `Vedak-512` | guide | PASS |
| `Vedak-768` | guide | PASS |
| `Vedak-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `Vedak-512` | 32 B | 16.9 k | 527.9 | 6.27 µs | 5.1 | 100000 (5 × 20000) |
| `Vedak-512` | 128 B | 23.1 k | 180.4 | 8.57 µs | 14.9 | 100000 (5 × 20000) |
| `Vedak-512` | 512 B | 77.3 k | 151.1 | 28.7 µs | 17.8 | 99380 (5 × 19876) |
| `Vedak-512` | 1024 B | 154.7 k | 151.1 | 57.4 µs | 17.8 | 53160 (5 × 10632) |
| `Vedak-512` | 4096 B | 593.2 k | 144.8 | 220 µs | 18.6 | 14265 (5 × 2853) |
| `Vedak-512` | 8192 B | 1.17 M | 143.0 | 435 µs | 18.8 | 7105 (5 × 1421) |
| `Vedak-512` | 16384 B | 2.35 M | 143.1 | 870 µs | 18.8 | 3605 (5 × 721) |
| `Vedak-512` | 65536 B | 9.34 M | 142.5 | 3.47 ms | 18.9 | 880 (5 × 176) |
| `Vedak-768` | 32 B | 16.9 k | 527.4 | 6.26 µs | 5.1 | 100000 (5 × 20000) |
| `Vedak-768` | 128 B | 37.7 k | 294.9 | 14 µs | 9.1 | 100000 (5 × 20000) |
| `Vedak-768` | 512 B | 106.7 k | 208.4 | 39.6 µs | 12.9 | 74420 (5 × 14884) |
| `Vedak-768` | 1024 B | 198.4 k | 193.7 | 73.6 µs | 13.9 | 41635 (5 × 8327) |
| `Vedak-768` | 4096 B | 754.9 k | 184.3 | 280 µs | 14.6 | 10870 (5 × 2174) |
| `Vedak-768` | 8192 B | 1.49 M | 182.3 | 554 µs | 14.8 | 5605 (5 × 1121) |
| `Vedak-768` | 16384 B | 3.40 M | 207.8 | 1.26 ms | 13.0 | 2590 (5 × 518) |
| `Vedak-768` | 65536 B | 11.86 M | 181.0 | 4.4 ms | 14.9 | 715 (5 × 143) |
| `Vedak-1024` | 32 B | 31.6 k | 986.2 | 11.7 µs | 2.7 | 100000 (5 × 20000) |
| `Vedak-1024` | 128 B | 67.2 k | 525.0 | 24.9 µs | 5.1 | 100000 (5 × 20000) |
| `Vedak-1024` | 512 B | 180.1 k | 351.8 | 66.8 µs | 7.7 | 45370 (5 × 9074) |
| `Vedak-1024` | 1024 B | 330.9 k | 323.1 | 123 µs | 8.3 | 25160 (5 × 5032) |
| `Vedak-1024` | 4096 B | 1.24 M | 302.6 | 460 µs | 8.9 | 6850 (5 × 1370) |
| `Vedak-1024` | 8192 B | 2.45 M | 299.5 | 910 µs | 9.0 | 3310 (5 × 662) |
| `Vedak-1024` | 16384 B | 4.87 M | 297.3 | 1.81 ms | 9.1 | 1745 (5 × 349) |
| `Vedak-1024` | 65536 B | 19.41 M | 296.1 | 7.2 ms | 9.1 | 435 (5 × 87) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Vedak-512` | hash_32 | 12660 | 1396 KiB | 1460 KiB |
| `Vedak-512` | hash_128 | 12660 | 1400 KiB | 1464 KiB |
| `Vedak-512` | hash_512 | 12660 | 1400 KiB | 1468 KiB |
| `Vedak-512` | hash_1024 | 12660 | 1404 KiB | 1468 KiB |
| `Vedak-512` | hash_4096 | 12660 | 1404 KiB | 1472 KiB |
| `Vedak-512` | hash_8192 | 12660 | 1408 KiB | 1480 KiB |
| `Vedak-512` | hash_16384 | 12660 | 1416 KiB | 1496 KiB |
| `Vedak-512` | hash_65536 | 12660 | 3444 KiB | 3508 KiB |
| `Vedak-768` | hash_32 | 12660 | 1400 KiB | 1464 KiB |
| `Vedak-768` | hash_128 | 12660 | 1400 KiB | 1464 KiB |
| `Vedak-768` | hash_512 | 12660 | 1400 KiB | 3512 KiB |
| `Vedak-768` | hash_1024 | 12660 | 1404 KiB | 1468 KiB |
| `Vedak-768` | hash_4096 | 12660 | 1404 KiB | 1472 KiB |
| `Vedak-768` | hash_8192 | 12660 | 3432 KiB | 3496 KiB |
| `Vedak-768` | hash_16384 | 12660 | 1416 KiB | 1496 KiB |
| `Vedak-768` | hash_65536 | 12660 | 1464 KiB | 1592 KiB |
| `Vedak-1024` | hash_32 | 12660 | 1400 KiB | 1464 KiB |
| `Vedak-1024` | hash_128 | 12660 | 1400 KiB | 1464 KiB |
| `Vedak-1024` | hash_512 | 12660 | 1400 KiB | 1468 KiB |
| `Vedak-1024` | hash_1024 | 12660 | 1404 KiB | 1468 KiB |
| `Vedak-1024` | hash_4096 | 12660 | 1404 KiB | 1472 KiB |
| `Vedak-1024` | hash_8192 | 12660 | 1408 KiB | 1480 KiB |
| `Vedak-1024` | hash_16384 | 12660 | 1416 KiB | 1496 KiB |
| `Vedak-1024` | hash_65536 | 12660 | 3480 KiB | 3544 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Vedak-512` | KAT 日志（sha256 `4b66af292f3726a7…`） | `kat/hash-27/Vedak-512.log` |
| `Vedak-512` | 计时 hash_1024 | `records/hash-27/Vedak-512__hash_1024.json` |
| `Vedak-512` | 计时 hash_128 | `records/hash-27/Vedak-512__hash_128.json` |
| `Vedak-512` | 计时 hash_16384 | `records/hash-27/Vedak-512__hash_16384.json` |
| `Vedak-512` | 计时 hash_32 | `records/hash-27/Vedak-512__hash_32.json` |
| `Vedak-512` | 计时 hash_4096 | `records/hash-27/Vedak-512__hash_4096.json` |
| `Vedak-512` | 计时 hash_512 | `records/hash-27/Vedak-512__hash_512.json` |
| `Vedak-512` | 计时 hash_65536 | `records/hash-27/Vedak-512__hash_65536.json` |
| `Vedak-512` | 计时 hash_8192 | `records/hash-27/Vedak-512__hash_8192.json` |
| `Vedak-768` | KAT 日志（sha256 `fa4ab72b5a26343e…`） | `kat/hash-27/Vedak-768.log` |
| `Vedak-768` | 计时 hash_1024 | `records/hash-27/Vedak-768__hash_1024.json` |
| `Vedak-768` | 计时 hash_128 | `records/hash-27/Vedak-768__hash_128.json` |
| `Vedak-768` | 计时 hash_16384 | `records/hash-27/Vedak-768__hash_16384.json` |
| `Vedak-768` | 计时 hash_32 | `records/hash-27/Vedak-768__hash_32.json` |
| `Vedak-768` | 计时 hash_4096 | `records/hash-27/Vedak-768__hash_4096.json` |
| `Vedak-768` | 计时 hash_512 | `records/hash-27/Vedak-768__hash_512.json` |
| `Vedak-768` | 计时 hash_65536 | `records/hash-27/Vedak-768__hash_65536.json` |
| `Vedak-768` | 计时 hash_8192 | `records/hash-27/Vedak-768__hash_8192.json` |
| `Vedak-1024` | KAT 日志（sha256 `0e18588bb850b98f…`） | `kat/hash-27/Vedak-1024.log` |
| `Vedak-1024` | 计时 hash_1024 | `records/hash-27/Vedak-1024__hash_1024.json` |
| `Vedak-1024` | 计时 hash_128 | `records/hash-27/Vedak-1024__hash_128.json` |
| `Vedak-1024` | 计时 hash_16384 | `records/hash-27/Vedak-1024__hash_16384.json` |
| `Vedak-1024` | 计时 hash_32 | `records/hash-27/Vedak-1024__hash_32.json` |
| `Vedak-1024` | 计时 hash_4096 | `records/hash-27/Vedak-1024__hash_4096.json` |
| `Vedak-1024` | 计时 hash_512 | `records/hash-27/Vedak-1024__hash_512.json` |
| `Vedak-1024` | 计时 hash_65536 | `records/hash-27/Vedak-1024__hash_65536.json` |
| `Vedak-1024` | 计时 hash_8192 | `records/hash-27/Vedak-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
