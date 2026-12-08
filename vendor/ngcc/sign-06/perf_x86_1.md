# sign-06 COMPASS-SIG：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-06` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561076912574464.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：COMPASS-SIG
- 测量的实现版本：参考实现
- 参数集：`COMPASS-SIG-128`, `COMPASS-SIG-256`, `COMPASS-SIG-384`, `COMPASS-SIG-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-06/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `COMPASS-SIG-128` | 指南配置 | 通过 |
| `COMPASS-SIG-256` | 指南配置 | 通过 |
| `COMPASS-SIG-384` | 指南配置 | 通过 |
| `COMPASS-SIG-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `COMPASS-SIG-128` | 密钥生成 | 1.41 M | 681 µs | 1.47e+03 | 681 µs | 7015 (5 × 1403) |
| `COMPASS-SIG-128` | 签名 | 1.81 M | 876 µs | 1.14e+03 | 875 µs | 5580 (5 × 1116) |
| `COMPASS-SIG-128` | 验签 | 1.37 M | 663 µs | 1.51e+03 | 663 µs | 7435 (5 × 1487) |
| `COMPASS-SIG-256` | 密钥生成 | 5.22 M | 2.53 ms | 395 | 2.53 ms | 1940 (5 × 388) |
| `COMPASS-SIG-256` | 签名 | 6.81 M | 3.3 ms | 303 | 3.29 ms | 1510 (5 × 302) |
| `COMPASS-SIG-256` | 验签 | 5.10 M | 2.47 ms | 404 | 2.47 ms | 2020 (5 × 404) |
| `COMPASS-SIG-384` | 密钥生成 | 3.87 M | 1.87 ms | 535 | 1.87 ms | 2585 (5 × 517) |
| `COMPASS-SIG-384` | 签名 | 5.58 M | 2.7 ms | 371 | 2.7 ms | 1800 (5 × 360) |
| `COMPASS-SIG-384` | 验签 | 3.51 M | 1.7 ms | 589 | 1.7 ms | 2930 (5 × 586) |
| `COMPASS-SIG-512` | 密钥生成 | 5.97 M | 2.89 ms | 346 | 2.89 ms | 1670 (5 × 334) |
| `COMPASS-SIG-512` | 签名 | 8.24 M | 3.98 ms | 251 | 3.98 ms | 1255 (5 × 251) |
| `COMPASS-SIG-512` | 验签 | 5.54 M | 2.68 ms | 373 | 2.68 ms | 1860 (5 × 372) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `COMPASS-SIG-128` | 密钥生成 | 35945 | 1704 KiB | 37500 KiB |
| `COMPASS-SIG-128` | 签名 | 35945 | 1756 KiB | 34132 KiB |
| `COMPASS-SIG-128` | 验签 | 35945 | 1840 KiB | 38644 KiB |
| `COMPASS-SIG-256` | 密钥生成 | 36097 | 1720 KiB | 41440 KiB |
| `COMPASS-SIG-256` | 签名 | 36097 | 1896 KiB | 36820 KiB |
| `COMPASS-SIG-256` | 验签 | 36097 | 2104 KiB | 42576 KiB |
| `COMPASS-SIG-384` | 密钥生成 | 37929 | 1736 KiB | 35068 KiB |
| `COMPASS-SIG-384` | 签名 | 37929 | 1908 KiB | 29744 KiB |
| `COMPASS-SIG-384` | 验签 | 37929 | 2096 KiB | 38084 KiB |
| `COMPASS-SIG-512` | 密钥生成 | 37353 | 1732 KiB | 36684 KiB |
| `COMPASS-SIG-512` | 签名 | 37353 | 2012 KiB | 32400 KiB |
| `COMPASS-SIG-512` | 验签 | 37353 | 2284 KiB | 39600 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `COMPASS-SIG-128` | 1664 | 960 | 2080 |
| `COMPASS-SIG-256` | 3616 | 2144 | 4080 |
| `COMPASS-SIG-384` | 5792 | 3136 | 7344 |
| `COMPASS-SIG-512` | 7648 | 4608 | 9024 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；名为 `shake*` 的函数是 pseudoXOF 的兼容包装。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `COMPASS-SIG-128` | 密钥生成 | 93% | 0.3% | drng 1, pseudoXOF 24 |
| `COMPASS-SIG-128` | 签名 | 88% | 0.0% | pseudoXOF 20 |
| `COMPASS-SIG-128` | 验签 | 93% | 0.0% | pseudoXOF 19 |
| `COMPASS-SIG-256` | 密钥生成 | 95% | 0.1% | drng 1, pseudoXOF 72 |
| `COMPASS-SIG-256` | 签名 | 89% | 0.0% | pseudoXOF 69 |
| `COMPASS-SIG-256` | 验签 | 95% | 0.0% | pseudoXOF 60 |
| `COMPASS-SIG-384` | 密钥生成 | 90% | 0.1% | drng 1, pseudoXOF 65 |
| `COMPASS-SIG-384` | 签名 | 77% | 0.0% | pseudoXOF 134 |
| `COMPASS-SIG-384` | 验签 | 88% | 0.0% | pseudoXOF 46 |
| `COMPASS-SIG-512` | 密钥生成 | 91% | 0.1% | drng 1, pseudoXOF 94 |
| `COMPASS-SIG-512` | 签名 | 79% | 0.0% | pseudoXOF 225 |
| `COMPASS-SIG-512` | 验签 | 90% | 0.0% | pseudoXOF 69 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `COMPASS-SIG-128` | KAT 日志（sha256 `1df83a242cadc1fa…`） | `kat/sign-06/COMPASS-SIG-128.log` |
| `COMPASS-SIG-128` | 密钥生成计时 | `records/sign-06/COMPASS-SIG-128__keygen.json` |
| `COMPASS-SIG-128` | 签名计时 | `records/sign-06/COMPASS-SIG-128__sign.json` |
| `COMPASS-SIG-128` | 验签计时 | `records/sign-06/COMPASS-SIG-128__verify.json` |
| `COMPASS-SIG-128` | 密钥生成哈希剖析 | `profile/sign-06/COMPASS-SIG-128__keygen.json` |
| `COMPASS-SIG-128` | 签名哈希剖析 | `profile/sign-06/COMPASS-SIG-128__sign.json` |
| `COMPASS-SIG-128` | 验签哈希剖析 | `profile/sign-06/COMPASS-SIG-128__verify.json` |
| `COMPASS-SIG-256` | KAT 日志（sha256 `9aaa6083b36535c9…`） | `kat/sign-06/COMPASS-SIG-256.log` |
| `COMPASS-SIG-256` | 密钥生成计时 | `records/sign-06/COMPASS-SIG-256__keygen.json` |
| `COMPASS-SIG-256` | 签名计时 | `records/sign-06/COMPASS-SIG-256__sign.json` |
| `COMPASS-SIG-256` | 验签计时 | `records/sign-06/COMPASS-SIG-256__verify.json` |
| `COMPASS-SIG-256` | 密钥生成哈希剖析 | `profile/sign-06/COMPASS-SIG-256__keygen.json` |
| `COMPASS-SIG-256` | 签名哈希剖析 | `profile/sign-06/COMPASS-SIG-256__sign.json` |
| `COMPASS-SIG-256` | 验签哈希剖析 | `profile/sign-06/COMPASS-SIG-256__verify.json` |
| `COMPASS-SIG-384` | KAT 日志（sha256 `67fe953b09a0e02b…`） | `kat/sign-06/COMPASS-SIG-384.log` |
| `COMPASS-SIG-384` | 密钥生成计时 | `records/sign-06/COMPASS-SIG-384__keygen.json` |
| `COMPASS-SIG-384` | 签名计时 | `records/sign-06/COMPASS-SIG-384__sign.json` |
| `COMPASS-SIG-384` | 验签计时 | `records/sign-06/COMPASS-SIG-384__verify.json` |
| `COMPASS-SIG-384` | 密钥生成哈希剖析 | `profile/sign-06/COMPASS-SIG-384__keygen.json` |
| `COMPASS-SIG-384` | 签名哈希剖析 | `profile/sign-06/COMPASS-SIG-384__sign.json` |
| `COMPASS-SIG-384` | 验签哈希剖析 | `profile/sign-06/COMPASS-SIG-384__verify.json` |
| `COMPASS-SIG-512` | KAT 日志（sha256 `5072e8f1e995163e…`） | `kat/sign-06/COMPASS-SIG-512.log` |
| `COMPASS-SIG-512` | 密钥生成计时 | `records/sign-06/COMPASS-SIG-512__keygen.json` |
| `COMPASS-SIG-512` | 签名计时 | `records/sign-06/COMPASS-SIG-512__sign.json` |
| `COMPASS-SIG-512` | 验签计时 | `records/sign-06/COMPASS-SIG-512__verify.json` |
| `COMPASS-SIG-512` | 密钥生成哈希剖析 | `profile/sign-06/COMPASS-SIG-512__keygen.json` |
| `COMPASS-SIG-512` | 签名哈希剖析 | `profile/sign-06/COMPASS-SIG-512__sign.json` |
| `COMPASS-SIG-512` | 验签哈希剖析 | `profile/sign-06/COMPASS-SIG-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
