# sign-22 Rhyme：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-22` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561095950520320.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Rhyme
- 测量的实现版本：参考实现
- 参数集：`Rhyme-SHAKE-128`, `Rhyme-SHAKE-256`, `Rhyme-SHAKE-384`, `Rhyme-SHAKE-512`, `Rhyme-SM3-128`, `Rhyme-SM3-256`, `Rhyme-SM3-384`, `Rhyme-SM3-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-22/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Rhyme-SHAKE-128` | 指南配置 | 通过 |
| `Rhyme-SHAKE-256` | 指南配置 | 通过 |
| `Rhyme-SHAKE-384` | 指南配置 | 通过 |
| `Rhyme-SHAKE-512` | 指南配置 | 通过 |
| `Rhyme-SM3-128` | 指南配置 | 通过 |
| `Rhyme-SM3-256` | 指南配置 | 通过 |
| `Rhyme-SM3-384` | 指南配置 | 通过 |
| `Rhyme-SM3-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Rhyme-SHAKE-128` | 密钥生成 | 391.43 M | 145 ms | 6.89 | 145 ms | 100 (5 × 20) |
| `Rhyme-SHAKE-128` | 签名 | 1.60 M | 592 µs | 1.69e+03 | 592 µs | 4590 (5 × 918) |
| `Rhyme-SHAKE-128` | 验签 | 139.2 k | 51.7 µs | 1.94e+04 | 51.4 µs | 38370 (5 × 7674) |
| `Rhyme-SHAKE-256` | 密钥生成 | 866.01 M | 321 ms | 3.11 | 321 ms | 100 (5 × 20) |
| `Rhyme-SHAKE-256` | 签名 | 7.33 M | 2.72 ms | 368 | 2.72 ms | 1105 (5 × 221) |
| `Rhyme-SHAKE-256` | 验签 | 372.4 k | 138 µs | 7.24e+03 | 136 µs | 16945 (5 × 3389) |
| `Rhyme-SHAKE-384` | 密钥生成 | 3.40 G | 1.26 s | 0.793 | 1.26 s | 100 (5 × 20) |
| `Rhyme-SHAKE-384` | 签名 | 3.47 M | 1.29 ms | 776 | 1.29 ms | 2100 (5 × 420) |
| `Rhyme-SHAKE-384` | 验签 | 628.9 k | 233 µs | 4.28e+03 | 234 µs | 10175 (5 × 2035) |
| `Rhyme-SHAKE-512` | 密钥生成 | 4.25 G | 1.58 s | 0.634 | 1.58 s | 80 (5 × 16) |
| `Rhyme-SHAKE-512` | 签名 | 7.25 M | 2.69 ms | 372 | 2.69 ms | 1045 (5 × 209) |
| `Rhyme-SHAKE-512` | 验签 | 930.1 k | 345 µs | 2.9e+03 | 343 µs | 7045 (5 × 1409) |
| `Rhyme-SM3-128` | 密钥生成 | 420.26 M | 156 ms | 6.41 | 156 ms | 100 (5 × 20) |
| `Rhyme-SM3-128` | 签名 | 3.80 M | 1.41 ms | 709 | 1.41 ms | 2085 (5 × 417) |
| `Rhyme-SM3-128` | 验签 | 274.1 k | 102 µs | 9.82e+03 | 102 µs | 23955 (5 × 4791) |
| `Rhyme-SM3-256` | 密钥生成 | 1.10 G | 408 ms | 2.45 | 408 ms | 100 (5 × 20) |
| `Rhyme-SM3-256` | 签名 | 14.01 M | 5.2 ms | 192 | 5.19 ms | 565 (5 × 113) |
| `Rhyme-SM3-256` | 验签 | 785.3 k | 292 µs | 3.43e+03 | 290 µs | 8755 (5 × 1751) |
| `Rhyme-SM3-384` | 密钥生成 | 2.96 G | 1.1 s | 0.91 | 1.1 s | 100 (5 × 20) |
| `Rhyme-SM3-384` | 签名 | 20.72 M | 7.69 ms | 130 | 7.68 ms | 405 (5 × 81) |
| `Rhyme-SM3-384` | 验签 | 1.40 M | 520 µs | 1.92e+03 | 519 µs | 5550 (5 × 1110) |
| `Rhyme-SM3-512` | 密钥生成 | 3.28 G | 1.22 s | 0.823 | 1.22 s | 100 (5 × 20) |
| `Rhyme-SM3-512` | 签名 | 29.31 M | 10.9 ms | 91.9 | 10.8 ms | 285 (5 × 57) |
| `Rhyme-SM3-512` | 验签 | 1.89 M | 702 µs | 1.42e+03 | 703 µs | 4180 (5 × 836) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Rhyme-SHAKE-128` | 密钥生成 | 158848 | 1588 KiB | 2556 KiB |
| `Rhyme-SHAKE-128` | 签名 | 158848 | 3876 KiB | 4020 KiB |
| `Rhyme-SHAKE-128` | 验签 | 158848 | 4412 KiB | 4476 KiB |
| `Rhyme-SHAKE-256` | 密钥生成 | 206680 | 1608 KiB | 4028 KiB |
| `Rhyme-SHAKE-256` | 签名 | 206680 | 4460 KiB | 4688 KiB |
| `Rhyme-SHAKE-256` | 验签 | 206680 | 4712 KiB | 4776 KiB |
| `Rhyme-SHAKE-384` | 密钥生成 | 298080 | 1636 KiB | 5708 KiB |
| `Rhyme-SHAKE-384` | 签名 | 298080 | 5660 KiB | 6012 KiB |
| `Rhyme-SHAKE-384` | 验签 | 298080 | 5692 KiB | 5756 KiB |
| `Rhyme-SHAKE-512` | 密钥生成 | 296568 | 1644 KiB | 5760 KiB |
| `Rhyme-SHAKE-512` | 签名 | 296568 | 4988 KiB | 5388 KiB |
| `Rhyme-SHAKE-512` | 验签 | 296568 | 5760 KiB | 5824 KiB |
| `Rhyme-SM3-128` | 密钥生成 | 155424 | 1592 KiB | 5304 KiB |
| `Rhyme-SM3-128` | 签名 | 155424 | 4244 KiB | 19916 KiB |
| `Rhyme-SM3-128` | 验签 | 155424 | 2508 KiB | 18184 KiB |
| `Rhyme-SM3-256` | 密钥生成 | 207072 | 1608 KiB | 6704 KiB |
| `Rhyme-SM3-256` | 签名 | 207072 | 4180 KiB | 20100 KiB |
| `Rhyme-SM3-256` | 验签 | 207072 | 4852 KiB | 18040 KiB |
| `Rhyme-SM3-384` | 密钥生成 | 294536 | 1636 KiB | 10568 KiB |
| `Rhyme-SM3-384` | 签名 | 294536 | 5552 KiB | 21208 KiB |
| `Rhyme-SM3-384` | 验签 | 294536 | 5440 KiB | 19864 KiB |
| `Rhyme-SM3-512` | 密钥生成 | 292912 | 1644 KiB | 9904 KiB |
| `Rhyme-SM3-512` | 签名 | 292912 | 5448 KiB | 20856 KiB |
| `Rhyme-SM3-512` | 验签 | 292912 | 5900 KiB | 17148 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Rhyme-SHAKE-128` | 800 | 11072 | 1483 ≈ 标称值 |
| `Rhyme-SHAKE-256` | 1824 | 22336 | 3258 ≈ 标称值 |
| `Rhyme-SHAKE-384` | 2720 | 45760 | 4743 ≈ 标称值 |
| `Rhyme-SHAKE-512` | 3872 | 44864 | 7002 ≈ 标称值 |
| `Rhyme-SM3-128` | 800 | 11072 | 1483 ≈ 标称值 |
| `Rhyme-SM3-256` | 1824 | 22336 | 3258 ≈ 标称值 |
| `Rhyme-SM3-384` | 2720 | 45760 | 4743 ≈ 标称值 |
| `Rhyme-SM3-512` | 3872 | 44864 | 7002 ≈ 标称值 |

