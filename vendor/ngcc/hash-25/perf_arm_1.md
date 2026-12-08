# hash-25 TaiChi：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `hash-25` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Submissions4/pc/content/content_2101536036577955840.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：密码杂凑算法；功能：杂凑
- 算法：TaiChi
- 测量的实现版本：参考实现
- 参数集：`TaiChi-512`, `TaiChi-768`, `TaiChi-1024`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `hash-25/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `TaiChi-512` | guide | PASS |
| `TaiChi-768` | guide | PASS |
| `TaiChi-1024` | guide | PASS |

## 4. 性能

| 实例 | 消息 | 平均周期 | 周期/字节 | 平均耗时 | MB/s | n |
|---|---|---|---|---|---|---|
| `TaiChi-512` | 32 B | 26.8 k | 836.2 | 9.93 µs | 3.2 | 100000 (5 × 20000) |
| `TaiChi-512` | 128 B | 24.7 k | 192.7 | 9.16 µs | 14.0 | 100000 (5 × 20000) |
| `TaiChi-512` | 512 B | 71.0 k | 138.6 | 26.3 µs | 19.4 | 73510 (5 × 14702) |
| `TaiChi-512` | 1024 B | 141.6 k | 138.2 | 52.5 µs | 19.5 | 54360 (5 × 10872) |
| `TaiChi-512` | 4096 B | 570.5 k | 139.3 | 212 µs | 19.3 | 14430 (5 × 2886) |
| `TaiChi-512` | 8192 B | 1.11 M | 134.9 | 410 µs | 20.0 | 7465 (5 × 1493) |
| `TaiChi-512` | 16384 B | 2.21 M | 135.1 | 821 µs | 19.9 | 3810 (5 × 762) |
| `TaiChi-512` | 65536 B | 8.76 M | 133.7 | 3.25 ms | 20.2 | 955 (5 × 191) |
| `TaiChi-768` | 32 B | 25.7 k | 804.7 | 9.56 µs | 3.3 | 100000 (5 × 20000) |
| `TaiChi-768` | 128 B | 23.9 k | 186.9 | 8.88 µs | 14.4 | 100000 (5 × 20000) |
| `TaiChi-768` | 512 B | 95.1 k | 185.8 | 35.3 µs | 14.5 | 74425 (5 × 14885) |
| `TaiChi-768` | 1024 B | 190.5 k | 186.1 | 70.7 µs | 14.5 | 39605 (5 × 7921) |
| `TaiChi-768` | 4096 B | 683.4 k | 166.8 | 254 µs | 16.2 | 12230 (5 × 2446) |
| `TaiChi-768` | 8192 B | 1.35 M | 164.8 | 501 µs | 16.4 | 6165 (5 × 1233) |
| `TaiChi-768` | 16384 B | 2.68 M | 163.6 | 995 µs | 16.5 | 3130 (5 × 626) |
| `TaiChi-768` | 65536 B | 10.74 M | 163.9 | 3.99 ms | 16.4 | 765 (5 × 153) |
| `TaiChi-1024` | 32 B | 48.4 k | 1513.9 | 18 µs | 1.8 | 100000 (5 × 20000) |
| `TaiChi-1024` | 128 B | 72.3 k | 564.6 | 26.8 µs | 4.8 | 89555 (5 × 17911) |
| `TaiChi-1024` | 512 B | 142.0 k | 277.3 | 52.8 µs | 9.7 | 52635 (5 × 10527) |
| `TaiChi-1024` | 1024 B | 261.0 k | 254.9 | 97.1 µs | 10.5 | 30675 (5 × 6135) |
| `TaiChi-1024` | 4096 B | 896.0 k | 218.8 | 333 µs | 12.3 | 9420 (5 × 1884) |
| `TaiChi-1024` | 8192 B | 1.76 M | 215.0 | 654 µs | 12.5 | 4770 (5 × 954) |
| `TaiChi-1024` | 16384 B | 3.48 M | 212.2 | 1.29 ms | 12.7 | 2335 (5 × 467) |
| `TaiChi-1024` | 65536 B | 13.83 M | 211.0 | 5.13 ms | 12.8 | 600 (5 × 120) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `TaiChi-512` | hash_32 | 12732 | 1400 KiB | 1464 KiB |
| `TaiChi-512` | hash_128 | 12732 | 1396 KiB | 1460 KiB |
| `TaiChi-512` | hash_512 | 12732 | 1400 KiB | 1468 KiB |
| `TaiChi-512` | hash_1024 | 12732 | 1404 KiB | 1468 KiB |
| `TaiChi-512` | hash_4096 | 12732 | 1404 KiB | 1472 KiB |
| `TaiChi-512` | hash_8192 | 12732 | 1408 KiB | 1480 KiB |
| `TaiChi-512` | hash_16384 | 12732 | 1416 KiB | 1496 KiB |
| `TaiChi-512` | hash_65536 | 12732 | 1464 KiB | 1592 KiB |
| `TaiChi-768` | hash_32 | 12732 | 1400 KiB | 1464 KiB |
| `TaiChi-768` | hash_128 | 12732 | 1400 KiB | 1464 KiB |
| `TaiChi-768` | hash_512 | 12732 | 1396 KiB | 1464 KiB |
| `TaiChi-768` | hash_1024 | 12732 | 1404 KiB | 1468 KiB |
| `TaiChi-768` | hash_4096 | 12732 | 1400 KiB | 1468 KiB |
| `TaiChi-768` | hash_8192 | 12732 | 1408 KiB | 1480 KiB |
| `TaiChi-768` | hash_16384 | 12732 | 3452 KiB | 3516 KiB |
| `TaiChi-768` | hash_65536 | 12732 | 3484 KiB | 3612 KiB |
| `TaiChi-1024` | hash_32 | 12764 | 1400 KiB | 5992 KiB |
| `TaiChi-1024` | hash_128 | 12764 | 1400 KiB | 7584 KiB |
| `TaiChi-1024` | hash_512 | 12764 | 1396 KiB | 8896 KiB |
| `TaiChi-1024` | hash_1024 | 12764 | 1404 KiB | 10032 KiB |
| `TaiChi-1024` | hash_4096 | 12764 | 1404 KiB | 10852 KiB |
| `TaiChi-1024` | hash_8192 | 12764 | 1408 KiB | 11164 KiB |
| `TaiChi-1024` | hash_16384 | 12764 | 1416 KiB | 10792 KiB |
| `TaiChi-1024` | hash_65536 | 12764 | 1464 KiB | 11380 KiB |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `TaiChi-512` | KAT 日志（sha256 `2bc8a362ec8802a4…`） | `kat/hash-25/TaiChi-512.log` |
| `TaiChi-512` | 计时 hash_1024 | `records/hash-25/TaiChi-512__hash_1024.json` |
| `TaiChi-512` | 计时 hash_128 | `records/hash-25/TaiChi-512__hash_128.json` |
| `TaiChi-512` | 计时 hash_16384 | `records/hash-25/TaiChi-512__hash_16384.json` |
| `TaiChi-512` | 计时 hash_32 | `records/hash-25/TaiChi-512__hash_32.json` |
| `TaiChi-512` | 计时 hash_4096 | `records/hash-25/TaiChi-512__hash_4096.json` |
| `TaiChi-512` | 计时 hash_512 | `records/hash-25/TaiChi-512__hash_512.json` |
| `TaiChi-512` | 计时 hash_65536 | `records/hash-25/TaiChi-512__hash_65536.json` |
| `TaiChi-512` | 计时 hash_8192 | `records/hash-25/TaiChi-512__hash_8192.json` |
| `TaiChi-768` | KAT 日志（sha256 `cbb02706e49c8446…`） | `kat/hash-25/TaiChi-768.log` |
| `TaiChi-768` | 计时 hash_1024 | `records/hash-25/TaiChi-768__hash_1024.json` |
| `TaiChi-768` | 计时 hash_128 | `records/hash-25/TaiChi-768__hash_128.json` |
| `TaiChi-768` | 计时 hash_16384 | `records/hash-25/TaiChi-768__hash_16384.json` |
| `TaiChi-768` | 计时 hash_32 | `records/hash-25/TaiChi-768__hash_32.json` |
| `TaiChi-768` | 计时 hash_4096 | `records/hash-25/TaiChi-768__hash_4096.json` |
| `TaiChi-768` | 计时 hash_512 | `records/hash-25/TaiChi-768__hash_512.json` |
| `TaiChi-768` | 计时 hash_65536 | `records/hash-25/TaiChi-768__hash_65536.json` |
| `TaiChi-768` | 计时 hash_8192 | `records/hash-25/TaiChi-768__hash_8192.json` |
| `TaiChi-1024` | KAT 日志（sha256 `dda0cfc32011b722…`） | `kat/hash-25/TaiChi-1024.log` |
| `TaiChi-1024` | 计时 hash_1024 | `records/hash-25/TaiChi-1024__hash_1024.json` |
| `TaiChi-1024` | 计时 hash_128 | `records/hash-25/TaiChi-1024__hash_128.json` |
| `TaiChi-1024` | 计时 hash_16384 | `records/hash-25/TaiChi-1024__hash_16384.json` |
| `TaiChi-1024` | 计时 hash_32 | `records/hash-25/TaiChi-1024__hash_32.json` |
| `TaiChi-1024` | 计时 hash_4096 | `records/hash-25/TaiChi-1024__hash_4096.json` |
| `TaiChi-1024` | 计时 hash_512 | `records/hash-25/TaiChi-1024__hash_512.json` |
| `TaiChi-1024` | 计时 hash_65536 | `records/hash-25/TaiChi-1024__hash_65536.json` |
| `TaiChi-1024` | 计时 hash_8192 | `records/hash-25/TaiChi-1024__hash_8192.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
