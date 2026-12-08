# sign-17 OPS Digital Signature Algorithm：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-17` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561086848880640.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：OPS Digital Signature Algorithm
- 测量的实现版本：参考实现
- 参数集：`OPSsig-128`, `OPSsig-256`, `OPSsig-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-17/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `OPSsig-128` | 指南配置 | 通过 |
| `OPSsig-256` | 指南配置 | 通过 |
| `OPSsig-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `OPSsig-128` | 密钥生成 | 2.22 M | 822 µs | 1.22e+03 | 813 µs | 3880 (5 × 776) |
| `OPSsig-128` | 签名 | 2.52 M | 936 µs | 1.07e+03 | 935 µs | 3350 (5 × 670) |
| `OPSsig-128` | 验签 | 2.05 M | 759 µs | 1.32e+03 | 759 µs | 3960 (5 × 792) |
| `OPSsig-256` | 密钥生成 | 3.73 M | 1.38 ms | 723 | 1.37 ms | 2230 (5 × 446) |
| `OPSsig-256` | 签名 | 4.91 M | 1.82 ms | 549 | 1.82 ms | 2035 (5 × 407) |
| `OPSsig-256` | 验签 | 3.47 M | 1.29 ms | 778 | 1.29 ms | 2445 (5 × 489) |
| `OPSsig-512` | 密钥生成 | 7.34 M | 2.72 ms | 367 | 2.7 ms | 1155 (5 × 231) |
| `OPSsig-512` | 签名 | 10.06 M | 3.73 ms | 268 | 3.73 ms | 685 (5 × 137) |
| `OPSsig-512` | 验签 | 6.89 M | 2.56 ms | 391 | 2.55 ms | 1180 (5 × 236) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `OPSsig-128` | 密钥生成 | 34288 | 1436 KiB | 1556 KiB |
| `OPSsig-128` | 签名 | 34288 | 1484 KiB | 1596 KiB |
| `OPSsig-128` | 验签 | 34288 | 1532 KiB | 1600 KiB |
| `OPSsig-256` | 密钥生成 | 34952 | 1444 KiB | 1588 KiB |
| `OPSsig-256` | 签名 | 34952 | 3552 KiB | 3688 KiB |
| `OPSsig-256` | 验签 | 34952 | 1588 KiB | 1660 KiB |
| `OPSsig-512` | 密钥生成 | 37440 | 1456 KiB | 1688 KiB |
| `OPSsig-512` | 签名 | 37440 | 1608 KiB | 1820 KiB |
| `OPSsig-512` | 验签 | 37440 | 1756 KiB | 1836 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `OPSsig-128` | 2560 | 3840 | 4349 |
| `OPSsig-256` | 3392 | 5056 | 5540 |
| `OPSsig-512` | 6720 | 9920 | 12021 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；优化版 AVX2 auxfunc.c 增加 sm3x4 / pseudoXOF_4x。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `OPSsig-128` | 密钥生成 | 92% | 0.6% | drng 2, pseudoXOF 17, pseudohash 1 |
| `OPSsig-128` | 签名 | 90% | 0.3% | drng 1, pseudoXOF 15.8, pseudohash 1, sm3hash 1.13 |
| `OPSsig-128` | 验签 | 87% | 0.0% | pseudoXOF 12, pseudohash 2, sm3hash 1 |
| `OPSsig-256` | 密钥生成 | 93% | 0.4% | drng 2, pseudoXOF 27.5, pseudohash 1 |
| `OPSsig-256` | 签名 | 89% | 0.2% | drng 1, pseudoXOF 27.6, pseudohash 2.93 |
| `OPSsig-256` | 验签 | 90% | 0.0% | pseudoXOF 18, pseudohash 3 |
| `OPSsig-512` | 密钥生成 | 92% | 0.2% | drng 2, pseudoXOF 27.1, pseudohash 1 |
| `OPSsig-512` | 签名 | 87% | 0.1% | drng 1, pseudoXOF 28.6, pseudohash 3.1 |
| `OPSsig-512` | 验签 | 89% | 0.0% | pseudoXOF 18, pseudohash 3 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `OPSsig-128` | KAT 日志（sha256 `f692d363f21e7d87…`） | `kat/sign-17/OPSsig-128.log` |
| `OPSsig-128` | 密钥生成计时 | `records/sign-17/OPSsig-128__keygen.json` |
| `OPSsig-128` | 签名计时 | `records/sign-17/OPSsig-128__sign.json` |
| `OPSsig-128` | 验签计时 | `records/sign-17/OPSsig-128__verify.json` |
| `OPSsig-128` | 密钥生成哈希剖析 | `profile/sign-17/OPSsig-128__keygen.json` |
| `OPSsig-128` | 签名哈希剖析 | `profile/sign-17/OPSsig-128__sign.json` |
| `OPSsig-128` | 验签哈希剖析 | `profile/sign-17/OPSsig-128__verify.json` |
| `OPSsig-256` | KAT 日志（sha256 `3d42fb4c2d7e0fd9…`） | `kat/sign-17/OPSsig-256.log` |
| `OPSsig-256` | 密钥生成计时 | `records/sign-17/OPSsig-256__keygen.json` |
| `OPSsig-256` | 签名计时 | `records/sign-17/OPSsig-256__sign.json` |
| `OPSsig-256` | 验签计时 | `records/sign-17/OPSsig-256__verify.json` |
| `OPSsig-256` | 密钥生成哈希剖析 | `profile/sign-17/OPSsig-256__keygen.json` |
| `OPSsig-256` | 签名哈希剖析 | `profile/sign-17/OPSsig-256__sign.json` |
| `OPSsig-256` | 验签哈希剖析 | `profile/sign-17/OPSsig-256__verify.json` |
| `OPSsig-512` | KAT 日志（sha256 `6e2b4228f846b432…`） | `kat/sign-17/OPSsig-512.log` |
| `OPSsig-512` | 密钥生成计时 | `records/sign-17/OPSsig-512__keygen.json` |
| `OPSsig-512` | 签名计时 | `records/sign-17/OPSsig-512__sign.json` |
| `OPSsig-512` | 验签计时 | `records/sign-17/OPSsig-512__verify.json` |
| `OPSsig-512` | 密钥生成哈希剖析 | `profile/sign-17/OPSsig-512__keygen.json` |
| `OPSsig-512` | 签名哈希剖析 | `profile/sign-17/OPSsig-512__sign.json` |
| `OPSsig-512` | 验签哈希剖析 | `profile/sign-17/OPSsig-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
