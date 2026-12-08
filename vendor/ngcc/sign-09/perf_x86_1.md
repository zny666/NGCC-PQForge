# sign-09 DOVE：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-09` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077311033344.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：DOVE
- 测量的实现版本：参考实现
- 参数集：`dove_classic_128`, `dove_classic_256`, `dove_classic_512`, `dove_pkc_skc_128`, `dove_pkc_skc_256`, `dove_pkc_skc_512`

## 2. 测评环境

| 项目 | 值 |
|---|---|
| 处理器 | 第 12 代 Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 时钟 | 最高 2.10 GHz，调频策略为 performance，关闭睿频和 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 测量开始 / 结束时间（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

## 3. 功能测试（KAT）

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-09/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `dove_classic_128` | 指南配置 | 通过 |
| `dove_classic_256` | 指南配置 | 通过 |
| `dove_classic_512` | 指南配置 | 通过 |
| `dove_pkc_skc_128` | 指南配置 | 通过 |
| `dove_pkc_skc_256` | 指南配置 | 通过 |
| `dove_pkc_skc_512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `dove_classic_128` | 密钥生成 | 101.87 M | 48.7 ms | 20.5 | 48.7 ms | 105 (5 × 21) |
| `dove_classic_128` | 签名 | 4.72 M | 2.26 ms | 442 | 2.26 ms | 2180 (5 × 436) |
| `dove_classic_128` | 验签 | 4.36 M | 2.08 ms | 480 | 2.07 ms | 2350 (5 × 470) |
| `dove_classic_256` | 密钥生成 | 2.16 G | 1.04 s | 0.965 | 1.04 s | 100 (5 × 20) |
| `dove_classic_256` | 签名 | 49.56 M | 23.8 ms | 41.9 | 23.8 ms | 210 (5 × 42) |
| `dove_classic_256` | 验签 | 43.98 M | 21.1 ms | 47.5 | 21 ms | 235 (5 × 47) |
| `dove_classic_512` | 密钥生成 | 48.53 G | 23.3 s | 0.0429 | 23.3 s | 35 (5 × 7) |
| `dove_classic_512` | 签名 | 529.87 M | 255 ms | 3.92 | 255 ms | 100 (5 × 20) |
| `dove_classic_512` | 验签 | 478.61 M | 232 ms | 4.32 | 230 ms | 100 (5 × 20) |
| `dove_pkc_skc_128` | 密钥生成 | 89.58 M | 42.8 ms | 23.4 | 42.8 ms | 120 (5 × 24) |
| `dove_pkc_skc_128` | 签名 | 27.89 M | 13.3 ms | 75.1 | 13.3 ms | 375 (5 × 75) |
| `dove_pkc_skc_128` | 验签 | 11.21 M | 5.35 ms | 187 | 5.35 ms | 930 (5 × 186) |
| `dove_pkc_skc_256` | 密钥生成 | 2.02 G | 970 ms | 1.03 | 972 ms | 100 (5 × 20) |
| `dove_pkc_skc_256` | 签名 | 409.22 M | 197 ms | 5.08 | 195 ms | 100 (5 × 20) |
| `dove_pkc_skc_256` | 验签 | 118.08 M | 56.5 ms | 17.7 | 56.4 ms | 100 (5 × 20) |
| `dove_pkc_skc_512` | 密钥生成 | 46.96 G | 22.5 s | 0.0444 | 22.5 s | 35 (5 × 7) |
| `dove_pkc_skc_512` | 签名 | 6.12 G | 2.94 s | 0.34 | 2.94 s | 100 (5 × 20) |
| `dove_pkc_skc_512` | 验签 | 1.30 G | 629 ms | 1.59 | 630 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `dove_classic_128` | 密钥生成 | 37149 | 1724 KiB | 2276 KiB |
| `dove_classic_128` | 签名 | 37149 | 2188 KiB | 2260 KiB |
| `dove_classic_128` | 验签 | 37149 | 2196 KiB | 2260 KiB |
| `dove_classic_256` | 密钥生成 | 37373 | 1708 KiB | 6244 KiB |
| `dove_classic_256` | 签名 | 37373 | 5788 KiB | 6244 KiB |
| `dove_classic_256` | 验签 | 37373 | 5792 KiB | 5948 KiB |
| `dove_classic_512` | 密钥生成 | 37981 | 1724 KiB | 48468 KiB |
| `dove_classic_512` | 签名 | 37981 | 44000 KiB | 48344 KiB |
| `dove_classic_512` | 验签 | 37981 | 44032 KiB | 48148 KiB |
| `dove_pkc_skc_128` | 密钥生成 | 36861 | 1768 KiB | 1924 KiB |
| `dove_pkc_skc_128` | 签名 | 36861 | 1840 KiB | 1952 KiB |
| `dove_pkc_skc_128` | 验签 | 36861 | 1856 KiB | 1920 KiB |
| `dove_pkc_skc_256` | 密钥生成 | 37117 | 1724 KiB | 2792 KiB |
| `dove_pkc_skc_256` | 签名 | 37117 | 2348 KiB | 2916 KiB |
| `dove_pkc_skc_256` | 验签 | 37117 | 2320 KiB | 2576 KiB |
| `dove_pkc_skc_512` | 密钥生成 | 37629 | 1708 KiB | 11364 KiB |
| `dove_pkc_skc_512` | 签名 | 37629 | 6932 KiB | 11384 KiB |
| `dove_pkc_skc_512` | 验签 | 37629 | 6968 KiB | 11052 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `dove_classic_128` | 191646 | 192990 | 136 |
| `dove_classic_256` | 2050352 | 1925976 | 296 |
| `dove_classic_512` | 22833052 | 20181508 | 648 |
| `dove_pkc_skc_128` | 43576 | 24 | 136 |
| `dove_pkc_skc_256` | 446992 | 40 | 296 |
| `dove_pkc_skc_512` | 5062192 | 72 | 648 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `dove_classic_128` | 密钥生成 | 19% | 0.0% | drng 1, pseudoXOF 140 |
| `dove_classic_128` | 签名 | 0.4% | 0.0% | pseudoXOF 3 |
| `dove_classic_128` | 验签 | 0.1% | 0.0% | pseudoXOF 1 |
| `dove_classic_256` | 密钥生成 | 10% | 0.0% | drng 1, pseudoXOF 299 |
| `dove_classic_256` | 签名 | 0.1% | 0.0% | pseudoXOF 3 |
| `dove_classic_256` | 验签 | 0.0% | 0.0% | pseudoXOF 1 |
| `dove_classic_512` | 密钥生成 | 5.0% | 0.0% | drng 1, pseudoXOF 664 |
| `dove_classic_512` | 签名 | 0.0% | 0.0% | pseudoXOF 3 |
| `dove_classic_512` | 验签 | 0.0% | 0.0% | pseudoXOF 1 |
| `dove_pkc_skc_128` | 密钥生成 | 7.8% | 0.0% | drng 1, pseudoXOF 52 |
| `dove_pkc_skc_128` | 签名 | 25% | 0.0% | pseudoXOF 55 |
| `dove_pkc_skc_128` | 验签 | 61% | 0.0% | pseudoXOF 52 |
| `dove_pkc_skc_256` | 密钥生成 | 3.7% | 0.0% | drng 1, pseudoXOF 107 |
| `dove_pkc_skc_256` | 签名 | 18% | 0.0% | pseudoXOF 110 |
| `dove_pkc_skc_256` | 验签 | 63% | 0.0% | pseudoXOF 107 |
| `dove_pkc_skc_512` | 密钥生成 | 1.8% | 0.0% | drng 1, pseudoXOF 232 |
| `dove_pkc_skc_512` | 签名 | 14% | 0.0% | pseudoXOF 235 |
| `dove_pkc_skc_512` | 验签 | 63% | 0.0% | pseudoXOF 232 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `dove_classic_128` | KAT 日志（sha256 `89d908ec521c5449…`） | `kat/sign-09/dove_classic_128.log` |
| `dove_classic_128` | 密钥生成计时 | `records/sign-09/dove_classic_128__keygen.json` |
| `dove_classic_128` | 签名计时 | `records/sign-09/dove_classic_128__sign.json` |
| `dove_classic_128` | 验签计时 | `records/sign-09/dove_classic_128__verify.json` |
| `dove_classic_128` | 密钥生成哈希剖析 | `profile/sign-09/dove_classic_128__keygen.json` |
| `dove_classic_128` | 签名哈希剖析 | `profile/sign-09/dove_classic_128__sign.json` |
| `dove_classic_128` | 验签哈希剖析 | `profile/sign-09/dove_classic_128__verify.json` |
| `dove_classic_256` | KAT 日志（sha256 `c6190207227a8975…`） | `kat/sign-09/dove_classic_256.log` |
| `dove_classic_256` | 密钥生成计时 | `records/sign-09/dove_classic_256__keygen.json` |
| `dove_classic_256` | 签名计时 | `records/sign-09/dove_classic_256__sign.json` |
| `dove_classic_256` | 验签计时 | `records/sign-09/dove_classic_256__verify.json` |
| `dove_classic_256` | 密钥生成哈希剖析 | `profile/sign-09/dove_classic_256__keygen.json` |
| `dove_classic_256` | 签名哈希剖析 | `profile/sign-09/dove_classic_256__sign.json` |
| `dove_classic_256` | 验签哈希剖析 | `profile/sign-09/dove_classic_256__verify.json` |
| `dove_classic_512` | KAT 日志（sha256 `648b6d6e96f5ee20…`） | `kat/sign-09/dove_classic_512.log` |
| `dove_classic_512` | 密钥生成计时 | `records/sign-09/dove_classic_512__keygen.json` |
| `dove_classic_512` | 签名计时 | `records/sign-09/dove_classic_512__sign.json` |
| `dove_classic_512` | 验签计时 | `records/sign-09/dove_classic_512__verify.json` |
| `dove_classic_512` | 密钥生成哈希剖析 | `profile/sign-09/dove_classic_512__keygen.json` |
| `dove_classic_512` | 签名哈希剖析 | `profile/sign-09/dove_classic_512__sign.json` |
| `dove_classic_512` | 验签哈希剖析 | `profile/sign-09/dove_classic_512__verify.json` |
| `dove_pkc_skc_128` | KAT 日志（sha256 `0bb503ffe73aacc5…`） | `kat/sign-09/dove_pkc_skc_128.log` |
| `dove_pkc_skc_128` | 密钥生成计时 | `records/sign-09/dove_pkc_skc_128__keygen.json` |
| `dove_pkc_skc_128` | 签名计时 | `records/sign-09/dove_pkc_skc_128__sign.json` |
| `dove_pkc_skc_128` | 验签计时 | `records/sign-09/dove_pkc_skc_128__verify.json` |
| `dove_pkc_skc_128` | 密钥生成哈希剖析 | `profile/sign-09/dove_pkc_skc_128__keygen.json` |
| `dove_pkc_skc_128` | 签名哈希剖析 | `profile/sign-09/dove_pkc_skc_128__sign.json` |
| `dove_pkc_skc_128` | 验签哈希剖析 | `profile/sign-09/dove_pkc_skc_128__verify.json` |
| `dove_pkc_skc_256` | KAT 日志（sha256 `74fdb823d2946684…`） | `kat/sign-09/dove_pkc_skc_256.log` |
| `dove_pkc_skc_256` | 密钥生成计时 | `records/sign-09/dove_pkc_skc_256__keygen.json` |
| `dove_pkc_skc_256` | 签名计时 | `records/sign-09/dove_pkc_skc_256__sign.json` |
| `dove_pkc_skc_256` | 验签计时 | `records/sign-09/dove_pkc_skc_256__verify.json` |
| `dove_pkc_skc_256` | 密钥生成哈希剖析 | `profile/sign-09/dove_pkc_skc_256__keygen.json` |
| `dove_pkc_skc_256` | 签名哈希剖析 | `profile/sign-09/dove_pkc_skc_256__sign.json` |
| `dove_pkc_skc_256` | 验签哈希剖析 | `profile/sign-09/dove_pkc_skc_256__verify.json` |
| `dove_pkc_skc_512` | KAT 日志（sha256 `fe782d759aa37f89…`） | `kat/sign-09/dove_pkc_skc_512.log` |
| `dove_pkc_skc_512` | 密钥生成计时 | `records/sign-09/dove_pkc_skc_512__keygen.json` |
| `dove_pkc_skc_512` | 签名计时 | `records/sign-09/dove_pkc_skc_512__sign.json` |
| `dove_pkc_skc_512` | 验签计时 | `records/sign-09/dove_pkc_skc_512__verify.json` |
| `dove_pkc_skc_512` | 密钥生成哈希剖析 | `profile/sign-09/dove_pkc_skc_512__keygen.json` |
| `dove_pkc_skc_512` | 签名哈希剖析 | `profile/sign-09/dove_pkc_skc_512__sign.json` |
| `dove_pkc_skc_512` | 验签哈希剖析 | `profile/sign-09/dove_pkc_skc_512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
