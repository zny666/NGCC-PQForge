# sign-33 VDOO: Vinegar-Diagonal-Oil-Oil：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-33` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561114325766144.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：VDOO: Vinegar-Diagonal-Oil-Oil
- 测量的实现版本：参考实现
- 参数集：`vdoo_128`, `vdoo_256`, `vdoo_512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-33/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `vdoo_128` | 指南配置 | 通过 |
| `vdoo_256` | 指南配置 | 通过 |
| `vdoo_512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `vdoo_128` | 密钥生成 | 962.71 M | 357 ms | 2.8 | 357 ms | 100 (5 × 20) |
| `vdoo_128` | 签名 | 180.66 M | 67 ms | 14.9 | 67 ms | 415 (5 × 83) |
| `vdoo_128` | 验签 | 1.80 M | 668 µs | 1.5e+03 | 668 µs | 4715 (5 × 943) |
| `vdoo_256` | 密钥生成 | 19.99 G | 7.42 s | 0.135 | 7.42 s | 50 (5 × 10) |
| `vdoo_256` | 签名 | 194.82 M | 72.3 ms | 13.8 | 72.3 ms | 100 (5 × 20) |
| `vdoo_256` | 验签 | 1.99 M | 738 µs | 1.35e+03 | 740 µs | 4175 (5 × 835) |
| `vdoo_512` | 密钥生成 | 128.85 G | 47.8 s | 0.0209 | 47.8 s | 5 (5 × 1) |
| `vdoo_512` | 签名 | 1.33 G | 492 ms | 2.03 | 490 ms | 100 (5 × 20) |
| `vdoo_512` | 验签 | 4.17 M | 1.55 ms | 646 | 1.54 ms | 2040 (5 × 408) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `vdoo_128` | 密钥生成 | 2018972 | 3448 KiB | 5496 KiB |
| `vdoo_128` | 签名 | 2018972 | 6120 KiB | 6184 KiB |
| `vdoo_128` | 验签 | 2018972 | 4076 KiB | 4140 KiB |
| `vdoo_256` | 密钥生成 | 25734420 | 1456 KiB | 35432 KiB |
| `vdoo_256` | 签名 | 25734420 | 35372 KiB | 35440 KiB |
| `vdoo_256` | 验签 | 25734420 | 35372 KiB | 35436 KiB |
| `vdoo_512` | 密钥生成 | 121254552 | 1456 KiB | 160500 KiB |
| `vdoo_512` | 签名 | 121254552 | 160436 KiB | 160504 KiB |
| `vdoo_512` | 验签 | 121254552 | 160440 KiB | 160504 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `vdoo_128` | 330855 | 342790 | 85 |
| `vdoo_256` | 4289250 | 4388307 | 316 |
| `vdoo_512` | 20229300 | 20474382 | 471 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `vdoo_128` | 密钥生成 | 0.0% | 12% | drng 2.39e+04 |
| `vdoo_128` | 签名 | 0.0% | 12% | drng 5.82e+03, pseudoXOF 2.48 |
| `vdoo_128` | 验签 | 0.3% | 0.0% | pseudoXOF 2 |
| `vdoo_256` | 密钥生成 | 0.0% | 3.0% | drng 9.94e+04 |
| `vdoo_256` | 签名 | 0.0% | 0.6% | drng 265, pseudoXOF 2 |
| `vdoo_256` | 验签 | 0.4% | 0.0% | pseudoXOF 2 |
| `vdoo_512` | 密钥生成 | 0.0% | 1.5% | drng 2.46e+05 |
| `vdoo_512` | 签名 | 0.0% | 0.2% | drng 434, pseudoXOF 2 |
| `vdoo_512` | 验签 | 0.3% | 0.0% | pseudoXOF 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `vdoo_128` | KAT 日志（sha256 `bb9199e815c8c0d2…`） | `kat/sign-33/vdoo_128.log` |
| `vdoo_128` | 密钥生成计时 | `records/sign-33/vdoo_128__keygen.json` |
| `vdoo_128` | 签名计时 | `records/sign-33/vdoo_128__sign.json` |
| `vdoo_128` | 验签计时 | `records/sign-33/vdoo_128__verify.json` |
| `vdoo_128` | 密钥生成哈希剖析 | `profile/sign-33/vdoo_128__keygen.json` |
| `vdoo_128` | 签名哈希剖析 | `profile/sign-33/vdoo_128__sign.json` |
| `vdoo_128` | 验签哈希剖析 | `profile/sign-33/vdoo_128__verify.json` |
| `vdoo_256` | KAT 日志（sha256 `a4aca7ccba685c77…`） | `kat/sign-33/vdoo_256.log` |
| `vdoo_256` | 密钥生成计时 | `records/sign-33/vdoo_256__keygen.json` |
| `vdoo_256` | 签名计时 | `records/sign-33/vdoo_256__sign.json` |
| `vdoo_256` | 验签计时 | `records/sign-33/vdoo_256__verify.json` |
| `vdoo_256` | 密钥生成哈希剖析 | `profile/sign-33/vdoo_256__keygen.json` |
| `vdoo_256` | 签名哈希剖析 | `profile/sign-33/vdoo_256__sign.json` |
| `vdoo_256` | 验签哈希剖析 | `profile/sign-33/vdoo_256__verify.json` |
| `vdoo_512` | KAT 日志（sha256 `87c98ccf7a324bd2…`） | `kat/sign-33/vdoo_512.log` |
| `vdoo_512` | 密钥生成计时 | `records/sign-33/vdoo_512__keygen.json` |
| `vdoo_512` | 签名计时 | `records/sign-33/vdoo_512__sign.json` |
| `vdoo_512` | 验签计时 | `records/sign-33/vdoo_512__verify.json` |
| `vdoo_512` | 密钥生成哈希剖析 | `profile/sign-33/vdoo_512__keygen.json` |
| `vdoo_512` | 签名哈希剖析 | `profile/sign-33/vdoo_512__sign.json` |
| `vdoo_512` | 验签哈希剖析 | `profile/sign-33/vdoo_512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
