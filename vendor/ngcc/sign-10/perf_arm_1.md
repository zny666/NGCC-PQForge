# sign-10 Facto-DSA：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-10` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077457833984.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Facto-DSA
- 测量的实现版本：参考实现
- 参数集：`Facto-DSA-128`, `Facto-DSA-256`, `Facto-DSA-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-10/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Facto-DSA-128` | 指南配置 | 通过 |
| `Facto-DSA-256` | 指南配置 | 通过 |
| `Facto-DSA-512` | 测试框架默认配置 | 无 KAT [1] |

[1] 无 KAT：提交包没有 Facto-DSA-512 的 KAT 文件，因此无法对照提交向量检查其输出；其余 Facto-DSA 实例通过。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Facto-DSA-128` | 密钥生成 | 6.14 M | 2.28 ms | 439 | 2.28 ms | 1345 (5 × 269) |
| `Facto-DSA-128` | 签名 | 1.91 M | 708 µs | 1.41e+03 | 708 µs | 7380 (5 × 1476) |
| `Facto-DSA-128` | 验签 | 909.9 k | 338 µs | 2.96e+03 | 338 µs | 9320 (5 × 1864) |
| `Facto-DSA-256` | 密钥生成 | 115.14 M | 42.7 ms | 23.4 | 42.8 ms | 100 (5 × 20) |
| `Facto-DSA-256` | 签名 | 10.61 M | 3.93 ms | 254 | 3.93 ms | 655 (5 × 131) |
| `Facto-DSA-256` | 验签 | 10.20 M | 3.79 ms | 264 | 3.77 ms | 840 (5 × 168) |
| `Facto-DSA-512` | 密钥生成 | 2.03 G | 754 ms | 1.33 | 754 ms | 100 (5 × 20) |
| `Facto-DSA-512` | 签名 | 132.53 M | 49.2 ms | 20.3 | 49.2 ms | 115 (5 × 23) |
| `Facto-DSA-512` | 验签 | 127.13 M | 47.2 ms | 21.2 | 46.7 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Facto-DSA-128` | 密钥生成 | 38436 | 3460 KiB | 3528 KiB |
| `Facto-DSA-128` | 签名 | 38436 | 3556 KiB | 3624 KiB |
| `Facto-DSA-128` | 验签 | 38436 | 3520 KiB | 3584 KiB |
| `Facto-DSA-256` | 密钥生成 | 39700 | 1888 KiB | 4576 KiB |
| `Facto-DSA-256` | 签名 | 39700 | 4016 KiB | 4100 KiB |
| `Facto-DSA-256` | 验签 | 39700 | 2492 KiB | 2556 KiB |
| `Facto-DSA-512` | 密钥生成 | 40956 | 1492 KiB | 15512 KiB |
| `Facto-DSA-512` | 签名 | 40956 | 7848 KiB | 15308 KiB |
| `Facto-DSA-512` | 验签 | 40956 | 7928 KiB | 13264 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Facto-DSA-128` | 40040 | 3094 | 40 |
| `Facto-DSA-256` | 456960 | 11662 | 68 |
| `Facto-DSA-512` | 5674240 | 61922 | 128 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Facto-DSA-128` | 密钥生成 | 13% | 2.9% | drng 1, sm3hash 1 |
| `Facto-DSA-128` | 签名 | 0.6% | 9.2% | drng 1, pseudoXOF 1 |
| `Facto-DSA-128` | 验签 | 88% | 0.0% | pseudoXOF 1, sm3hash 1 |
| `Facto-DSA-256` | 密钥生成 | 7.9% | 0.5% | drng 3, sm3hash 1 |
| `Facto-DSA-256` | 签名 | 0.1% | 1.8% | drng 1, pseudoXOF 1 |
| `Facto-DSA-256` | 验签 | 89% | 0.0% | pseudoXOF 1, sm3hash 1 |
| `Facto-DSA-512` | 密钥生成 | 5.6% | 0.1% | drng 16, sm3hash 1 |
| `Facto-DSA-512` | 签名 | 0.0% | 0.1% | drng 1, pseudoXOF 1 |
| `Facto-DSA-512` | 验签 | 89% | 0.0% | pseudoXOF 1, sm3hash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Facto-DSA-128` | KAT 日志（sha256 `f375c0bbeb2acc01…`） | `kat/sign-10/Facto-DSA-128.log` |
| `Facto-DSA-128` | 密钥生成计时 | `records/sign-10/Facto-DSA-128__keygen.json` |
| `Facto-DSA-128` | 签名计时 | `records/sign-10/Facto-DSA-128__sign.json` |
| `Facto-DSA-128` | 验签计时 | `records/sign-10/Facto-DSA-128__verify.json` |
| `Facto-DSA-128` | 密钥生成哈希剖析 | `profile/sign-10/Facto-DSA-128__keygen.json` |
| `Facto-DSA-128` | 签名哈希剖析 | `profile/sign-10/Facto-DSA-128__sign.json` |
| `Facto-DSA-128` | 验签哈希剖析 | `profile/sign-10/Facto-DSA-128__verify.json` |
| `Facto-DSA-256` | KAT 日志（sha256 `4268b6c5028e6366…`） | `kat/sign-10/Facto-DSA-256.log` |
| `Facto-DSA-256` | 密钥生成计时 | `records/sign-10/Facto-DSA-256__keygen.json` |
| `Facto-DSA-256` | 签名计时 | `records/sign-10/Facto-DSA-256__sign.json` |
| `Facto-DSA-256` | 验签计时 | `records/sign-10/Facto-DSA-256__verify.json` |
| `Facto-DSA-256` | 密钥生成哈希剖析 | `profile/sign-10/Facto-DSA-256__keygen.json` |
| `Facto-DSA-256` | 签名哈希剖析 | `profile/sign-10/Facto-DSA-256__sign.json` |
| `Facto-DSA-256` | 验签哈希剖析 | `profile/sign-10/Facto-DSA-256__verify.json` |
| `Facto-DSA-512` | KAT 日志（sha256 `65e40dfec44d2542…`） | `kat/sign-10/Facto-DSA-512.log` |
| `Facto-DSA-512` | 密钥生成计时 | `records/sign-10/Facto-DSA-512__keygen.json` |
| `Facto-DSA-512` | 签名计时 | `records/sign-10/Facto-DSA-512__sign.json` |
| `Facto-DSA-512` | 验签计时 | `records/sign-10/Facto-DSA-512__verify.json` |
| `Facto-DSA-512` | 密钥生成哈希剖析 | `profile/sign-10/Facto-DSA-512__keygen.json` |
| `Facto-DSA-512` | 签名哈希剖析 | `profile/sign-10/Facto-DSA-512__sign.json` |
| `Facto-DSA-512` | 验签哈希剖析 | `profile/sign-10/Facto-DSA-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
