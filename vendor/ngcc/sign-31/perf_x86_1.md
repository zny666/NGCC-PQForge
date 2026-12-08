# sign-31 TSUOV：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-31` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561105597419520.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：TSUOV
- 测量的实现版本：参考实现
- 参数集：`TSUOV_128`, `TSUOV_256`, `TSUOV_512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-31/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `TSUOV_128` | 指南配置 | 通过 |
| `TSUOV_256` | 指南配置 | 通过 |
| `TSUOV_512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `TSUOV_128` | 密钥生成 | 10.52 M | 5.02 ms | 199 | 5.02 ms | 995 (5 × 199) |
| `TSUOV_128` | 签名 | 14.54 M | 6.95 ms | 144 | 6.95 ms | 720 (5 × 144) |
| `TSUOV_128` | 验签 | 11.83 M | 5.65 ms | 177 | 5.65 ms | 880 (5 × 176) |
| `TSUOV_256` | 密钥生成 | 67.40 M | 32.2 ms | 31.1 | 32.2 ms | 160 (5 × 32) |
| `TSUOV_256` | 签名 | 94.37 M | 45.1 ms | 22.2 | 45.1 ms | 115 (5 × 23) |
| `TSUOV_256` | 验签 | 79.44 M | 37.9 ms | 26.4 | 37.9 ms | 135 (5 × 27) |
| `TSUOV_512` | 密钥生成 | 918.12 M | 441 ms | 2.27 | 439 ms | 100 (5 × 20) |
| `TSUOV_512` | 签名 | 862.97 M | 414 ms | 2.42 | 412 ms | 100 (5 × 20) |
| `TSUOV_512` | 验签 | 898.63 M | 431 ms | 2.32 | 429 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `TSUOV_128` | 密钥生成 | 41693 | 1712 KiB | 1792 KiB |
| `TSUOV_128` | 签名 | 41693 | 1720 KiB | 1880 KiB |
| `TSUOV_128` | 验签 | 41693 | 1776 KiB | 1868 KiB |
| `TSUOV_256` | 密钥生成 | 50789 | 1716 KiB | 1856 KiB |
| `TSUOV_256` | 签名 | 50789 | 1780 KiB | 2028 KiB |
| `TSUOV_256` | 验签 | 50789 | 1900 KiB | 1972 KiB |
| `TSUOV_512` | 密钥生成 | 166297 | 1728 KiB | 2128 KiB |
| `TSUOV_512` | 签名 | 166297 | 2044 KiB | 2324 KiB |
| `TSUOV_512` | 验签 | 166297 | 2252 KiB | 2384 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `TSUOV_128` | 779 | 32 | 896 |
| `TSUOV_256` | 2170 | 64 | 2412 |
| `TSUOV_512` | 21319 | 128 | 2939 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `TSUOV_128` | 密钥生成 | 77% | 0.1% | drng 2, pseudoXOF 123 |
| `TSUOV_128` | 签名 | 56% | 0.1% | drng 3, pseudoXOF 126, pseudohash 1, sm3hash 1.35 |
| `TSUOV_128` | 验签 | 69% | 0.0% | pseudoXOF 123, pseudohash 1 |
| `TSUOV_256` | 密钥生成 | 75% | 0.0% | drng 2, pseudoXOF 229 |
| `TSUOV_256` | 签名 | 54% | 0.0% | drng 3, pseudoXOF 234, pseudohash 1, sm3hash 4.17 |
| `TSUOV_256` | 验签 | 64% | 0.0% | pseudoXOF 229, pseudohash 1 |
| `TSUOV_512` | 密钥生成 | 74% | 0.0% | drng 2, pseudoXOF 437 |
| `TSUOV_512` | 签名 | 79% | 0.0% | drng 3, pseudoXOF 439, pseudohash 1, sm3hash 2 |
| `TSUOV_512` | 验签 | 75% | 0.0% | pseudoXOF 437, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `TSUOV_128` | KAT 日志（sha256 `2cadb0d4c4d3a9ee…`） | `kat/sign-31/TSUOV_128.log` |
| `TSUOV_128` | 密钥生成计时 | `records/sign-31/TSUOV_128__keygen.json` |
| `TSUOV_128` | 签名计时 | `records/sign-31/TSUOV_128__sign.json` |
| `TSUOV_128` | 验签计时 | `records/sign-31/TSUOV_128__verify.json` |
| `TSUOV_128` | 密钥生成哈希剖析 | `profile/sign-31/TSUOV_128__keygen.json` |
| `TSUOV_128` | 签名哈希剖析 | `profile/sign-31/TSUOV_128__sign.json` |
| `TSUOV_128` | 验签哈希剖析 | `profile/sign-31/TSUOV_128__verify.json` |
| `TSUOV_256` | KAT 日志（sha256 `d282e795801b7da9…`） | `kat/sign-31/TSUOV_256.log` |
| `TSUOV_256` | 密钥生成计时 | `records/sign-31/TSUOV_256__keygen.json` |
| `TSUOV_256` | 签名计时 | `records/sign-31/TSUOV_256__sign.json` |
| `TSUOV_256` | 验签计时 | `records/sign-31/TSUOV_256__verify.json` |
| `TSUOV_256` | 密钥生成哈希剖析 | `profile/sign-31/TSUOV_256__keygen.json` |
| `TSUOV_256` | 签名哈希剖析 | `profile/sign-31/TSUOV_256__sign.json` |
| `TSUOV_256` | 验签哈希剖析 | `profile/sign-31/TSUOV_256__verify.json` |
| `TSUOV_512` | KAT 日志（sha256 `78508e695ef81c4a…`） | `kat/sign-31/TSUOV_512.log` |
| `TSUOV_512` | 密钥生成计时 | `records/sign-31/TSUOV_512__keygen.json` |
| `TSUOV_512` | 签名计时 | `records/sign-31/TSUOV_512__sign.json` |
| `TSUOV_512` | 验签计时 | `records/sign-31/TSUOV_512__verify.json` |
| `TSUOV_512` | 密钥生成哈希剖析 | `profile/sign-31/TSUOV_512__keygen.json` |
| `TSUOV_512` | 签名哈希剖析 | `profile/sign-31/TSUOV_512__sign.json` |
| `TSUOV_512` | 验签哈希剖析 | `profile/sign-31/TSUOV_512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
