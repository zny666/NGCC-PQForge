# sign-30 TRINE：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-30` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561105463201792.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：TRINE
- 测量的实现版本：参考实现
- 参数集：`TRINE-128-Balanced`, `TRINE-128-ShortSig`, `TRINE-256-Balanced`, `TRINE-256-ShortSig`, `TRINE-512-Balanced`, `TRINE-512-ShortSig`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-30/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `TRINE-128-Balanced` | 指南配置 | 通过 |
| `TRINE-128-ShortSig` | 指南配置 | 通过 |
| `TRINE-256-Balanced` | 指南配置 | 通过 |
| `TRINE-256-ShortSig` | 指南配置 | 通过 |
| `TRINE-512-Balanced` | 测试框架默认配置 | 超时 [1] |
| `TRINE-512-ShortSig` | 指南配置 | 通过 |

[1] 仅 KAT 超时：ICCS 构建缓冲整个签名转录并在末尾哈希（level 512 每个签名达数百 MB，见 sign-30/pseudocode.md），因此在有负载的机器上，即使缩减 KAT 运行也会超时；其余三个 TRINE 实例通过。时限为 4 小时的单记录检查复现了这三个实例提交的首条 KAT 记录（通过；日志在 performance/data/x86_1/katcheck/）。arm_1 上仅 TRINE-512-Balanced 超时；相同的单记录检查在那里也通过（performance/data/arm_1/katcheck/）。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `TRINE-128-Balanced` | 密钥生成 | 8.49 M | 3.15 ms | 318 | 3.15 ms | 965 (5 × 193) |
| `TRINE-128-Balanced` | 签名 | 31.87 G | 11.8 s | 0.0846 | 11.8 s | 30 (5 × 6) |
| `TRINE-128-Balanced` | 验签 | 20.38 G | 7.56 s | 0.132 | 7.56 s | 50 (5 × 10) |
| `TRINE-128-ShortSig` | 密钥生成 | 16.64 M | 6.17 ms | 162 | 6.15 ms | 495 (5 × 99) |
| `TRINE-128-ShortSig` | 签名 | 14.43 G | 5.36 s | 0.187 | 5.33 s | 60 (5 × 12) |
| `TRINE-128-ShortSig` | 验签 | 7.05 G | 2.62 s | 0.382 | 2.61 s | 100 (5 × 20) |
| `TRINE-256-Balanced` | 密钥生成 | 45.79 M | 17 ms | 58.8 | 17 ms | 185 (5 × 37) |
| `TRINE-256-Balanced` | 签名 | 330.30 G | 123 s | 0.00816 | 123 s | 2 (2 × 1) |
| `TRINE-256-Balanced` | 验签 | 213.24 G | 79.1 s | 0.0126 | 79.1 s | 3 (3 × 1) |
| `TRINE-256-ShortSig` | 密钥生成 | 111.66 M | 41.4 ms | 24.1 | 41.4 ms | 100 (5 × 20) |
| `TRINE-256-ShortSig` | 签名 | 134.44 G | 49.9 s | 0.02 | 49.9 s | 5 (5 × 1) |
| `TRINE-256-ShortSig` | 验签 | 50.92 G | 18.9 s | 0.0529 | 18.9 s | 15 (5 × 3) |
| `TRINE-512-Balanced` | 密钥生成 | 862.57 M | 320 ms | 3.12 | 321 ms | 100 (5 × 20) |
| `TRINE-512-Balanced` | 签名 | 6234.95 G | 2.31e+03 s | 0.000432 | 2.31e+03 s | 1 (1 × 1) |
| `TRINE-512-Balanced` | 验签 | 4120.90 G | 1.53e+03 s | 0.000654 | 1.53e+03 s | 1 (1 × 1) |
| `TRINE-512-ShortSig` | 密钥生成 | 1.85 G | 688 ms | 1.45 | 687 ms | 100 (5 × 20) |
| `TRINE-512-ShortSig` | 签名 | 2508.52 G | 931 s | 0.00107 | 931 s | 1 (1 × 1) |
| `TRINE-512-ShortSig` | 验签 | 1150.27 G | 427 s | 0.00234 | 427 s | 1 (1 × 1) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `TRINE-128-Balanced` | 密钥生成 | 49048 | 1456 KiB | 3632 KiB |
| `TRINE-128-Balanced` | 签名 | 49048 | 1584 KiB | 9580 KiB |
| `TRINE-128-Balanced` | 验签 | 49048 | 3060 KiB | 8816 KiB |
| `TRINE-128-ShortSig` | 密钥生成 | 53848 | 3480 KiB | 3548 KiB |
| `TRINE-128-ShortSig` | 签名 | 53848 | 1740 KiB | 7884 KiB |
| `TRINE-128-ShortSig` | 验签 | 53848 | 3384 KiB | 6480 KiB |
| `TRINE-256-Balanced` | 密钥生成 | 49488 | 1548 KiB | 4152 KiB |
| `TRINE-256-Balanced` | 签名 | 49488 | 2160 KiB | 88408 KiB |
| `TRINE-256-Balanced` | 验签 | 49488 | 28244 KiB | 89068 KiB |
| `TRINE-256-ShortSig` | 密钥生成 | 50168 | 1824 KiB | 4892 KiB |
| `TRINE-256-ShortSig` | 签名 | 50168 | 4412 KiB | 42856 KiB |
| `TRINE-256-ShortSig` | 验签 | 50168 | 15496 KiB | 43224 KiB |
| `TRINE-512-Balanced` | 密钥生成 | 49672 | 2264 KiB | 11188 KiB |
| `TRINE-512-Balanced` | 签名 | 49672 | 2476 KiB | 1372492 KiB |
| `TRINE-512-Balanced` | 验签 | 49672 | 16944 KiB | 1374600 KiB |
| `TRINE-512-ShortSig` | 密钥生成 | 50720 | 1468 KiB | 18428 KiB |
| `TRINE-512-ShortSig` | 签名 | 50720 | 6212 KiB | 633708 KiB |
| `TRINE-512-ShortSig` | 验签 | 50720 | 11724 KiB | 639188 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `TRINE-128-Balanced` | 16004 | 32 | 3156 |
| `TRINE-128-ShortSig` | 63920 | 32 | 1652 |
| `TRINE-256-Balanced` | 96064 | 64 | 11712 |
| `TRINE-256-ShortSig` | 384064 | 64 | 5968 |
| `TRINE-512-Balanced` | 797290 | 128 | 46565 |
| `TRINE-512-ShortSig` | 3188776 | 128 | 23672 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；使用 -DUSE_ICCS（也可选择 SHA3 构建）。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `TRINE-128-Balanced` | 密钥生成 | 68% | 0.1% | drng 1, pseudoXOF 29 |
| `TRINE-128-Balanced` | 签名 | 19% | 0.0% | drng 2, pseudoXOF 1.7e+03, sm3hash 1 |
| `TRINE-128-Balanced` | 验签 | 19% | 0.0% | pseudoXOF 1.06e+03, sm3hash 1 |
| `TRINE-128-ShortSig` | 密钥生成 | 40% | 0.0% | drng 1, pseudoXOF 83 |
| `TRINE-128-ShortSig` | 签名 | 20% | 0.0% | drng 2, pseudoXOF 772, sm3hash 1 |
| `TRINE-128-ShortSig` | 验签 | 19% | 0.0% | pseudoXOF 326, sm3hash 1 |
| `TRINE-256-Balanced` | 密钥生成 | 53% | 0.0% | drng 1, pseudoXOF 37 |
| `TRINE-256-Balanced` | 签名 | 10% | 0.0% | drng 2, pseudoXOF 3.54e+03, pseudohash 1 |
| `TRINE-256-Balanced` | 验签 | 10% | 0.0% | pseudoXOF 2.19e+03, pseudohash 1 |
| `TRINE-256-ShortSig` | 密钥生成 | 27% | 0.0% | drng 1, pseudoXOF 109 |
| `TRINE-256-ShortSig` | 签名 | 10% | 0.0% | drng 2, pseudoXOF 1.58e+03, pseudohash 1 |
| `TRINE-256-ShortSig` | 验签 | 10% | 0.0% | pseudoXOF 533, pseudohash 1 |
| `TRINE-512-Balanced` | 密钥生成 | 61% | 0.0% | drng 1, pseudoXOF 47 |
| `TRINE-512-Balanced` | 签名 | 3.0% | 0.0% | drng 2, pseudoXOF 7.56e+03, pseudohash 1 |
| `TRINE-512-Balanced` | 验签 | 3.0% | 0.0% | pseudoXOF 4.6e+03, pseudohash 1 |
| `TRINE-512-ShortSig` | 密钥生成 | 30% | 0.0% | drng 1, pseudoXOF 137 |
| `TRINE-512-ShortSig` | 签名 | 3.1% | 0.0% | drng 2, pseudoXOF 3.31e+03, pseudohash 1 |
| `TRINE-512-ShortSig` | 验签 | 3.1% | 0.0% | pseudoXOF 1.21e+03, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `TRINE-128-Balanced` | KAT 日志（sha256 `51c2205aeca42e5f…`） | `kat/sign-30/TRINE-128-Balanced.log` |
| `TRINE-128-Balanced` | 密钥生成计时 | `records/sign-30/TRINE-128-Balanced__keygen.json` |
| `TRINE-128-Balanced` | 签名计时 | `records/sign-30/TRINE-128-Balanced__sign.json` |
| `TRINE-128-Balanced` | 验签计时 | `records/sign-30/TRINE-128-Balanced__verify.json` |
| `TRINE-128-Balanced` | 密钥生成哈希剖析 | `profile/sign-30/TRINE-128-Balanced__keygen.json` |
| `TRINE-128-Balanced` | 签名哈希剖析 | `profile/sign-30/TRINE-128-Balanced__sign.json` |
| `TRINE-128-Balanced` | 验签哈希剖析 | `profile/sign-30/TRINE-128-Balanced__verify.json` |
| `TRINE-128-ShortSig` | KAT 日志（sha256 `90c834996d3377b2…`） | `kat/sign-30/TRINE-128-ShortSig.log` |
| `TRINE-128-ShortSig` | 密钥生成计时 | `records/sign-30/TRINE-128-ShortSig__keygen.json` |
| `TRINE-128-ShortSig` | 签名计时 | `records/sign-30/TRINE-128-ShortSig__sign.json` |
| `TRINE-128-ShortSig` | 验签计时 | `records/sign-30/TRINE-128-ShortSig__verify.json` |
| `TRINE-128-ShortSig` | 密钥生成哈希剖析 | `profile/sign-30/TRINE-128-ShortSig__keygen.json` |
| `TRINE-128-ShortSig` | 签名哈希剖析 | `profile/sign-30/TRINE-128-ShortSig__sign.json` |
| `TRINE-128-ShortSig` | 验签哈希剖析 | `profile/sign-30/TRINE-128-ShortSig__verify.json` |
| `TRINE-256-Balanced` | KAT 日志（sha256 `109e6e055d9448b2…`） | `kat/sign-30/TRINE-256-Balanced.log` |
| `TRINE-256-Balanced` | 密钥生成计时 | `records/sign-30/TRINE-256-Balanced__keygen.json` |
| `TRINE-256-Balanced` | 签名计时 | `records/sign-30/TRINE-256-Balanced__sign.json` |
| `TRINE-256-Balanced` | 验签计时 | `records/sign-30/TRINE-256-Balanced__verify.json` |
| `TRINE-256-Balanced` | 密钥生成哈希剖析 | `profile/sign-30/TRINE-256-Balanced__keygen.json` |
| `TRINE-256-Balanced` | 签名哈希剖析 | `profile/sign-30/TRINE-256-Balanced__sign.json` |
| `TRINE-256-Balanced` | 验签哈希剖析 | `profile/sign-30/TRINE-256-Balanced__verify.json` |
| `TRINE-256-ShortSig` | KAT 日志（sha256 `b2e38ee0bf2612d7…`） | `kat/sign-30/TRINE-256-ShortSig.log` |
| `TRINE-256-ShortSig` | 密钥生成计时 | `records/sign-30/TRINE-256-ShortSig__keygen.json` |
| `TRINE-256-ShortSig` | 签名计时 | `records/sign-30/TRINE-256-ShortSig__sign.json` |
| `TRINE-256-ShortSig` | 验签计时 | `records/sign-30/TRINE-256-ShortSig__verify.json` |
| `TRINE-256-ShortSig` | 密钥生成哈希剖析 | `profile/sign-30/TRINE-256-ShortSig__keygen.json` |
| `TRINE-256-ShortSig` | 签名哈希剖析 | `profile/sign-30/TRINE-256-ShortSig__sign.json` |
| `TRINE-256-ShortSig` | 验签哈希剖析 | `profile/sign-30/TRINE-256-ShortSig__verify.json` |
| `TRINE-512-Balanced` | KAT 日志（sha256 `3c856110aefec347…`） | `kat/sign-30/TRINE-512-Balanced.log` |
| `TRINE-512-Balanced` | 密钥生成计时 | `records/sign-30/TRINE-512-Balanced__keygen.json` |
| `TRINE-512-Balanced` | 签名计时 | `records/sign-30/TRINE-512-Balanced__sign.json` |
| `TRINE-512-Balanced` | 验签计时 | `records/sign-30/TRINE-512-Balanced__verify.json` |
| `TRINE-512-Balanced` | 密钥生成哈希剖析 | `profile/sign-30/TRINE-512-Balanced__keygen.json` |
| `TRINE-512-Balanced` | 签名哈希剖析 | `profile/sign-30/TRINE-512-Balanced__sign.json` |
| `TRINE-512-Balanced` | 验签哈希剖析 | `profile/sign-30/TRINE-512-Balanced__verify.json` |
| `TRINE-512-ShortSig` | KAT 日志（sha256 `017d43d0061955ce…`） | `kat/sign-30/TRINE-512-ShortSig.log` |
| `TRINE-512-ShortSig` | 密钥生成计时 | `records/sign-30/TRINE-512-ShortSig__keygen.json` |
| `TRINE-512-ShortSig` | 签名计时 | `records/sign-30/TRINE-512-ShortSig__sign.json` |
| `TRINE-512-ShortSig` | 验签计时 | `records/sign-30/TRINE-512-ShortSig__verify.json` |
| `TRINE-512-ShortSig` | 密钥生成哈希剖析 | `profile/sign-30/TRINE-512-ShortSig__keygen.json` |
| `TRINE-512-ShortSig` | 签名哈希剖析 | `profile/sign-30/TRINE-512-ShortSig__sign.json` |
| `TRINE-512-ShortSig` | 验签哈希剖析 | `profile/sign-30/TRINE-512-ShortSig__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
