# hash-03 C Hash：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-03` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101540728942972928.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：C Hash
- 测量的实现版本：参考实现
- 参数集：`CHash_512`, `CHash_1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-03/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `CHash_512` | guide | PASS |
| `CHash_1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `CHash_512` | 32 B | 210.0 k | 6563.4 | 77.9 µs | 0.4 | 35375 (5 × 7075) |
| `CHash_512` | 128 B | 210.1 k | 1641.8 | 78 µs | 1.6 | 38525 (5 × 7705) |
| `CHash_512` | 512 B | 842.9 k | 1646.2 | 313 µs | 1.6 | 9690 (5 × 1938) |
| `CHash_512` | 1024 B | 1.47 M | 1440.0 | 547 µs | 1.9 | 5785 (5 × 1157) |
| `CHash_512` | 4096 B | 4.95 M | 1208.3 | 1.84 ms | 2.2 | 1720 (5 × 344) |
| `CHash_512` | 8192 B | 9.69 M | 1182.6 | 3.59 ms | 2.3 | 875 (5 × 175) |
| `CHash_512` | 16384 B | 19.06 M | 1163.6 | 7.07 ms | 2.3 | 450 (5 × 90) |
| `CHash_512` | 65536 B | 75.29 M | 1148.9 | 27.9 ms | 2.3 | 115 (5 × 23) |
| `CHash_1024` | 32 B | 209.9 k | 6560.3 | 77.9 µs | 0.4 | 36310 (5 × 7262) |
| `CHash_1024` | 128 B | 210.0 k | 1640.5 | 77.9 µs | 1.6 | 37385 (5 × 7477) |
| `CHash_1024` | 512 B | 843.0 k | 1646.4 | 313 µs | 1.6 | 9840 (5 × 1968) |
| `CHash_1024` | 1024 B | 1.48 M | 1441.1 | 548 µs | 1.9 | 5675 (5 × 1135) |
| `CHash_1024` | 4096 B | 4.95 M | 1208.6 | 1.84 ms | 2.2 | 1715 (5 × 343) |
| `CHash_1024` | 8192 B | 9.69 M | 1183.0 | 3.6 ms | 2.3 | 875 (5 × 175) |
| `CHash_1024` | 16384 B | 19.08 M | 1164.4 | 7.08 ms | 2.3 | 445 (5 × 89) |
| `CHash_1024` | 65536 B | 75.33 M | 1149.4 | 27.9 ms | 2.3 | 115 (5 × 23) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CHash_512` | hash_32 | 14484 | 1404 KiB | 1468 KiB |
| `CHash_512` | hash_128 | 14484 | 1404 KiB | 1468 KiB |
| `CHash_512` | hash_512 | 14484 | 1404 KiB | 1472 KiB |
| `CHash_512` | hash_1024 | 14484 | 1408 KiB | 1472 KiB |
| `CHash_512` | hash_4096 | 14484 | 1404 KiB | 1472 KiB |
| `CHash_512` | hash_8192 | 14484 | 1412 KiB | 1484 KiB |
| `CHash_512` | hash_16384 | 14484 | 1420 KiB | 1500 KiB |
| `CHash_512` | hash_65536 | 14484 | 1468 KiB | 1596 KiB |
| `CHash_1024` | hash_32 | 14484 | 1404 KiB | 1468 KiB |
| `CHash_1024` | hash_128 | 14484 | 1404 KiB | 1468 KiB |
| `CHash_1024` | hash_512 | 14484 | 1404 KiB | 1472 KiB |
| `CHash_1024` | hash_1024 | 14484 | 1408 KiB | 1472 KiB |
| `CHash_1024` | hash_4096 | 14484 | 1408 KiB | 1476 KiB |
| `CHash_1024` | hash_8192 | 14484 | 1412 KiB | 1484 KiB |
| `CHash_1024` | hash_16384 | 14484 | 1420 KiB | 1500 KiB |
| `CHash_1024` | hash_65536 | 14484 | 1468 KiB | 3624 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CHash_512` | KAT 日志（sha256 `71a608714d05cd9f…`） | `kat/hash-03/CHash_512.log` |
| `CHash_512` | 计时 hash_1024 | `records/hash-03/CHash_512__hash_1024.json` |
| `CHash_512` | 计时 hash_128 | `records/hash-03/CHash_512__hash_128.json` |
| `CHash_512` | 计时 hash_16384 | `records/hash-03/CHash_512__hash_16384.json` |
| `CHash_512` | 计时 hash_32 | `records/hash-03/CHash_512__hash_32.json` |
| `CHash_512` | 计时 hash_4096 | `records/hash-03/CHash_512__hash_4096.json` |
| `CHash_512` | 计时 hash_512 | `records/hash-03/CHash_512__hash_512.json` |
| `CHash_512` | 计时 hash_65536 | `records/hash-03/CHash_512__hash_65536.json` |
| `CHash_512` | 计时 hash_8192 | `records/hash-03/CHash_512__hash_8192.json` |
| `CHash_1024` | KAT 日志（sha256 `9bd96d2af2cf58f4…`） | `kat/hash-03/CHash_1024.log` |
| `CHash_1024` | 计时 hash_1024 | `records/hash-03/CHash_1024__hash_1024.json` |
| `CHash_1024` | 计时 hash_128 | `records/hash-03/CHash_1024__hash_128.json` |
| `CHash_1024` | 计时 hash_16384 | `records/hash-03/CHash_1024__hash_16384.json` |
| `CHash_1024` | 计时 hash_32 | `records/hash-03/CHash_1024__hash_32.json` |
| `CHash_1024` | 计时 hash_4096 | `records/hash-03/CHash_1024__hash_4096.json` |
| `CHash_1024` | 计时 hash_512 | `records/hash-03/CHash_1024__hash_512.json` |
| `CHash_1024` | 计时 hash_65536 | `records/hash-03/CHash_1024__hash_65536.json` |
| `CHash_1024` | 计时 hash_8192 | `records/hash-03/CHash_1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
