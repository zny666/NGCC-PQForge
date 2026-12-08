# sign-16 Octarine：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-16` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561078258946048.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Octarine
- 测量的实现版本：参考实现
- 参数集：`Octarine-128`, `Octarine-256`, `Octarine-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-16/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Octarine-128` | 指南配置 | 通过 |
| `Octarine-256` | 指南配置 | 通过 |
| `Octarine-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Octarine-128` | 密钥生成 | 767.9 k | 367 µs | 2.73e+03 | 367 µs | 12610 (5 × 2522) |
| `Octarine-128` | 签名 | 2.09 M | 999 µs | 1e+03 | 999 µs | 3190 (5 × 638) |
| `Octarine-128` | 验签 | 879.7 k | 420 µs | 2.38e+03 | 420 µs | 11670 (5 × 2334) |
| `Octarine-256` | 密钥生成 | 1.48 M | 705 µs | 1.42e+03 | 705 µs | 6675 (5 × 1335) |
| `Octarine-256` | 签名 | 4.58 M | 2.19 ms | 457 | 2.19 ms | 3985 (5 × 797) |
| `Octarine-256` | 验签 | 1.71 M | 817 µs | 1.22e+03 | 817 µs | 6040 (5 × 1208) |
| `Octarine-512` | 密钥生成 | 3.79 M | 1.81 ms | 553 | 1.81 ms | 2640 (5 × 528) |
| `Octarine-512` | 签名 | 17.20 M | 8.22 ms | 122 | 8.21 ms | 1545 (5 × 309) |
| `Octarine-512` | 验签 | 4.35 M | 2.08 ms | 481 | 2.08 ms | 2395 (5 × 479) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Octarine-128` | 密钥生成 | 54217 | 1740 KiB | 1848 KiB |
| `Octarine-128` | 签名 | 54217 | 1784 KiB | 1876 KiB |
| `Octarine-128` | 验签 | 54217 | 1812 KiB | 1880 KiB |
| `Octarine-256` | 密钥生成 | 56113 | 1748 KiB | 1908 KiB |
| `Octarine-256` | 签名 | 56113 | 1832 KiB | 1956 KiB |
| `Octarine-256` | 验签 | 56113 | 1852 KiB | 1960 KiB |
| `Octarine-512` | 密钥生成 | 56249 | 1756 KiB | 2012 KiB |
| `Octarine-512` | 签名 | 56249 | 1956 KiB | 2120 KiB |
| `Octarine-512` | 验签 | 56249 | 2052 KiB | 2144 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Octarine-128` | 1344 | 2432 | 2564 |
| `Octarine-256` | 2368 | 4608 | 5449 |
| `Octarine-512` | 5184 | 11776 | 14713 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Octarine-128` | 密钥生成 | 60% | 0.8% | drng 1, pseudoXOF 7 |
| `Octarine-128` | 签名 | 52% | 0.3% | drng 1, pseudoXOF 21.2 |
| `Octarine-128` | 验签 | 51% | 0.0% | pseudoXOF 9 |
| `Octarine-256` | 密钥生成 | 57% | 0.4% | drng 1, pseudoXOF 12 |
| `Octarine-256` | 签名 | 53% | 0.1% | drng 1, pseudoXOF 37.1 |
| `Octarine-256` | 验签 | 50% | 0.0% | pseudoXOF 13 |
| `Octarine-512` | 密钥生成 | 53% | 0.2% | drng 1, pseudoXOF 27 |
| `Octarine-512` | 签名 | 55% | 0.0% | drng 1, pseudoXOF 115 |
| `Octarine-512` | 验签 | 47% | 0.0% | pseudoXOF 26 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Octarine-128` | KAT 日志（sha256 `eb1ad326a3768e2d…`） | `kat/sign-16/Octarine-128.log` |
| `Octarine-128` | 密钥生成计时 | `records/sign-16/Octarine-128__keygen.json` |
| `Octarine-128` | 签名计时 | `records/sign-16/Octarine-128__sign.json` |
| `Octarine-128` | 验签计时 | `records/sign-16/Octarine-128__verify.json` |
| `Octarine-128` | 密钥生成哈希剖析 | `profile/sign-16/Octarine-128__keygen.json` |
| `Octarine-128` | 签名哈希剖析 | `profile/sign-16/Octarine-128__sign.json` |
| `Octarine-128` | 验签哈希剖析 | `profile/sign-16/Octarine-128__verify.json` |
| `Octarine-256` | KAT 日志（sha256 `908f9d4dd5d4b62b…`） | `kat/sign-16/Octarine-256.log` |
| `Octarine-256` | 密钥生成计时 | `records/sign-16/Octarine-256__keygen.json` |
| `Octarine-256` | 签名计时 | `records/sign-16/Octarine-256__sign.json` |
| `Octarine-256` | 验签计时 | `records/sign-16/Octarine-256__verify.json` |
| `Octarine-256` | 密钥生成哈希剖析 | `profile/sign-16/Octarine-256__keygen.json` |
| `Octarine-256` | 签名哈希剖析 | `profile/sign-16/Octarine-256__sign.json` |
| `Octarine-256` | 验签哈希剖析 | `profile/sign-16/Octarine-256__verify.json` |
| `Octarine-512` | KAT 日志（sha256 `ad0d23d697962d09…`） | `kat/sign-16/Octarine-512.log` |
| `Octarine-512` | 密钥生成计时 | `records/sign-16/Octarine-512__keygen.json` |
| `Octarine-512` | 签名计时 | `records/sign-16/Octarine-512__sign.json` |
| `Octarine-512` | 验签计时 | `records/sign-16/Octarine-512__verify.json` |
| `Octarine-512` | 密钥生成哈希剖析 | `profile/sign-16/Octarine-512__keygen.json` |
| `Octarine-512` | 签名哈希剖析 | `profile/sign-16/Octarine-512__sign.json` |
| `Octarine-512` | 验签哈希剖析 | `profile/sign-16/Octarine-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
