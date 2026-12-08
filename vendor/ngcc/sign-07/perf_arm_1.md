# sign-07 CS：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-07` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077046792192.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：CS
- 测量的实现版本：参考实现
- 参数集：`CS-128`, `CS-256`, `CS-512`

## 2. 测评环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 时钟 | 固定 2.71 GHz（调频策略为 performance，最低频率 = 最高频率），关闭加速，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 测量开始 / 结束时间（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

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
| `CS-128` | 密钥生成 | 487.3 k | 181 µs | 5.53e+03 | 181 µs | 15580 (5 × 3116) |
| `CS-128` | 签名 | 3.72 M | 1.38 ms | 724 | 1.37 ms | 3135 (5 × 627) |
| `CS-128` | 验签 | 522.9 k | 194 µs | 5.15e+03 | 194 µs | 15660 (5 × 3132) |
| `CS-256` | 密钥生成 | 797.0 k | 296 µs | 3.38e+03 | 296 µs | 9985 (5 × 1997) |
| `CS-256` | 签名 | 10.86 M | 4.03 ms | 248 | 4.03 ms | 570 (5 × 114) |
| `CS-256` | 验签 | 997.6 k | 370 µs | 2.7e+03 | 368 µs | 8320 (5 × 1664) |
| `CS-512` | 密钥生成 | 2.60 M | 964 µs | 1.04e+03 | 964 µs | 3135 (5 × 627) |
| `CS-512` | 签名 | 41.58 M | 15.4 ms | 64.8 | 15.4 ms | 210 (5 × 42) |
| `CS-512` | 验签 | 3.29 M | 1.22 ms | 819 | 1.22 ms | 2595 (5 × 519) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CS-128` | 密钥生成 | 93472 | 1460 KiB | 1552 KiB |
| `CS-128` | 签名 | 93472 | 1488 KiB | 1608 KiB |
| `CS-128` | 验签 | 93472 | 1540 KiB | 1604 KiB |
| `CS-256` | 密钥生成 | 125496 | 1464 KiB | 1580 KiB |
| `CS-256` | 签名 | 125496 | 1516 KiB | 1704 KiB |
| `CS-256` | 验签 | 125496 | 1632 KiB | 1696 KiB |
| `CS-512` | 密钥生成 | 255668 | 1472 KiB | 1660 KiB |
| `CS-512` | 签名 | 255668 | 1592 KiB | 1952 KiB |
| `CS-512` | 验签 | 255668 | 1888 KiB | 1952 KiB |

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
| `CS-128` | 密钥生成 | 4.7% | 61% | drng 16, pseudoXOF 2 |
| `CS-128` | 签名 | 62% | 14% | drng 75.6, pseudoXOF 16.5 |
| `CS-128` | 验签 | 6.9% | 62% | drng 33, pseudoXOF 3 |
| `CS-256` | 密钥生成 | 10% | 63% | drng 16, pseudoXOF 2 |
| `CS-256` | 签名 | 57% | 10% | drng 155, pseudoXOF 18 |
| `CS-256` | 验签 | 12% | 63% | drng 54, pseudoXOF 3 |
| `CS-512` | 密钥生成 | 15% | 60% | drng 42.1, pseudoXOF 2 |
| `CS-512` | 签名 | 69% | 7.0% | drng 410, pseudoXOF 31.2 |
| `CS-512` | 验签 | 16% | 62% | drng 171, pseudoXOF 3 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CS-128` | KAT 日志（sha256 `9934c932cc4177eb…`） | `kat/sign-07/CS-128.log` |
| `CS-128` | 密钥生成计时 | `records/sign-07/CS-128__keygen.json` |
| `CS-128` | 签名计时 | `records/sign-07/CS-128__sign.json` |
| `CS-128` | 验签计时 | `records/sign-07/CS-128__verify.json` |
| `CS-128` | 密钥生成哈希剖析 | `profile/sign-07/CS-128__keygen.json` |
| `CS-128` | 签名哈希剖析 | `profile/sign-07/CS-128__sign.json` |
| `CS-128` | 验签哈希剖析 | `profile/sign-07/CS-128__verify.json` |
| `CS-256` | KAT 日志（sha256 `b3e4e6d6b9227c58…`） | `kat/sign-07/CS-256.log` |
| `CS-256` | 密钥生成计时 | `records/sign-07/CS-256__keygen.json` |
| `CS-256` | 签名计时 | `records/sign-07/CS-256__sign.json` |
| `CS-256` | 验签计时 | `records/sign-07/CS-256__verify.json` |
| `CS-256` | 密钥生成哈希剖析 | `profile/sign-07/CS-256__keygen.json` |
| `CS-256` | 签名哈希剖析 | `profile/sign-07/CS-256__sign.json` |
| `CS-256` | 验签哈希剖析 | `profile/sign-07/CS-256__verify.json` |
| `CS-512` | KAT 日志（sha256 `1f4ecd9cebbd2cc4…`） | `kat/sign-07/CS-512.log` |
| `CS-512` | 密钥生成计时 | `records/sign-07/CS-512__keygen.json` |
| `CS-512` | 签名计时 | `records/sign-07/CS-512__sign.json` |
| `CS-512` | 验签计时 | `records/sign-07/CS-512__verify.json` |
| `CS-512` | 密钥生成哈希剖析 | `profile/sign-07/CS-512__keygen.json` |
| `CS-512` | 签名哈希剖析 | `profile/sign-07/CS-512__sign.json` |
| `CS-512` | 验签哈希剖析 | `profile/sign-07/CS-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
