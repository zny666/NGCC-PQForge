# sign-08 DARTS：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-08` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077176815616.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：DARTS
- 测量的实现版本：参考实现
- 参数集：`DARTS128`, `DARTS256`, `DARTS512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-08/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `DARTS128` | 指南配置 | 通过 |
| `DARTS256` | 指南配置 | 通过 |
| `DARTS512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `DARTS128` | 密钥生成 | 792.1 k | 294 µs | 3.4e+03 | 293 µs | 16755 (5 × 3351) |
| `DARTS128` | 签名 | 42.56 M | 15.8 ms | 63.3 | 15.7 ms | 205 (5 × 41) |
| `DARTS128` | 验签 | 316.0 k | 117 µs | 8.53e+03 | 117 µs | 25825 (5 × 5165) |
| `DARTS256` | 密钥生成 | 1.07 M | 396 µs | 2.52e+03 | 396 µs | 8395 (5 × 1679) |
| `DARTS256` | 签名 | 31.33 M | 11.6 ms | 86 | 11.6 ms | 270 (5 × 54) |
| `DARTS256` | 验签 | 798.8 k | 296 µs | 3.37e+03 | 293 µs | 10270 (5 × 2054) |
| `DARTS512` | 密钥生成 | 1.84 M | 683 µs | 1.46e+03 | 678 µs | 4415 (5 × 883) |
| `DARTS512` | 签名 | 9.97 M | 3.7 ms | 270 | 3.7 ms | 840 (5 × 168) |
| `DARTS512` | 验签 | 1.54 M | 571 µs | 1.75e+03 | 570 µs | 5430 (5 × 1086) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `DARTS128` | 密钥生成 | 50576 | 1444 KiB | 1540 KiB |
| `DARTS128` | 签名 | 50576 | 1472 KiB | 3624 KiB |
| `DARTS128` | 验签 | 50576 | 1536 KiB | 1600 KiB |
| `DARTS256` | 密钥生成 | 53360 | 3480 KiB | 3592 KiB |
| `DARTS256` | 签名 | 53360 | 1500 KiB | 1668 KiB |
| `DARTS256` | 验签 | 53360 | 1592 KiB | 1660 KiB |
| `DARTS512` | 密钥生成 | 59728 | 3492 KiB | 3656 KiB |
| `DARTS512` | 签名 | 59728 | 1568 KiB | 1828 KiB |
| `DARTS512` | 验签 | 59728 | 1756 KiB | 1820 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `DARTS128` | 1120 | 1536 | 1449 |
| `DARTS256` | 2208 | 2880 | 2489 |
| `DARTS512` | 4672 | 6016 | 5851 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；名为 x4 shake 的函数循环调用 ICCS XOF。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `DARTS128` | 密钥生成 | 53% | 0.5% | drng 1, pseudoXOF 8.61, pseudohash 8.61 |
| `DARTS128` | 签名 | 90% | 0.0% | pseudoXOF 210, pseudohash 83 |
| `DARTS128` | 验签 | 68% | 0.0% | pseudoXOF 3, pseudohash 3 |
| `DARTS256` | 密钥生成 | 70% | 0.4% | drng 1, pseudoXOF 19.1, pseudohash 12 |
| `DARTS256` | 签名 | 89% | 0.0% | pseudoXOF 148, pseudohash 55 |
| `DARTS256` | 验签 | 75% | 0.0% | pseudoXOF 6, pseudohash 6 |
| `DARTS512` | 密钥生成 | 66% | 0.3% | drng 1, pseudoXOF 50, pseudohash 10 |
| `DARTS512` | 签名 | 88% | 0.0% | pseudoXOF 77, pseudohash 13 |
| `DARTS512` | 验签 | 78% | 0.0% | pseudoXOF 47, pseudohash 6 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `DARTS128` | KAT 日志（sha256 `90fe2a8656951957…`） | `kat/sign-08/DARTS128.log` |
| `DARTS128` | 密钥生成计时 | `records/sign-08/DARTS128__keygen.json` |
| `DARTS128` | 签名计时 | `records/sign-08/DARTS128__sign.json` |
| `DARTS128` | 验签计时 | `records/sign-08/DARTS128__verify.json` |
| `DARTS128` | 密钥生成哈希剖析 | `profile/sign-08/DARTS128__keygen.json` |
| `DARTS128` | 签名哈希剖析 | `profile/sign-08/DARTS128__sign.json` |
| `DARTS128` | 验签哈希剖析 | `profile/sign-08/DARTS128__verify.json` |
| `DARTS256` | KAT 日志（sha256 `303c94164bf10d95…`） | `kat/sign-08/DARTS256.log` |
| `DARTS256` | 密钥生成计时 | `records/sign-08/DARTS256__keygen.json` |
| `DARTS256` | 签名计时 | `records/sign-08/DARTS256__sign.json` |
| `DARTS256` | 验签计时 | `records/sign-08/DARTS256__verify.json` |
| `DARTS256` | 密钥生成哈希剖析 | `profile/sign-08/DARTS256__keygen.json` |
| `DARTS256` | 签名哈希剖析 | `profile/sign-08/DARTS256__sign.json` |
| `DARTS256` | 验签哈希剖析 | `profile/sign-08/DARTS256__verify.json` |
| `DARTS512` | KAT 日志（sha256 `b4b786dd37a6582c…`） | `kat/sign-08/DARTS512.log` |
| `DARTS512` | 密钥生成计时 | `records/sign-08/DARTS512__keygen.json` |
| `DARTS512` | 签名计时 | `records/sign-08/DARTS512__sign.json` |
| `DARTS512` | 验签计时 | `records/sign-08/DARTS512__verify.json` |
| `DARTS512` | 密钥生成哈希剖析 | `profile/sign-08/DARTS512__keygen.json` |
| `DARTS512` | 签名哈希剖析 | `profile/sign-08/DARTS512__sign.json` |
| `DARTS512` | 验签哈希剖析 | `profile/sign-08/DARTS512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
