# sign-03 CEDRUS+C：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-03` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561076497338368.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：CEDRUS+C
- 测量的实现版本：参考实现
- 参数集：`CEDRUSC-160f`, `CEDRUSC-160s`, `CEDRUSC-256f`, `CEDRUSC-256s`, `CEDRUSC-384f`, `CEDRUSC-384s`, `CEDRUSC-512f`, `CEDRUSC-512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-03/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `CEDRUSC-160f` | 指南配置 | 通过 |
| `CEDRUSC-160s` | 指南配置 | 通过 |
| `CEDRUSC-256f` | 指南配置 | 通过 |
| `CEDRUSC-256s` | 指南配置 | 通过 |
| `CEDRUSC-384f` | 指南配置 | 通过 |
| `CEDRUSC-384s` | 指南配置 | 通过 |
| `CEDRUSC-512f` | 指南配置 | 通过 |
| `CEDRUSC-512s` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `CEDRUSC-160f` | 密钥生成 | 13.62 M | 5.05 ms | 198 | 5.05 ms | 625 (5 × 125) |
| `CEDRUSC-160f` | 签名 | 488.05 M | 181 ms | 5.52 | 181 ms | 100 (5 × 20) |
| `CEDRUSC-160f` | 验签 | 14.58 M | 5.41 ms | 185 | 5.41 ms | 585 (5 × 117) |
| `CEDRUSC-160s` | 密钥生成 | 560.03 M | 208 ms | 4.81 | 206 ms | 100 (5 × 20) |
| `CEDRUSC-160s` | 签名 | 8.23 G | 3.06 s | 0.327 | 3.05 s | 100 (5 × 20) |
| `CEDRUSC-160s` | 验签 | 19.88 M | 7.38 ms | 136 | 7.38 ms | 430 (5 × 86) |
| `CEDRUSC-256f` | 密钥生成 | 43.98 M | 16.3 ms | 61.3 | 16.2 ms | 195 (5 × 39) |
| `CEDRUSC-256f` | 签名 | 1.19 G | 441 ms | 2.27 | 437 ms | 100 (5 × 20) |
| `CEDRUSC-256f` | 验签 | 20.06 M | 7.44 ms | 134 | 7.44 ms | 425 (5 × 85) |
| `CEDRUSC-256s` | 密钥生成 | 909.66 M | 338 ms | 2.96 | 338 ms | 100 (5 × 20) |
| `CEDRUSC-256s` | 签名 | 12.03 G | 4.46 s | 0.224 | 4.45 s | 80 (5 × 16) |
| `CEDRUSC-256s` | 验签 | 33.22 M | 12.3 ms | 81.1 | 12.3 ms | 260 (5 × 52) |
| `CEDRUSC-384f` | 密钥生成 | 624.24 M | 232 ms | 4.32 | 231 ms | 100 (5 × 20) |
| `CEDRUSC-384f` | 签名 | 11.81 G | 4.38 s | 0.228 | 4.38 s | 85 (5 × 17) |
| `CEDRUSC-384f` | 验签 | 119.41 M | 44.3 ms | 22.6 | 44.3 ms | 100 (5 × 20) |
| `CEDRUSC-384s` | 密钥生成 | 3.11 G | 1.15 s | 0.868 | 1.15 s | 100 (5 × 20) |
| `CEDRUSC-384s` | 签名 | 46.73 G | 17.3 s | 0.0577 | 17.3 s | 20 (5 × 4) |
| `CEDRUSC-384s` | 验签 | 50.58 M | 18.8 ms | 53.3 | 18.8 ms | 165 (5 × 33) |
| `CEDRUSC-512f` | 密钥生成 | 1.67 G | 619 ms | 1.62 | 619 ms | 100 (5 × 20) |
| `CEDRUSC-512f` | 签名 | 23.46 G | 8.7 s | 0.115 | 8.7 s | 40 (5 × 8) |
| `CEDRUSC-512f` | 验签 | 150.81 M | 56 ms | 17.9 | 56 ms | 100 (5 × 20) |
| `CEDRUSC-512s` | 密钥生成 | 6.64 G | 2.46 s | 0.406 | 2.46 s | 100 (5 × 20) |
| `CEDRUSC-512s` | 签名 | 83.37 G | 30.9 s | 0.0323 | 30.6 s | 10 (5 × 2) |
| `CEDRUSC-512s` | 验签 | 109.23 M | 40.5 ms | 24.7 | 40.5 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CEDRUSC-160f` | 密钥生成 | 28016 | 1440 KiB | 1504 KiB |
| `CEDRUSC-160f` | 签名 | 28016 | 1440 KiB | 1504 KiB |
| `CEDRUSC-160f` | 验签 | 28016 | 1440 KiB | 1504 KiB |
| `CEDRUSC-160s` | 密钥生成 | 27800 | 1432 KiB | 1496 KiB |
| `CEDRUSC-160s` | 签名 | 27800 | 3436 KiB | 3500 KiB |
| `CEDRUSC-160s` | 验签 | 27800 | 1432 KiB | 1496 KiB |
| `CEDRUSC-256f` | 密钥生成 | 28012 | 1464 KiB | 1532 KiB |
| `CEDRUSC-256f` | 签名 | 28012 | 1468 KiB | 1532 KiB |
| `CEDRUSC-256f` | 验签 | 28012 | 1468 KiB | 1532 KiB |
| `CEDRUSC-256s` | 密钥生成 | 27908 | 1444 KiB | 1508 KiB |
| `CEDRUSC-256s` | 签名 | 27908 | 1444 KiB | 1508 KiB |
| `CEDRUSC-256s` | 验签 | 27908 | 1444 KiB | 1508 KiB |
| `CEDRUSC-384f` | 密钥生成 | 28212 | 1496 KiB | 1572 KiB |
| `CEDRUSC-384f` | 签名 | 28212 | 3536 KiB | 3600 KiB |
| `CEDRUSC-384f` | 验签 | 28212 | 1504 KiB | 1572 KiB |
| `CEDRUSC-384s` | 密钥生成 | 28356 | 1480 KiB | 1564 KiB |
| `CEDRUSC-384s` | 签名 | 28356 | 1496 KiB | 1564 KiB |
| `CEDRUSC-384s` | 验签 | 28356 | 1496 KiB | 1564 KiB |
| `CEDRUSC-512f` | 密钥生成 | 28540 | 1540 KiB | 1632 KiB |
| `CEDRUSC-512f` | 签名 | 28540 | 1560 KiB | 1632 KiB |
| `CEDRUSC-512f` | 验签 | 28540 | 1560 KiB | 1628 KiB |
| `CEDRUSC-512s` | 密钥生成 | 28540 | 1512 KiB | 1604 KiB |
| `CEDRUSC-512s` | 签名 | 28540 | 1536 KiB | 1604 KiB |
| `CEDRUSC-512s` | 验签 | 28540 | 1540 KiB | 1608 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `CEDRUSC-160f` | 40 | 80 | 19812 |
| `CEDRUSC-160s` | 40 | 80 | 9460 |
| `CEDRUSC-256f` | 64 | 128 | 43548 |
| `CEDRUSC-256s` | 64 | 128 | 24104 |
| `CEDRUSC-384f` | 96 | 192 | 75988 |
| `CEDRUSC-384s` | 96 | 192 | 61572 |
| `CEDRUSC-512f` | 128 | 256 | 121520 |
| `CEDRUSC-512s` | 128 | 256 | 98212 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `CEDRUSC-160f` | 密钥生成 | 97% | 0.0% | drng 1, sm3hash 5.01e+03 |
| `CEDRUSC-160f` | 签名 | 97% | 0.0% | drng 1, pseudoXOF 348, sm3hash 1.79e+05 |
| `CEDRUSC-160f` | 验签 | 97% | 0.0% | pseudoXOF 1, sm3hash 5.3e+03 |
| `CEDRUSC-160s` | 密钥生成 | 97% | 0.0% | drng 1, sm3hash 2.05e+05 |
| `CEDRUSC-160s` | 签名 | 97% | 0.0% | drng 1, pseudoXOF 3.32e+04, sm3hash 2.99e+06 |
| `CEDRUSC-160s` | 验签 | 97% | 0.0% | pseudoXOF 1, sm3hash 7.34e+03 |
| `CEDRUSC-256f` | 密钥生成 | 97% | 0.0% | drng 1, sm3hash 1.62e+04 |
| `CEDRUSC-256f` | 签名 | 97% | 0.0% | drng 1, pseudoXOF 708, sm3hash 4.25e+05 |
| `CEDRUSC-256f` | 验签 | 97% | 0.0% | pseudoXOF 1, sm3hash 7.1e+03 |
| `CEDRUSC-256s` | 密钥生成 | 97% | 0.0% | drng 1, sm3hash 3.4e+05 |
| `CEDRUSC-256s` | 签名 | 97% | 0.0% | drng 1, pseudoXOF 1.93e+04, sm3hash 4.34e+06 |
| `CEDRUSC-256s` | 验签 | 97% | 0.0% | pseudoXOF 1, sm3hash 1.22e+04 |
| `CEDRUSC-384f` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 7.79e+04 |
| `CEDRUSC-384f` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 1.47e+06 |
| `CEDRUSC-384f` | 验签 | 99% | 0.0% | pseudoXOF 1.48e+04 |
| `CEDRUSC-384s` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 3.86e+05 |
| `CEDRUSC-384s` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 5.46e+06 |
| `CEDRUSC-384s` | 验签 | 99% | 0.0% | pseudoXOF 6.19e+03 |
| `CEDRUSC-512f` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 2.08e+05 |
| `CEDRUSC-512f` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 2.88e+06 |
| `CEDRUSC-512f` | 验签 | 99% | 0.0% | pseudoXOF 1.81e+04 |
| `CEDRUSC-512s` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 8.28e+05 |
| `CEDRUSC-512s` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 9.97e+06 |
| `CEDRUSC-512s` | 验签 | 99% | 0.0% | pseudoXOF 1.33e+04 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CEDRUSC-160f` | KAT 日志（sha256 `582b1a79a961bd03…`） | `kat/sign-03/CEDRUSC-160f.log` |
| `CEDRUSC-160f` | 密钥生成计时 | `records/sign-03/CEDRUSC-160f__keygen.json` |
| `CEDRUSC-160f` | 签名计时 | `records/sign-03/CEDRUSC-160f__sign.json` |
| `CEDRUSC-160f` | 验签计时 | `records/sign-03/CEDRUSC-160f__verify.json` |
| `CEDRUSC-160f` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-160f__keygen.json` |
| `CEDRUSC-160f` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-160f__sign.json` |
| `CEDRUSC-160f` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-160f__verify.json` |
| `CEDRUSC-160s` | KAT 日志（sha256 `36424750ef9791d5…`） | `kat/sign-03/CEDRUSC-160s.log` |
| `CEDRUSC-160s` | 密钥生成计时 | `records/sign-03/CEDRUSC-160s__keygen.json` |
| `CEDRUSC-160s` | 签名计时 | `records/sign-03/CEDRUSC-160s__sign.json` |
| `CEDRUSC-160s` | 验签计时 | `records/sign-03/CEDRUSC-160s__verify.json` |
| `CEDRUSC-160s` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-160s__keygen.json` |
| `CEDRUSC-160s` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-160s__sign.json` |
| `CEDRUSC-160s` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-160s__verify.json` |
| `CEDRUSC-256f` | KAT 日志（sha256 `01406bbcff9dcbd3…`） | `kat/sign-03/CEDRUSC-256f.log` |
| `CEDRUSC-256f` | 密钥生成计时 | `records/sign-03/CEDRUSC-256f__keygen.json` |
| `CEDRUSC-256f` | 签名计时 | `records/sign-03/CEDRUSC-256f__sign.json` |
| `CEDRUSC-256f` | 验签计时 | `records/sign-03/CEDRUSC-256f__verify.json` |
| `CEDRUSC-256f` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-256f__keygen.json` |
| `CEDRUSC-256f` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-256f__sign.json` |
| `CEDRUSC-256f` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-256f__verify.json` |
| `CEDRUSC-256s` | KAT 日志（sha256 `2bcc2ccc9dd12780…`） | `kat/sign-03/CEDRUSC-256s.log` |
| `CEDRUSC-256s` | 密钥生成计时 | `records/sign-03/CEDRUSC-256s__keygen.json` |
| `CEDRUSC-256s` | 签名计时 | `records/sign-03/CEDRUSC-256s__sign.json` |
| `CEDRUSC-256s` | 验签计时 | `records/sign-03/CEDRUSC-256s__verify.json` |
| `CEDRUSC-256s` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-256s__keygen.json` |
| `CEDRUSC-256s` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-256s__sign.json` |
| `CEDRUSC-256s` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-256s__verify.json` |
| `CEDRUSC-384f` | KAT 日志（sha256 `4761a33e8eb4e390…`） | `kat/sign-03/CEDRUSC-384f.log` |
| `CEDRUSC-384f` | 密钥生成计时 | `records/sign-03/CEDRUSC-384f__keygen.json` |
| `CEDRUSC-384f` | 签名计时 | `records/sign-03/CEDRUSC-384f__sign.json` |
| `CEDRUSC-384f` | 验签计时 | `records/sign-03/CEDRUSC-384f__verify.json` |
| `CEDRUSC-384f` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-384f__keygen.json` |
| `CEDRUSC-384f` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-384f__sign.json` |
| `CEDRUSC-384f` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-384f__verify.json` |
| `CEDRUSC-384s` | KAT 日志（sha256 `7ca9a520bc929d9f…`） | `kat/sign-03/CEDRUSC-384s.log` |
| `CEDRUSC-384s` | 密钥生成计时 | `records/sign-03/CEDRUSC-384s__keygen.json` |
| `CEDRUSC-384s` | 签名计时 | `records/sign-03/CEDRUSC-384s__sign.json` |
| `CEDRUSC-384s` | 验签计时 | `records/sign-03/CEDRUSC-384s__verify.json` |
| `CEDRUSC-384s` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-384s__keygen.json` |
| `CEDRUSC-384s` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-384s__sign.json` |
| `CEDRUSC-384s` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-384s__verify.json` |
| `CEDRUSC-512f` | KAT 日志（sha256 `3d55b1c089da2493…`） | `kat/sign-03/CEDRUSC-512f.log` |
| `CEDRUSC-512f` | 密钥生成计时 | `records/sign-03/CEDRUSC-512f__keygen.json` |
| `CEDRUSC-512f` | 签名计时 | `records/sign-03/CEDRUSC-512f__sign.json` |
| `CEDRUSC-512f` | 验签计时 | `records/sign-03/CEDRUSC-512f__verify.json` |
| `CEDRUSC-512f` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-512f__keygen.json` |
| `CEDRUSC-512f` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-512f__sign.json` |
| `CEDRUSC-512f` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-512f__verify.json` |
| `CEDRUSC-512s` | KAT 日志（sha256 `600a4468fc4626e2…`） | `kat/sign-03/CEDRUSC-512s.log` |
| `CEDRUSC-512s` | 密钥生成计时 | `records/sign-03/CEDRUSC-512s__keygen.json` |
| `CEDRUSC-512s` | 签名计时 | `records/sign-03/CEDRUSC-512s__sign.json` |
| `CEDRUSC-512s` | 验签计时 | `records/sign-03/CEDRUSC-512s__verify.json` |
| `CEDRUSC-512s` | 密钥生成哈希剖析 | `profile/sign-03/CEDRUSC-512s__keygen.json` |
| `CEDRUSC-512s` | 签名哈希剖析 | `profile/sign-03/CEDRUSC-512s__sign.json` |
| `CEDRUSC-512s` | 验签哈希剖析 | `profile/sign-03/CEDRUSC-512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
