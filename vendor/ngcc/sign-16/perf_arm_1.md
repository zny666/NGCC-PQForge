# sign-16 Octarine：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-16` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561078258946048.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Octarine
- 测量的实现版本：参考实现
- 参数集：`Octarine-128`, `Octarine-256`, `Octarine-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-16/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Octarine-128` | 指南配置 | 通过 |
| `Octarine-256` | 指南配置 | 通过 |
| `Octarine-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Octarine-128` | 密钥生成 | 684.0 k | 254 µs | 3.94e+03 | 253 µs | 11265 (5 × 2253) |
| `Octarine-128` | 签名 | 1.84 M | 684 µs | 1.46e+03 | 680 µs | 4675 (5 × 935) |
| `Octarine-128` | 验签 | 767.8 k | 285 µs | 3.51e+03 | 285 µs | 10730 (5 × 2146) |
| `Octarine-256` | 密钥生成 | 1.32 M | 489 µs | 2.04e+03 | 487 µs | 6180 (5 × 1236) |
| `Octarine-256` | 签名 | 4.01 M | 1.49 ms | 672 | 1.48 ms | 3630 (5 × 726) |
| `Octarine-256` | 验签 | 1.50 M | 559 µs | 1.79e+03 | 558 µs | 5620 (5 × 1124) |
| `Octarine-512` | 密钥生成 | 3.40 M | 1.26 ms | 792 | 1.26 ms | 2340 (5 × 468) |
| `Octarine-512` | 签名 | 15.20 M | 5.64 ms | 177 | 5.64 ms | 905 (5 × 181) |
| `Octarine-512` | 验签 | 3.85 M | 1.43 ms | 700 | 1.43 ms | 2205 (5 × 441) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Octarine-128` | 密钥生成 | 54108 | 1452 KiB | 1560 KiB |
| `Octarine-128` | 签名 | 54108 | 1496 KiB | 1588 KiB |
| `Octarine-128` | 验签 | 54108 | 1524 KiB | 1588 KiB |
| `Octarine-256` | 密钥生成 | 51660 | 1456 KiB | 1600 KiB |
| `Octarine-256` | 签名 | 51660 | 1536 KiB | 1648 KiB |
| `Octarine-256` | 验签 | 51660 | 3608 KiB | 3672 KiB |
| `Octarine-512` | 密钥生成 | 52308 | 1476 KiB | 1732 KiB |
| `Octarine-512` | 签名 | 52308 | 1664 KiB | 1820 KiB |
| `Octarine-512` | 验签 | 52308 | 1756 KiB | 1828 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Octarine-128` | 1344 | 2432 | 2564 |
| `Octarine-256` | 2368 | 4608 | 5449 |
| `Octarine-512` | 5184 | 11776 | 14713 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Octarine-128` | 密钥生成 | 64% | 0.9% | drng 1, pseudoXOF 7 |
| `Octarine-128` | 签名 | 56% | 0.3% | drng 1, pseudoXOF 21.3 |
| `Octarine-128` | 验签 | 55% | 0.0% | pseudoXOF 9 |
| `Octarine-256` | 密钥生成 | 61% | 0.4% | drng 1, pseudoXOF 12 |
| `Octarine-256` | 签名 | 57% | 0.1% | drng 1, pseudoXOF 36.8 |
| `Octarine-256` | 验签 | 54% | 0.0% | pseudoXOF 13 |
| `Octarine-512` | 密钥生成 | 56% | 0.2% | drng 1, pseudoXOF 27 |
| `Octarine-512` | 签名 | 58% | 0.0% | drng 1, pseudoXOF 114 |
| `Octarine-512` | 验签 | 50% | 0.0% | pseudoXOF 26 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Octarine-128` | KAT 日志（sha256 `28ac09e7cbb93f95…`） | `kat/sign-16/Octarine-128.log` |
| `Octarine-128` | 密钥生成计时 | `records/sign-16/Octarine-128__keygen.json` |
| `Octarine-128` | 签名计时 | `records/sign-16/Octarine-128__sign.json` |
| `Octarine-128` | 验签计时 | `records/sign-16/Octarine-128__verify.json` |
| `Octarine-128` | 密钥生成哈希剖析 | `profile/sign-16/Octarine-128__keygen.json` |
| `Octarine-128` | 签名哈希剖析 | `profile/sign-16/Octarine-128__sign.json` |
| `Octarine-128` | 验签哈希剖析 | `profile/sign-16/Octarine-128__verify.json` |
| `Octarine-256` | KAT 日志（sha256 `284c6461568dcbd2…`） | `kat/sign-16/Octarine-256.log` |
| `Octarine-256` | 密钥生成计时 | `records/sign-16/Octarine-256__keygen.json` |
| `Octarine-256` | 签名计时 | `records/sign-16/Octarine-256__sign.json` |
| `Octarine-256` | 验签计时 | `records/sign-16/Octarine-256__verify.json` |
| `Octarine-256` | 密钥生成哈希剖析 | `profile/sign-16/Octarine-256__keygen.json` |
| `Octarine-256` | 签名哈希剖析 | `profile/sign-16/Octarine-256__sign.json` |
| `Octarine-256` | 验签哈希剖析 | `profile/sign-16/Octarine-256__verify.json` |
| `Octarine-512` | KAT 日志（sha256 `e08ca5eefdab1447…`） | `kat/sign-16/Octarine-512.log` |
| `Octarine-512` | 密钥生成计时 | `records/sign-16/Octarine-512__keygen.json` |
| `Octarine-512` | 签名计时 | `records/sign-16/Octarine-512__sign.json` |
| `Octarine-512` | 验签计时 | `records/sign-16/Octarine-512__verify.json` |
| `Octarine-512` | 密钥生成哈希剖析 | `profile/sign-16/Octarine-512__keygen.json` |
| `Octarine-512` | 签名哈希剖析 | `profile/sign-16/Octarine-512__sign.json` |
| `Octarine-512` | 验签哈希剖析 | `profile/sign-16/Octarine-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
