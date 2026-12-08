# sign-06 COMPASS-SIG：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-06` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561076912574464.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：COMPASS-SIG
- 测量的实现版本：参考实现
- 参数集：`COMPASS-SIG-128`, `COMPASS-SIG-256`, `COMPASS-SIG-384`, `COMPASS-SIG-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-06/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `COMPASS-SIG-128` | 指南配置 | 通过 |
| `COMPASS-SIG-256` | 指南配置 | 通过 |
| `COMPASS-SIG-384` | 指南配置 | 通过 |
| `COMPASS-SIG-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `COMPASS-SIG-128` | 密钥生成 | 1.31 M | 487 µs | 2.05e+03 | 487 µs | 6155 (5 × 1231) |
| `COMPASS-SIG-128` | 签名 | 1.69 M | 629 µs | 1.59e+03 | 628 µs | 4800 (5 × 960) |
| `COMPASS-SIG-128` | 验签 | 1.27 M | 472 µs | 2.12e+03 | 472 µs | 6480 (5 × 1296) |
| `COMPASS-SIG-256` | 密钥生成 | 4.92 M | 1.83 ms | 548 | 1.81 ms | 1645 (5 × 329) |
| `COMPASS-SIG-256` | 签名 | 6.33 M | 2.35 ms | 425 | 2.35 ms | 1295 (5 × 259) |
| `COMPASS-SIG-256` | 验签 | 4.75 M | 1.76 ms | 567 | 1.76 ms | 1740 (5 × 348) |
| `COMPASS-SIG-384` | 密钥生成 | 3.56 M | 1.32 ms | 755 | 1.32 ms | 2240 (5 × 448) |
| `COMPASS-SIG-384` | 签名 | 5.02 M | 1.86 ms | 537 | 1.86 ms | 1590 (5 × 318) |
| `COMPASS-SIG-384` | 验签 | 3.21 M | 1.19 ms | 838 | 1.19 ms | 2595 (5 × 519) |
| `COMPASS-SIG-512` | 密钥生成 | 5.56 M | 2.07 ms | 484 | 2.06 ms | 1470 (5 × 294) |
| `COMPASS-SIG-512` | 签名 | 7.60 M | 2.82 ms | 354 | 2.85 ms | 1095 (5 × 219) |
| `COMPASS-SIG-512` | 验签 | 5.15 M | 1.91 ms | 523 | 1.9 ms | 1640 (5 × 328) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `COMPASS-SIG-128` | 密钥生成 | 33200 | 1428 KiB | 34692 KiB |
| `COMPASS-SIG-128` | 签名 | 33200 | 1488 KiB | 31136 KiB |
| `COMPASS-SIG-128` | 验签 | 33200 | 3592 KiB | 35096 KiB |
| `COMPASS-SIG-256` | 密钥生成 | 33552 | 1436 KiB | 37200 KiB |
| `COMPASS-SIG-256` | 签名 | 33552 | 1628 KiB | 33648 KiB |
| `COMPASS-SIG-256` | 验签 | 33552 | 1820 KiB | 38456 KiB |
| `COMPASS-SIG-384` | 密钥生成 | 39024 | 1448 KiB | 32216 KiB |
| `COMPASS-SIG-384` | 签名 | 39024 | 1640 KiB | 28044 KiB |
| `COMPASS-SIG-384` | 验签 | 39024 | 1832 KiB | 35324 KiB |
| `COMPASS-SIG-512` | 密钥生成 | 34784 | 1452 KiB | 34280 KiB |
| `COMPASS-SIG-512` | 签名 | 34784 | 1736 KiB | 29880 KiB |
| `COMPASS-SIG-512` | 验签 | 34784 | 2016 KiB | 36180 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `COMPASS-SIG-128` | 1664 | 960 | 2080 |
| `COMPASS-SIG-256` | 3616 | 2144 | 4080 |
| `COMPASS-SIG-384` | 5792 | 3136 | 7344 |
| `COMPASS-SIG-512` | 7648 | 4608 | 9024 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；名为 `shake*` 的函数是 pseudoXOF 的兼容包装。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `COMPASS-SIG-128` | 密钥生成 | 93% | 0.3% | drng 1, pseudoXOF 24 |
| `COMPASS-SIG-128` | 签名 | 88% | 0.0% | pseudoXOF 20 |
| `COMPASS-SIG-128` | 验签 | 93% | 0.0% | pseudoXOF 19 |
| `COMPASS-SIG-256` | 密钥生成 | 96% | 0.1% | drng 1, pseudoXOF 72 |
| `COMPASS-SIG-256` | 签名 | 90% | 0.0% | pseudoXOF 69 |
| `COMPASS-SIG-256` | 验签 | 95% | 0.0% | pseudoXOF 60 |
| `COMPASS-SIG-384` | 密钥生成 | 91% | 0.1% | drng 1, pseudoXOF 65 |
| `COMPASS-SIG-384` | 签名 | 81% | 0.0% | pseudoXOF 134 |
| `COMPASS-SIG-384` | 验签 | 90% | 0.0% | pseudoXOF 46 |
| `COMPASS-SIG-512` | 密钥生成 | 92% | 0.1% | drng 1, pseudoXOF 94 |
| `COMPASS-SIG-512` | 签名 | 82% | 0.0% | pseudoXOF 225 |
| `COMPASS-SIG-512` | 验签 | 91% | 0.0% | pseudoXOF 69 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `COMPASS-SIG-128` | KAT 日志（sha256 `0b9eb2f7d9b6a74a…`） | `kat/sign-06/COMPASS-SIG-128.log` |
| `COMPASS-SIG-128` | 密钥生成计时 | `records/sign-06/COMPASS-SIG-128__keygen.json` |
| `COMPASS-SIG-128` | 签名计时 | `records/sign-06/COMPASS-SIG-128__sign.json` |
| `COMPASS-SIG-128` | 验签计时 | `records/sign-06/COMPASS-SIG-128__verify.json` |
| `COMPASS-SIG-128` | 密钥生成哈希剖析 | `profile/sign-06/COMPASS-SIG-128__keygen.json` |
| `COMPASS-SIG-128` | 签名哈希剖析 | `profile/sign-06/COMPASS-SIG-128__sign.json` |
| `COMPASS-SIG-128` | 验签哈希剖析 | `profile/sign-06/COMPASS-SIG-128__verify.json` |
| `COMPASS-SIG-256` | KAT 日志（sha256 `60303efad5b30986…`） | `kat/sign-06/COMPASS-SIG-256.log` |
| `COMPASS-SIG-256` | 密钥生成计时 | `records/sign-06/COMPASS-SIG-256__keygen.json` |
| `COMPASS-SIG-256` | 签名计时 | `records/sign-06/COMPASS-SIG-256__sign.json` |
| `COMPASS-SIG-256` | 验签计时 | `records/sign-06/COMPASS-SIG-256__verify.json` |
| `COMPASS-SIG-256` | 密钥生成哈希剖析 | `profile/sign-06/COMPASS-SIG-256__keygen.json` |
| `COMPASS-SIG-256` | 签名哈希剖析 | `profile/sign-06/COMPASS-SIG-256__sign.json` |
| `COMPASS-SIG-256` | 验签哈希剖析 | `profile/sign-06/COMPASS-SIG-256__verify.json` |
| `COMPASS-SIG-384` | KAT 日志（sha256 `120820888e4c1e3f…`） | `kat/sign-06/COMPASS-SIG-384.log` |
| `COMPASS-SIG-384` | 密钥生成计时 | `records/sign-06/COMPASS-SIG-384__keygen.json` |
| `COMPASS-SIG-384` | 签名计时 | `records/sign-06/COMPASS-SIG-384__sign.json` |
| `COMPASS-SIG-384` | 验签计时 | `records/sign-06/COMPASS-SIG-384__verify.json` |
| `COMPASS-SIG-384` | 密钥生成哈希剖析 | `profile/sign-06/COMPASS-SIG-384__keygen.json` |
| `COMPASS-SIG-384` | 签名哈希剖析 | `profile/sign-06/COMPASS-SIG-384__sign.json` |
| `COMPASS-SIG-384` | 验签哈希剖析 | `profile/sign-06/COMPASS-SIG-384__verify.json` |
| `COMPASS-SIG-512` | KAT 日志（sha256 `9a1d5333d830ce56…`） | `kat/sign-06/COMPASS-SIG-512.log` |
| `COMPASS-SIG-512` | 密钥生成计时 | `records/sign-06/COMPASS-SIG-512__keygen.json` |
| `COMPASS-SIG-512` | 签名计时 | `records/sign-06/COMPASS-SIG-512__sign.json` |
| `COMPASS-SIG-512` | 验签计时 | `records/sign-06/COMPASS-SIG-512__verify.json` |
| `COMPASS-SIG-512` | 密钥生成哈希剖析 | `profile/sign-06/COMPASS-SIG-512__keygen.json` |
| `COMPASS-SIG-512` | 签名哈希剖析 | `profile/sign-06/COMPASS-SIG-512__sign.json` |
| `COMPASS-SIG-512` | 验签哈希剖析 | `profile/sign-06/COMPASS-SIG-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
