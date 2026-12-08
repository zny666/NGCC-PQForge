# sign-24 Sigurd：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-24` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561096235732992.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Sigurd
- 测量的实现版本：参考实现
- 参数集：`Sigurd-128`, `Sigurd-256`, `Sigurd-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-24/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Sigurd-128` | 指南配置 | 通过 |
| `Sigurd-256` | 指南配置 | 通过 |
| `Sigurd-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Sigurd-128` | 密钥生成 | 15.95 M | 5.92 ms | 169 | 5.92 ms | 295 (5 × 59) |
| `Sigurd-128` | 签名 | 30.42 M | 11.3 ms | 88.6 | 11.2 ms | 245 (5 × 49) |
| `Sigurd-128` | 验签 | 13.81 M | 5.12 ms | 195 | 5.12 ms | 510 (5 × 102) |
| `Sigurd-256` | 密钥生成 | 86.23 M | 32 ms | 31.2 | 31.9 ms | 100 (5 × 20) |
| `Sigurd-256` | 签名 | 282.20 M | 105 ms | 9.55 | 104 ms | 100 (5 × 20) |
| `Sigurd-256` | 验签 | 100.85 M | 37.4 ms | 26.7 | 37.4 ms | 100 (5 × 20) |
| `Sigurd-512` | 密钥生成 | 461.63 M | 171 ms | 5.84 | 171 ms | 100 (5 × 20) |
| `Sigurd-512` | 签名 | 2.78 G | 1.03 s | 0.97 | 1.03 s | 100 (5 × 20) |
| `Sigurd-512` | 验签 | 922.08 M | 345 ms | 2.9 | 344 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Sigurd-128` | 密钥生成 | 771640 | 1504 KiB | 4436 KiB |
| `Sigurd-128` | 签名 | 771640 | 4348 KiB | 4476 KiB |
| `Sigurd-128` | 验签 | 771640 | 4504 KiB | 10808 KiB |
| `Sigurd-256` | 密钥生成 | 838352 | 1576 KiB | 5660 KiB |
| `Sigurd-256` | 签名 | 838352 | 4020 KiB | 8340 KiB |
| `Sigurd-256` | 验签 | 838352 | 6004 KiB | 32436 KiB |
| `Sigurd-512` | 密钥生成 | 1763548 | 3552 KiB | 17340 KiB |
| `Sigurd-512` | 签名 | 1763548 | 4524 KiB | 31388 KiB |
| `Sigurd-512` | 验签 | 1763548 | 17476 KiB | 131240 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Sigurd-128` | 112 | 80 | 25108 ≈ 标称值 |
| `Sigurd-256` | 212 | 128 | 74756 ≈ 标称值 |
| `Sigurd-512` | 435 | 256 | 282692 ≈ 标称值 |

提交的签名 API 报告缓冲区容量，而非固定传输长度；上述标称值是规范中的代表性尺寸，实际签名长度可变。

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Sigurd-128` | 密钥生成 | 26% | 0.1% | drng 2, pseudoXOF 2 |
| `Sigurd-128` | 签名 | 36% | 1.6% | drng 2, pseudoXOF 7, sm3hash 3.15e+03 |
| `Sigurd-128` | 验签 | 45% | 0.0% | pseudoXOF 6, sm3hash 743 |
| `Sigurd-256` | 密钥生成 | 39% | 0.0% | drng 2, pseudoXOF 2 |
| `Sigurd-256` | 签名 | 62% | 0.4% | drng 2, pseudoXOF 7, pseudohash 1.04e+04 |
| `Sigurd-256` | 验签 | 51% | 0.0% | pseudoXOF 6, pseudohash 1.05e+03 |
| `Sigurd-512` | 密钥生成 | 46% | 0.0% | drng 2, pseudoXOF 2 |
| `Sigurd-512` | 签名 | 63% | 0.2% | drng 2, pseudoXOF 7, pseudohash 3.97e+04 |
| `Sigurd-512` | 验签 | 34% | 0.0% | pseudoXOF 6, pseudohash 1.96e+03 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Sigurd-128` | KAT 日志（sha256 `9e997f2b63c1c7e5…`） | `kat/sign-24/Sigurd-128.log` |
| `Sigurd-128` | 密钥生成计时 | `records/sign-24/Sigurd-128__keygen.json` |
| `Sigurd-128` | 签名计时 | `records/sign-24/Sigurd-128__sign.json` |
| `Sigurd-128` | 验签计时 | `records/sign-24/Sigurd-128__verify.json` |
| `Sigurd-128` | 密钥生成哈希剖析 | `profile/sign-24/Sigurd-128__keygen.json` |
| `Sigurd-128` | 签名哈希剖析 | `profile/sign-24/Sigurd-128__sign.json` |
| `Sigurd-128` | 验签哈希剖析 | `profile/sign-24/Sigurd-128__verify.json` |
| `Sigurd-256` | KAT 日志（sha256 `30230e598c678dfe…`） | `kat/sign-24/Sigurd-256.log` |
| `Sigurd-256` | 密钥生成计时 | `records/sign-24/Sigurd-256__keygen.json` |
| `Sigurd-256` | 签名计时 | `records/sign-24/Sigurd-256__sign.json` |
| `Sigurd-256` | 验签计时 | `records/sign-24/Sigurd-256__verify.json` |
| `Sigurd-256` | 密钥生成哈希剖析 | `profile/sign-24/Sigurd-256__keygen.json` |
| `Sigurd-256` | 签名哈希剖析 | `profile/sign-24/Sigurd-256__sign.json` |
| `Sigurd-256` | 验签哈希剖析 | `profile/sign-24/Sigurd-256__verify.json` |
| `Sigurd-512` | KAT 日志（sha256 `9a8fab8cbd7d2362…`） | `kat/sign-24/Sigurd-512.log` |
| `Sigurd-512` | 密钥生成计时 | `records/sign-24/Sigurd-512__keygen.json` |
| `Sigurd-512` | 签名计时 | `records/sign-24/Sigurd-512__sign.json` |
| `Sigurd-512` | 验签计时 | `records/sign-24/Sigurd-512__verify.json` |
| `Sigurd-512` | 密钥生成哈希剖析 | `profile/sign-24/Sigurd-512__keygen.json` |
| `Sigurd-512` | 签名哈希剖析 | `profile/sign-24/Sigurd-512__sign.json` |
| `Sigurd-512` | 验签哈希剖析 | `profile/sign-24/Sigurd-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
