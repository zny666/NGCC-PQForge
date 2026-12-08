# sign-22 Rhyme：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-22` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561095950520320.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Rhyme
- 测量的实现版本：参考实现
- 参数集：`Rhyme-SHAKE-128`, `Rhyme-SHAKE-256`, `Rhyme-SHAKE-384`, `Rhyme-SHAKE-512`, `Rhyme-SM3-128`, `Rhyme-SM3-256`, `Rhyme-SM3-384`, `Rhyme-SM3-512`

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
| `Rhyme-SHAKE-128` | 密钥生成 | 813.50 M | 390 ms | 2.56 | 389 ms | 100 (5 × 20) |
| `Rhyme-SHAKE-128` | 签名 | 2.18 M | 1.04 ms | 961 | 1.04 ms | 4290 (5 × 858) |
| `Rhyme-SHAKE-128` | 验签 | 191.2 k | 91.3 µs | 1.1e+04 | 91.3 µs | 35535 (5 × 7107) |
| `Rhyme-SHAKE-256` | 密钥生成 | 1.86 G | 892 ms | 1.12 | 890 ms | 100 (5 × 20) |
| `Rhyme-SHAKE-256` | 签名 | 9.75 M | 4.66 ms | 215 | 4.66 ms | 1070 (5 × 214) |
| `Rhyme-SHAKE-256` | 验签 | 433.3 k | 207 µs | 4.83e+03 | 207 µs | 15310 (5 × 3062) |
| `Rhyme-SHAKE-384` | 密钥生成 | 7.40 G | 3.55 s | 0.281 | 3.55 s | 100 (5 × 20) |
| `Rhyme-SHAKE-384` | 签名 | 4.97 M | 2.37 ms | 421 | 2.37 ms | 2025 (5 × 405) |
| `Rhyme-SHAKE-384` | 验签 | 788.2 k | 376 µs | 2.66e+03 | 376 µs | 8815 (5 × 1763) |
| `Rhyme-SHAKE-512` | 密钥生成 | 10.49 G | 5.04 s | 0.199 | 5.04 s | 75 (5 × 15) |
| `Rhyme-SHAKE-512` | 签名 | 9.88 M | 4.72 ms | 212 | 4.72 ms | 1040 (5 × 208) |
| `Rhyme-SHAKE-512` | 验签 | 1.18 M | 565 µs | 1.77e+03 | 565 µs | 6885 (5 × 1377) |
| `Rhyme-SM3-128` | 密钥生成 | 867.63 M | 416 ms | 2.4 | 415 ms | 100 (5 × 20) |
| `Rhyme-SM3-128` | 签名 | 4.27 M | 2.05 ms | 487 | 2.05 ms | 2325 (5 × 465) |
| `Rhyme-SM3-128` | 验签 | 338.8 k | 163 µs | 6.14e+03 | 163 µs | 24045 (5 × 4809) |
| `Rhyme-SM3-256` | 密钥生成 | 2.32 G | 1.11 s | 0.898 | 1.12 s | 100 (5 × 20) |
| `Rhyme-SM3-256` | 签名 | 15.55 M | 7.48 ms | 134 | 7.48 ms | 660 (5 × 132) |
| `Rhyme-SM3-256` | 验签 | 870.9 k | 419 µs | 2.39e+03 | 419 µs | 8475 (5 × 1695) |
| `Rhyme-SM3-384` | 密钥生成 | 6.54 G | 3.14 s | 0.319 | 3.14 s | 100 (5 × 20) |
| `Rhyme-SM3-384` | 签名 | 23.32 M | 11.2 ms | 89.2 | 11.2 ms | 440 (5 × 88) |
| `Rhyme-SM3-384` | 验签 | 1.60 M | 770 µs | 1.3e+03 | 770 µs | 5270 (5 × 1054) |
| `Rhyme-SM3-512` | 密钥生成 | 6.87 G | 3.3 s | 0.303 | 3.3 s | 100 (5 × 20) |
| `Rhyme-SM3-512` | 签名 | 32.58 M | 15.7 ms | 63.8 | 15.7 ms | 320 (5 × 64) |
| `Rhyme-SM3-512` | 验签 | 2.22 M | 1.07 ms | 936 | 1.07 ms | 4100 (5 × 820) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Rhyme-SHAKE-128` | 密钥生成 | 166137 | 2132 KiB | 3160 KiB |
| `Rhyme-SHAKE-128` | 签名 | 166137 | 3008 KiB | 3152 KiB |
| `Rhyme-SHAKE-128` | 验签 | 166137 | 3072 KiB | 3136 KiB |
| `Rhyme-SHAKE-256` | 密钥生成 | 213849 | 2148 KiB | 3584 KiB |
| `Rhyme-SHAKE-256` | 签名 | 213849 | 3136 KiB | 3368 KiB |
| `Rhyme-SHAKE-256` | 验签 | 213849 | 3312 KiB | 3376 KiB |
| `Rhyme-SHAKE-384` | 密钥生成 | 305521 | 2172 KiB | 4564 KiB |
| `Rhyme-SHAKE-384` | 签名 | 305521 | 3664 KiB | 4016 KiB |
| `Rhyme-SHAKE-384` | 验签 | 305521 | 3960 KiB | 4032 KiB |
| `Rhyme-SHAKE-512` | 密钥生成 | 303657 | 2168 KiB | 4548 KiB |
| `Rhyme-SHAKE-512` | 签名 | 303657 | 3996 KiB | 4404 KiB |
| `Rhyme-SHAKE-512` | 验签 | 303657 | 4328 KiB | 4392 KiB |
| `Rhyme-SM3-128` | 密钥生成 | 161729 | 2100 KiB | 3812 KiB |
| `Rhyme-SM3-128` | 签名 | 161729 | 3028 KiB | 20364 KiB |
| `Rhyme-SM3-128` | 验签 | 161729 | 3036 KiB | 17196 KiB |
| `Rhyme-SM3-256` | 密钥生成 | 209089 | 2140 KiB | 5520 KiB |
| `Rhyme-SM3-256` | 签名 | 209089 | 3404 KiB | 21552 KiB |
| `Rhyme-SM3-256` | 验签 | 209089 | 3588 KiB | 16232 KiB |
| `Rhyme-SM3-384` | 密钥生成 | 300953 | 2152 KiB | 9288 KiB |
| `Rhyme-SM3-384` | 签名 | 300953 | 3812 KiB | 21336 KiB |
| `Rhyme-SM3-384` | 验签 | 300953 | 4076 KiB | 18568 KiB |
| `Rhyme-SM3-512` | 密钥生成 | 299057 | 2180 KiB | 9004 KiB |
| `Rhyme-SM3-512` | 签名 | 299057 | 3836 KiB | 22096 KiB |
| `Rhyme-SM3-512` | 验签 | 299057 | 4236 KiB | 16032 KiB |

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
| `Rhyme-SM3-128` | 密钥生成 | 0.3% | 0.0% | drng 1, sm3hash 796 |
| `Rhyme-SM3-128` | 签名 | 75% | 0.0% | sm3hash 1.18e+03 |
| `Rhyme-SM3-128` | 验签 | 55% | 0.0% | sm3hash 92 |
| `Rhyme-SM3-256` | 密钥生成 | 0.4% | 0.0% | drng 1, sm3hash 1.77e+03 |
| `Rhyme-SM3-256` | 签名 | 77% | 0.0% | sm3hash 4.35e+03 |
| `Rhyme-SM3-256` | 验签 | 59% | 0.0% | sm3hash 241 |
| `Rhyme-SM3-384` | 密钥生成 | 0.2% | 0.0% | drng 1, sm3hash 1.38e+04 |
| `Rhyme-SM3-384` | 签名 | 74% | 0.0% | sm3hash 6.26e+03 |
| `Rhyme-SM3-384` | 验签 | 59% | 0.0% | sm3hash 446 |
| `Rhyme-SM3-512` | 密钥生成 | 0.3% | 0.0% | drng 1, sm3hash 6.59e+03 |
| `Rhyme-SM3-512` | 签名 | 76% | 0.0% | sm3hash 8.85e+03 |
| `Rhyme-SM3-512` | 验签 | 55% | 0.0% | sm3hash 474 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Rhyme-SHAKE-128` | KAT 日志（sha256 `3559fce51665e4e4…`） | `kat/sign-22/Rhyme-SHAKE-128.log` |
| `Rhyme-SHAKE-128` | 密钥生成计时 | `records/sign-22/Rhyme-SHAKE-128__keygen.json` |
| `Rhyme-SHAKE-128` | 签名计时 | `records/sign-22/Rhyme-SHAKE-128__sign.json` |
| `Rhyme-SHAKE-128` | 验签计时 | `records/sign-22/Rhyme-SHAKE-128__verify.json` |
| `Rhyme-SHAKE-128` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SHAKE-128__keygen.json` |
| `Rhyme-SHAKE-128` | 签名哈希剖析 | `profile/sign-22/Rhyme-SHAKE-128__sign.json` |
| `Rhyme-SHAKE-128` | 验签哈希剖析 | `profile/sign-22/Rhyme-SHAKE-128__verify.json` |
| `Rhyme-SHAKE-256` | KAT 日志（sha256 `1b3f5916ff3c9d6e…`） | `kat/sign-22/Rhyme-SHAKE-256.log` |
| `Rhyme-SHAKE-256` | 密钥生成计时 | `records/sign-22/Rhyme-SHAKE-256__keygen.json` |
| `Rhyme-SHAKE-256` | 签名计时 | `records/sign-22/Rhyme-SHAKE-256__sign.json` |
| `Rhyme-SHAKE-256` | 验签计时 | `records/sign-22/Rhyme-SHAKE-256__verify.json` |
| `Rhyme-SHAKE-256` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SHAKE-256__keygen.json` |
| `Rhyme-SHAKE-256` | 签名哈希剖析 | `profile/sign-22/Rhyme-SHAKE-256__sign.json` |
| `Rhyme-SHAKE-256` | 验签哈希剖析 | `profile/sign-22/Rhyme-SHAKE-256__verify.json` |
| `Rhyme-SHAKE-384` | KAT 日志（sha256 `2f14c775c51e2634…`） | `kat/sign-22/Rhyme-SHAKE-384.log` |
| `Rhyme-SHAKE-384` | 密钥生成计时 | `records/sign-22/Rhyme-SHAKE-384__keygen.json` |
| `Rhyme-SHAKE-384` | 签名计时 | `records/sign-22/Rhyme-SHAKE-384__sign.json` |
| `Rhyme-SHAKE-384` | 验签计时 | `records/sign-22/Rhyme-SHAKE-384__verify.json` |
| `Rhyme-SHAKE-384` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SHAKE-384__keygen.json` |
| `Rhyme-SHAKE-384` | 签名哈希剖析 | `profile/sign-22/Rhyme-SHAKE-384__sign.json` |
| `Rhyme-SHAKE-384` | 验签哈希剖析 | `profile/sign-22/Rhyme-SHAKE-384__verify.json` |
| `Rhyme-SHAKE-512` | KAT 日志（sha256 `a8fb3bfafed8377f…`） | `kat/sign-22/Rhyme-SHAKE-512.log` |
| `Rhyme-SHAKE-512` | 密钥生成计时 | `records/sign-22/Rhyme-SHAKE-512__keygen.json` |
| `Rhyme-SHAKE-512` | 签名计时 | `records/sign-22/Rhyme-SHAKE-512__sign.json` |
| `Rhyme-SHAKE-512` | 验签计时 | `records/sign-22/Rhyme-SHAKE-512__verify.json` |
| `Rhyme-SHAKE-512` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SHAKE-512__keygen.json` |
| `Rhyme-SHAKE-512` | 签名哈希剖析 | `profile/sign-22/Rhyme-SHAKE-512__sign.json` |
| `Rhyme-SHAKE-512` | 验签哈希剖析 | `profile/sign-22/Rhyme-SHAKE-512__verify.json` |
| `Rhyme-SM3-128` | KAT 日志（sha256 `790ffcbf37411ca1…`） | `kat/sign-22/Rhyme-SM3-128.log` |
| `Rhyme-SM3-128` | 密钥生成计时 | `records/sign-22/Rhyme-SM3-128__keygen.json` |
| `Rhyme-SM3-128` | 签名计时 | `records/sign-22/Rhyme-SM3-128__sign.json` |
| `Rhyme-SM3-128` | 验签计时 | `records/sign-22/Rhyme-SM3-128__verify.json` |
| `Rhyme-SM3-128` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SM3-128__keygen.json` |
| `Rhyme-SM3-128` | 签名哈希剖析 | `profile/sign-22/Rhyme-SM3-128__sign.json` |
| `Rhyme-SM3-128` | 验签哈希剖析 | `profile/sign-22/Rhyme-SM3-128__verify.json` |
| `Rhyme-SM3-256` | KAT 日志（sha256 `ffdcf5cf85f00df6…`） | `kat/sign-22/Rhyme-SM3-256.log` |
| `Rhyme-SM3-256` | 密钥生成计时 | `records/sign-22/Rhyme-SM3-256__keygen.json` |
| `Rhyme-SM3-256` | 签名计时 | `records/sign-22/Rhyme-SM3-256__sign.json` |
| `Rhyme-SM3-256` | 验签计时 | `records/sign-22/Rhyme-SM3-256__verify.json` |
| `Rhyme-SM3-256` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SM3-256__keygen.json` |
| `Rhyme-SM3-256` | 签名哈希剖析 | `profile/sign-22/Rhyme-SM3-256__sign.json` |
| `Rhyme-SM3-256` | 验签哈希剖析 | `profile/sign-22/Rhyme-SM3-256__verify.json` |
| `Rhyme-SM3-384` | KAT 日志（sha256 `6aedb8a92abbbf48…`） | `kat/sign-22/Rhyme-SM3-384.log` |
| `Rhyme-SM3-384` | 密钥生成计时 | `records/sign-22/Rhyme-SM3-384__keygen.json` |
| `Rhyme-SM3-384` | 签名计时 | `records/sign-22/Rhyme-SM3-384__sign.json` |
| `Rhyme-SM3-384` | 验签计时 | `records/sign-22/Rhyme-SM3-384__verify.json` |
| `Rhyme-SM3-384` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SM3-384__keygen.json` |
| `Rhyme-SM3-384` | 签名哈希剖析 | `profile/sign-22/Rhyme-SM3-384__sign.json` |
| `Rhyme-SM3-384` | 验签哈希剖析 | `profile/sign-22/Rhyme-SM3-384__verify.json` |
| `Rhyme-SM3-512` | KAT 日志（sha256 `76fa3baf6bf63f87…`） | `kat/sign-22/Rhyme-SM3-512.log` |
| `Rhyme-SM3-512` | 密钥生成计时 | `records/sign-22/Rhyme-SM3-512__keygen.json` |
| `Rhyme-SM3-512` | 签名计时 | `records/sign-22/Rhyme-SM3-512__sign.json` |
| `Rhyme-SM3-512` | 验签计时 | `records/sign-22/Rhyme-SM3-512__verify.json` |
| `Rhyme-SM3-512` | 密钥生成哈希剖析 | `profile/sign-22/Rhyme-SM3-512__keygen.json` |
| `Rhyme-SM3-512` | 签名哈希剖析 | `profile/sign-22/Rhyme-SM3-512__sign.json` |
| `Rhyme-SM3-512` | 验签哈希剖析 | `profile/sign-22/Rhyme-SM3-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
