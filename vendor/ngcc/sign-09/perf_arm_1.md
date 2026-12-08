# sign-09 DOVE：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-09` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077311033344.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：DOVE
- 测量的实现版本：参考实现
- 参数集：`dove_classic_128`, `dove_classic_256`, `dove_classic_512`, `dove_pkc_skc_128`, `dove_pkc_skc_256`, `dove_pkc_skc_512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-09/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `dove_classic_128` | 指南配置 | 通过 |
| `dove_classic_256` | 指南配置 | 通过 |
| `dove_classic_512` | 指南配置 | 通过 |
| `dove_pkc_skc_128` | 指南配置 | 通过 |
| `dove_pkc_skc_256` | 指南配置 | 通过 |
| `dove_pkc_skc_512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `dove_classic_128` | 密钥生成 | 96.51 M | 35.8 ms | 27.9 | 35.8 ms | 100 (5 × 20) |
| `dove_classic_128` | 签名 | 2.22 M | 822 µs | 1.22e+03 | 822 µs | 3795 (5 × 759) |
| `dove_classic_128` | 验签 | 1.18 M | 438 µs | 2.28e+03 | 438 µs | 7145 (5 × 1429) |
| `dove_classic_256` | 密钥生成 | 1.98 G | 736 ms | 1.36 | 736 ms | 100 (5 × 20) |
| `dove_classic_256` | 签名 | 21.95 M | 8.14 ms | 123 | 8.14 ms | 390 (5 × 78) |
| `dove_classic_256` | 验签 | 4.93 M | 1.84 ms | 544 | 1.83 ms | 1715 (5 × 343) |
| `dove_classic_512` | 密钥生成 | 45.42 G | 16.9 s | 0.0593 | 16.9 s | 20 (5 × 4) |
| `dove_classic_512` | 签名 | 242.40 M | 90 ms | 11.1 | 90 ms | 100 (5 × 20) |
| `dove_classic_512` | 验签 | 59.19 M | 22 ms | 45.5 | 22 ms | 145 (5 × 29) |
| `dove_pkc_skc_128` | 密钥生成 | 85.06 M | 31.6 ms | 31.7 | 31.6 ms | 100 (5 × 20) |
| `dove_pkc_skc_128` | 签名 | 24.15 M | 8.96 ms | 112 | 8.96 ms | 355 (5 × 71) |
| `dove_pkc_skc_128` | 验签 | 7.57 M | 2.81 ms | 356 | 2.81 ms | 1125 (5 × 225) |
| `dove_pkc_skc_256` | 密钥生成 | 1.86 G | 689 ms | 1.45 | 689 ms | 100 (5 × 20) |
| `dove_pkc_skc_256` | 签名 | 355.93 M | 132 ms | 7.57 | 132 ms | 100 (5 × 20) |
| `dove_pkc_skc_256` | 验签 | 74.47 M | 27.6 ms | 36.2 | 27.4 ms | 120 (5 × 24) |
| `dove_pkc_skc_512` | 密钥生成 | 43.98 G | 16.3 s | 0.0613 | 16.3 s | 20 (5 × 4) |
| `dove_pkc_skc_512` | 签名 | 5.50 G | 2.04 s | 0.49 | 2.04 s | 100 (5 × 20) |
| `dove_pkc_skc_512` | 验签 | 822.09 M | 305 ms | 3.28 | 305 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `dove_classic_128` | 密钥生成 | 34236 | 1800 KiB | 1960 KiB |
| `dove_classic_128` | 签名 | 34236 | 3520 KiB | 3592 KiB |
| `dove_classic_128` | 验签 | 34236 | 3564 KiB | 3628 KiB |
| `dove_classic_256` | 密钥生成 | 34192 | 3428 KiB | 7956 KiB |
| `dove_classic_256` | 签名 | 34192 | 7420 KiB | 7496 KiB |
| `dove_classic_256` | 验签 | 34192 | 7380 KiB | 7564 KiB |
| `dove_classic_512` | 密钥生成 | 34684 | 1436 KiB | 50004 KiB |
| `dove_classic_512` | 签名 | 34684 | 45656 KiB | 49864 KiB |
| `dove_classic_512` | 验签 | 34684 | 45488 KiB | 49312 KiB |
| `dove_pkc_skc_128` | 密钥生成 | 34084 | 1468 KiB | 1628 KiB |
| `dove_pkc_skc_128` | 签名 | 34084 | 1556 KiB | 1636 KiB |
| `dove_pkc_skc_128` | 验签 | 34084 | 1564 KiB | 1628 KiB |
| `dove_pkc_skc_256` | 密钥生成 | 34008 | 3552 KiB | 4428 KiB |
| `dove_pkc_skc_256` | 签名 | 34008 | 3940 KiB | 4576 KiB |
| `dove_pkc_skc_256` | 验签 | 34008 | 4044 KiB | 4264 KiB |
| `dove_pkc_skc_512` | 密钥生成 | 34400 | 1432 KiB | 13080 KiB |
| `dove_pkc_skc_512` | 签名 | 34400 | 8368 KiB | 12576 KiB |
| `dove_pkc_skc_512` | 验签 | 34400 | 8652 KiB | 12868 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `dove_classic_128` | 191646 | 192990 | 136 |
| `dove_classic_256` | 2050352 | 1925976 | 296 |
| `dove_classic_512` | 22833052 | 20181508 | 648 |
| `dove_pkc_skc_128` | 43576 | 24 | 136 |
| `dove_pkc_skc_256` | 446992 | 40 | 296 |
| `dove_pkc_skc_512` | 5062192 | 72 | 648 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `dove_classic_128` | 密钥生成 | 19% | 0.0% | drng 1, pseudoXOF 140 |
| `dove_classic_128` | 签名 | 0.7% | 0.0% | pseudoXOF 3 |
| `dove_classic_128` | 验签 | 0.5% | 0.0% | pseudoXOF 1 |
| `dove_classic_256` | 密钥生成 | 10% | 0.0% | drng 1, pseudoXOF 299 |
| `dove_classic_256` | 签名 | 0.2% | 0.0% | pseudoXOF 3 |
| `dove_classic_256` | 验签 | 0.2% | 0.0% | pseudoXOF 1 |
| `dove_classic_512` | 密钥生成 | 4.9% | 0.0% | drng 1, pseudoXOF 664 |
| `dove_classic_512` | 签名 | 0.0% | 0.0% | pseudoXOF 3 |
| `dove_classic_512` | 验签 | 0.0% | 0.0% | pseudoXOF 1 |
| `dove_pkc_skc_128` | 密钥生成 | 7.8% | 0.0% | drng 1, pseudoXOF 52 |
| `dove_pkc_skc_128` | 签名 | 27% | 0.0% | pseudoXOF 55 |
| `dove_pkc_skc_128` | 验签 | 84% | 0.0% | pseudoXOF 52 |
| `dove_pkc_skc_256` | 密钥生成 | 3.7% | 0.0% | drng 1, pseudoXOF 107 |
| `dove_pkc_skc_256` | 签名 | 20% | 0.0% | pseudoXOF 110 |
| `dove_pkc_skc_256` | 验签 | 93% | 0.0% | pseudoXOF 107 |
| `dove_pkc_skc_512` | 密钥生成 | 1.7% | 0.0% | drng 1, pseudoXOF 232 |
| `dove_pkc_skc_512` | 签名 | 14% | 0.0% | pseudoXOF 235 |
| `dove_pkc_skc_512` | 验签 | 93% | 0.0% | pseudoXOF 232 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `dove_classic_128` | KAT 日志（sha256 `23e16a529c5a6371…`） | `kat/sign-09/dove_classic_128.log` |
| `dove_classic_128` | 密钥生成计时 | `records/sign-09/dove_classic_128__keygen.json` |
| `dove_classic_128` | 签名计时 | `records/sign-09/dove_classic_128__sign.json` |
| `dove_classic_128` | 验签计时 | `records/sign-09/dove_classic_128__verify.json` |
| `dove_classic_128` | 密钥生成哈希剖析 | `profile/sign-09/dove_classic_128__keygen.json` |
| `dove_classic_128` | 签名哈希剖析 | `profile/sign-09/dove_classic_128__sign.json` |
| `dove_classic_128` | 验签哈希剖析 | `profile/sign-09/dove_classic_128__verify.json` |
| `dove_classic_256` | KAT 日志（sha256 `792c5647145ad4a7…`） | `kat/sign-09/dove_classic_256.log` |
| `dove_classic_256` | 密钥生成计时 | `records/sign-09/dove_classic_256__keygen.json` |
| `dove_classic_256` | 签名计时 | `records/sign-09/dove_classic_256__sign.json` |
| `dove_classic_256` | 验签计时 | `records/sign-09/dove_classic_256__verify.json` |
| `dove_classic_256` | 密钥生成哈希剖析 | `profile/sign-09/dove_classic_256__keygen.json` |
| `dove_classic_256` | 签名哈希剖析 | `profile/sign-09/dove_classic_256__sign.json` |
| `dove_classic_256` | 验签哈希剖析 | `profile/sign-09/dove_classic_256__verify.json` |
| `dove_classic_512` | KAT 日志（sha256 `69edb4f157ff011e…`） | `kat/sign-09/dove_classic_512.log` |
| `dove_classic_512` | 密钥生成计时 | `records/sign-09/dove_classic_512__keygen.json` |
| `dove_classic_512` | 签名计时 | `records/sign-09/dove_classic_512__sign.json` |
| `dove_classic_512` | 验签计时 | `records/sign-09/dove_classic_512__verify.json` |
| `dove_classic_512` | 密钥生成哈希剖析 | `profile/sign-09/dove_classic_512__keygen.json` |
| `dove_classic_512` | 签名哈希剖析 | `profile/sign-09/dove_classic_512__sign.json` |
| `dove_classic_512` | 验签哈希剖析 | `profile/sign-09/dove_classic_512__verify.json` |
| `dove_pkc_skc_128` | KAT 日志（sha256 `f3c805d44d668704…`） | `kat/sign-09/dove_pkc_skc_128.log` |
| `dove_pkc_skc_128` | 密钥生成计时 | `records/sign-09/dove_pkc_skc_128__keygen.json` |
| `dove_pkc_skc_128` | 签名计时 | `records/sign-09/dove_pkc_skc_128__sign.json` |
| `dove_pkc_skc_128` | 验签计时 | `records/sign-09/dove_pkc_skc_128__verify.json` |
| `dove_pkc_skc_128` | 密钥生成哈希剖析 | `profile/sign-09/dove_pkc_skc_128__keygen.json` |
| `dove_pkc_skc_128` | 签名哈希剖析 | `profile/sign-09/dove_pkc_skc_128__sign.json` |
| `dove_pkc_skc_128` | 验签哈希剖析 | `profile/sign-09/dove_pkc_skc_128__verify.json` |
| `dove_pkc_skc_256` | KAT 日志（sha256 `b40153a220226c63…`） | `kat/sign-09/dove_pkc_skc_256.log` |
| `dove_pkc_skc_256` | 密钥生成计时 | `records/sign-09/dove_pkc_skc_256__keygen.json` |
| `dove_pkc_skc_256` | 签名计时 | `records/sign-09/dove_pkc_skc_256__sign.json` |
| `dove_pkc_skc_256` | 验签计时 | `records/sign-09/dove_pkc_skc_256__verify.json` |
| `dove_pkc_skc_256` | 密钥生成哈希剖析 | `profile/sign-09/dove_pkc_skc_256__keygen.json` |
| `dove_pkc_skc_256` | 签名哈希剖析 | `profile/sign-09/dove_pkc_skc_256__sign.json` |
| `dove_pkc_skc_256` | 验签哈希剖析 | `profile/sign-09/dove_pkc_skc_256__verify.json` |
| `dove_pkc_skc_512` | KAT 日志（sha256 `cc7cb2851e54484f…`） | `kat/sign-09/dove_pkc_skc_512.log` |
| `dove_pkc_skc_512` | 密钥生成计时 | `records/sign-09/dove_pkc_skc_512__keygen.json` |
| `dove_pkc_skc_512` | 签名计时 | `records/sign-09/dove_pkc_skc_512__sign.json` |
| `dove_pkc_skc_512` | 验签计时 | `records/sign-09/dove_pkc_skc_512__verify.json` |
| `dove_pkc_skc_512` | 密钥生成哈希剖析 | `profile/sign-09/dove_pkc_skc_512__keygen.json` |
| `dove_pkc_skc_512` | 签名哈希剖析 | `profile/sign-09/dove_pkc_skc_512__sign.json` |
| `dove_pkc_skc_512` | 验签哈希剖析 | `profile/sign-09/dove_pkc_skc_512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
