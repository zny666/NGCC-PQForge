# sign-18 Origami：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-18` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561086978904064.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Origami
- 测量的实现版本：参考实现
- 参数集：`Origami-128`, `Origami-256`, `Origami-384`, `Origami-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-18/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Origami-128` | 指南配置 | 通过 [1] |
| `Origami-256` | 指南配置 | 通过 [1] |
| `Origami-384` | 指南配置 | 通过 [1] |
| `Origami-512` | 指南配置 | 通过 [1] |

[1] 此处不是 KAT 问题（KAT 通过）：约 8% 的（消息、盐值）对使 sig_sign 失败并返回 -4；对于某些目标，origami_ref.c 中 MAX_SIGN_ATTEMPTS = 8192 次区域求解全部失败，而 API 不重试。基准测试像应用程序一样更换盐值后重新签名；重试计入签名耗时，并在每条记录中计数（sign_failures_retried）。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Origami-128` | 密钥生成 | 2.53 M | 1.21 ms | 829 | 1.21 ms | 4005 (5 × 801) |
| `Origami-128` | 签名 | 405.85 M | 194 ms | 5.16 | 194 ms | 360 (5 × 72)；重试 15 次失败的签名尝试 |
| `Origami-128` | 验签 | 25.87 M | 12.4 ms | 80.9 | 12.4 ms | 405 (5 × 81)；重试 5 次失败的签名尝试 |
| `Origami-256` | 密钥生成 | 88.77 M | 42.4 ms | 23.6 | 42.4 ms | 120 (5 × 24) |
| `Origami-256` | 签名 | 1.51 G | 722 ms | 1.39 | 719 ms | 100 (5 × 20) |
| `Origami-256` | 验签 | 1.38 G | 659 ms | 1.52 | 659 ms | 100 (5 × 20) |
| `Origami-384` | 密钥生成 | 306.15 M | 146 ms | 6.84 | 146 ms | 100 (5 × 20) |
| `Origami-384` | 签名 | 19.85 G | 9.48 s | 0.105 | 9.48 s | 25 (5 × 5)；重试 5 次失败的签名尝试 |
| `Origami-384` | 验签 | 6.48 G | 3.1 s | 0.323 | 3.09 s | 100 (5 × 20) |
| `Origami-512` | 密钥生成 | 499.54 M | 240 ms | 4.17 | 239 ms | 100 (5 × 20) |
| `Origami-512` | 签名 | 13.08 G | 6.28 s | 0.159 | 6.27 s | 100 (5 × 20) |
| `Origami-512` | 验签 | 11.92 G | 5.71 s | 0.175 | 5.71 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Origami-128` | 密钥生成 | 41989 | 1728 KiB | 1832 KiB |
| `Origami-128` | 签名 | 41989 | 1724 KiB | 1800 KiB |
| `Origami-128` | 验签 | 41989 | 1732 KiB | 1840 KiB |
| `Origami-256` | 密钥生成 | 42437 | 1740 KiB | 1924 KiB |
| `Origami-256` | 签名 | 42437 | 1824 KiB | 1960 KiB |
| `Origami-256` | 验签 | 42437 | 1844 KiB | 1948 KiB |
| `Origami-384` | 密钥生成 | 42501 | 1692 KiB | 1992 KiB |
| `Origami-384` | 签名 | 42501 | 1900 KiB | 2056 KiB |
| `Origami-384` | 验签 | 42501 | 1940 KiB | 2004 KiB |
| `Origami-512` | 密钥生成 | 42717 | 1748 KiB | 2020 KiB |
| `Origami-512` | 签名 | 42717 | 1892 KiB | 2080 KiB |
| `Origami-512` | 验签 | 42717 | 1964 KiB | 2076 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Origami-128` | 2996 | 16 | 116 |
| `Origami-256` | 14968 | 32 | 516 |
| `Origami-384` | 27940 | 48 | 948 |
| `Origami-512` | 35924 | 64 | 1220 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；名为 `shake*` 的函数是 pseudoXOF 的兼容包装。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Origami-128` | 密钥生成 | 98% | 0.2% | drng 1, pseudoXOF 349 |
| `Origami-128` | 签名 | 91% | 0.0% | drng 1.03, pseudoXOF 2.29e+03, pseudohash 1.03 |
| `Origami-128` | 验签 | 83% | 0.0% | pseudoXOF 304, pseudohash 1 |
| `Origami-256` | 密钥生成 | 100% | 0.0% | drng 1, pseudoXOF 1.68e+03 |
| `Origami-256` | 签名 | 81% | 0.0% | drng 1, pseudoXOF 4.78e+03, pseudohash 1 |
| `Origami-256` | 验签 | 82% | 0.0% | pseudoXOF 3.86e+03, pseudohash 1 |
| `Origami-384` | 密钥生成 | 100% | 0.0% | drng 1, pseudoXOF 3.11e+03 |
| `Origami-384` | 签名 | 81% | 0.0% | drng 1.33, pseudoXOF 6.69e+04, pseudohash 1.33 |
| `Origami-384` | 验签 | 81% | 0.0% | pseudoXOF 1.56e+04, pseudohash 1 |
| `Origami-512` | 密钥生成 | 100% | 0.0% | drng 1, pseudoXOF 4e+03 |
| `Origami-512` | 签名 | 79% | 0.0% | drng 1, pseudoXOF 2.95e+04, pseudohash 1 |
| `Origami-512` | 验签 | 81% | 0.0% | pseudoXOF 2.77e+04, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Origami-128` | KAT 日志（sha256 `5d4395c0a8cd394d…`） | `kat/sign-18/Origami-128.log` |
| `Origami-128` | 密钥生成计时 | `records/sign-18/Origami-128__keygen.json` |
| `Origami-128` | 签名计时 | `records/sign-18/Origami-128__sign.json` |
| `Origami-128` | 验签计时 | `records/sign-18/Origami-128__verify.json` |
| `Origami-128` | 密钥生成哈希剖析 | `profile/sign-18/Origami-128__keygen.json` |
| `Origami-128` | 签名哈希剖析 | `profile/sign-18/Origami-128__sign.json` |
| `Origami-128` | 验签哈希剖析 | `profile/sign-18/Origami-128__verify.json` |
| `Origami-256` | KAT 日志（sha256 `5591616a49cbc2f2…`） | `kat/sign-18/Origami-256.log` |
| `Origami-256` | 密钥生成计时 | `records/sign-18/Origami-256__keygen.json` |
| `Origami-256` | 签名计时 | `records/sign-18/Origami-256__sign.json` |
| `Origami-256` | 验签计时 | `records/sign-18/Origami-256__verify.json` |
| `Origami-256` | 密钥生成哈希剖析 | `profile/sign-18/Origami-256__keygen.json` |
| `Origami-256` | 签名哈希剖析 | `profile/sign-18/Origami-256__sign.json` |
| `Origami-256` | 验签哈希剖析 | `profile/sign-18/Origami-256__verify.json` |
| `Origami-384` | KAT 日志（sha256 `daff883390fdc4fd…`） | `kat/sign-18/Origami-384.log` |
| `Origami-384` | 密钥生成计时 | `records/sign-18/Origami-384__keygen.json` |
| `Origami-384` | 签名计时 | `records/sign-18/Origami-384__sign.json` |
| `Origami-384` | 验签计时 | `records/sign-18/Origami-384__verify.json` |
| `Origami-384` | 密钥生成哈希剖析 | `profile/sign-18/Origami-384__keygen.json` |
| `Origami-384` | 签名哈希剖析 | `profile/sign-18/Origami-384__sign.json` |
| `Origami-384` | 验签哈希剖析 | `profile/sign-18/Origami-384__verify.json` |
| `Origami-512` | KAT 日志（sha256 `f7e6265d0c1d6da4…`） | `kat/sign-18/Origami-512.log` |
| `Origami-512` | 密钥生成计时 | `records/sign-18/Origami-512__keygen.json` |
| `Origami-512` | 签名计时 | `records/sign-18/Origami-512__sign.json` |
| `Origami-512` | 验签计时 | `records/sign-18/Origami-512__verify.json` |
| `Origami-512` | 密钥生成哈希剖析 | `profile/sign-18/Origami-512__keygen.json` |
| `Origami-512` | 签名哈希剖析 | `profile/sign-18/Origami-512__sign.json` |
| `Origami-512` | 验签哈希剖析 | `profile/sign-18/Origami-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
