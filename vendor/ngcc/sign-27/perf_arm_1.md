# sign-27 SQIsignTriangle：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-27` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561096613220352.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：SQIsignTriangle
- 测量的实现版本：参考实现
- 参数集：`SQIsignTriangle_lvl1`, `SQIsignTriangle_lvl2`, `SQIsignTriangle_lvl5`, `SQIsignTriangle_lvl6`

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
| `SQIsignTriangle_lvl1` | 密钥生成 | 96.61 M | 35.8 ms | 27.9 | 35.8 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl1` | 签名 | 185.52 M | 68.8 ms | 14.5 | 67.8 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl1` | 验签 | 16.49 M | 6.12 ms | 163 | 6.12 ms | 495 (5 × 99) |
| `SQIsignTriangle_lvl2` | 密钥生成 | 148.83 M | 55.2 ms | 18.1 | 55.3 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl2` | 签名 | 343.83 M | 128 ms | 7.84 | 124 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl2` | 验签 | 25.75 M | 9.55 ms | 105 | 9.54 ms | 330 (5 × 66) |
| `SQIsignTriangle_lvl5` | 密钥生成 | 477.10 M | 177 ms | 5.65 | 170 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl5` | 签名 | 913.34 M | 339 ms | 2.95 | 339 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl5` | 验签 | 134.00 M | 49.7 ms | 20.1 | 49.8 ms | 100 (5 × 20) |
| `SQIsignTriangle_lvl6` | 密钥生成 | 3.51 G | 1.3 s | 0.768 | 1.3 s | 100 (5 × 20) |
| `SQIsignTriangle_lvl6` | 签名 | 9.03 G | 3.35 s | 0.298 | 3.25 s | 100 (5 × 20) |
| `SQIsignTriangle_lvl6` | 验签 | 3.06 G | 1.13 s | 0.881 | 1.13 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `SQIsignTriangle_lvl1` | 密钥生成 | 262712 | 1668 KiB | 2564 KiB |
| `SQIsignTriangle_lvl1` | 签名 | 262712 | 2380 KiB | 4560 KiB |
| `SQIsignTriangle_lvl1` | 验签 | 262712 | 4492 KiB | 4556 KiB |
| `SQIsignTriangle_lvl2` | 密钥生成 | 255696 | 1656 KiB | 4544 KiB |
| `SQIsignTriangle_lvl2` | 签名 | 255696 | 2408 KiB | 4832 KiB |
| `SQIsignTriangle_lvl2` | 验签 | 255696 | 4584 KiB | 4648 KiB |
| `SQIsignTriangle_lvl5` | 密钥生成 | 262996 | 1668 KiB | 4576 KiB |
| `SQIsignTriangle_lvl5` | 签名 | 262996 | 4476 KiB | 4548 KiB |
| `SQIsignTriangle_lvl5` | 验签 | 262996 | 4668 KiB | 4732 KiB |
| `SQIsignTriangle_lvl6` | 密钥生成 | 273488 | 1680 KiB | 4632 KiB |
| `SQIsignTriangle_lvl6` | 签名 | 273488 | 2680 KiB | 4964 KiB |
| `SQIsignTriangle_lvl6` | 验签 | 273488 | 2956 KiB | 3056 KiB |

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
| `SQIsignTriangle_lvl1` | 密钥生成 | 0.0% | 7.5% | drng 1.62e+03 |
| `SQIsignTriangle_lvl1` | 签名 | 3.0% | 8.4% | drng 3.56e+03, pseudoXOF 49.3 |
| `SQIsignTriangle_lvl1` | 验签 | 4.0% | 0.0% | pseudoXOF 21 |
| `SQIsignTriangle_lvl2` | 密钥生成 | 0.0% | 4.6% | drng 1.59e+03 |
| `SQIsignTriangle_lvl2` | 签名 | 6.1% | 5.1% | drng 4.59e+03, pseudoXOF 76.9 |
| `SQIsignTriangle_lvl2` | 验签 | 0.4% | 0.0% | pseudoXOF 7 |
| `SQIsignTriangle_lvl5` | 密钥生成 | 0.0% | 2.9% | drng 3.13e+03 |
| `SQIsignTriangle_lvl5` | 签名 | 4.4% | 3.4% | drng 8.01e+03, pseudoXOF 67.8 |
| `SQIsignTriangle_lvl5` | 验签 | 42% | 0.0% | pseudoXOF 121 |
| `SQIsignTriangle_lvl6` | 密钥生成 | 0.0% | 0.7% | drng 4.72e+03 |
| `SQIsignTriangle_lvl6` | 签名 | 2.1% | 0.6% | drng 1.07e+04, pseudoXOF 119 |
| `SQIsignTriangle_lvl6` | 验签 | 84% | 0.0% | pseudoXOF 506 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `SQIsignTriangle_lvl1` | KAT 日志（sha256 `50654ed991102bb7…`） | `kat/sign-27/SQIsignTriangle_lvl1.log` |
| `SQIsignTriangle_lvl1` | 密钥生成计时 | `records/sign-27/SQIsignTriangle_lvl1__keygen.json` |
| `SQIsignTriangle_lvl1` | 签名计时 | `records/sign-27/SQIsignTriangle_lvl1__sign.json` |
| `SQIsignTriangle_lvl1` | 验签计时 | `records/sign-27/SQIsignTriangle_lvl1__verify.json` |
| `SQIsignTriangle_lvl1` | 密钥生成哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl1__keygen.json` |
| `SQIsignTriangle_lvl1` | 签名哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl1__sign.json` |
| `SQIsignTriangle_lvl1` | 验签哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl1__verify.json` |
| `SQIsignTriangle_lvl2` | KAT 日志（sha256 `abdd3dc441e83e18…`） | `kat/sign-27/SQIsignTriangle_lvl2.log` |
| `SQIsignTriangle_lvl2` | 密钥生成计时 | `records/sign-27/SQIsignTriangle_lvl2__keygen.json` |
| `SQIsignTriangle_lvl2` | 签名计时 | `records/sign-27/SQIsignTriangle_lvl2__sign.json` |
| `SQIsignTriangle_lvl2` | 验签计时 | `records/sign-27/SQIsignTriangle_lvl2__verify.json` |
| `SQIsignTriangle_lvl2` | 密钥生成哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl2__keygen.json` |
| `SQIsignTriangle_lvl2` | 签名哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl2__sign.json` |
| `SQIsignTriangle_lvl2` | 验签哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl2__verify.json` |
| `SQIsignTriangle_lvl5` | KAT 日志（sha256 `cd59356ad08ce15a…`） | `kat/sign-27/SQIsignTriangle_lvl5.log` |
| `SQIsignTriangle_lvl5` | 密钥生成计时 | `records/sign-27/SQIsignTriangle_lvl5__keygen.json` |
| `SQIsignTriangle_lvl5` | 签名计时 | `records/sign-27/SQIsignTriangle_lvl5__sign.json` |
| `SQIsignTriangle_lvl5` | 验签计时 | `records/sign-27/SQIsignTriangle_lvl5__verify.json` |
| `SQIsignTriangle_lvl5` | 密钥生成哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl5__keygen.json` |
| `SQIsignTriangle_lvl5` | 签名哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl5__sign.json` |
| `SQIsignTriangle_lvl5` | 验签哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl5__verify.json` |
| `SQIsignTriangle_lvl6` | KAT 日志（sha256 `a74525bc7fb68cd1…`） | `kat/sign-27/SQIsignTriangle_lvl6.log` |
| `SQIsignTriangle_lvl6` | 密钥生成计时 | `records/sign-27/SQIsignTriangle_lvl6__keygen.json` |
| `SQIsignTriangle_lvl6` | 签名计时 | `records/sign-27/SQIsignTriangle_lvl6__sign.json` |
| `SQIsignTriangle_lvl6` | 验签计时 | `records/sign-27/SQIsignTriangle_lvl6__verify.json` |
| `SQIsignTriangle_lvl6` | 密钥生成哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl6__keygen.json` |
| `SQIsignTriangle_lvl6` | 签名哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl6__sign.json` |
| `SQIsignTriangle_lvl6` | 验签哈希剖析 | `profile/sign-27/SQIsignTriangle_lvl6__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
