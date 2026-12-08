# sign-18 Origami：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-18` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561086978904064.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Origami
- 测量的实现版本：参考实现
- 参数集：`Origami-128`, `Origami-256`, `Origami-384`, `Origami-512`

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
| `Origami-128` | 密钥生成 | 2.36 M | 877 µs | 1.14e+03 | 877 µs | 3525 (5 × 705) |
| `Origami-128` | 签名 | 816.33 M | 303 ms | 3.3 | 300 ms | 80 (5 × 16)；重试 10 次失败的签名尝试 |
| `Origami-128` | 验签 | 23.04 M | 8.55 ms | 117 | 8.54 ms | 370 (5 × 74)；重试 5 次失败的签名尝试 |
| `Origami-256` | 密钥生成 | 85.41 M | 31.7 ms | 31.6 | 31.7 ms | 100 (5 × 20) |
| `Origami-256` | 签名 | 1.38 G | 513 ms | 1.95 | 513 ms | 100 (5 × 20) |
| `Origami-256` | 验签 | 1.25 G | 464 ms | 2.15 | 461 ms | 100 (5 × 20) |
| `Origami-384` | 密钥生成 | 291.60 M | 108 ms | 9.24 | 107 ms | 100 (5 × 20) |
| `Origami-384` | 签名 | 12.12 G | 4.5 s | 0.222 | 4.5 s | 100 (5 × 20)；重试 10 次失败的签名尝试 |
| `Origami-384` | 验签 | 5.82 G | 2.16 s | 0.463 | 2.13 s | 100 (5 × 20) |
| `Origami-512` | 密钥生成 | 469.27 M | 174 ms | 5.74 | 174 ms | 100 (5 × 20) |
| `Origami-512` | 签名 | 11.43 G | 4.24 s | 0.236 | 4.24 s | 90 (5 × 18) |
| `Origami-512` | 验签 | 10.54 G | 3.91 s | 0.256 | 3.89 s | 95 (5 × 19) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Origami-128` | 密钥生成 | 37016 | 1432 KiB | 1516 KiB |
| `Origami-128` | 签名 | 37016 | 3456 KiB | 3532 KiB |
| `Origami-128` | 验签 | 37016 | 1456 KiB | 1524 KiB |
| `Origami-256` | 密钥生成 | 37040 | 1444 KiB | 1616 KiB |
| `Origami-256` | 签名 | 37040 | 1548 KiB | 1644 KiB |
| `Origami-256` | 验签 | 37040 | 1576 KiB | 1640 KiB |
| `Origami-384` | 密钥生成 | 37176 | 1456 KiB | 1700 KiB |
| `Origami-384` | 签名 | 37176 | 3528 KiB | 3640 KiB |
| `Origami-384` | 验签 | 37176 | 1680 KiB | 1744 KiB |
| `Origami-512` | 密钥生成 | 37400 | 1464 KiB | 1752 KiB |
| `Origami-512` | 签名 | 37400 | 3616 KiB | 3740 KiB |
| `Origami-512` | 验签 | 37400 | 3668 KiB | 3732 KiB |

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
| `Origami-128` | 密钥生成 | 97% | 0.2% | drng 1, pseudoXOF 349 |
| `Origami-128` | 签名 | 86% | 0.0% | drng 1, pseudoXOF 452, pseudohash 1 |
| `Origami-128` | 验签 | 88% | 0.0% | pseudoXOF 304, pseudohash 1 |
| `Origami-256` | 密钥生成 | 99% | 0.0% | drng 1, pseudoXOF 1.67e+03 |
| `Origami-256` | 签名 | 85% | 0.0% | drng 1, pseudoXOF 4.78e+03, pseudohash 1 |
| `Origami-256` | 验签 | 87% | 0.0% | pseudoXOF 3.86e+03, pseudohash 1 |
| `Origami-384` | 密钥生成 | 100% | 0.0% | drng 1, pseudoXOF 3.11e+03 |
| `Origami-384` | 签名 | 85% | 0.0% | drng 1.33, pseudoXOF 6.69e+04, pseudohash 1.33 |
| `Origami-384` | 验签 | 86% | 0.0% | pseudoXOF 1.56e+04, pseudohash 1 |
| `Origami-512` | 密钥生成 | 100% | 0.0% | drng 1, pseudoXOF 4e+03 |
| `Origami-512` | 签名 | 84% | 0.0% | drng 1, pseudoXOF 2.94e+04, pseudohash 1 |
| `Origami-512` | 验签 | 86% | 0.0% | pseudoXOF 2.77e+04, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Origami-128` | KAT 日志（sha256 `6ba57e0847541400…`） | `kat/sign-18/Origami-128.log` |
| `Origami-128` | 密钥生成计时 | `records/sign-18/Origami-128__keygen.json` |
| `Origami-128` | 签名计时 | `records/sign-18/Origami-128__sign.json` |
| `Origami-128` | 验签计时 | `records/sign-18/Origami-128__verify.json` |
| `Origami-128` | 密钥生成哈希剖析 | `profile/sign-18/Origami-128__keygen.json` |
| `Origami-128` | 签名哈希剖析 | `profile/sign-18/Origami-128__sign.json` |
| `Origami-128` | 验签哈希剖析 | `profile/sign-18/Origami-128__verify.json` |
| `Origami-256` | KAT 日志（sha256 `d700ce0ab237b67c…`） | `kat/sign-18/Origami-256.log` |
| `Origami-256` | 密钥生成计时 | `records/sign-18/Origami-256__keygen.json` |
| `Origami-256` | 签名计时 | `records/sign-18/Origami-256__sign.json` |
| `Origami-256` | 验签计时 | `records/sign-18/Origami-256__verify.json` |
| `Origami-256` | 密钥生成哈希剖析 | `profile/sign-18/Origami-256__keygen.json` |
| `Origami-256` | 签名哈希剖析 | `profile/sign-18/Origami-256__sign.json` |
| `Origami-256` | 验签哈希剖析 | `profile/sign-18/Origami-256__verify.json` |
| `Origami-384` | KAT 日志（sha256 `8a2fdf6828cf60d5…`） | `kat/sign-18/Origami-384.log` |
| `Origami-384` | 密钥生成计时 | `records/sign-18/Origami-384__keygen.json` |
| `Origami-384` | 签名计时 | `records/sign-18/Origami-384__sign.json` |
| `Origami-384` | 验签计时 | `records/sign-18/Origami-384__verify.json` |
| `Origami-384` | 密钥生成哈希剖析 | `profile/sign-18/Origami-384__keygen.json` |
| `Origami-384` | 签名哈希剖析 | `profile/sign-18/Origami-384__sign.json` |
| `Origami-384` | 验签哈希剖析 | `profile/sign-18/Origami-384__verify.json` |
| `Origami-512` | KAT 日志（sha256 `8b741e0ce4742c54…`） | `kat/sign-18/Origami-512.log` |
| `Origami-512` | 密钥生成计时 | `records/sign-18/Origami-512__keygen.json` |
| `Origami-512` | 签名计时 | `records/sign-18/Origami-512__sign.json` |
| `Origami-512` | 验签计时 | `records/sign-18/Origami-512__verify.json` |
| `Origami-512` | 密钥生成哈希剖析 | `profile/sign-18/Origami-512__keygen.json` |
| `Origami-512` | 签名哈希剖析 | `profile/sign-18/Origami-512__sign.json` |
| `Origami-512` | 验签哈希剖析 | `profile/sign-18/Origami-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
