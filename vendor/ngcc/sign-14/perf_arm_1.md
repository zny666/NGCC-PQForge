# sign-14 Lynxer：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-14` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077990510592.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Lynxer
- 测量的实现版本：参考实现
- 参数集：`Lynxer-160f`, `Lynxer-160s`, `Lynxer-256f`, `Lynxer-256s`, `Lynxer-384f`, `Lynxer-384s`, `Lynxer-512f`, `Lynxer-512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-14/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Lynxer-160f` | 指南配置 | 通过 |
| `Lynxer-160s` | 指南配置 | 通过 |
| `Lynxer-256f` | 指南配置 | 通过 |
| `Lynxer-256s` | 指南配置 | 通过 |
| `Lynxer-384f` | 指南配置 | 通过 |
| `Lynxer-384s` | 指南配置 | 通过 |
| `Lynxer-512f` | 指南配置 | 通过 |
| `Lynxer-512s` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Lynxer-160f` | 密钥生成 | 22.72 M | 8.43 ms | 119 | 8.43 ms | 375 (5 × 75) |
| `Lynxer-160f` | 签名 | 403.20 M | 150 ms | 6.69 | 149 ms | 100 (5 × 20) |
| `Lynxer-160f` | 验签 | 352.92 M | 131 ms | 7.64 | 131 ms | 100 (5 × 20) |
| `Lynxer-160s` | 密钥生成 | 22.74 M | 8.43 ms | 119 | 8.43 ms | 370 (5 × 74) |
| `Lynxer-160s` | 签名 | 2.92 G | 1.08 s | 0.924 | 1.08 s | 100 (5 × 20) |
| `Lynxer-160s` | 验签 | 2.85 G | 1.06 s | 0.947 | 1.06 s | 100 (5 × 20) |
| `Lynxer-256f` | 密钥生成 | 167.67 M | 62.2 ms | 16.1 | 62 ms | 100 (5 × 20) |
| `Lynxer-256f` | 签名 | 1.29 G | 478 ms | 2.09 | 477 ms | 100 (5 × 20) |
| `Lynxer-256f` | 验签 | 941.25 M | 349 ms | 2.86 | 349 ms | 100 (5 × 20) |
| `Lynxer-256s` | 密钥生成 | 167.06 M | 62 ms | 16.1 | 62 ms | 100 (5 × 20) |
| `Lynxer-256s` | 签名 | 8.36 G | 3.1 s | 0.322 | 3.1 s | 100 (5 × 20) |
| `Lynxer-256s` | 验签 | 7.97 G | 2.96 s | 0.338 | 2.96 s | 100 (5 × 20) |
| `Lynxer-384f` | 密钥生成 | 695.57 M | 258 ms | 3.87 | 258 ms | 100 (5 × 20) |
| `Lynxer-384f` | 签名 | 4.48 G | 1.66 s | 0.602 | 1.66 s | 100 (5 × 20) |
| `Lynxer-384f` | 验签 | 3.04 G | 1.13 s | 0.886 | 1.13 s | 100 (5 × 20) |
| `Lynxer-384s` | 密钥生成 | 709.99 M | 263 ms | 3.8 | 258 ms | 100 (5 × 20) |
| `Lynxer-384s` | 签名 | 24.71 G | 9.17 s | 0.109 | 9.16 s | 40 (5 × 8) |
| `Lynxer-384s` | 验签 | 23.00 G | 8.53 s | 0.117 | 8.53 s | 40 (5 × 8) |
| `Lynxer-512f` | 密钥生成 | 2.01 G | 745 ms | 1.34 | 745 ms | 100 (5 × 20) |
| `Lynxer-512f` | 签名 | 6.34 G | 2.35 s | 0.425 | 2.35 s | 100 (5 × 20) |
| `Lynxer-512f` | 验签 | 2.32 G | 860 ms | 1.16 | 860 ms | 100 (5 × 20) |
| `Lynxer-512s` | 密钥生成 | 2.01 G | 745 ms | 1.34 | 745 ms | 100 (5 × 20) |
| `Lynxer-512s` | 签名 | 8.82 G | 3.27 s | 0.305 | 3.27 s | 100 (5 × 20) |
| `Lynxer-512s` | 验签 | 4.55 G | 1.69 s | 0.592 | 1.68 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Lynxer-160f` | 密钥生成 | 436796 | 1528 KiB | 1808 KiB |
| `Lynxer-160f` | 签名 | 436796 | 1740 KiB | 4276 KiB |
| `Lynxer-160f` | 验签 | 436796 | 4184 KiB | 4248 KiB |
| `Lynxer-160s` | 密钥生成 | 436796 | 1524 KiB | 1808 KiB |
| `Lynxer-160s` | 签名 | 436796 | 1740 KiB | 6916 KiB |
| `Lynxer-160s` | 验签 | 436796 | 3272 KiB | 6628 KiB |
| `Lynxer-256f` | 密钥生成 | 436796 | 3552 KiB | 3872 KiB |
| `Lynxer-256f` | 签名 | 436796 | 1852 KiB | 2920 KiB |
| `Lynxer-256f` | 验签 | 436796 | 4880 KiB | 4876 KiB |
| `Lynxer-256s` | 密钥生成 | 436796 | 1532 KiB | 1912 KiB |
| `Lynxer-256s` | 签名 | 436796 | 3876 KiB | 12780 KiB |
| `Lynxer-256s` | 验签 | 436796 | 5636 KiB | 12480 KiB |
| `Lynxer-384f` | 密钥生成 | 436796 | 1556 KiB | 2008 KiB |
| `Lynxer-384f` | 签名 | 436796 | 1944 KiB | 6120 KiB |
| `Lynxer-384f` | 验签 | 436796 | 4904 KiB | 5924 KiB |
| `Lynxer-384s` | 密钥生成 | 436796 | 1548 KiB | 2008 KiB |
| `Lynxer-384s` | 签名 | 436796 | 3860 KiB | 21632 KiB |
| `Lynxer-384s` | 验签 | 436796 | 4644 KiB | 21168 KiB |
| `Lynxer-512f` | 密钥生成 | 436796 | 1580 KiB | 2132 KiB |
| `Lynxer-512f` | 签名 | 436796 | 2064 KiB | 7560 KiB |
| `Lynxer-512f` | 验签 | 436796 | 6024 KiB | 7344 KiB |
| `Lynxer-512s` | 密钥生成 | 436796 | 1568 KiB | 3992 KiB |
| `Lynxer-512s` | 签名 | 436796 | 2052 KiB | 35184 KiB |
| `Lynxer-512s` | 验签 | 436796 | 5160 KiB | 34716 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Lynxer-160f` | 40 | 40 | 5801 |
| `Lynxer-160s` | 40 | 40 | 4607 |
| `Lynxer-256f` | 64 | 64 | 15097 |
| `Lynxer-256s` | 64 | 64 | 12191 |
| `Lynxer-384f` | 96 | 96 | 34109 |
| `Lynxer-384s` | 96 | 96 | 27495 |
| `Lynxer-512f` | 128 | 128 | 61091 |
| `Lynxer-512s` | 128 | 128 | 48879 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**混合**；使用 KAT 所需的 -DXOF_PSEUDO 时，预言机通过 pseudoXOF 实现，PRG 通过 AES/Rijndael/SHACAL-2 实现；源码默认采用自带的 Keccak（绕过 ICCS）。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Lynxer-160f` | 密钥生成 | 95% | 0.0% | drng 2, pseudoXOF 62 |
| `Lynxer-160f` | 签名 | 18% | 0.0% | drng 1, pseudoXOF 436 |
| `Lynxer-160f` | 验签 | 7.8% | 0.0% | pseudoXOF 88 |
| `Lynxer-160s` | 密钥生成 | 95% | 0.0% | drng 2, pseudoXOF 62 |
| `Lynxer-160s` | 签名 | 4.2% | 0.0% | drng 1, pseudoXOF 3.64e+03 |
| `Lynxer-160s` | 验签 | 2.4% | 0.0% | pseudoXOF 81 |
| `Lynxer-256f` | 密钥生成 | 99% | 0.0% | drng 2, pseudoXOF 123 |
| `Lynxer-256f` | 签名 | 40% | 0.0% | drng 1, pseudoXOF 525 |
| `Lynxer-256f` | 验签 | 19% | 0.0% | pseudoXOF 163 |
| `Lynxer-256s` | 密钥生成 | 99% | 0.0% | drng 2, pseudoXOF 123 |
| `Lynxer-256s` | 签名 | 8.2% | 0.0% | drng 1, pseudoXOF 1.22e+04 |
| `Lynxer-256s` | 验签 | 3.7% | 0.0% | pseudoXOF 150 |
| `Lynxer-384f` | 密钥生成 | 99% | 0.0% | drng 2, pseudoXOF 255 |
| `Lynxer-384f` | 签名 | 48% | 0.0% | drng 1, pseudoXOF 971 |
| `Lynxer-384f` | 验签 | 24% | 0.0% | pseudoXOF 313 |
| `Lynxer-384s` | 密钥生成 | 99% | 0.0% | drng 2, pseudoXOF 255 |
| `Lynxer-384s` | 签名 | 11% | 0.0% | drng 1, pseudoXOF 2.73e+04 |
| `Lynxer-384s` | 验签 | 4.8% | 0.0% | pseudoXOF 294 |
| `Lynxer-512f` | 密钥生成 | 100% | 0.0% | drng 2, pseudoXOF 435 |
| `Lynxer-512f` | 签名 | 96% | 0.0% | drng 1, pseudoXOF 1.55e+03 |
| `Lynxer-512f` | 验签 | 91% | 0.0% | pseudoXOF 512 |
| `Lynxer-512s` | 密钥生成 | 100% | 0.0% | drng 2, pseudoXOF 435 |
| `Lynxer-512s` | 签名 | 82% | 0.0% | drng 1, pseudoXOF 1.21e+04 |
| `Lynxer-512s` | 验签 | 66% | 0.0% | pseudoXOF 486 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Lynxer-160f` | KAT 日志（sha256 `a84705093d5baee0…`） | `kat/sign-14/Lynxer-160f.log` |
| `Lynxer-160f` | 密钥生成计时 | `records/sign-14/Lynxer-160f__keygen.json` |
| `Lynxer-160f` | 签名计时 | `records/sign-14/Lynxer-160f__sign.json` |
| `Lynxer-160f` | 验签计时 | `records/sign-14/Lynxer-160f__verify.json` |
| `Lynxer-160f` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-160f__keygen.json` |
| `Lynxer-160f` | 签名哈希剖析 | `profile/sign-14/Lynxer-160f__sign.json` |
| `Lynxer-160f` | 验签哈希剖析 | `profile/sign-14/Lynxer-160f__verify.json` |
| `Lynxer-160s` | KAT 日志（sha256 `3f03764067260fb7…`） | `kat/sign-14/Lynxer-160s.log` |
| `Lynxer-160s` | 密钥生成计时 | `records/sign-14/Lynxer-160s__keygen.json` |
| `Lynxer-160s` | 签名计时 | `records/sign-14/Lynxer-160s__sign.json` |
| `Lynxer-160s` | 验签计时 | `records/sign-14/Lynxer-160s__verify.json` |
| `Lynxer-160s` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-160s__keygen.json` |
| `Lynxer-160s` | 签名哈希剖析 | `profile/sign-14/Lynxer-160s__sign.json` |
| `Lynxer-160s` | 验签哈希剖析 | `profile/sign-14/Lynxer-160s__verify.json` |
| `Lynxer-256f` | KAT 日志（sha256 `30d2e64fc5d04d20…`） | `kat/sign-14/Lynxer-256f.log` |
| `Lynxer-256f` | 密钥生成计时 | `records/sign-14/Lynxer-256f__keygen.json` |
| `Lynxer-256f` | 签名计时 | `records/sign-14/Lynxer-256f__sign.json` |
| `Lynxer-256f` | 验签计时 | `records/sign-14/Lynxer-256f__verify.json` |
| `Lynxer-256f` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-256f__keygen.json` |
| `Lynxer-256f` | 签名哈希剖析 | `profile/sign-14/Lynxer-256f__sign.json` |
| `Lynxer-256f` | 验签哈希剖析 | `profile/sign-14/Lynxer-256f__verify.json` |
| `Lynxer-256s` | KAT 日志（sha256 `b6838c63bd06e987…`） | `kat/sign-14/Lynxer-256s.log` |
| `Lynxer-256s` | 密钥生成计时 | `records/sign-14/Lynxer-256s__keygen.json` |
| `Lynxer-256s` | 签名计时 | `records/sign-14/Lynxer-256s__sign.json` |
| `Lynxer-256s` | 验签计时 | `records/sign-14/Lynxer-256s__verify.json` |
| `Lynxer-256s` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-256s__keygen.json` |
| `Lynxer-256s` | 签名哈希剖析 | `profile/sign-14/Lynxer-256s__sign.json` |
| `Lynxer-256s` | 验签哈希剖析 | `profile/sign-14/Lynxer-256s__verify.json` |
| `Lynxer-384f` | KAT 日志（sha256 `df109a8beb466ef2…`） | `kat/sign-14/Lynxer-384f.log` |
| `Lynxer-384f` | 密钥生成计时 | `records/sign-14/Lynxer-384f__keygen.json` |
| `Lynxer-384f` | 签名计时 | `records/sign-14/Lynxer-384f__sign.json` |
| `Lynxer-384f` | 验签计时 | `records/sign-14/Lynxer-384f__verify.json` |
| `Lynxer-384f` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-384f__keygen.json` |
| `Lynxer-384f` | 签名哈希剖析 | `profile/sign-14/Lynxer-384f__sign.json` |
| `Lynxer-384f` | 验签哈希剖析 | `profile/sign-14/Lynxer-384f__verify.json` |
| `Lynxer-384s` | KAT 日志（sha256 `dd0fe00cf6e819f9…`） | `kat/sign-14/Lynxer-384s.log` |
| `Lynxer-384s` | 密钥生成计时 | `records/sign-14/Lynxer-384s__keygen.json` |
| `Lynxer-384s` | 签名计时 | `records/sign-14/Lynxer-384s__sign.json` |
| `Lynxer-384s` | 验签计时 | `records/sign-14/Lynxer-384s__verify.json` |
| `Lynxer-384s` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-384s__keygen.json` |
| `Lynxer-384s` | 签名哈希剖析 | `profile/sign-14/Lynxer-384s__sign.json` |
| `Lynxer-384s` | 验签哈希剖析 | `profile/sign-14/Lynxer-384s__verify.json` |
| `Lynxer-512f` | KAT 日志（sha256 `c2cd6643c4f9d01d…`） | `kat/sign-14/Lynxer-512f.log` |
| `Lynxer-512f` | 密钥生成计时 | `records/sign-14/Lynxer-512f__keygen.json` |
| `Lynxer-512f` | 签名计时 | `records/sign-14/Lynxer-512f__sign.json` |
| `Lynxer-512f` | 验签计时 | `records/sign-14/Lynxer-512f__verify.json` |
| `Lynxer-512f` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-512f__keygen.json` |
| `Lynxer-512f` | 签名哈希剖析 | `profile/sign-14/Lynxer-512f__sign.json` |
| `Lynxer-512f` | 验签哈希剖析 | `profile/sign-14/Lynxer-512f__verify.json` |
| `Lynxer-512s` | KAT 日志（sha256 `8ef142b4f046ba42…`） | `kat/sign-14/Lynxer-512s.log` |
| `Lynxer-512s` | 密钥生成计时 | `records/sign-14/Lynxer-512s__keygen.json` |
| `Lynxer-512s` | 签名计时 | `records/sign-14/Lynxer-512s__sign.json` |
| `Lynxer-512s` | 验签计时 | `records/sign-14/Lynxer-512s__verify.json` |
| `Lynxer-512s` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-512s__keygen.json` |
| `Lynxer-512s` | 签名哈希剖析 | `profile/sign-14/Lynxer-512s__sign.json` |
| `Lynxer-512s` | 验签哈希剖析 | `profile/sign-14/Lynxer-512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