提交的签名 API 报告缓冲区容量，而非固定传输长度；上述标称值是规范中的代表性尺寸，实际签名长度可变。

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**取决于实例**；SM3 参数集采用基于 sm3hash 的计数器 XOF；SHAKE 参数集采用自带 FIPS 202（绕过 ICCS）。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Rhyme-SHAKE-128` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Rhyme-SHAKE-128` | 签名 | 0.0% | 0.0% | – |
| `Rhyme-SHAKE-128` | 验签 | 0.0% | 0.0% | – |
| `Rhyme-SHAKE-256` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Rhyme-SHAKE-256` | 签名 | 0.0% | 0.0% | – |
| `Rhyme-SHAKE-256` | 验签 | 0.0% | 0.0% | – |
| `Rhyme-SHAKE-384` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Rhyme-SHAKE-384` | 签名 | 0.0% | 0.0% | – |
| `Rhyme-SHAKE-384` | 验签 | 0.0% | 0.0% | – |
| `Rhyme-SHAKE-512` | 密钥生成 | 0.0% | 0.0% | drng 1 |
| `Rhyme-SHAKE-512` | 签名 | 0.0% | 0.0% | – |
| `Rhyme-SHAKE-512` | 验签 | 0.0% | 0.0% | – |
| `Rhyme-SM3-128` | 密钥生成 | 0.7% | 0.0% | drng 1, sm3hash 953 |
| `Rhyme-SM3-128` | 签名 | 81% | 0.0% | sm3hash 1.18e+03 |
| `Rhyme-SM3-128` | 验签 | 64% | 0.0% | sm3hash 92 |
| `Rhyme-SM3-256` | 密钥生成 | 0.9% | 0.0% | drng 1, sm3hash 1.77e+03 |
| `Rhyme-SM3-256` | 签名 | 82% | 0.0% | sm3hash 4.35e+03 |
| `Rhyme-SM3-256` | 验签 | 66% | 0.0% | sm3hash 241 |
| `Rhyme-SM3-384` | 密钥生成 | 0.5% | 0.0% | drng 1, sm3hash 1.38e+04 |
| `Rhyme-SM3-384` | 签名 | 80% | 0.0% | sm3hash 6.26e+03 |
| `Rhyme-SM3-384` | 验签 | 65% | 0.0% | sm3hash 446 |
| `Rhyme-SM3-512` | 密钥生成 | 0.6% | 0.0% | drng 1, sm3hash 6.59e+03 |
| `Rhyme-SM3-512` | 签名 | 81% | 0.0% | sm3hash 8.85e+03 |
| `Rhyme-SM3-512` | 验签 | 62% | 0.0% | sm3hash 474 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Rhyme-SHAKE-128` | KAT 日志（sha256 `fb31d19acdd3d901…`） | `kat/sign-22/Rhyme-SHAKE-128.log` |
| `Rhyme-SHAKE-128` | 密钥生成计时 | `records/sign-22/Rhyme-SHAKE-128__keygen.json` |
| `Rhyme-SHAKE-128` | 签名计时 | `records/sign-22/Rhyme-SHAKE-128__sign.json` |
| `Rhyme-SHAKE-128` | 验签计时 | `records/sign-22/Rhyme-SHAKE-128__verify.json` |
| `Rhyme-SHAKE-128` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SHAKE-128__keygen.json` |
| `Rhyme-SHAKE-128` | 签名哈希剖析 | `profile/sign-22/Rhyme-SHAKE-128__sign.json` |
| `Rhyme-SHAKE-128` | 验签哈希剖析 | `profile/sign-22/Rhyme-SHAKE-128__verify.json` |
| `Rhyme-SHAKE-256` | KAT 日志（sha256 `1e0baf52abf29bb1…`） | `kat/sign-22/Rhyme-SHAKE-256.log` |
| `Rhyme-SHAKE-256` | 密钥生成计时 | `records/sign-22/Rhyme-SHAKE-256__keygen.json` |
| `Rhyme-SHAKE-256` | 签名计时 | `records/sign-22/Rhyme-SHAKE-256__sign.json` |
| `Rhyme-SHAKE-256` | 验签计时 | `records/sign-22/Rhyme-SHAKE-256__verify.json` |
| `Rhyme-SHAKE-256` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SHAKE-256__keygen.json` |
| `Rhyme-SHAKE-256` | 签名哈希剖析 | `profile/sign-22/Rhyme-SHAKE-256__sign.json` |
| `Rhyme-SHAKE-256` | 验签哈希剖析 | `profile/sign-22/Rhyme-SHAKE-256__verify.json` |
| `Rhyme-SHAKE-384` | KAT 日志（sha256 `960929cd2bbdd68c…`） | `kat/sign-22/Rhyme-SHAKE-384.log` |
| `Rhyme-SHAKE-384` | 密钥生成计时 | `records/sign-22/Rhyme-SHAKE-384__keygen.json` |
| `Rhyme-SHAKE-384` | 签名计时 | `records/sign-22/Rhyme-SHAKE-384__sign.json` |
| `Rhyme-SHAKE-384` | 验签计时 | `records/sign-22/Rhyme-SHAKE-384__verify.json` |
| `Rhyme-SHAKE-384` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SHAKE-384__keygen.json` |
| `Rhyme-SHAKE-384` | 签名哈希剖析 | `profile/sign-22/Rhyme-SHAKE-384__sign.json` |
| `Rhyme-SHAKE-384` | 验签哈希剖析 | `profile/sign-22/Rhyme-SHAKE-384__verify.json` |
| `Rhyme-SHAKE-512` | KAT 日志（sha256 `e3a85502f0ae9b7f…`） | `kat/sign-22/Rhyme-SHAKE-512.log` |
| `Rhyme-SHAKE-512` | 密钥生成计时 | `records/sign-22/Rhyme-SHAKE-512__keygen.json` |
| `Rhyme-SHAKE-512` | 签名计时 | `records/sign-22/Rhyme-SHAKE-512__sign.json` |
| `Rhyme-SHAKE-512` | 验签计时 | `records/sign-22/Rhyme-SHAKE-512__verify.json` |
| `Rhyme-SHAKE-512` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SHAKE-512__keygen.json` |
| `Rhyme-SHAKE-512` | 签名哈希剖析 | `profile/sign-22/Rhyme-SHAKE-512__sign.json` |
| `Rhyme-SHAKE-512` | 验签哈希剖析 | `profile/sign-22/Rhyme-SHAKE-512__verify.json` |
| `Rhyme-SM3-128` | KAT 日志（sha256 `6bab502cc5fbb099…`） | `kat/sign-22/Rhyme-SM3-128.log` |
| `Rhyme-SM3-128` | 密钥生成计时 | `records/sign-22/Rhyme-SM3-128__keygen.json` |
| `Rhyme-SM3-128` | 签名计时 | `records/sign-22/Rhyme-SM3-128__sign.json` |
| `Rhyme-SM3-128` | 验签计时 | `records/sign-22/Rhyme-SM3-128__verify.json` |
| `Rhyme-SM3-128` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SM3-128__keygen.json` |
| `Rhyme-SM3-128` | 签名哈希剖析 | `profile/sign-22/Rhyme-SM3-128__sign.json` |
| `Rhyme-SM3-128` | 验签哈希剖析 | `profile/sign-22/Rhyme-SM3-128__verify.json` |
| `Rhyme-SM3-256` | KAT 日志（sha256 `75ec3acd7b40e127…`） | `kat/sign-22/Rhyme-SM3-256.log` |
| `Rhyme-SM3-256` | 密钥生成计时 | `records/sign-22/Rhyme-SM3-256__keygen.json` |
| `Rhyme-SM3-256` | 签名计时 | `records/sign-22/Rhyme-SM3-256__sign.json` |
| `Rhyme-SM3-256` | 验签计时 | `records/sign-22/Rhyme-SM3-256__verify.json` |
| `Rhyme-SM3-256` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SM3-256__keygen.json` |
| `Rhyme-SM3-256` | 签名哈希剖析 | `profile/sign-22/Rhyme-SM3-256__sign.json` |
| `Rhyme-SM3-256` | 验签哈希剖析 | `profile/sign-22/Rhyme-SM3-256__verify.json` |
| `Rhyme-SM3-384` | KAT 日志（sha256 `0d25194d08819cf7…`） | `kat/sign-22/Rhyme-SM3-384.log` |
| `Rhyme-SM3-384` | 密钥生成计时 | `records/sign-22/Rhyme-SM3-384__keygen.json` |
| `Rhyme-SM3-384` | 签名计时 | `records/sign-22/Rhyme-SM3-384__sign.json` |
| `Rhyme-SM3-384` | 验签计时 | `records/sign-22/Rhyme-SM3-384__verify.json` |
| `Rhyme-SM3-384` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SM3-384__keygen.json` |
| `Rhyme-SM3-384` | 签名哈希剖析 | `profile/sign-22/Rhyme-SM3-384__sign.json` |
| `Rhyme-SM3-384` | 验签哈希剖析 | `profile/sign-22/Rhyme-SM3-384__verify.json` |
| `Rhyme-SM3-512` | KAT 日志（sha256 `7f6a15f4e5f4530f…`） | `kat/sign-22/Rhyme-SM3-512.log` |
| `Rhyme-SM3-512` | 密钥生成计时 | `records/sign-22/Rhyme-SM3-512__keygen.json` |
| `Rhyme-SM3-512` | 签名计时 | `records/sign-22/Rhyme-SM3-512__sign.json` |
| `Rhyme-SM3-512` | 验签计时 | `records/sign-22/Rhyme-SM3-512__verify.json` |
| `Rhyme-SM3-512` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SM3-512__keygen.json` |
| `Rhyme-SM3-512` | 签名哈希剖析 | `profile/sign-22/Rhyme-SM3-512__sign.json` |
| `Rhyme-SM3-512` | 验签哈希剖析 | `profile/sign-22/Rhyme-SM3-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
