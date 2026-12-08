# sign-07 CS：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-07` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077046792192.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：CS
- 测量的实现版本：参考实现
- 参数集：`CS-128`, `CS-256`, `CS-512`

## 2. 测评环境

| 项目 | 值 |
|---|---|
| 处理器 | 第 12 代 Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 时钟 | 最高 2.10 GHz，调频策略为 performance，关闭睿频和 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 测量开始 / 结束时间（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

## 3. 功能测试（KAT）

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-07/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `CS-128` | 指南配置 | 通过 |
| `CS-256` | 指南配置 | 通过 |
| `CS-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `CS-128` | 密钥生成 | 546.7 k | 261 µs | 3.83e+03 | 261 µs | 17560 (5 × 3512) |
| `CS-128` | 签名 | 4.42 M | 2.11 ms | 474 | 2.11 ms | 3660 (5 × 732) |
| `CS-128` | 验签 | 593.9 k | 284 µs | 3.52e+03 | 284 µs | 16885 (5 × 3377) |
| `CS-256` | 密钥生成 | 896.1 k | 428 µs | 2.34e+03 | 428 µs | 10830 (5 × 2166) |
| `CS-256` | 签名 | 13.25 M | 6.33 ms | 158 | 6.33 ms | 745 (5 × 149) |
| `CS-256` | 验签 | 1.13 M | 538 µs | 1.86e+03 | 538 µs | 9090 (5 × 1818) |
| `CS-512` | 密钥生成 | 2.88 M | 1.37 ms | 728 | 1.37 ms | 3485 (5 × 697) |
| `CS-512` | 签名 | 52.45 M | 25.1 ms | 39.9 | 25.1 ms | 125 (5 × 25) |
| `CS-512` | 验签 | 3.62 M | 1.73 ms | 578 | 1.73 ms | 2850 (5 × 570) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CS-128` | 密钥生成 | 99733 | 1744 KiB | 1896 KiB |
| `CS-128` | 签名 | 99733 | 1800 KiB | 1892 KiB |
| `CS-128` | 验签 | 99733 | 1816 KiB | 1900 KiB |
| `CS-256` | 密钥生成 | 131581 | 1764 KiB | 1908 KiB |
| `CS-256` | 签名 | 131581 | 1820 KiB | 2024 KiB |
| `CS-256` | 验签 | 131581 | 1928 KiB | 2004 KiB |
| `CS-512` | 密钥生成 | 261549 | 1784 KiB | 1992 KiB |
| `CS-512` | 签名 | 261549 | 1892 KiB | 2272 KiB |
| `CS-512` | 验签 | 261549 | 2152 KiB | 2268 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `CS-128` | 976 | 1888 | 1548 |
| `CS-256` | 1760 | 3968 | 3164 |
| `CS-512` | 4288 | 7808 | 5975 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `CS-128` | 密钥生成 | 4.7% | 58% | drng 16, pseudoXOF 2 |
| `CS-128` | 签名 | 56% | 12% | drng 75.3, pseudoXOF 16.4 |
| `CS-128` | 验签 | 6.3% | 58% | drng 33, pseudoXOF 3 |
| `CS-256` | 密钥生成 | 10% | 60% | drng 16, pseudoXOF 2 |
| `CS-256` | 签名 | 49% | 8.4% | drng 154, pseudoXOF 17.7 |
| `CS-256` | 验签 | 11% | 59% | drng 54, pseudoXOF 3 |
| `CS-512` | 密钥生成 | 14% | 58% | drng 42.1, pseudoXOF 2 |
| `CS-512` | 签名 | 62% | 6.3% | drng 430, pseudoXOF 32.7 |
| `CS-512` | 验签 | 16% | 60% | drng 171, pseudoXOF 3 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CS-128` | KAT 日志（sha256 `d54361d3e5dd46ad…`） | `kat/sign-07/CS-128.log` |
| `CS-128` | 密钥生成计时 | `records/sign-07/CS-128__keygen.json` |
| `CS-128` | 签名计时 | `records/sign-07/CS-128__sign.json` |
| `CS-128` | 验签计时 | `records/sign-07/CS-128__verify.json` |
| `CS-128` | 密钥生成哈希剖析 | `profile/sign-07/CS-128__keygen.json` |
| `CS-128` | 签名哈希剖析 | `profile/sign-07/CS-128__sign.json` |
| `CS-128` | 验签哈希剖析 | `profile/sign-07/CS-128__verify.json` |
| `CS-256` | KAT 日志（sha256 `a41ece74a4dc846c…`） | `kat/sign-07/CS-256.log` |
| `CS-256` | 密钥生成计时 | `records/sign-07/CS-256__keygen.json` |
| `CS-256` | 签名计时 | `records/sign-07/CS-256__sign.json` |
| `CS-256` | 验签计时 | `records/sign-07/CS-256__verify.json` |
| `CS-256` | 密钥生成哈希剖析 | `profile/sign-07/CS-256__keygen.json` |
| `CS-256` | 签名哈希剖析 | `profile/sign-07/CS-256__sign.json` |
| `CS-256` | 验签哈希剖析 | `profile/sign-07/CS-256__verify.json` |
| `CS-512` | KAT 日志（sha256 `9d01f80e3bb7c8fd…`） | `kat/sign-07/CS-512.log` |
| `CS-512` | 密钥生成计时 | `records/sign-07/CS-512__keygen.json` |
| `CS-512` | 签名计时 | `records/sign-07/CS-512__sign.json` |
| `CS-512` | 验签计时 | `records/sign-07/CS-512__verify.json` |
| `CS-512` | 密钥生成哈希剖析 | `profile/sign-07/CS-512__keygen.json` |
| `CS-512` | 签名哈希剖析 | `profile/sign-07/CS-512__sign.json` |
| `CS-512` | 验签哈希剖析 | `profile/sign-07/CS-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
