# sign-27 SQIsignTriangle：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-27` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561096613220352.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：SQIsignTriangle
- 测量的实现版本：参考实现
- 参数集：`SQIsignTriangle_lvl1`, `SQIsignTriangle_lvl2`, `SQIsignTriangle_lvl5`, `SQIsignTriangle_lvl6`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-27/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `SQIsignTriangle_lvl1` | 指南配置 | 通过 |
| `SQIsignTriangle_lvl2` | 指南配置 | 通过 |
| `SQIsignTriangle_lvl5` | 指南配置 | 通过 |
| `SQIsignTriangle_lvl6` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `SQIsignTriangle_lvl1` | 密钥生成 | 108.98 M | 52.1 ms | 19.2 | 52.1 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl1` | 签名 | 203.28 M | 97.1 ms | 10.3 | 97.1 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl1` | 验签 | 19.98 M | 9.54 ms | 105 | 9.49 ms | 525 (5 × 105) |
| `SQIsignTriangle_lvl2` | 密钥生成 | 164.50 M | 78.6 ms | 12.7 | 78.6 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl2` | 签名 | 373.20 M | 178 ms | 5.61 | 178 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl2` | 验签 | 32.79 M | 15.7 ms | 63.9 | 15.7 ms | 320 (5 × 64) |
| `SQIsignTriangle_lvl5` | 密钥生成 | 533.79 M | 255 ms | 3.92 | 255 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl5` | 签名 | 1.06 G | 508 ms | 1.97 | 506 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl5` | 验签 | 155.70 M | 74.4 ms | 13.4 | 74.4 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl6` | 密钥生成 | 4.16 G | 2 s | 0.501 | 2 s | 100 (5 × 20) |
| `SQIsignTriangle_lvl6` | 签名 | 10.05 G | 4.83 s | 0.207 | 4.83 s | 100 (5 × 20) |
| `SQIsignTriangle_lvl6` | 验签 | 3.31 G | 1.59 s | 0.63 | 1.59 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `SQIsignTriangle_lvl1` | 密钥生成 | 275681 | 2208 KiB | 3028 KiB |
| `SQIsignTriangle_lvl1` | 签名 | 275681 | 2900 KiB | 3160 KiB |
| `SQIsignTriangle_lvl1` | 验签 | 275681 | 3008 KiB | 3072 KiB |
| `SQIsignTriangle_lvl2` | 密钥生成 | 267729 | 2232 KiB | 3084 KiB |
| `SQIsignTriangle_lvl2` | 签名 | 267729 | 2900 KiB | 3196 KiB |
| `SQIsignTriangle_lvl2` | 验签 | 267729 | 3012 KiB | 3080 KiB |
| `SQIsignTriangle_lvl5` | 密钥生成 | 268609 | 2200 KiB | 3180 KiB |
| `SQIsignTriangle_lvl5` | 签名 | 268609 | 2964 KiB | 3280 KiB |
| `SQIsignTriangle_lvl5` | 验签 | 268609 | 3140 KiB | 3208 KiB |
| `SQIsignTriangle_lvl6` | 密钥生成 | 284229 | 2240 KiB | 3372 KiB |
| `SQIsignTriangle_lvl6` | 签名 | 284229 | 3172 KiB | 3492 KiB |
| `SQIsignTriangle_lvl6` | 验签 | 284229 | 3364 KiB | 3452 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `SQIsignTriangle_lvl1` | 65 | 353 | 204 |
| `SQIsignTriangle_lvl2` | 81 | 437 | 255 |
| `SQIsignTriangle_lvl5` | 129 | 701 | 408 |
| `SQIsignTriangle_lvl6` | 257 | 1409 | 816 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；名为 `shake*` 的函数是 pseudoXOF 的兼容包装。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `SQIsignTriangle_lvl1` | 密钥生成 | 0.0% | 7.2% | drng 1.76e+03 |
| `SQIsignTriangle_lvl1` | 签名 | 1.6% | 7.9% | drng 3.5e+03, pseudoXOF 37.4 |
| `SQIsignTriangle_lvl1` | 验签 | 3.4% | 0.0% | pseudoXOF 21 |
| `SQIsignTriangle_lvl2` | 密钥生成 | 0.0% | 4.4% | drng 1.54e+03 |
| `SQIsignTriangle_lvl2` | 签名 | 3.4% | 4.9% | drng 3.63e+03, pseudoXOF 50.9 |
| `SQIsignTriangle_lvl2` | 验签 | 0.4% | 0.0% | pseudoXOF 7 |
| `SQIsignTriangle_lvl5` | 密钥生成 | 0.0% | 3.5% | drng 3.79e+03 |
| `SQIsignTriangle_lvl5` | 签名 | 4.7% | 2.9% | drng 7.84e+03, pseudoXOF 79.5 |
| `SQIsignTriangle_lvl5` | 验签 | 39% | 0.0% | pseudoXOF 121 |
| `SQIsignTriangle_lvl6` | 密钥生成 | 0.0% | 0.6% | drng 4.72e+03 |
| `SQIsignTriangle_lvl6` | 签名 | 1.7% | 0.6% | drng 1.09e+04, pseudoXOF 106 |
| `SQIsignTriangle_lvl6` | 验签 | 83% | 0.0% | pseudoXOF 506 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `SQIsignTriangle_lvl1` | KAT 日志（sha256 `ce1a0bde8562c494…`） | `kat/sign-27/SQIsignTriangle_lvl1.log` |
| `SQIsignTriangle_lvl1` | 密钥生成计时 | `records/sign-27/SQIsignTriangle_lvl1__keygen.json` |
| `SQIsignTriangle_lvl1` | 签名计时 | `records/sign-27/SQIsignTriangle_lvl1__sign.json` |
| `SQIsignTriangle_lvl1` | 验签计时 | `records/sign-27/SQIsignTriangle_lvl1__verify.json` |
| `SQIsignTriangle_lvl1` | 密钥生成哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl1__keygen.json` |
| `SQIsignTriangle_lvl1` | 签名哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl1__sign.json` |
| `SQIsignTriangle_lvl1` | 验签哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl1__verify.json` |
| `SQIsignTriangle_lvl2` | KAT 日志（sha256 `a6394a9518e2a6d2…`） | `kat/sign-27/SQIsignTriangle_lvl2.log` |
| `SQIsignTriangle_lvl2` | 密钥生成计时 | `records/sign-27/SQIsignTriangle_lvl2__keygen.json` |
| `SQIsignTriangle_lvl2` | 签名计时 | `records/sign-27/SQIsignTriangle_lvl2__sign.json` |
| `SQIsignTriangle_lvl2` | 验签计时 | `records/sign-27/SQIsignTriangle_lvl2__verify.json` |
| `SQIsignTriangle_lvl2` | 密钥生成哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl2__keygen.json` |
| `SQIsignTriangle_lvl2` | 签名哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl2__sign.json` |
| `SQIsignTriangle_lvl2` | 验签哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl2__verify.json` |
| `SQIsignTriangle_lvl5` | KAT 日志（sha256 `212314496d10cd49…`） | `kat/sign-27/SQIsignTriangle_lvl5.log` |
| `SQIsignTriangle_lvl5` | 密钥生成计时 | `records/sign-27/SQIsignTriangle_lvl5__keygen.json` |
| `SQIsignTriangle_lvl5` | 签名计时 | `records/sign-27/SQIsignTriangle_lvl5__sign.json` |
| `SQIsignTriangle_lvl5` | 验签计时 | `records/sign-27/SQIsignTriangle_lvl5__verify.json` |
| `SQIsignTriangle_lvl5` | 密钥生成哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl5__keygen.json` |
| `SQIsignTriangle_lvl5` | 签名哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl5__sign.json` |
| `SQIsignTriangle_lvl5` | 验签哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl5__verify.json` |
| `SQIsignTriangle_lvl6` | KAT 日志（sha256 `c9a77f77a6b42ff4…`） | `kat/sign-27/SQIsignTriangle_lvl6.log` |
| `SQIsignTriangle_lvl6` | 密钥生成计时 | `records/sign-27/SQIsignTriangle_lvl6__keygen.json` |
| `SQIsignTriangle_lvl6` | 签名计时 | `records/sign-27/SQIsignTriangle_lvl6__sign.json` |
| `SQIsignTriangle_lvl6` | 验签计时 | `records/sign-27/SQIsignTriangle_lvl6__verify.json` |
| `SQIsignTriangle_lvl6` | 密钥生成哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl6__keygen.json` |
| `SQIsignTriangle_lvl6` | 签名哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl6__sign.json` |
| `SQIsignTriangle_lvl6` | 验签哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl6__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
