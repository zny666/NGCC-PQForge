# sign-31 TSUOV：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-31` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561105597419520.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：TSUOV
- 测量的实现版本：参考实现
- 参数集：`TSUOV_128`, `TSUOV_256`, `TSUOV_512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-31/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `TSUOV_128` | 指南配置 | 通过 |
| `TSUOV_256` | 指南配置 | 通过 |
| `TSUOV_512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `TSUOV_128` | 密钥生成 | 9.63 M | 3.57 ms | 280 | 3.57 ms | 850 (5 × 170) |
| `TSUOV_128` | 签名 | 11.95 M | 4.43 ms | 226 | 4.43 ms | 695 (5 × 139) |
| `TSUOV_128` | 验签 | 10.50 M | 3.9 ms | 257 | 3.88 ms | 810 (5 × 162) |
| `TSUOV_256` | 密钥生成 | 62.40 M | 23.2 ms | 43.2 | 23 ms | 140 (5 × 28) |
| `TSUOV_256` | 签名 | 78.30 M | 29 ms | 34.4 | 29.1 ms | 110 (5 × 22) |
| `TSUOV_256` | 验签 | 70.79 M | 26.3 ms | 38.1 | 26.3 ms | 120 (5 × 24) |
| `TSUOV_512` | 密钥生成 | 801.46 M | 297 ms | 3.36 | 297 ms | 100 (5 × 20) |
| `TSUOV_512` | 签名 | 798.30 M | 296 ms | 3.38 | 296 ms | 100 (5 × 20) |
| `TSUOV_512` | 验签 | 785.82 M | 292 ms | 3.43 | 291 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `TSUOV_128` | 密钥生成 | 35116 | 1428 KiB | 1504 KiB |
| `TSUOV_128` | 签名 | 35116 | 3468 KiB | 3584 KiB |
| `TSUOV_128` | 验签 | 35116 | 1488 KiB | 1560 KiB |
| `TSUOV_256` | 密钥生成 | 47276 | 1432 KiB | 1568 KiB |
| `TSUOV_256` | 签名 | 47276 | 1504 KiB | 1732 KiB |
| `TSUOV_256` | 验签 | 47276 | 1644 KiB | 1712 KiB |
| `TSUOV_512` | 密钥生成 | 158216 | 1448 KiB | 1812 KiB |
| `TSUOV_512` | 签名 | 158216 | 1744 KiB | 2072 KiB |
| `TSUOV_512` | 验签 | 158216 | 2008 KiB | 2132 KiB |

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
| `TSUOV_128` | 密钥生成 | 78% | 0.1% | drng 2, pseudoXOF 123 |
| `TSUOV_128` | 签名 | 64% | 0.1% | drng 3, pseudoXOF 126, pseudohash 1, sm3hash 1.52 |
| `TSUOV_128` | 验签 | 71% | 0.0% | pseudoXOF 123, pseudohash 1 |
| `TSUOV_256` | 密钥生成 | 77% | 0.0% | drng 2, pseudoXOF 229 |
| `TSUOV_256` | 签名 | 61% | 0.0% | drng 3, pseudoXOF 233, pseudohash 1, sm3hash 3.23 |
| `TSUOV_256` | 验签 | 68% | 0.0% | pseudoXOF 229, pseudohash 1 |
| `TSUOV_512` | 密钥生成 | 81% | 0.0% | drng 2, pseudoXOF 437 |
| `TSUOV_512` | 签名 | 81% | 0.0% | drng 3, pseudoXOF 439, pseudohash 1, sm3hash 2 |
| `TSUOV_512` | 验签 | 83% | 0.0% | pseudoXOF 437, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `TSUOV_128` | KAT 日志（sha256 `c12bf323184e6b0c…`） | `kat/sign-31/TSUOV_128.log` |
| `TSUOV_128` | 密钥生成计时 | `records/sign-31/TSUOV_128__keygen.json` |
| `TSUOV_128` | 签名计时 | `records/sign-31/TSUOV_128__sign.json` |
| `TSUOV_128` | 验签计时 | `records/sign-31/TSUOV_128__verify.json` |
| `TSUOV_128` | 密钥生成哈希剖析 | `profile/sign-31/TSUOV_128__keygen.json` |
| `TSUOV_128` | 签名哈希剖析 | `profile/sign-31/TSUOV_128__sign.json` |
| `TSUOV_128` | 验签哈希剖析 | `profile/sign-31/TSUOV_128__verify.json` |
| `TSUOV_256` | KAT 日志（sha256 `24a9505d93ae66e7…`） | `kat/sign-31/TSUOV_256.log` |
| `TSUOV_256` | 密钥生成计时 | `records/sign-31/TSUOV_256__keygen.json` |
| `TSUOV_256` | 签名计时 | `records/sign-31/TSUOV_256__sign.json` |
| `TSUOV_256` | 验签计时 | `records/sign-31/TSUOV_256__verify.json` |
| `TSUOV_256` | 密钥生成哈希剖析 | `profile/sign-31/TSUOV_256__keygen.json` |
| `TSUOV_256` | 签名哈希剖析 | `profile/sign-31/TSUOV_256__sign.json` |
| `TSUOV_256` | 验签哈希剖析 | `profile/sign-31/TSUOV_256__verify.json` |
| `TSUOV_512` | KAT 日志（sha256 `8a5e6176e1a0593d…`） | `kat/sign-31/TSUOV_512.log` |
| `TSUOV_512` | 密钥生成计时 | `records/sign-31/TSUOV_512__keygen.json` |
| `TSUOV_512` | 签名计时 | `records/sign-31/TSUOV_512__sign.json` |
| `TSUOV_512` | 验签计时 | `records/sign-31/TSUOV_512__verify.json` |
| `TSUOV_512` | 密钥生成哈希剖析 | `profile/sign-31/TSUOV_512__keygen.json` |
| `TSUOV_512` | 签名哈希剖析 | `profile/sign-31/TSUOV_512__sign.json` |
| `TSUOV_512` | 验签哈希剖析 | `profile/sign-31/TSUOV_512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
