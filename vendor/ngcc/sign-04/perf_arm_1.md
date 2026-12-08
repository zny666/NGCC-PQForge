# sign-04 CEDRUSɑ：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-04` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561076644139008.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：CEDRUSɑ
- 测量的实现版本：参考实现
- 参数集：`CEDRUSALPHA-160f`, `CEDRUSALPHA-160s`, `CEDRUSALPHA-256f`, `CEDRUSALPHA-256s`, `CEDRUSALPHA-384f`, `CEDRUSALPHA-384s`, `CEDRUSALPHA-512f`, `CEDRUSALPHA-512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-04/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `CEDRUSALPHA-160f` | 指南配置 | 通过 |
| `CEDRUSALPHA-160s` | 指南配置 | 通过 |
| `CEDRUSALPHA-256f` | 指南配置 | 通过 |
| `CEDRUSALPHA-256s` | 指南配置 | 通过 |
| `CEDRUSALPHA-384f` | 指南配置 | 通过 |
| `CEDRUSALPHA-384s` | 指南配置 | 通过 |
| `CEDRUSALPHA-512f` | 指南配置 | 通过 |
| `CEDRUSALPHA-512s` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `CEDRUSALPHA-160f` | 密钥生成 | 15.29 M | 5.67 ms | 176 | 5.63 ms | 540 (5 × 108) |
| `CEDRUSALPHA-160f` | 签名 | 539.58 M | 200 ms | 5 | 200 ms | 100 (5 × 20) |
| `CEDRUSALPHA-160f` | 验签 | 16.75 M | 6.21 ms | 161 | 6.21 ms | 495 (5 × 99) |
| `CEDRUSALPHA-160s` | 密钥生成 | 494.89 M | 184 ms | 5.45 | 184 ms | 100 (5 × 20) |
| `CEDRUSALPHA-160s` | 签名 | 7.35 G | 2.73 s | 0.367 | 2.73 s | 100 (5 × 20) |
| `CEDRUSALPHA-160s` | 验签 | 18.11 M | 6.72 ms | 149 | 6.72 ms | 470 (5 × 94) |
| `CEDRUSALPHA-256f` | 密钥生成 | 49.08 M | 18.2 ms | 54.9 | 18.2 ms | 140 (5 × 28) |
| `CEDRUSALPHA-256f` | 签名 | 1.27 G | 472 ms | 2.12 | 470 ms | 100 (5 × 20) |
| `CEDRUSALPHA-256f` | 验签 | 22.63 M | 8.4 ms | 119 | 8.39 ms | 380 (5 × 76) |
| `CEDRUSALPHA-256s` | 密钥生成 | 743.45 M | 276 ms | 3.63 | 276 ms | 100 (5 × 20) |
| `CEDRUSALPHA-256s` | 签名 | 11.33 G | 4.2 s | 0.238 | 4.19 s | 90 (5 × 18) |
| `CEDRUSALPHA-256s` | 验签 | 27.40 M | 10.2 ms | 98.4 | 10.2 ms | 315 (5 × 63) |
| `CEDRUSALPHA-384f` | 密钥生成 | 607.42 M | 225 ms | 4.44 | 224 ms | 100 (5 × 20) |
| `CEDRUSALPHA-384f` | 签名 | 11.81 G | 4.38 s | 0.228 | 4.37 s | 85 (5 × 17) |
| `CEDRUSALPHA-384f` | 验签 | 117.06 M | 43.4 ms | 23 | 43.4 ms | 100 (5 × 20) |
| `CEDRUSALPHA-384s` | 密钥生成 | 3.88 G | 1.44 s | 0.695 | 1.44 s | 100 (5 × 20) |
| `CEDRUSALPHA-384s` | 签名 | 42.44 G | 15.7 s | 0.0635 | 15.6 s | 20 (5 × 4) |
| `CEDRUSALPHA-384s` | 验签 | 65.29 M | 24.2 ms | 41.3 | 24 ms | 135 (5 × 27) |
| `CEDRUSALPHA-512f` | 密钥生成 | 1.51 G | 560 ms | 1.78 | 560 ms | 100 (5 × 20) |
| `CEDRUSALPHA-512f` | 签名 | 19.86 G | 7.37 s | 0.136 | 7.37 s | 50 (5 × 10) |
| `CEDRUSALPHA-512f` | 验签 | 137.72 M | 51.1 ms | 19.6 | 51.1 ms | 100 (5 × 20) |
| `CEDRUSALPHA-512s` | 密钥生成 | 7.30 G | 2.71 s | 0.369 | 2.71 s | 100 (5 × 20) |
| `CEDRUSALPHA-512s` | 签名 | 84.16 G | 31.2 s | 0.032 | 31.2 s | 10 (5 × 2) |
| `CEDRUSALPHA-512s` | 验签 | 121.91 M | 45.2 ms | 22.1 | 45.2 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CEDRUSALPHA-160f` | 密钥生成 | 248864 | 1440 KiB | 1720 KiB |
| `CEDRUSALPHA-160f` | 签名 | 248864 | 3688 KiB | 3752 KiB |
| `CEDRUSALPHA-160f` | 验签 | 248864 | 1656 KiB | 1720 KiB |
| `CEDRUSALPHA-160s` | 密钥生成 | 377728 | 1432 KiB | 1828 KiB |
| `CEDRUSALPHA-160s` | 签名 | 377728 | 1764 KiB | 1828 KiB |
| `CEDRUSALPHA-160s` | 验签 | 377728 | 1764 KiB | 1828 KiB |
| `CEDRUSALPHA-256f` | 密钥生成 | 1125044 | 1464 KiB | 2592 KiB |
| `CEDRUSALPHA-256f` | 签名 | 1125044 | 2528 KiB | 2592 KiB |
| `CEDRUSALPHA-256f` | 验签 | 1125044 | 2524 KiB | 2588 KiB |
| `CEDRUSALPHA-256s` | 密钥生成 | 1689260 | 1448 KiB | 3112 KiB |
| `CEDRUSALPHA-256s` | 签名 | 1689260 | 3048 KiB | 3112 KiB |
| `CEDRUSALPHA-256s` | 验签 | 1689260 | 5064 KiB | 5128 KiB |
| `CEDRUSALPHA-384f` | 密钥生成 | 4502484 | 1496 KiB | 5896 KiB |
| `CEDRUSALPHA-384f` | 签名 | 4502484 | 7864 KiB | 7928 KiB |
| `CEDRUSALPHA-384f` | 验签 | 4502484 | 5824 KiB | 7936 KiB |
| `CEDRUSALPHA-384s` | 密钥生成 | 3940612 | 1480 KiB | 5344 KiB |
| `CEDRUSALPHA-384s` | 签名 | 3940612 | 5276 KiB | 7376 KiB |
| `CEDRUSALPHA-384s` | 验签 | 3940612 | 5280 KiB | 5348 KiB |
| `CEDRUSALPHA-512f` | 密钥生成 | 10101852 | 1548 KiB | 11388 KiB |
| `CEDRUSALPHA-512f` | 签名 | 10101852 | 11320 KiB | 11392 KiB |
| `CEDRUSALPHA-512f` | 验签 | 10101852 | 11320 KiB | 11392 KiB |
| `CEDRUSALPHA-512s` | 密钥生成 | 11399340 | 1516 KiB | 12608 KiB |
| `CEDRUSALPHA-512s` | 签名 | 11399340 | 12540 KiB | 12608 KiB |
| `CEDRUSALPHA-512s` | 验签 | 11399340 | 14452 KiB | 14516 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `CEDRUSALPHA-160f` | 40 | 80 | 19420 |
| `CEDRUSALPHA-160s` | 40 | 80 | 10300 |
| `CEDRUSALPHA-256f` | 64 | 128 | 43296 |
| `CEDRUSALPHA-256s` | 64 | 128 | 25568 |
| `CEDRUSALPHA-384f` | 96 | 192 | 76176 |
| `CEDRUSALPHA-384s` | 96 | 192 | 60672 |
| `CEDRUSALPHA-512f` | 128 | 256 | 127488 |
| `CEDRUSALPHA-512s` | 128 | 256 | 98048 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `CEDRUSALPHA-160f` | 密钥生成 | 97% | 0.0% | drng 1, sm3hash 5.74e+03 |
| `CEDRUSALPHA-160f` | 签名 | 97% | 0.0% | drng 1, pseudoXOF 1, sm3hash 2.05e+05 |
| `CEDRUSALPHA-160f` | 验签 | 97% | 0.0% | pseudoXOF 1, sm3hash 6.09e+03 |
| `CEDRUSALPHA-160s` | 密钥生成 | 97% | 0.0% | drng 1, sm3hash 1.85e+05 |
| `CEDRUSALPHA-160s` | 签名 | 97% | 0.0% | drng 1, pseudoXOF 1, sm3hash 2.75e+06 |
| `CEDRUSALPHA-160s` | 验签 | 97% | 0.0% | pseudoXOF 1, sm3hash 6.65e+03 |
| `CEDRUSALPHA-256f` | 密钥生成 | 97% | 0.0% | drng 1, sm3hash 1.82e+04 |
| `CEDRUSALPHA-256f` | 签名 | 97% | 0.0% | drng 1, pseudoXOF 1, sm3hash 4.64e+05 |
| `CEDRUSALPHA-256f` | 验签 | 96% | 0.0% | pseudoXOF 1, sm3hash 8.01e+03 |
| `CEDRUSALPHA-256s` | 密钥生成 | 97% | 0.0% | drng 1, sm3hash 2.78e+05 |
| `CEDRUSALPHA-256s` | 签名 | 97% | 0.0% | drng 1, pseudoXOF 1, sm3hash 4.17e+06 |
| `CEDRUSALPHA-256s` | 验签 | 96% | 0.0% | pseudoXOF 1, sm3hash 9.95e+03 |
| `CEDRUSALPHA-384f` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 7.63e+04 |
| `CEDRUSALPHA-384f` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 1.51e+06 |
| `CEDRUSALPHA-384f` | 验签 | 99% | 0.0% | pseudoXOF 1.45e+04 |
| `CEDRUSALPHA-384s` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 4.92e+05 |
| `CEDRUSALPHA-384s` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 5.36e+06 |
| `CEDRUSALPHA-384s` | 验签 | 98% | 0.0% | pseudoXOF 7.96e+03 |
| `CEDRUSALPHA-512f` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 1.9e+05 |
| `CEDRUSALPHA-512f` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 2.5e+06 |
| `CEDRUSALPHA-512f` | 验签 | 98% | 0.0% | pseudoXOF 1.66e+04 |
| `CEDRUSALPHA-512s` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 9.18e+05 |
| `CEDRUSALPHA-512s` | 签名 | 99% | 0.0% | drng 1, pseudoXOF 1.06e+07 |
| `CEDRUSALPHA-512s` | 验签 | 98% | 0.0% | pseudoXOF 1.47e+04 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CEDRUSALPHA-160f` | KAT 日志（sha256 `152206311d5445f1…`） | `kat/sign-04/CEDRUSALPHA-160f.log` |
| `CEDRUSALPHA-160f` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-160f__keygen.json` |
| `CEDRUSALPHA-160f` | 签名计时 | `records/sign-04/CEDRUSALPHA-160f__sign.json` |
| `CEDRUSALPHA-160f` | 验签计时 | `records/sign-04/CEDRUSALPHA-160f__verify.json` |
| `CEDRUSALPHA-160f` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-160f__keygen.json` |
| `CEDRUSALPHA-160f` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-160f__sign.json` |
| `CEDRUSALPHA-160f` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-160f__verify.json` |
| `CEDRUSALPHA-160s` | KAT 日志（sha256 `6cee78969fb3159e…`） | `kat/sign-04/CEDRUSALPHA-160s.log` |
| `CEDRUSALPHA-160s` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-160s__keygen.json` |
| `CEDRUSALPHA-160s` | 签名计时 | `records/sign-04/CEDRUSALPHA-160s__sign.json` |
| `CEDRUSALPHA-160s` | 验签计时 | `records/sign-04/CEDRUSALPHA-160s__verify.json` |
| `CEDRUSALPHA-160s` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-160s__keygen.json` |
| `CEDRUSALPHA-160s` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-160s__sign.json` |
| `CEDRUSALPHA-160s` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-160s__verify.json` |
| `CEDRUSALPHA-256f` | KAT 日志（sha256 `4e8cba962c6e2a49…`） | `kat/sign-04/CEDRUSALPHA-256f.log` |
| `CEDRUSALPHA-256f` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-256f__keygen.json` |
| `CEDRUSALPHA-256f` | 签名计时 | `records/sign-04/CEDRUSALPHA-256f__sign.json` |
| `CEDRUSALPHA-256f` | 验签计时 | `records/sign-04/CEDRUSALPHA-256f__verify.json` |
| `CEDRUSALPHA-256f` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-256f__keygen.json` |
| `CEDRUSALPHA-256f` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-256f__sign.json` |
| `CEDRUSALPHA-256f` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-256f__verify.json` |
| `CEDRUSALPHA-256s` | KAT 日志（sha256 `925ebb5fafafd670…`） | `kat/sign-04/CEDRUSALPHA-256s.log` |
| `CEDRUSALPHA-256s` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-256s__keygen.json` |
| `CEDRUSALPHA-256s` | 签名计时 | `records/sign-04/CEDRUSALPHA-256s__sign.json` |
| `CEDRUSALPHA-256s` | 验签计时 | `records/sign-04/CEDRUSALPHA-256s__verify.json` |
| `CEDRUSALPHA-256s` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-256s__keygen.json` |
| `CEDRUSALPHA-256s` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-256s__sign.json` |
| `CEDRUSALPHA-256s` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-256s__verify.json` |
| `CEDRUSALPHA-384f` | KAT 日志（sha256 `c1c610c80d5317b3…`） | `kat/sign-04/CEDRUSALPHA-384f.log` |
| `CEDRUSALPHA-384f` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-384f__keygen.json` |
| `CEDRUSALPHA-384f` | 签名计时 | `records/sign-04/CEDRUSALPHA-384f__sign.json` |
| `CEDRUSALPHA-384f` | 验签计时 | `records/sign-04/CEDRUSALPHA-384f__verify.json` |
| `CEDRUSALPHA-384f` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-384f__keygen.json` |
| `CEDRUSALPHA-384f` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-384f__sign.json` |
| `CEDRUSALPHA-384f` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-384f__verify.json` |
| `CEDRUSALPHA-384s` | KAT 日志（sha256 `d49255fbcd986b11…`） | `kat/sign-04/CEDRUSALPHA-384s.log` |
| `CEDRUSALPHA-384s` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-384s__keygen.json` |
| `CEDRUSALPHA-384s` | 签名计时 | `records/sign-04/CEDRUSALPHA-384s__sign.json` |
| `CEDRUSALPHA-384s` | 验签计时 | `records/sign-04/CEDRUSALPHA-384s__verify.json` |
| `CEDRUSALPHA-384s` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-384s__keygen.json` |
| `CEDRUSALPHA-384s` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-384s__sign.json` |
| `CEDRUSALPHA-384s` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-384s__verify.json` |
| `CEDRUSALPHA-512f` | KAT 日志（sha256 `3fe07db393a89dd2…`） | `kat/sign-04/CEDRUSALPHA-512f.log` |
| `CEDRUSALPHA-512f` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-512f__keygen.json` |
| `CEDRUSALPHA-512f` | 签名计时 | `records/sign-04/CEDRUSALPHA-512f__sign.json` |
| `CEDRUSALPHA-512f` | 验签计时 | `records/sign-04/CEDRUSALPHA-512f__verify.json` |
| `CEDRUSALPHA-512f` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-512f__keygen.json` |
| `CEDRUSALPHA-512f` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-512f__sign.json` |
| `CEDRUSALPHA-512f` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-512f__verify.json` |
| `CEDRUSALPHA-512s` | KAT 日志（sha256 `e196c87b22c20f22…`） | `kat/sign-04/CEDRUSALPHA-512s.log` |
| `CEDRUSALPHA-512s` | 密钥生成计时 | `records/sign-04/CEDRUSALPHA-512s__keygen.json` |
| `CEDRUSALPHA-512s` | 签名计时 | `records/sign-04/CEDRUSALPHA-512s__sign.json` |
| `CEDRUSALPHA-512s` | 验签计时 | `records/sign-04/CEDRUSALPHA-512s__verify.json` |
| `CEDRUSALPHA-512s` | 密钥生成哈希剖析 | `profile/sign-04/CEDRUSALPHA-512s__keygen.json` |
| `CEDRUSALPHA-512s` | 签名哈希剖析 | `profile/sign-04/CEDRUSALPHA-512s__sign.json` |
| `CEDRUSALPHA-512s` | 验签哈希剖析 | `profile/sign-04/CEDRUSALPHA-512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
