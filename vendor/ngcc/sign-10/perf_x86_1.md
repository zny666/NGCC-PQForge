# sign-10 Facto-DSA：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-10` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077457833984.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Facto-DSA
- 测量的实现版本：参考实现
- 参数集：`Facto-DSA-128`, `Facto-DSA-256`, `Facto-DSA-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-10/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Facto-DSA-128` | 指南配置 | 通过 |
| `Facto-DSA-256` | 指南配置 | 通过 |
| `Facto-DSA-512` | 测试框架默认配置 | 无 KAT [1] |

[1] 无 KAT：提交包没有 Facto-DSA-512 的 KAT 文件，因此无法对照提交向量检查其输出；其余 Facto-DSA 实例通过。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Facto-DSA-128` | 密钥生成 | 7.34 M | 3.52 ms | 284 | 3.52 ms | 1355 (5 × 271) |
| `Facto-DSA-128` | 签名 | 2.10 M | 1 ms | 996 | 1 ms | 2595 (5 × 519) |
| `Facto-DSA-128` | 验签 | 983.9 k | 470 µs | 2.13e+03 | 470 µs | 10495 (5 × 2099) |
| `Facto-DSA-256` | 密钥生成 | 107.58 M | 51.4 ms | 19.4 | 51.3 ms | 100 (5 × 20) |
| `Facto-DSA-256` | 签名 | 11.72 M | 5.6 ms | 179 | 5.6 ms | 1260 (5 × 252) |
| `Facto-DSA-256` | 验签 | 11.19 M | 5.34 ms | 187 | 5.34 ms | 935 (5 × 187) |
| `Facto-DSA-512` | 密钥生成 | 2.24 G | 1.08 s | 0.928 | 1.08 s | 100 (5 × 20) |
| `Facto-DSA-512` | 签名 | 124.35 M | 59.5 ms | 16.8 | 59.4 ms | 900 (5 × 180) |
| `Facto-DSA-512` | 验签 | 140.34 M | 67.1 ms | 14.9 | 67.1 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Facto-DSA-128` | 密钥生成 | 43449 | 1764 KiB | 1916 KiB |
| `Facto-DSA-128` | 签名 | 43449 | 1844 KiB | 1912 KiB |
| `Facto-DSA-128` | 验签 | 43449 | 1844 KiB | 1908 KiB |
| `Facto-DSA-256` | 密钥生成 | 44533 | 1712 KiB | 2860 KiB |
| `Facto-DSA-256` | 签名 | 44533 | 2304 KiB | 2564 KiB |
| `Facto-DSA-256` | 验签 | 44533 | 2328 KiB | 2572 KiB |
| `Facto-DSA-512` | 密钥生成 | – | 1772 KiB | 13848 KiB |
| `Facto-DSA-512` | 签名 | – | 7488 KiB | 13540 KiB |
| `Facto-DSA-512` | 验签 | – | 7576 KiB | 13476 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Facto-DSA-128` | 40040 | 3094 | 40 |
| `Facto-DSA-256` | 456960 | 11662 | 68 |
| `Facto-DSA-512` | 5674240 | 61922 | 128 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Facto-DSA-128` | 密钥生成 | 11% | 2.6% | drng 1, sm3hash 1 |
| `Facto-DSA-128` | 签名 | 0.5% | 9.0% | drng 1, pseudoXOF 1 |
| `Facto-DSA-128` | 验签 | 87% | 0.0% | pseudoXOF 1, sm3hash 1 |
| `Facto-DSA-256` | 密钥生成 | 9.2% | 0.5% | drng 3, sm3hash 1 |
| `Facto-DSA-256` | 签名 | 0.1% | 1.6% | drng 1, pseudoXOF 1 |
| `Facto-DSA-256` | 验签 | 87% | 0.0% | pseudoXOF 1, sm3hash 1 |
| `Facto-DSA-512` | 密钥生成 | 5.5% | 0.1% | drng 16, sm3hash 1 |
| `Facto-DSA-512` | 签名 | 0.0% | 0.2% | drng 1, pseudoXOF 1 |
| `Facto-DSA-512` | 验签 | 88% | 0.0% | pseudoXOF 1, sm3hash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Facto-DSA-128` | KAT 日志（sha256 `8885ba74036818dd…`） | `kat/sign-10/Facto-DSA-128.log` |
| `Facto-DSA-128` | 密钥生成计时 | `records/sign-10/Facto-DSA-128__keygen.json` |
| `Facto-DSA-128` | 签名计时 | `records/sign-10/Facto-DSA-128__sign.json` |
| `Facto-DSA-128` | 验签计时 | `records/sign-10/Facto-DSA-128__verify.json` |
| `Facto-DSA-128` | 密钥生成哈希剖析 | `profile/sign-10/Facto-DSA-128__keygen.json` |
| `Facto-DSA-128` | 签名哈希剖析 | `profile/sign-10/Facto-DSA-128__sign.json` |
| `Facto-DSA-128` | 验签哈希剖析 | `profile/sign-10/Facto-DSA-128__verify.json` |
| `Facto-DSA-256` | KAT 日志（sha256 `b26cf631cc16129a…`） | `kat/sign-10/Facto-DSA-256.log` |
| `Facto-DSA-256` | 密钥生成计时 | `records/sign-10/Facto-DSA-256__keygen.json` |
| `Facto-DSA-256` | 签名计时 | `records/sign-10/Facto-DSA-256__sign.json` |
| `Facto-DSA-256` | 验签计时 | `records/sign-10/Facto-DSA-256__verify.json` |
| `Facto-DSA-256` | 密钥生成哈希剖析 | `profile/sign-10/Facto-DSA-256__keygen.json` |
| `Facto-DSA-256` | 签名哈希剖析 | `profile/sign-10/Facto-DSA-256__sign.json` |
| `Facto-DSA-256` | 验签哈希剖析 | `profile/sign-10/Facto-DSA-256__verify.json` |
| `Facto-DSA-512` | KAT 日志（sha256 `46d8a75c2710998c…`） | `kat/sign-10/Facto-DSA-512.log` |
| `Facto-DSA-512` | 密钥生成计时 | `records/sign-10/Facto-DSA-512__keygen.json` |
| `Facto-DSA-512` | 签名计时 | `records/sign-10/Facto-DSA-512__sign.json` |
| `Facto-DSA-512` | 验签计时 | `records/sign-10/Facto-DSA-512__verify.json` |
| `Facto-DSA-512` | 密钥生成哈希剖析 | `profile/sign-10/Facto-DSA-512__keygen.json` |
| `Facto-DSA-512` | 签名哈希剖析 | `profile/sign-10/Facto-DSA-512__sign.json` |
| `Facto-DSA-512` | 验签哈希剖析 | `profile/sign-10/Facto-DSA-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
