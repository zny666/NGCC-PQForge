# sign-20 Qing Luan：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-20` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561087243145216.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Qing Luan
- 测量的实现版本：参考实现
- 参数集：`QingLuan-128`, `QingLuan-256`, `QingLuan-384`, `QingLuan-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-20/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `QingLuan-128` | 指南配置 | 通过 |
| `QingLuan-256` | 指南配置 | 通过 |
| `QingLuan-384` | 指南配置 | 通过 |
| `QingLuan-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `QingLuan-128` | 密钥生成 | 259.4 k | 96.2 µs | 1.04e+04 | 95.5 µs | 30190 (5 × 6038) |
| `QingLuan-128` | 签名 | 14.93 M | 5.54 ms | 180 | 5.54 ms | 570 (5 × 114) |
| `QingLuan-128` | 验签 | 6.83 M | 2.53 ms | 395 | 2.53 ms | 1240 (5 × 248) |
| `QingLuan-256` | 密钥生成 | 1.60 M | 595 µs | 1.68e+03 | 595 µs | 5195 (5 × 1039) |
| `QingLuan-256` | 签名 | 93.84 M | 34.8 ms | 28.7 | 34.7 ms | 100 (5 × 20) |
| `QingLuan-256` | 验签 | 43.03 M | 16 ms | 62.6 | 16 ms | 200 (5 × 40) |
| `QingLuan-384` | 密钥生成 | 3.44 M | 1.28 ms | 783 | 1.28 ms | 2435 (5 × 487) |
| `QingLuan-384` | 签名 | 227.75 M | 84.5 ms | 11.8 | 84.5 ms | 100 (5 × 20) |
| `QingLuan-384` | 验签 | 108.13 M | 40.1 ms | 24.9 | 40.1 ms | 100 (5 × 20) |
| `QingLuan-512` | 密钥生成 | 8.44 M | 3.13 ms | 319 | 3.13 ms | 1000 (5 × 200) |
| `QingLuan-512` | 签名 | 538.64 M | 200 ms | 5 | 200 ms | 100 (5 × 20) |
| `QingLuan-512` | 验签 | 255.28 M | 94.7 ms | 10.6 | 94.6 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `QingLuan-128` | 密钥生成 | 31884 | 1444 KiB | 1512 KiB |
| `QingLuan-128` | 签名 | 31884 | 1448 KiB | 1628 KiB |
| `QingLuan-128` | 验签 | 31884 | 3560 KiB | 3624 KiB |
| `QingLuan-256` | 密钥生成 | 32288 | 1500 KiB | 1576 KiB |
| `QingLuan-256` | 签名 | 32288 | 1508 KiB | 3692 KiB |
| `QingLuan-256` | 验签 | 32288 | 3772 KiB | 3836 KiB |
| `QingLuan-384` | 密钥生成 | 32412 | 1588 KiB | 1684 KiB |
| `QingLuan-384` | 签名 | 32412 | 1616 KiB | 4924 KiB |
| `QingLuan-384` | 验签 | 32412 | 4396 KiB | 4704 KiB |
| `QingLuan-512` | 密钥生成 | 32672 | 3508 KiB | 3572 KiB |
| `QingLuan-512` | 签名 | 32672 | 3556 KiB | 6076 KiB |
| `QingLuan-512` | 验签 | 32672 | 4000 KiB | 5748 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `QingLuan-128` | 77 | 32 | 18720 |
| `QingLuan-256` | 153 | 64 | 74248 |
| `QingLuan-384` | 227 | 96 | 164940 |
| `QingLuan-512` | 302 | 128 | 292816 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；宽输出哈希与计数器 XOF 基于 sm3hash 构造，而非 pseudohash/pseudoXOF。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `QingLuan-128` | 密钥生成 | 68% | 1.6% | drng 1, sm3hash 133 |
| `QingLuan-128` | 签名 | 63% | 0.1% | drng 2, sm3hash 5.93e+03 |
| `QingLuan-128` | 验签 | 64% | 0.0% | sm3hash 2.54e+03 |
| `QingLuan-256` | 密钥生成 | 81% | 0.3% | drng 1, sm3hash 497 |
| `QingLuan-256` | 签名 | 76% | 0.0% | drng 2, sm3hash 2.28e+04 |
| `QingLuan-256` | 验签 | 77% | 0.0% | sm3hash 9.73e+03 |
| `QingLuan-384` | 密钥生成 | 82% | 0.2% | drng 1, sm3hash 1.07e+03 |
| `QingLuan-384` | 签名 | 77% | 0.0% | drng 2, sm3hash 5.01e+04 |
| `QingLuan-384` | 验签 | 80% | 0.0% | sm3hash 2.13e+04 |
| `QingLuan-512` | 密钥生成 | 86% | 0.1% | drng 1, sm3hash 1.87e+03 |
| `QingLuan-512` | 签名 | 82% | 0.0% | drng 2, sm3hash 8.85e+04 |
| `QingLuan-512` | 验签 | 84% | 0.0% | sm3hash 3.76e+04 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `QingLuan-128` | KAT 日志（sha256 `27641702af1bac89…`） | `kat/sign-20/QingLuan-128.log` |
| `QingLuan-128` | 密钥生成计时 | `records/sign-20/QingLuan-128__keygen.json` |
| `QingLuan-128` | 签名计时 | `records/sign-20/QingLuan-128__sign.json` |
| `QingLuan-128` | 验签计时 | `records/sign-20/QingLuan-128__verify.json` |
| `QingLuan-128` | 密钥生成哈希剖析 | `profile/sign-20/QingLuan-128__keygen.json` |
| `QingLuan-128` | 签名哈希剖析 | `profile/sign-20/QingLuan-128__sign.json` |
| `QingLuan-128` | 验签哈希剖析 | `profile/sign-20/QingLuan-128__verify.json` |
| `QingLuan-256` | KAT 日志（sha256 `92604f0ea56dafe9…`） | `kat/sign-20/QingLuan-256.log` |
| `QingLuan-256` | 密钥生成计时 | `records/sign-20/QingLuan-256__keygen.json` |
| `QingLuan-256` | 签名计时 | `records/sign-20/QingLuan-256__sign.json` |
| `QingLuan-256` | 验签计时 | `records/sign-20/QingLuan-256__verify.json` |
| `QingLuan-256` | 密钥生成哈希剖析 | `profile/sign-20/QingLuan-256__keygen.json` |
| `QingLuan-256` | 签名哈希剖析 | `profile/sign-20/QingLuan-256__sign.json` |
| `QingLuan-256` | 验签哈希剖析 | `profile/sign-20/QingLuan-256__verify.json` |
| `QingLuan-384` | KAT 日志（sha256 `74a73c25081b5b42…`） | `kat/sign-20/QingLuan-384.log` |
| `QingLuan-384` | 密钥生成计时 | `records/sign-20/QingLuan-384__keygen.json` |
| `QingLuan-384` | 签名计时 | `records/sign-20/QingLuan-384__sign.json` |
| `QingLuan-384` | 验签计时 | `records/sign-20/QingLuan-384__verify.json` |
| `QingLuan-384` | 密钥生成哈希剖析 | `profile/sign-20/QingLuan-384__keygen.json` |
| `QingLuan-384` | 签名哈希剖析 | `profile/sign-20/QingLuan-384__sign.json` |
| `QingLuan-384` | 验签哈希剖析 | `profile/sign-20/QingLuan-384__verify.json` |
| `QingLuan-512` | KAT 日志（sha256 `ed2031c69e9759cb…`） | `kat/sign-20/QingLuan-512.log` |
| `QingLuan-512` | 密钥生成计时 | `records/sign-20/QingLuan-512__keygen.json` |
| `QingLuan-512` | 签名计时 | `records/sign-20/QingLuan-512__sign.json` |
| `QingLuan-512` | 验签计时 | `records/sign-20/QingLuan-512__verify.json` |
| `QingLuan-512` | 密钥生成哈希剖析 | `profile/sign-20/QingLuan-512__keygen.json` |
| `QingLuan-512` | 签名哈希剖析 | `profile/sign-20/QingLuan-512__sign.json` |
| `QingLuan-512` | 验签哈希剖析 | `profile/sign-20/QingLuan-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
