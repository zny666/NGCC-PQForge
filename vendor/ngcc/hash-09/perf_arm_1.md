# hash-09 Eijen Hash Function：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-09` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101539361927024640.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：Eijen Hash Function
- 测量的实现版本：参考实现
- 参数集：`Eijen-256`, `Eijen-384`, `Eijen-512`, `Eijen-768`, `Eijen-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-09/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `Eijen-256` | guide | PASS |
| `Eijen-384` | guide | PASS |
| `Eijen-512` | guide | PASS |
| `Eijen-768` | guide | PASS |
| `Eijen-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `Eijen-256` | 32 B | 1419 | 44.3 | 529 ns | 60.5 | 100000 (5 × 20000) |
| `Eijen-256` | 128 B | 1432 | 11.2 | 533 ns | 240.0 | 100000 (5 × 20000) |
| `Eijen-256` | 512 B | 4155 | 8.1 | 1.54 µs | 331.6 | 100000 (5 × 20000) |
| `Eijen-256` | 1024 B | 6864 | 6.7 | 2.55 µs | 401.6 | 100000 (5 × 20000) |
| `Eijen-256` | 4096 B | 25.8 k | 6.3 | 9.59 µs | 427.2 | 100000 (5 × 20000) |
| `Eijen-256` | 8192 B | 51.6 k | 6.3 | 19.2 µs | 427.6 | 100000 (5 × 20000) |
| `Eijen-256` | 16384 B | 103.1 k | 6.3 | 38.3 µs | 428.2 | 79605 (5 × 15921) |
| `Eijen-256` | 65536 B | 412.0 k | 6.3 | 153 µs | 428.6 | 20490 (5 × 4098) |
| `Eijen-384` | 32 B | 1422 | 44.5 | 529 ns | 60.5 | 100000 (5 × 20000) |
| `Eijen-384` | 128 B | 1439 | 11.2 | 535 ns | 239.3 | 100000 (5 × 20000) |
| `Eijen-384` | 512 B | 4167 | 8.1 | 1.55 µs | 330.8 | 100000 (5 × 20000) |
| `Eijen-384` | 1024 B | 8221 | 8.0 | 3.05 µs | 335.5 | 100000 (5 × 20000) |
| `Eijen-384` | 4096 B | 28.6 k | 7.0 | 10.6 µs | 386.6 | 100000 (5 × 20000) |
| `Eijen-384` | 8192 B | 55.7 k | 6.8 | 20.7 µs | 396.6 | 100000 (5 × 20000) |
| `Eijen-384` | 16384 B | 111.3 k | 6.8 | 41.3 µs | 396.7 | 72840 (5 × 14568) |
| `Eijen-384` | 65536 B | 444.7 k | 6.8 | 165 µs | 397.1 | 19005 (5 × 3801) |
| `Eijen-512` | 32 B | 1424 | 44.5 | 530 ns | 60.4 | 100000 (5 × 20000) |
| `Eijen-512` | 128 B | 1420 | 11.1 | 529 ns | 242.1 | 100000 (5 × 20000) |
| `Eijen-512` | 512 B | 4162 | 8.1 | 1.55 µs | 331.0 | 100000 (5 × 20000) |
| `Eijen-512` | 1024 B | 8234 | 8.0 | 3.06 µs | 335.0 | 100000 (5 × 20000) |
| `Eijen-512` | 4096 B | 31.3 k | 7.6 | 11.6 µs | 352.7 | 100000 (5 × 20000) |
| `Eijen-512` | 8192 B | 61.1 k | 7.5 | 22.7 µs | 361.1 | 100000 (5 × 20000) |
| `Eijen-512` | 16384 B | 122.2 k | 7.5 | 45.3 µs | 361.3 | 67045 (5 × 13409) |
| `Eijen-512` | 65536 B | 484.4 k | 7.4 | 180 µs | 364.6 | 17490 (5 × 3498) |
| `Eijen-768` | 32 B | 1431 | 44.7 | 533 ns | 60.0 | 100000 (5 × 20000) |
| `Eijen-768` | 128 B | 1427 | 11.1 | 531 ns | 241.1 | 100000 (5 × 20000) |
| `Eijen-768` | 512 B | 5538 | 10.8 | 2.06 µs | 248.8 | 100000 (5 × 20000) |
| `Eijen-768` | 1024 B | 9623 | 9.4 | 3.57 µs | 286.5 | 100000 (5 × 20000) |
| `Eijen-768` | 4096 B | 36.8 k | 9.0 | 13.7 µs | 299.6 | 100000 (5 × 20000) |
| `Eijen-768` | 8192 B | 73.6 k | 9.0 | 27.4 µs | 299.5 | 100000 (5 × 20000) |
| `Eijen-768` | 16384 B | 147.0 k | 9.0 | 54.6 µs | 300.3 | 56210 (5 × 11242) |
| `Eijen-768` | 65536 B | 587.8 k | 9.0 | 218 µs | 300.4 | 14405 (5 × 2881) |
| `Eijen-1024` | 32 B | 1433 | 44.8 | 533 ns | 60.0 | 100000 (5 × 20000) |
| `Eijen-1024` | 128 B | 2815 | 22.0 | 1.05 µs | 122.3 | 100000 (5 × 20000) |
| `Eijen-1024` | 512 B | 6907 | 13.5 | 2.56 µs | 199.7 | 100000 (5 × 20000) |
| `Eijen-1024` | 1024 B | 12.4 k | 12.1 | 4.59 µs | 223.2 | 100000 (5 × 20000) |
| `Eijen-1024` | 4096 B | 47.8 k | 11.7 | 17.7 µs | 231.1 | 100000 (5 × 20000) |
| `Eijen-1024` | 8192 B | 94.1 k | 11.5 | 34.9 µs | 234.6 | 86175 (5 × 17235) |
| `Eijen-1024` | 16384 B | 186.7 k | 11.4 | 69.3 µs | 236.5 | 44695 (5 × 8939) |
| `Eijen-1024` | 65536 B | 745.3 k | 11.4 | 277 µs | 237.0 | 11380 (5 × 2276) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Eijen-256` | hash_32 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-256` | hash_128 | 12440 | 1396 KiB | 1460 KiB |
| `Eijen-256` | hash_512 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-256` | hash_1024 | 12440 | 1404 KiB | 1468 KiB |
| `Eijen-256` | hash_4096 | 12440 | 1404 KiB | 1468 KiB |
| `Eijen-256` | hash_8192 | 12440 | 1408 KiB | 1472 KiB |
| `Eijen-256` | hash_16384 | 12440 | 1416 KiB | 1480 KiB |
| `Eijen-256` | hash_65536 | 12440 | 1464 KiB | 1528 KiB |
| `Eijen-384` | hash_32 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-384` | hash_128 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-384` | hash_512 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-384` | hash_1024 | 12440 | 1404 KiB | 1468 KiB |
| `Eijen-384` | hash_4096 | 12440 | 1404 KiB | 1468 KiB |
| `Eijen-384` | hash_8192 | 12440 | 1408 KiB | 1472 KiB |
| `Eijen-384` | hash_16384 | 12440 | 1416 KiB | 1480 KiB |
| `Eijen-384` | hash_65536 | 12440 | 1464 KiB | 1528 KiB |
| `Eijen-512` | hash_32 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-512` | hash_128 | 12440 | 3444 KiB | 3508 KiB |
| `Eijen-512` | hash_512 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-512` | hash_1024 | 12440 | 1404 KiB | 1468 KiB |
| `Eijen-512` | hash_4096 | 12440 | 1404 KiB | 1468 KiB |
| `Eijen-512` | hash_8192 | 12440 | 1408 KiB | 1472 KiB |
| `Eijen-512` | hash_16384 | 12440 | 1416 KiB | 1480 KiB |
| `Eijen-512` | hash_65536 | 12440 | 1464 KiB | 1528 KiB |
| `Eijen-768` | hash_32 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-768` | hash_128 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-768` | hash_512 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-768` | hash_1024 | 12440 | 1404 KiB | 1468 KiB |
| `Eijen-768` | hash_4096 | 12440 | 3432 KiB | 3496 KiB |
| `Eijen-768` | hash_8192 | 12440 | 1408 KiB | 1472 KiB |
| `Eijen-768` | hash_16384 | 12440 | 3452 KiB | 3516 KiB |
| `Eijen-768` | hash_65536 | 12440 | 1464 KiB | 1528 KiB |
| `Eijen-1024` | hash_32 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-1024` | hash_128 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-1024` | hash_512 | 12440 | 1400 KiB | 1464 KiB |
| `Eijen-1024` | hash_1024 | 12440 | 1404 KiB | 1468 KiB |
| `Eijen-1024` | hash_4096 | 12440 | 1404 KiB | 1468 KiB |
| `Eijen-1024` | hash_8192 | 12440 | 1408 KiB | 1472 KiB |
| `Eijen-1024` | hash_16384 | 12440 | 1416 KiB | 1480 KiB |
| `Eijen-1024` | hash_65536 | 12440 | 1460 KiB | 1524 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Eijen-256` | KAT 日志（sha256 `75fd74e5b83ee9bd…`） | `kat/hash-09/Eijen-256.log` |
| `Eijen-256` | 计时 hash_1024 | `records/hash-09/Eijen-256__hash_1024.json` |
| `Eijen-256` | 计时 hash_128 | `records/hash-09/Eijen-256__hash_128.json` |
| `Eijen-256` | 计时 hash_16384 | `records/hash-09/Eijen-256__hash_16384.json` |
| `Eijen-256` | 计时 hash_32 | `records/hash-09/Eijen-256__hash_32.json` |
| `Eijen-256` | 计时 hash_4096 | `records/hash-09/Eijen-256__hash_4096.json` |
| `Eijen-256` | 计时 hash_512 | `records/hash-09/Eijen-256__hash_512.json` |
| `Eijen-256` | 计时 hash_65536 | `records/hash-09/Eijen-256__hash_65536.json` |
| `Eijen-256` | 计时 hash_8192 | `records/hash-09/Eijen-256__hash_8192.json` |
| `Eijen-384` | KAT 日志（sha256 `a4c96dfa6b2b5786…`） | `kat/hash-09/Eijen-384.log` |
| `Eijen-384` | 计时 hash_1024 | `records/hash-09/Eijen-384__hash_1024.json` |
| `Eijen-384` | 计时 hash_128 | `records/hash-09/Eijen-384__hash_128.json` |
| `Eijen-384` | 计时 hash_16384 | `records/hash-09/Eijen-384__hash_16384.json` |
| `Eijen-384` | 计时 hash_32 | `records/hash-09/Eijen-384__hash_32.json` |
| `Eijen-384` | 计时 hash_4096 | `records/hash-09/Eijen-384__hash_4096.json` |
| `Eijen-384` | 计时 hash_512 | `records/hash-09/Eijen-384__hash_512.json` |
| `Eijen-384` | 计时 hash_65536 | `records/hash-09/Eijen-384__hash_65536.json` |
| `Eijen-384` | 计时 hash_8192 | `records/hash-09/Eijen-384__hash_8192.json` |
| `Eijen-512` | KAT 日志（sha256 `b2861bb7b8a4d8cc…`） | `kat/hash-09/Eijen-512.log` |
| `Eijen-512` | 计时 hash_1024 | `records/hash-09/Eijen-512__hash_1024.json` |
| `Eijen-512` | 计时 hash_128 | `records/hash-09/Eijen-512__hash_128.json` |
| `Eijen-512` | 计时 hash_16384 | `records/hash-09/Eijen-512__hash_16384.json` |
| `Eijen-512` | 计时 hash_32 | `records/hash-09/Eijen-512__hash_32.json` |
| `Eijen-512` | 计时 hash_4096 | `records/hash-09/Eijen-512__hash_4096.json` |
| `Eijen-512` | 计时 hash_512 | `records/hash-09/Eijen-512__hash_512.json` |
| `Eijen-512` | 计时 hash_65536 | `records/hash-09/Eijen-512__hash_65536.json` |
| `Eijen-512` | 计时 hash_8192 | `records/hash-09/Eijen-512__hash_8192.json` |
| `Eijen-768` | KAT 日志（sha256 `17bca75b514aed08…`） | `kat/hash-09/Eijen-768.log` |
| `Eijen-768` | 计时 hash_1024 | `records/hash-09/Eijen-768__hash_1024.json` |
| `Eijen-768` | 计时 hash_128 | `records/hash-09/Eijen-768__hash_128.json` |
| `Eijen-768` | 计时 hash_16384 | `records/hash-09/Eijen-768__hash_16384.json` |
| `Eijen-768` | 计时 hash_32 | `records/hash-09/Eijen-768__hash_32.json` |
| `Eijen-768` | 计时 hash_4096 | `records/hash-09/Eijen-768__hash_4096.json` |
| `Eijen-768` | 计时 hash_512 | `records/hash-09/Eijen-768__hash_512.json` |
| `Eijen-768` | 计时 hash_65536 | `records/hash-09/Eijen-768__hash_65536.json` |
| `Eijen-768` | 计时 hash_8192 | `records/hash-09/Eijen-768__hash_8192.json` |
| `Eijen-1024` | KAT 日志（sha256 `0bb0da6e7c0ebded…`） | `kat/hash-09/Eijen-1024.log` |
| `Eijen-1024` | 计时 hash_1024 | `records/hash-09/Eijen-1024__hash_1024.json` |
| `Eijen-1024` | 计时 hash_128 | `records/hash-09/Eijen-1024__hash_128.json` |
| `Eijen-1024` | 计时 hash_16384 | `records/hash-09/Eijen-1024__hash_16384.json` |
| `Eijen-1024` | 计时 hash_32 | `records/hash-09/Eijen-1024__hash_32.json` |
| `Eijen-1024` | 计时 hash_4096 | `records/hash-09/Eijen-1024__hash_4096.json` |
| `Eijen-1024` | 计时 hash_512 | `records/hash-09/Eijen-1024__hash_512.json` |
| `Eijen-1024` | 计时 hash_65536 | `records/hash-09/Eijen-1024__hash_65536.json` |
| `Eijen-1024` | 计时 hash_8192 | `records/hash-09/Eijen-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
