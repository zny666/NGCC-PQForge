# sign-29 Tins：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-29` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561105320595456.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Tins
- 测量的实现版本：参考实现
- 参数集：`Tins128`, `Tins256`, `Tins512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-29/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Tins128` | 测试框架默认配置 | 密码功能失败 [1] |
| `Tins256` | 指南配置 | 通过 |
| `Tins512` | 指南配置 | 通过 |

[1] 密码功能失败：Tins128 验证器用重新计算的哈希覆盖从签名解析的 h_piop，再将其与未初始化的栈缓冲区比较（src/Tins128/SIG_TINS128.c:414-439；Tins256/Tins512 正确），因此结果取决于栈残留内容，本构建拒绝合法签名（sign-29/pseudocode.md，差异 1）。密钥生成与签名正常计时；验签也计时，但每次调用都拒绝合法签名（计为 verify_rejections），因此测量的是有缺陷的验证器。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Tins128` | 密钥生成 | 1.71 M | 818 µs | 1.22e+03 | 818 µs | 5850 (5 × 1170) |
| `Tins128` | 签名 | 1.35 G | 643 ms | 1.55 | 643 ms | 100 (5 × 20) |
| `Tins128` | 验签 | 1.25 G | 596 ms | 1.68 | 596 ms | 100 (5 × 20) |
| `Tins256` | 密钥生成 | 9.67 M | 4.62 ms | 216 | 4.62 ms | 1065 (5 × 213) |
| `Tins256` | 签名 | 4.77 G | 2.29 s | 0.437 | 2.28 s | 100 (5 × 20) |
| `Tins256` | 验签 | 4.64 G | 2.23 s | 0.449 | 2.23 s | 100 (5 × 20) |
| `Tins512` | 密钥生成 | 62.90 M | 30 ms | 33.3 | 30 ms | 170 (5 × 34) |
| `Tins512` | 签名 | 20.33 G | 9.77 s | 0.102 | 9.77 s | 90 (5 × 18) |
| `Tins512` | 验签 | 20.14 G | 9.67 s | 0.103 | 9.67 s | 90 (5 × 18) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Tins128` | 密钥生成 | – | 1732 KiB | 1816 KiB |
| `Tins128` | 签名 | – | 1744 KiB | 15116 KiB |
| `Tins128` | 验签 | – | 3280 KiB | 14760 KiB |
| `Tins256` | 密钥生成 | 44889 | 1720 KiB | 1884 KiB |
| `Tins256` | 签名 | 44889 | 1808 KiB | 45280 KiB |
| `Tins256` | 验签 | 44889 | 14152 KiB | 45056 KiB |
| `Tins512` | 密钥生成 | 49081 | 1720 KiB | 2160 KiB |
| `Tins512` | 签名 | 49081 | 2080 KiB | 213952 KiB |
| `Tins512` | 验签 | 49081 | 26316 KiB | 136500 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Tins128` | 51 | 32 | 3284（最大值） |
| `Tins256` | 98 | 64 | 13012（最大值） |
| `Tins512` | 195 | 128 | 51187（最大值） |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Tins128` | 密钥生成 | 0.0% | 28% | drng 6 |
| `Tins128` | 签名 | 20% | 24% | drng 5.25e+04, pseudoXOF 9.83e+04, sm3hash 4.92e+04 |
| `Tins128` | 验签 | 20% | 24% | drng 4.91e+04, pseudoXOF 9.8e+04, sm3hash 4.91e+04 |
| `Tins256` | 密钥生成 | 0.0% | 17% | drng 6 |
| `Tins256` | 签名 | 37% | 16% | drng 1.08e+05, pseudoXOF 1.97e+05, pseudohash 9.83e+04 |
| `Tins256` | 验签 | 39% | 16% | drng 9.83e+04, pseudoXOF 1.96e+05, pseudohash 9.83e+04 |
| `Tins512` | 密钥生成 | 0.0% | 10% | drng 6 |
| `Tins512` | 签名 | 54% | 10% | drng 1.93e+05, pseudoXOF 3.85e+05, pseudohash 1.93e+05 |
| `Tins512` | 验签 | 55% | 10% | drng 1.92e+05, pseudoXOF 3.84e+05, pseudohash 1.92e+05 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Tins128` | KAT 日志（sha256 `5b3e2d11ab37b331…`） | `kat/sign-29/Tins128.log` |
| `Tins128` | 密钥生成计时 | `records/sign-29/Tins128__keygen.json` |
| `Tins128` | 签名计时 | `records/sign-29/Tins128__sign.json` |
| `Tins128` | 验签计时 | `records/sign-29/Tins128__verify.json` |
| `Tins128` | 密钥生成哈希剖析 | `profile/sign-29/Tins128__keygen.json` |
| `Tins128` | 签名哈希剖析 | `profile/sign-29/Tins128__sign.json` |
| `Tins128` | 验签哈希剖析 | `profile/sign-29/Tins128__verify.json` |
| `Tins256` | KAT 日志（sha256 `c1d0be4cb3c51276…`） | `kat/sign-29/Tins256.log` |
| `Tins256` | 密钥生成计时 | `records/sign-29/Tins256__keygen.json` |
| `Tins256` | 签名计时 | `records/sign-29/Tins256__sign.json` |
| `Tins256` | 验签计时 | `records/sign-29/Tins256__verify.json` |
| `Tins256` | 密钥生成哈希剖析 | `profile/sign-29/Tins256__keygen.json` |
| `Tins256` | 签名哈希剖析 | `profile/sign-29/Tins256__sign.json` |
| `Tins256` | 验签哈希剖析 | `profile/sign-29/Tins256__verify.json` |
| `Tins512` | KAT 日志（sha256 `f4dca575f7eb4faa…`） | `kat/sign-29/Tins512.log` |
| `Tins512` | 密钥生成计时 | `records/sign-29/Tins512__keygen.json` |
| `Tins512` | 签名计时 | `records/sign-29/Tins512__sign.json` |
| `Tins512` | 验签计时 | `records/sign-29/Tins512__verify.json` |
| `Tins512` | 密钥生成哈希剖析 | `profile/sign-29/Tins512__keygen.json` |
| `Tins512` | 签名哈希剖析 | `profile/sign-29/Tins512__sign.json` |
| `Tins512` | 验签哈希剖析 | `profile/sign-29/Tins512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
