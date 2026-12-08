# sign-28 SYDO：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-28` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561105194766336.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：SYDO
- 测量的实现版本：参考实现
- 参数集：`sydo_160f`, `sydo_160s`, `sydo_256f`, `sydo_256s`, `sydo_512f`, `sydo_512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-28/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `sydo_160f` | 指南配置 | 通过 |
| `sydo_160s` | 指南配置 | 通过 |
| `sydo_256f` | 指南配置 | 通过 |
| `sydo_256s` | 指南配置 | 通过 |
| `sydo_512f` | 指南配置 | 通过 |
| `sydo_512s` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `sydo_160f` | 密钥生成 | 784.4 k | 291 µs | 3.44e+03 | 291 µs | 10375 (5 × 2075) |
| `sydo_160f` | 签名 | 265.41 M | 98.5 ms | 10.2 | 98.4 ms | 100 (5 × 20) |
| `sydo_160f` | 验签 | 246.41 M | 91.5 ms | 10.9 | 91.4 ms | 100 (5 × 20) |
| `sydo_160s` | 密钥生成 | 782.9 k | 291 µs | 3.44e+03 | 291 µs | 10360 (5 × 2072) |
| `sydo_160s` | 签名 | 684.75 M | 254 ms | 3.94 | 253 ms | 100 (5 × 20) |
| `sydo_160s` | 验签 | 649.73 M | 241 ms | 4.15 | 241 ms | 100 (5 × 20) |
| `sydo_256f` | 密钥生成 | 1.37 M | 509 µs | 1.96e+03 | 509 µs | 6030 (5 × 1206) |
| `sydo_256f` | 签名 | 564.11 M | 209 ms | 4.78 | 209 ms | 100 (5 × 20) |
| `sydo_256f` | 验签 | 534.40 M | 198 ms | 5.04 | 199 ms | 100 (5 × 20) |
| `sydo_256s` | 密钥生成 | 1.37 M | 510 µs | 1.96e+03 | 509 µs | 6040 (5 × 1208) |
| `sydo_256s` | 签名 | 1.48 G | 549 ms | 1.82 | 548 ms | 100 (5 × 20) |
| `sydo_256s` | 验签 | 1.45 G | 537 ms | 1.86 | 537 ms | 100 (5 × 20) |
| `sydo_512f` | 密钥生成 | 665.9 k | 247 µs | 4.05e+03 | 247 µs | 11855 (5 × 2371) |
| `sydo_512f` | 签名 | 1.60 G | 594 ms | 1.68 | 593 ms | 100 (5 × 20) |
| `sydo_512f` | 验签 | 1.52 G | 564 ms | 1.77 | 564 ms | 100 (5 × 20) |
| `sydo_512s` | 密钥生成 | 669.9 k | 249 µs | 4.02e+03 | 249 µs | 12235 (5 × 2447) |
| `sydo_512s` | 签名 | 3.71 G | 1.38 s | 0.726 | 1.38 s | 100 (5 × 20) |
| `sydo_512s` | 验签 | 3.53 G | 1.31 s | 0.763 | 1.31 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `sydo_160f` | 密钥生成 | 255640 | 1520 KiB | 1588 KiB |
| `sydo_160f` | 签名 | 255640 | 1524 KiB | 5368 KiB |
| `sydo_160f` | 验签 | 255640 | 3068 KiB | 5476 KiB |
| `sydo_160s` | 密钥生成 | 255640 | 1520 KiB | 1588 KiB |
| `sydo_160s` | 签名 | 255640 | 1524 KiB | 7876 KiB |
| `sydo_160s` | 验签 | 255640 | 3648 KiB | 7320 KiB |
| `sydo_256f` | 密钥生成 | 255640 | 1532 KiB | 1600 KiB |
| `sydo_256f` | 签名 | 255640 | 1536 KiB | 8064 KiB |
| `sydo_256f` | 验签 | 255640 | 4588 KiB | 7028 KiB |
| `sydo_256s` | 密钥生成 | 255640 | 1528 KiB | 1596 KiB |
| `sydo_256s` | 签名 | 255640 | 1532 KiB | 13180 KiB |
| `sydo_256s` | 验签 | 255640 | 3924 KiB | 12508 KiB |
| `sydo_512f` | 密钥生成 | 255640 | 1580 KiB | 1644 KiB |
| `sydo_512f` | 签名 | 255640 | 1580 KiB | 19964 KiB |
| `sydo_512f` | 验签 | 255640 | 2660 KiB | 17952 KiB |
| `sydo_512s` | 密钥生成 | 255640 | 1568 KiB | 1636 KiB |
| `sydo_512s` | 签名 | 255640 | 1572 KiB | 43580 KiB |
| `sydo_512s` | 验签 | 255640 | 4636 KiB | 43032 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `sydo_160f` | 80 | 174 | 6724 |
| `sydo_160s` | 80 | 174 | 5428 |
| `sydo_256f` | 128 | 278 | 17604 |
| `sydo_256s` | 128 | 278 | 14444 |
| `sydo_512f` | 246 | 534 | 67716 |
| `sydo_512s` | 246 | 534 | 56672 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**混合**；哈希通过 pseudoXOF 实现，PRG 采用自带的 AES/Rijndael 和基于 BLAKE2s 轮函数的密码。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `sydo_160f` | 密钥生成 | 1.5% | 0.7% | drng 1, pseudoXOF 8 |
| `sydo_160f` | 签名 | 3.3% | 0.0% | drng 1, pseudoXOF 35.5 |
| `sydo_160f` | 验签 | 3.6% | 0.0% | pseudoXOF 25 |
| `sydo_160s` | 密钥生成 | 1.5% | 0.7% | drng 1, pseudoXOF 8 |
| `sydo_160s` | 签名 | 8.6% | 0.0% | drng 1, pseudoXOF 2.35e+03 |
| `sydo_160s` | 验签 | 7.1% | 0.0% | pseudoXOF 19 |
| `sydo_256f` | 密钥生成 | 1.3% | 0.4% | drng 1, pseudoXOF 12 |
| `sydo_256f` | 签名 | 4.1% | 0.0% | drng 1, pseudoXOF 50 |
| `sydo_256f` | 验签 | 4.3% | 0.0% | pseudoXOF 37 |
| `sydo_256s` | 密钥生成 | 1.3% | 0.4% | drng 1, pseudoXOF 12 |
| `sydo_256s` | 签名 | 8.4% | 0.0% | drng 1, pseudoXOF 145 |
| `sydo_256s` | 验签 | 8.5% | 0.0% | pseudoXOF 28 |
| `sydo_512f` | 密钥生成 | 10% | 1.3% | drng 1, pseudoXOF 23 |
| `sydo_512f` | 签名 | 11% | 0.0% | drng 1, pseudoXOF 97.3 |
| `sydo_512f` | 验签 | 12% | 0.0% | pseudoXOF 69 |
| `sydo_512s` | 密钥生成 | 10% | 1.3% | drng 1, pseudoXOF 23 |
| `sydo_512s` | 签名 | 28% | 0.0% | drng 1, pseudoXOF 2.98e+03 |
| `sydo_512s` | 验签 | 28% | 0.0% | pseudoXOF 51 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `sydo_160f` | KAT 日志（sha256 `416ceeead1cb94ff…`） | `kat/sign-28/sydo_160f.log` |
| `sydo_160f` | 密钥生成计时 | `records/sign-28/sydo_160f__keygen.json` |
| `sydo_160f` | 签名计时 | `records/sign-28/sydo_160f__sign.json` |
| `sydo_160f` | 验签计时 | `records/sign-28/sydo_160f__verify.json` |
| `sydo_160f` | 密钥生成哈希剖析 | `profile/sign-28/sydo_160f__keygen.json` |
| `sydo_160f` | 签名哈希剖析 | `profile/sign-28/sydo_160f__sign.json` |
| `sydo_160f` | 验签哈希剖析 | `profile/sign-28/sydo_160f__verify.json` |
| `sydo_160s` | KAT 日志（sha256 `5879a813ce53a187…`） | `kat/sign-28/sydo_160s.log` |
| `sydo_160s` | 密钥生成计时 | `records/sign-28/sydo_160s__keygen.json` |
| `sydo_160s` | 签名计时 | `records/sign-28/sydo_160s__sign.json` |
| `sydo_160s` | 验签计时 | `records/sign-28/sydo_160s__verify.json` |
| `sydo_160s` | 密钥生成哈希剖析 | `profile/sign-28/sydo_160s__keygen.json` |
| `sydo_160s` | 签名哈希剖析 | `profile/sign-28/sydo_160s__sign.json` |
| `sydo_160s` | 验签哈希剖析 | `profile/sign-28/sydo_160s__verify.json` |
| `sydo_256f` | KAT 日志（sha256 `bbbac8ac3fc50d70…`） | `kat/sign-28/sydo_256f.log` |
| `sydo_256f` | 密钥生成计时 | `records/sign-28/sydo_256f__keygen.json` |
| `sydo_256f` | 签名计时 | `records/sign-28/sydo_256f__sign.json` |
| `sydo_256f` | 验签计时 | `records/sign-28/sydo_256f__verify.json` |
| `sydo_256f` | 密钥生成哈希剖析 | `profile/sign-28/sydo_256f__keygen.json` |
| `sydo_256f` | 签名哈希剖析 | `profile/sign-28/sydo_256f__sign.json` |
| `sydo_256f` | 验签哈希剖析 | `profile/sign-28/sydo_256f__verify.json` |
| `sydo_256s` | KAT 日志（sha256 `45b9fe4e302b799c…`） | `kat/sign-28/sydo_256s.log` |
| `sydo_256s` | 密钥生成计时 | `records/sign-28/sydo_256s__keygen.json` |
| `sydo_256s` | 签名计时 | `records/sign-28/sydo_256s__sign.json` |
| `sydo_256s` | 验签计时 | `records/sign-28/sydo_256s__verify.json` |
| `sydo_256s` | 密钥生成哈希剖析 | `profile/sign-28/sydo_256s__keygen.json` |
| `sydo_256s` | 签名哈希剖析 | `profile/sign-28/sydo_256s__sign.json` |
| `sydo_256s` | 验签哈希剖析 | `profile/sign-28/sydo_256s__verify.json` |
| `sydo_512f` | KAT 日志（sha256 `814255a38b7e7498…`） | `kat/sign-28/sydo_512f.log` |
| `sydo_512f` | 密钥生成计时 | `records/sign-28/sydo_512f__keygen.json` |
| `sydo_512f` | 签名计时 | `records/sign-28/sydo_512f__sign.json` |
| `sydo_512f` | 验签计时 | `records/sign-28/sydo_512f__verify.json` |
| `sydo_512f` | 密钥生成哈希剖析 | `profile/sign-28/sydo_512f__keygen.json` |
| `sydo_512f` | 签名哈希剖析 | `profile/sign-28/sydo_512f__sign.json` |
| `sydo_512f` | 验签哈希剖析 | `profile/sign-28/sydo_512f__verify.json` |
| `sydo_512s` | KAT 日志（sha256 `ff3fed828a4fe83a…`） | `kat/sign-28/sydo_512s.log` |
| `sydo_512s` | 密钥生成计时 | `records/sign-28/sydo_512s__keygen.json` |
| `sydo_512s` | 签名计时 | `records/sign-28/sydo_512s__sign.json` |
| `sydo_512s` | 验签计时 | `records/sign-28/sydo_512s__verify.json` |
| `sydo_512s` | 密钥生成哈希剖析 | `profile/sign-28/sydo_512s__keygen.json` |
| `sydo_512s` | 签名哈希剖析 | `profile/sign-28/sydo_512s__sign.json` |
| `sydo_512s` | 验签哈希剖析 | `profile/sign-28/sydo_512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
