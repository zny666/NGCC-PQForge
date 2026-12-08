# sign-12 Galas Signature Scheme：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-12` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077713686528.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Galas Signature Scheme
- 测量的实现版本：参考实现
- 参数集：`Galas-160F`, `Galas-160S`, `Galas-256F`, `Galas-256S`, `Galas-384F`, `Galas-384S`, `Galas-512F`, `Galas-512S`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-12/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Galas-160F` | 测试框架默认配置 | 不匹配 [1] |
| `Galas-160S` | 测试框架默认配置 | 不匹配 [1] |
| `Galas-256F` | 测试框架默认配置 | 不匹配 [1] |
| `Galas-256S` | 测试框架默认配置 | 不匹配 [1] |
| `Galas-384F` | 测试框架默认配置 | 不匹配 [1] |
| `Galas-384S` | 测试框架默认配置 | 不匹配 [1] |
| `Galas-512F` | 测试框架默认配置 | 不匹配 [1] |
| `Galas-512S` | 测试框架默认配置 | 不匹配 [1] |

[1] API 偏差：sig_keygen 不从 drng_algorithm 取随机数，而用 32 个零字节为私有 DRNG 播种（或使用提交方自带 KAT 生成器专用的非 API 辅助函数设置的种子），因此官方 KAT 流程产生不同的密钥；改为从 DRNG 取数后，首条 KAT 记录可精确复现（sign-12/Makefile）。Galas-512S 还超过了 900 s 的 KAT 时限。仍进行计时；须注意密钥生成始终产生相同的密钥对。这些实例的输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Galas-160F` | 密钥生成 | 17.40 M | 6.45 ms | 155 | 6.46 ms | 485 (5 × 97) |
| `Galas-160F` | 签名 | 1.58 G | 585 ms | 1.71 | 589 ms | 100 (5 × 20) |
| `Galas-160F` | 验签 | 968.28 M | 359 ms | 2.78 | 360 ms | 100 (5 × 20) |
| `Galas-160S` | 密钥生成 | 17.39 M | 6.45 ms | 155 | 6.46 ms | 490 (5 × 98) |
| `Galas-160S` | 签名 | 2.04 G | 758 ms | 1.32 | 758 ms | 100 (5 × 20) |
| `Galas-160S` | 验签 | 1.40 G | 519 ms | 1.92 | 519 ms | 100 (5 × 20) |
| `Galas-256F` | 密钥生成 | 45.48 M | 16.9 ms | 59.3 | 16.9 ms | 190 (5 × 38) |
| `Galas-256F` | 签名 | 6.53 G | 2.42 s | 0.413 | 2.44 s | 100 (5 × 20) |
| `Galas-256F` | 验签 | 3.90 G | 1.45 s | 0.692 | 1.47 s | 100 (5 × 20) |
| `Galas-256S` | 密钥生成 | 45.24 M | 16.8 ms | 59.6 | 16.9 ms | 190 (5 × 38) |
| `Galas-256S` | 签名 | 10.48 G | 3.89 s | 0.257 | 3.89 s | 80 (5 × 16) |
| `Galas-256S` | 验签 | 7.81 G | 2.9 s | 0.345 | 2.9 s | 100 (5 × 20) |
| `Galas-384F` | 密钥生成 | 106.98 M | 39.7 ms | 25.2 | 39.7 ms | 100 (5 × 20) |
| `Galas-384F` | 签名 | 24.98 G | 9.27 s | 0.108 | 9.27 s | 30 (5 × 6) |
| `Galas-384F` | 验签 | 14.31 G | 5.31 s | 0.188 | 5.31 s | 65 (5 × 13) |
| `Galas-384S` | 密钥生成 | 107.01 M | 39.7 ms | 25.2 | 39.7 ms | 100 (5 × 20) |
| `Galas-384S` | 签名 | 33.17 G | 12.3 s | 0.0813 | 12.3 s | 25 (5 × 5) |
| `Galas-384S` | 验签 | 22.25 G | 8.26 s | 0.121 | 8.26 s | 40 (5 × 8) |
| `Galas-512F` | 密钥生成 | 195.39 M | 72.5 ms | 13.8 | 73 ms | 100 (5 × 20) |
| `Galas-512F` | 签名 | 66.84 G | 24.8 s | 0.0403 | 25 s | 10 (5 × 2) |
| `Galas-512F` | 验签 | 35.30 G | 13.1 s | 0.0763 | 13.1 s | 30 (5 × 6) |
| `Galas-512S` | 密钥生成 | 196.94 M | 73.1 ms | 13.7 | 73.1 ms | 100 (5 × 20) |
| `Galas-512S` | 签名 | 83.19 G | 30.9 s | 0.0324 | 30.8 s | 10 (5 × 2) |
| `Galas-512S` | 验签 | 50.62 G | 18.8 s | 0.0532 | 18.8 s | 15 (5 × 3) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Galas-160F` | 密钥生成 | 590452 | 3620 KiB | 3684 KiB |
| `Galas-160F` | 签名 | 590452 | 1592 KiB | 7388 KiB |
| `Galas-160F` | 验签 | 590452 | 6844 KiB | 7192 KiB |
| `Galas-160S` | 密钥生成 | 590452 | 1592 KiB | 1656 KiB |
| `Galas-160S` | 签名 | 590452 | 1592 KiB | 9596 KiB |
| `Galas-160S` | 验签 | 590452 | 7992 KiB | 9512 KiB |
| `Galas-256F` | 密钥生成 | 590452 | 1600 KiB | 1728 KiB |
| `Galas-256F` | 签名 | 590452 | 1664 KiB | 13848 KiB |
| `Galas-256F` | 验签 | 590452 | 13444 KiB | 14012 KiB |
| `Galas-256S` | 密钥生成 | 590452 | 1596 KiB | 1724 KiB |
| `Galas-256S` | 签名 | 590452 | 1660 KiB | 26608 KiB |
| `Galas-256S` | 验签 | 590452 | 12280 KiB | 26264 KiB |
| `Galas-384F` | 密钥生成 | 590452 | 1620 KiB | 1876 KiB |
| `Galas-384F` | 签名 | 590452 | 1812 KiB | 38896 KiB |
| `Galas-384F` | 验签 | 590452 | 35064 KiB | 38068 KiB |
| `Galas-384S` | 密钥生成 | 590452 | 1612 KiB | 1868 KiB |
| `Galas-384S` | 签名 | 590452 | 1804 KiB | 64592 KiB |
| `Galas-384S` | 验签 | 590452 | 36452 KiB | 64100 KiB |
| `Galas-512F` | 密钥生成 | 590452 | 1644 KiB | 2028 KiB |
| `Galas-512F` | 签名 | 590452 | 1964 KiB | 84780 KiB |
| `Galas-512F` | 验签 | 590452 | 78904 KiB | 83928 KiB |
| `Galas-512S` | 密钥生成 | 590452 | 1632 KiB | 2020 KiB |
| `Galas-512S` | 签名 | 590452 | 1956 KiB | 134496 KiB |
| `Galas-512S` | 验签 | 590452 | 80608 KiB | 134100 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Galas-160F` | 40 | 40 | 5964 |
| `Galas-160S` | 40 | 40 | 4812 |
| `Galas-256F` | 64 | 64 | 15950 |
| `Galas-256S` | 64 | 64 | 12114 |
| `Galas-384F` | 96 | 96 | 33384 |
| `Galas-384S` | 96 | 96 | 27784 |
| `Galas-512F` | 128 | 128 | 59416 |
| `Galas-512S` | 128 | 128 | 49516 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Galas-160F` | 密钥生成 | 0.0% | 0.1% | drng 6 |
| `Galas-160F` | 签名 | 4.7% | 0.0% | pseudoXOF 3.69e+04, pseudohash 102 |
| `Galas-160F` | 验签 | 7.5% | 0.0% | pseudoXOF 3.65e+04, pseudohash 28 |
| `Galas-160S` | 密钥生成 | 0.0% | 0.1% | drng 6 |
| `Galas-160S` | 签名 | 25% | 0.0% | pseudoXOF 2.49e+05, pseudohash 1.85e+03 |
| `Galas-160S` | 验签 | 34% | 0.0% | pseudoXOF 2.49e+05, pseudohash 22 |
| `Galas-256F` | 密钥生成 | 0.0% | 0.1% | drng 6 |
| `Galas-256F` | 签名 | 3.6% | 0.0% | pseudoXOF 6.18e+04, pseudohash 297 |
| `Galas-256F` | 验签 | 5.7% | 0.0% | pseudoXOF 6.11e+04, pseudohash 44 |
| `Galas-256S` | 密钥生成 | 0.0% | 0.1% | drng 6 |
| `Galas-256S` | 签名 | 38% | 0.0% | pseudoXOF 1.12e+06, pseudohash 5.65e+03 |
| `Galas-256S` | 验签 | 50% | 0.0% | pseudoXOF 1.12e+06, pseudohash 30 |
| `Galas-384F` | 密钥生成 | 0.0% | 0.0% | drng 6 |
| `Galas-384F` | 签名 | 3.2% | 0.0% | pseudoXOF 2.3e+05, pseudohash 266 |
| `Galas-384F` | 验签 | 5.8% | 0.0% | pseudoXOF 2.29e+05, pseudohash 57 |
| `Galas-384S` | 密钥生成 | 0.0% | 0.0% | drng 6 |
| `Galas-384S` | 签名 | 25% | 0.0% | pseudoXOF 2.38e+06, pseudohash 3.04e+03 |
| `Galas-384S` | 验签 | 39% | 0.0% | pseudoXOF 2.37e+06, pseudohash 41 |
| `Galas-512F` | 密钥生成 | 0.0% | 0.0% | drng 6 |
| `Galas-512F` | 签名 | 2.3% | 0.0% | pseudoXOF 4.22e+05, pseudohash 178 |
| `Galas-512F` | 验签 | 4.4% | 0.0% | pseudoXOF 4.19e+05, pseudohash 73 |
| `Galas-512S` | 密钥生成 | 0.0% | 0.0% | drng 6 |
| `Galas-512S` | 签名 | 21% | 0.0% | pseudoXOF 4.64e+06, pseudohash 3.29e+03 |
| `Galas-512S` | 验签 | 34% | 0.0% | pseudoXOF 4.64e+06, pseudohash 51 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Galas-160F` | KAT 日志（sha256 `ce820a23f0eb5a0a…`） | `kat/sign-12/Galas-160F.log` |
| `Galas-160F` | 密钥生成计时 | `records/sign-12/Galas-160F__keygen.json` |
| `Galas-160F` | 签名计时 | `records/sign-12/Galas-160F__sign.json` |
| `Galas-160F` | 验签计时 | `records/sign-12/Galas-160F__verify.json` |
| `Galas-160F` | 密钥生成哈希剖析 | `profile/sign-12/Galas-160F__keygen.json` |
| `Galas-160F` | 签名哈希剖析 | `profile/sign-12/Galas-160F__sign.json` |
| `Galas-160F` | 验签哈希剖析 | `profile/sign-12/Galas-160F__verify.json` |
| `Galas-160S` | KAT 日志（sha256 `fe7595055ff70d19…`） | `kat/sign-12/Galas-160S.log` |
| `Galas-160S` | 密钥生成计时 | `records/sign-12/Galas-160S__keygen.json` |
| `Galas-160S` | 签名计时 | `records/sign-12/Galas-160S__sign.json` |
| `Galas-160S` | 验签计时 | `records/sign-12/Galas-160S__verify.json` |
| `Galas-160S` | 密钥生成哈希剖析 | `profile/sign-12/Galas-160S__keygen.json` |
| `Galas-160S` | 签名哈希剖析 | `profile/sign-12/Galas-160S__sign.json` |
| `Galas-160S` | 验签哈希剖析 | `profile/sign-12/Galas-160S__verify.json` |
| `Galas-256F` | KAT 日志（sha256 `047d8cb9dbadb4c6…`） | `kat/sign-12/Galas-256F.log` |
| `Galas-256F` | 密钥生成计时 | `records/sign-12/Galas-256F__keygen.json` |
| `Galas-256F` | 签名计时 | `records/sign-12/Galas-256F__sign.json` |
| `Galas-256F` | 验签计时 | `records/sign-12/Galas-256F__verify.json` |
| `Galas-256F` | 密钥生成哈希剖析 | `profile/sign-12/Galas-256F__keygen.json` |
| `Galas-256F` | 签名哈希剖析 | `profile/sign-12/Galas-256F__sign.json` |
| `Galas-256F` | 验签哈希剖析 | `profile/sign-12/Galas-256F__verify.json` |
| `Galas-256S` | KAT 日志（sha256 `5b3011221b86b9b0…`） | `kat/sign-12/Galas-256S.log` |
| `Galas-256S` | 密钥生成计时 | `records/sign-12/Galas-256S__keygen.json` |
| `Galas-256S` | 签名计时 | `records/sign-12/Galas-256S__sign.json` |
| `Galas-256S` | 验签计时 | `records/sign-12/Galas-256S__verify.json` |
| `Galas-256S` | 密钥生成哈希剖析 | `profile/sign-12/Galas-256S__keygen.json` |
| `Galas-256S` | 签名哈希剖析 | `profile/sign-12/Galas-256S__sign.json` |
| `Galas-256S` | 验签哈希剖析 | `profile/sign-12/Galas-256S__verify.json` |
| `Galas-384F` | KAT 日志（sha256 `119f01db3d3f3732…`） | `kat/sign-12/Galas-384F.log` |
| `Galas-384F` | 密钥生成计时 | `records/sign-12/Galas-384F__keygen.json` |
| `Galas-384F` | 签名计时 | `records/sign-12/Galas-384F__sign.json` |
| `Galas-384F` | 验签计时 | `records/sign-12/Galas-384F__verify.json` |
| `Galas-384F` | 密钥生成哈希剖析 | `profile/sign-12/Galas-384F__keygen.json` |
| `Galas-384F` | 签名哈希剖析 | `profile/sign-12/Galas-384F__sign.json` |
| `Galas-384F` | 验签哈希剖析 | `profile/sign-12/Galas-384F__verify.json` |
| `Galas-384S` | KAT 日志（sha256 `2d1a95e4e5f779f3…`） | `kat/sign-12/Galas-384S.log` |
| `Galas-384S` | 密钥生成计时 | `records/sign-12/Galas-384S__keygen.json` |
| `Galas-384S` | 签名计时 | `records/sign-12/Galas-384S__sign.json` |
| `Galas-384S` | 验签计时 | `records/sign-12/Galas-384S__verify.json` |
| `Galas-384S` | 密钥生成哈希剖析 | `profile/sign-12/Galas-384S__keygen.json` |
| `Galas-384S` | 签名哈希剖析 | `profile/sign-12/Galas-384S__sign.json` |
| `Galas-384S` | 验签哈希剖析 | `profile/sign-12/Galas-384S__verify.json` |
| `Galas-512F` | KAT 日志（sha256 `046f335400853e85…`） | `kat/sign-12/Galas-512F.log` |
| `Galas-512F` | 密钥生成计时 | `records/sign-12/Galas-512F__keygen.json` |
| `Galas-512F` | 签名计时 | `records/sign-12/Galas-512F__sign.json` |
| `Galas-512F` | 验签计时 | `records/sign-12/Galas-512F__verify.json` |
| `Galas-512F` | 密钥生成哈希剖析 | `profile/sign-12/Galas-512F__keygen.json` |
| `Galas-512F` | 签名哈希剖析 | `profile/sign-12/Galas-512F__sign.json` |
| `Galas-512F` | 验签哈希剖析 | `profile/sign-12/Galas-512F__verify.json` |
| `Galas-512S` | KAT 日志（sha256 `6fee394bdc94afbe…`） | `kat/sign-12/Galas-512S.log` |
| `Galas-512S` | 密钥生成计时 | `records/sign-12/Galas-512S__keygen.json` |
| `Galas-512S` | 签名计时 | `records/sign-12/Galas-512S__sign.json` |
| `Galas-512S` | 验签计时 | `records/sign-12/Galas-512S__verify.json` |
| `Galas-512S` | 密钥生成哈希剖析 | `profile/sign-12/Galas-512S__keygen.json` |
| `Galas-512S` | 签名哈希剖析 | `profile/sign-12/Galas-512S__sign.json` |
| `Galas-512S` | 验签哈希剖析 | `profile/sign-12/Galas-512S__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
