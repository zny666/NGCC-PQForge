# hash-24 QuantaSylva Hash：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-24` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101536223673274368.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：QuantaSylva Hash
- 测量的实现版本：参考实现
- 参数集：`QSH-512`, `QSH-768`, `QSH-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-24/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `QSH-512` | guide | PASS |
| `QSH-768` | guide | PASS |
| `QSH-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `QSH-512` | 32 B | 66.8 k | 2087.8 | 24.8 µs | 1.3 | 100000 (5 × 20000) |
| `QSH-512` | 128 B | 89.0 k | 695.5 | 33 µs | 3.9 | 85260 (5 × 17052) |
| `QSH-512` | 512 B | 155.5 k | 303.7 | 57.7 µs | 8.9 | 51615 (5 × 10323) |
| `QSH-512` | 1024 B | 245.0 k | 239.2 | 90.9 µs | 11.3 | 33640 (5 × 6728) |
| `QSH-512` | 4096 B | 905.4 k | 221.0 | 336 µs | 12.2 | 9545 (5 × 1909) |
| `QSH-512` | 8192 B | 1.66 M | 202.9 | 617 µs | 13.3 | 4990 (5 × 998) |
| `QSH-512` | 16384 B | 3.27 M | 199.3 | 1.21 ms | 13.5 | 2565 (5 × 513) |
| `QSH-512` | 65536 B | 12.84 M | 195.9 | 4.76 ms | 13.8 | 645 (5 × 129) |
| `QSH-768` | 32 B | 131.0 k | 4094.0 | 48.6 µs | 0.7 | 60455 (5 × 12091) |
| `QSH-768` | 128 B | 130.5 k | 1019.6 | 48.4 µs | 2.6 | 60000 (5 × 12000) |
| `QSH-768` | 512 B | 218.5 k | 426.7 | 81.1 µs | 6.3 | 37210 (5 × 7442) |
| `QSH-768` | 1024 B | 319.3 k | 311.8 | 119 µs | 8.6 | 27030 (5 × 5406) |
| `QSH-768` | 4096 B | 913.7 k | 223.1 | 339 µs | 12.1 | 9215 (5 × 1843) |
| `QSH-768` | 8192 B | 1.70 M | 207.2 | 630 µs | 13.0 | 4945 (5 × 989) |
| `QSH-768` | 16384 B | 3.26 M | 198.9 | 1.21 ms | 13.6 | 2595 (5 × 519) |
| `QSH-768` | 65536 B | 12.63 M | 192.7 | 4.69 ms | 14.0 | 660 (5 × 132) |
| `QSH-1024` | 32 B | 131.2 k | 4099.2 | 48.7 µs | 0.7 | 59045 (5 × 11809) |
| `QSH-1024` | 128 B | 130.7 k | 1020.9 | 48.5 µs | 2.6 | 59410 (5 × 11882) |
| `QSH-1024` | 512 B | 217.7 k | 425.2 | 80.8 µs | 6.3 | 30365 (5 × 6073) |
| `QSH-1024` | 1024 B | 305.5 k | 298.3 | 113 µs | 9.0 | 27135 (5 × 5427) |
| `QSH-1024` | 4096 B | 912.9 k | 222.9 | 339 µs | 12.1 | 9270 (5 × 1854) |
| `QSH-1024` | 8192 B | 1.69 M | 206.8 | 629 µs | 13.0 | 4870 (5 × 974) |
| `QSH-1024` | 16384 B | 3.26 M | 199.0 | 1.21 ms | 13.5 | 2615 (5 × 523) |
| `QSH-1024` | 65536 B | 12.64 M | 192.9 | 4.69 ms | 14.0 | 670 (5 × 134) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `QSH-512` | hash_32 | 13420 | 1400 KiB | 1464 KiB |
| `QSH-512` | hash_128 | 13420 | 1396 KiB | 1460 KiB |
| `QSH-512` | hash_512 | 13420 | 1400 KiB | 1464 KiB |
| `QSH-512` | hash_1024 | 13420 | 1404 KiB | 1468 KiB |
| `QSH-512` | hash_4096 | 13420 | 3440 KiB | 3504 KiB |
| `QSH-512` | hash_8192 | 13420 | 3444 KiB | 3512 KiB |
| `QSH-512` | hash_16384 | 13420 | 1416 KiB | 1492 KiB |
| `QSH-512` | hash_65536 | 13420 | 1464 KiB | 1544 KiB |
| `QSH-768` | hash_32 | 13420 | 1400 KiB | 1464 KiB |
| `QSH-768` | hash_128 | 13420 | 1400 KiB | 1464 KiB |
| `QSH-768` | hash_512 | 13420 | 1400 KiB | 1464 KiB |
| `QSH-768` | hash_1024 | 13420 | 1404 KiB | 1468 KiB |
| `QSH-768` | hash_4096 | 13420 | 1404 KiB | 1468 KiB |
| `QSH-768` | hash_8192 | 13420 | 1408 KiB | 1476 KiB |
| `QSH-768` | hash_16384 | 13420 | 3440 KiB | 3512 KiB |
| `QSH-768` | hash_65536 | 13420 | 3476 KiB | 3548 KiB |
| `QSH-1024` | hash_32 | 13404 | 1400 KiB | 1464 KiB |
| `QSH-1024` | hash_128 | 13404 | 1400 KiB | 1464 KiB |
| `QSH-1024` | hash_512 | 13404 | 1400 KiB | 1464 KiB |
| `QSH-1024` | hash_1024 | 13404 | 1404 KiB | 1468 KiB |
| `QSH-1024` | hash_4096 | 13404 | 1404 KiB | 1468 KiB |
| `QSH-1024` | hash_8192 | 13404 | 1408 KiB | 1476 KiB |
| `QSH-1024` | hash_16384 | 13404 | 1416 KiB | 1484 KiB |
| `QSH-1024` | hash_65536 | 13404 | 3480 KiB | 3552 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `QSH-512` | KAT 日志（sha256 `f2bd5effe140b5a9…`） | `kat/hash-24/QSH-512.log` |
| `QSH-512` | 计时 hash_1024 | `records/hash-24/QSH-512__hash_1024.json` |
| `QSH-512` | 计时 hash_128 | `records/hash-24/QSH-512__hash_128.json` |
| `QSH-512` | 计时 hash_16384 | `records/hash-24/QSH-512__hash_16384.json` |
| `QSH-512` | 计时 hash_32 | `records/hash-24/QSH-512__hash_32.json` |
| `QSH-512` | 计时 hash_4096 | `records/hash-24/QSH-512__hash_4096.json` |
| `QSH-512` | 计时 hash_512 | `records/hash-24/QSH-512__hash_512.json` |
| `QSH-512` | 计时 hash_65536 | `records/hash-24/QSH-512__hash_65536.json` |
| `QSH-512` | 计时 hash_8192 | `records/hash-24/QSH-512__hash_8192.json` |
| `QSH-768` | KAT 日志（sha256 `9345d9fb706dd2c2…`） | `kat/hash-24/QSH-768.log` |
| `QSH-768` | 计时 hash_1024 | `records/hash-24/QSH-768__hash_1024.json` |
| `QSH-768` | 计时 hash_128 | `records/hash-24/QSH-768__hash_128.json` |
| `QSH-768` | 计时 hash_16384 | `records/hash-24/QSH-768__hash_16384.json` |
| `QSH-768` | 计时 hash_32 | `records/hash-24/QSH-768__hash_32.json` |
| `QSH-768` | 计时 hash_4096 | `records/hash-24/QSH-768__hash_4096.json` |
| `QSH-768` | 计时 hash_512 | `records/hash-24/QSH-768__hash_512.json` |
| `QSH-768` | 计时 hash_65536 | `records/hash-24/QSH-768__hash_65536.json` |
| `QSH-768` | 计时 hash_8192 | `records/hash-24/QSH-768__hash_8192.json` |
| `QSH-1024` | KAT 日志（sha256 `d12a55414cdc4bab…`） | `kat/hash-24/QSH-1024.log` |
| `QSH-1024` | 计时 hash_1024 | `records/hash-24/QSH-1024__hash_1024.json` |
| `QSH-1024` | 计时 hash_128 | `records/hash-24/QSH-1024__hash_128.json` |
| `QSH-1024` | 计时 hash_16384 | `records/hash-24/QSH-1024__hash_16384.json` |
| `QSH-1024` | 计时 hash_32 | `records/hash-24/QSH-1024__hash_32.json` |
| `QSH-1024` | 计时 hash_4096 | `records/hash-24/QSH-1024__hash_4096.json` |
| `QSH-1024` | 计时 hash_512 | `records/hash-24/QSH-1024__hash_512.json` |
| `QSH-1024` | 计时 hash_65536 | `records/hash-24/QSH-1024__hash_65536.json` |
| `QSH-1024` | 计时 hash_8192 | `records/hash-24/QSH-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
