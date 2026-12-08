# sign-12 Galas Signature Scheme：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-12` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077713686528.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Galas Signature Scheme
- 测量的实现版本：参考实现
- 参数集：`Galas-160F`, `Galas-160S`, `Galas-256F`, `Galas-256S`, `Galas-384F`, `Galas-384S`, `Galas-512F`, `Galas-512S`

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
| `Galas-512S` | 测试框架默认配置 | 超时 [1] |

[1] API 偏差：sig_keygen 不从 drng_algorithm 取随机数，而用 32 个零字节为私有 DRNG 播种（或使用提交方自带 KAT 生成器专用的非 API 辅助函数设置的种子），因此官方 KAT 流程产生不同的密钥；改为从 DRNG 取数后，首条 KAT 记录可精确复现（sign-12/Makefile）。Galas-512S 还超过了 900 s 的 KAT 时限。仍进行计时；须注意密钥生成始终产生相同的密钥对。这些实例的输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Galas-160F` | 密钥生成 | 22.14 M | 10.6 ms | 94.3 | 10.6 ms | 475 (5 × 95) |
| `Galas-160F` | 签名 | 1.88 G | 901 ms | 1.11 | 903 ms | 100 (5 × 20) |
| `Galas-160F` | 验签 | 1.20 G | 571 ms | 1.75 | 571 ms | 100 (5 × 20) |
| `Galas-160S` | 密钥生成 | 22.13 M | 10.6 ms | 94.3 | 10.6 ms | 475 (5 × 95) |
| `Galas-160S` | 签名 | 2.39 G | 1.14 s | 0.874 | 1.15 s | 100 (5 × 20) |
| `Galas-160S` | 验签 | 1.68 G | 805 ms | 1.24 | 802 ms | 100 (5 × 20) |
| `Galas-256F` | 密钥生成 | 57.79 M | 27.7 ms | 36.1 | 27.7 ms | 185 (5 × 37) |
| `Galas-256F` | 签名 | 7.73 G | 3.7 s | 0.271 | 3.69 s | 100 (5 × 20) |
| `Galas-256F` | 验签 | 4.89 G | 2.34 s | 0.427 | 2.34 s | 100 (5 × 20) |
| `Galas-256S` | 密钥生成 | 57.82 M | 27.7 ms | 36.1 | 27.7 ms | 185 (5 × 37) |
| `Galas-256S` | 签名 | 12.12 G | 5.82 s | 0.172 | 5.82 s | 100 (5 × 20) |
| `Galas-256S` | 验签 | 9.06 G | 4.33 s | 0.231 | 4.33 s | 100 (5 × 20) |
| `Galas-384F` | 密钥生成 | 136.91 M | 65.5 ms | 15.3 | 65.5 ms | 100 (5 × 20) |
| `Galas-384F` | 签名 | 29.61 G | 14.2 s | 0.0704 | 14.2 s | 60 (5 × 12) |
| `Galas-384F` | 验签 | 17.90 G | 8.59 s | 0.116 | 8.59 s | 100 (5 × 20) |
| `Galas-384S` | 密钥生成 | 137.02 M | 65.5 ms | 15.3 | 65.5 ms | 100 (5 × 20) |
| `Galas-384S` | 签名 | 38.44 G | 18.4 s | 0.0544 | 18.4 s | 50 (5 × 10) |
| `Galas-384S` | 验签 | 26.58 G | 12.7 s | 0.0785 | 12.7 s | 70 (5 × 14) |
| `Galas-512F` | 密钥生成 | 254.11 M | 121 ms | 8.23 | 121 ms | 100 (5 × 20) |
| `Galas-512F` | 签名 | 75.51 G | 36.2 s | 0.0276 | 35.9 s | 25 (5 × 5) |
| `Galas-512F` | 验签 | 44.76 G | 21.5 s | 0.0466 | 21.5 s | 40 (5 × 8) |
| `Galas-512S` | 密钥生成 | 254.15 M | 121 ms | 8.23 | 121 ms | 100 (5 × 20) |
| `Galas-512S` | 签名 | 92.54 G | 44.4 s | 0.0225 | 44 s | 20 (5 × 4) |
| `Galas-512S` | 验签 | 61.40 G | 29.4 s | 0.034 | 29.4 s | 30 (5 × 6) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Galas-160F` | 密钥生成 | – | 1920 KiB | 2076 KiB |
| `Galas-160F` | 签名 | – | 1968 KiB | 5740 KiB |
| `Galas-160F` | 验签 | – | 4904 KiB | 5448 KiB |
| `Galas-160S` | 密钥生成 | – | 1896 KiB | 2024 KiB |
| `Galas-160S` | 签名 | – | 1960 KiB | 8068 KiB |
| `Galas-160S` | 验签 | – | 5280 KiB | 7636 KiB |
| `Galas-256F` | 密钥生成 | – | 1924 KiB | 2096 KiB |
| `Galas-256F` | 签名 | – | 2040 KiB | 12968 KiB |
| `Galas-256F` | 验签 | – | 11448 KiB | 12712 KiB |
| `Galas-256S` | 密钥生成 | – | 1908 KiB | 2100 KiB |
| `Galas-256S` | 签名 | – | 2032 KiB | 25216 KiB |
| `Galas-256S` | 验签 | – | 12216 KiB | 24456 KiB |
| `Galas-384F` | 密钥生成 | – | 1916 KiB | 2172 KiB |
| `Galas-384F` | 签名 | – | 2140 KiB | 37536 KiB |
| `Galas-384F` | 验签 | – | 33688 KiB | 37372 KiB |
| `Galas-384S` | 密钥生成 | – | 1916 KiB | 2196 KiB |
| `Galas-384S` | 签名 | – | 2116 KiB | 63708 KiB |
| `Galas-384S` | 验签 | – | 35868 KiB | 63552 KiB |
| `Galas-512F` | 密钥生成 | – | 1976 KiB | 2236 KiB |
| `Galas-512F` | 签名 | – | 2100 KiB | 82948 KiB |
| `Galas-512F` | 验签 | – | 76224 KiB | 82596 KiB |
| `Galas-512S` | 密钥生成 | – | 1928 KiB | 2200 KiB |
| `Galas-512S` | 签名 | – | 2048 KiB | 132640 KiB |
| `Galas-512S` | 验签 | – | 78712 KiB | 132376 KiB |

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
| `Galas-160F` | 签名 | 4.1% | 0.0% | pseudoXOF 3.69e+04, pseudohash 102 |
| `Galas-160F` | 验签 | 6.3% | 0.0% | pseudoXOF 3.65e+04, pseudohash 28 |
| `Galas-160S` | 密钥生成 | 0.0% | 0.1% | drng 6 |
| `Galas-160S` | 签名 | 23% | 0.0% | pseudoXOF 2.49e+05, pseudohash 1.85e+03 |
| `Galas-160S` | 验签 | 30% | 0.0% | pseudoXOF 2.49e+05, pseudohash 22 |
| `Galas-256F` | 密钥生成 | 0.0% | 0.0% | drng 6 |
| `Galas-256F` | 签名 | 3.1% | 0.0% | pseudoXOF 6.18e+04, pseudohash 297 |
| `Galas-256F` | 验签 | 4.7% | 0.0% | pseudoXOF 6.11e+04, pseudohash 44 |
| `Galas-256S` | 密钥生成 | 0.0% | 0.0% | drng 6 |
| `Galas-256S` | 签名 | 33% | 0.0% | pseudoXOF 1.12e+06, pseudohash 5.65e+03 |
| `Galas-256S` | 验签 | 46% | 0.0% | pseudoXOF 1.12e+06, pseudohash 30 |
| `Galas-384F` | 密钥生成 | 0.0% | 0.0% | drng 6 |
| `Galas-384F` | 签名 | 2.8% | 0.0% | pseudoXOF 2.3e+05, pseudohash 266 |
| `Galas-384F` | 验签 | 4.9% | 0.0% | pseudoXOF 2.29e+05, pseudohash 57 |
| `Galas-384S` | 密钥生成 | 0.0% | 0.0% | drng 6 |
| `Galas-384S` | 签名 | 23% | 0.0% | pseudoXOF 2.38e+06, pseudohash 3.04e+03 |
| `Galas-384S` | 验签 | 34% | 0.0% | pseudoXOF 2.37e+06, pseudohash 41 |
| `Galas-512F` | 密钥生成 | 0.0% | 0.0% | drng 6 |
| `Galas-512F` | 签名 | 2.0% | 0.0% | pseudoXOF 4.22e+05, pseudohash 178 |
| `Galas-512F` | 验签 | 3.5% | 0.0% | pseudoXOF 4.19e+05, pseudohash 73 |
| `Galas-512S` | 密钥生成 | 0.0% | 0.0% | drng 6 |
| `Galas-512S` | 签名 | 18% | 0.0% | pseudoXOF 4.64e+06, pseudohash 3.29e+03 |
| `Galas-512S` | 验签 | 28% | 0.0% | pseudoXOF 4.64e+06, pseudohash 51 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Galas-160F` | KAT 日志（sha256 `d390f96532059a82…`） | `kat/sign-12/Galas-160F.log` |
| `Galas-160F` | 密钥生成计时 | `records/sign-12/Galas-160F__keygen.json` |
| `Galas-160F` | 签名计时 | `records/sign-12/Galas-160F__sign.json` |
| `Galas-160F` | 验签计时 | `records/sign-12/Galas-160F__verify.json` |
| `Galas-160F` | 密钥生成哈希剖析 | `profile/sign-12/Galas-160F__keygen.json` |
| `Galas-160F` | 签名哈希剖析 | `profile/sign-12/Galas-160F__sign.json` |
| `Galas-160F` | 验签哈希剖析 | `profile/sign-12/Galas-160F__verify.json` |
| `Galas-160S` | KAT 日志（sha256 `422e3efbdef6caed…`） | `kat/sign-12/Galas-160S.log` |
| `Galas-160S` | 密钥生成计时 | `records/sign-12/Galas-160S__keygen.json` |
| `Galas-160S` | 签名计时 | `records/sign-12/Galas-160S__sign.json` |
| `Galas-160S` | 验签计时 | `records/sign-12/Galas-160S__verify.json` |
| `Galas-160S` | 密钥生成哈希剖析 | `profile/sign-12/Galas-160S__keygen.json` |
| `Galas-160S` | 签名哈希剖析 | `profile/sign-12/Galas-160S__sign.json` |
| `Galas-160S` | 验签哈希剖析 | `profile/sign-12/Galas-160S__verify.json` |
| `Galas-256F` | KAT 日志（sha256 `0f05989039c3406e…`） | `kat/sign-12/Galas-256F.log` |
| `Galas-256F` | 密钥生成计时 | `records/sign-12/Galas-256F__keygen.json` |
| `Galas-256F` | 签名计时 | `records/sign-12/Galas-256F__sign.json` |
| `Galas-256F` | 验签计时 | `records/sign-12/Galas-256F__verify.json` |
| `Galas-256F` | 密钥生成哈希剖析 | `profile/sign-12/Galas-256F__keygen.json` |
| `Galas-256F` | 签名哈希剖析 | `profile/sign-12/Galas-256F__sign.json` |
| `Galas-256F` | 验签哈希剖析 | `profile/sign-12/Galas-256F__verify.json` |
| `Galas-256S` | KAT 日志（sha256 `7c3471c83d5a206f…`） | `kat/sign-12/Galas-256S.log` |
| `Galas-256S` | 密钥生成计时 | `records/sign-12/Galas-256S__keygen.json` |
| `Galas-256S` | 签名计时 | `records/sign-12/Galas-256S__sign.json` |
| `Galas-256S` | 验签计时 | `records/sign-12/Galas-256S__verify.json` |
| `Galas-256S` | 密钥生成哈希剖析 | `profile/sign-12/Galas-256S__keygen.json` |
| `Galas-256S` | 签名哈希剖析 | `profile/sign-12/Galas-256S__sign.json` |
| `Galas-256S` | 验签哈希剖析 | `profile/sign-12/Galas-256S__verify.json` |
| `Galas-384F` | KAT 日志（sha256 `b71d473d8c7862ac…`） | `kat/sign-12/Galas-384F.log` |
| `Galas-384F` | 密钥生成计时 | `records/sign-12/Galas-384F__keygen.json` |
| `Galas-384F` | 签名计时 | `records/sign-12/Galas-384F__sign.json` |
| `Galas-384F` | 验签计时 | `records/sign-12/Galas-384F__verify.json` |
| `Galas-384F` | 密钥生成哈希剖析 | `profile/sign-12/Galas-384F__keygen.json` |
| `Galas-384F` | 签名哈希剖析 | `profile/sign-12/Galas-384F__sign.json` |
| `Galas-384F` | 验签哈希剖析 | `profile/sign-12/Galas-384F__verify.json` |
| `Galas-384S` | KAT 日志（sha256 `137d78ac3c2056c1…`） | `kat/sign-12/Galas-384S.log` |
| `Galas-384S` | 密钥生成计时 | `records/sign-12/Galas-384S__keygen.json` |
| `Galas-384S` | 签名计时 | `records/sign-12/Galas-384S__sign.json` |
| `Galas-384S` | 验签计时 | `records/sign-12/Galas-384S__verify.json` |
| `Galas-384S` | 密钥生成哈希剖析 | `profile/sign-12/Galas-384S__keygen.json` |
| `Galas-384S` | 签名哈希剖析 | `profile/sign-12/Galas-384S__sign.json` |
| `Galas-384S` | 验签哈希剖析 | `profile/sign-12/Galas-384S__verify.json` |
| `Galas-512F` | KAT 日志（sha256 `b6b80fc45a83d57d…`） | `kat/sign-12/Galas-512F.log` |
| `Galas-512F` | 密钥生成计时 | `records/sign-12/Galas-512F__keygen.json` |
| `Galas-512F` | 签名计时 | `records/sign-12/Galas-512F__sign.json` |
| `Galas-512F` | 验签计时 | `records/sign-12/Galas-512F__verify.json` |
| `Galas-512F` | 密钥生成哈希剖析 | `profile/sign-12/Galas-512F__keygen.json` |
| `Galas-512F` | 签名哈希剖析 | `profile/sign-12/Galas-512F__sign.json` |
| `Galas-512F` | 验签哈希剖析 | `profile/sign-12/Galas-512F__verify.json` |
| `Galas-512S` | KAT 日志（sha256 `d0cc58f59ba98ad8…`） | `kat/sign-12/Galas-512S.log` |
| `Galas-512S` | 密钥生成计时 | `records/sign-12/Galas-512S__keygen.json` |
| `Galas-512S` | 签名计时 | `records/sign-12/Galas-512S__sign.json` |
| `Galas-512S` | 验签计时 | `records/sign-12/Galas-512S__verify.json` |
| `Galas-512S` | 密钥生成哈希剖析 | `profile/sign-12/Galas-512S__keygen.json` |
| `Galas-512S` | 签名哈希剖析 | `profile/sign-12/Galas-512S__sign.json` |
| `Galas-512S` | 验签哈希剖析 | `profile/sign-12/Galas-512S__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
