# sign-23 Shuttle：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-23` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561096101515264.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Shuttle
- 测量的实现版本：参考实现
- 参数集：`SHUTTLE-128`, `SHUTTLE-256`, `SHUTTLE-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-23/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `SHUTTLE-128` | 指南配置 | 通过 |
| `SHUTTLE-256` | 指南配置 | 通过 |
| `SHUTTLE-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `SHUTTLE-128` | 密钥生成 | 8.65 M | 4.13 ms | 242 | 4.13 ms | 3045 (5 × 609) |
| `SHUTTLE-128` | 签名 | 4.51 M | 2.15 ms | 465 | 2.15 ms | 2345 (5 × 469) |
| `SHUTTLE-128` | 验签 | 1.11 M | 532 µs | 1.88e+03 | 532 µs | 9195 (5 × 1839) |
| `SHUTTLE-256` | 密钥生成 | 9.11 M | 4.35 ms | 230 | 4.35 ms | 765 (5 × 153) |
| `SHUTTLE-256` | 签名 | 7.15 M | 3.42 ms | 293 | 3.42 ms | 1465 (5 × 293) |
| `SHUTTLE-256` | 验签 | 1.51 M | 723 µs | 1.38e+03 | 723 µs | 6740 (5 × 1348) |
| `SHUTTLE-512` | 密钥生成 | 20.92 M | 10 ms | 100 | 9.99 ms | 1185 (5 × 237) |
| `SHUTTLE-512` | 签名 | 14.60 M | 6.99 ms | 143 | 6.99 ms | 715 (5 × 143) |
| `SHUTTLE-512` | 验签 | 2.83 M | 1.35 ms | 741 | 1.35 ms | 3635 (5 × 727) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `SHUTTLE-128` | 密钥生成 | 82449 | 1704 KiB | 1868 KiB |
| `SHUTTLE-128` | 签名 | 82449 | 1760 KiB | 1936 KiB |
| `SHUTTLE-128` | 验签 | 82449 | 1856 KiB | 1940 KiB |
| `SHUTTLE-256` | 密钥生成 | 85213 | 1644 KiB | 1836 KiB |
| `SHUTTLE-256` | 签名 | 85213 | 1788 KiB | 1980 KiB |
| `SHUTTLE-256` | 验签 | 85213 | 1900 KiB | 2024 KiB |
| `SHUTTLE-512` | 密钥生成 | 86253 | 1732 KiB | 1956 KiB |
| `SHUTTLE-512` | 签名 | 86253 | 1856 KiB | 2168 KiB |
| `SHUTTLE-512` | 验签 | 86253 | 2068 KiB | 2156 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `SHUTTLE-128` | 1264 | 2288 | 1183 |
| `SHUTTLE-256` | 1952 | 3680 | 2417 |
| `SHUTTLE-512` | 3648 | 7104 | 5001 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；将 ICCS SM3 DRBG（init/get_random_number）用作 XOF；优化版使用 AVX2/AVX-512 SM3 DRBG。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `SHUTTLE-128` | 密钥生成 | 0.0% | 81% | drng 289 |
| `SHUTTLE-128` | 签名 | 0.0% | 68% | drng 90 |
| `SHUTTLE-128` | 验签 | 0.0% | 57% | drng 20 |
| `SHUTTLE-256` | 密钥生成 | 0.0% | 80% | drng 293 |
| `SHUTTLE-256` | 签名 | 0.0% | 68% | drng 135 |
| `SHUTTLE-256` | 验签 | 0.0% | 55% | drng 20 |
| `SHUTTLE-512` | 密钥生成 | 0.0% | 83% | drng 648 |
| `SHUTTLE-512` | 签名 | 0.0% | 64% | drng 230 |
| `SHUTTLE-512` | 验签 | 0.0% | 56% | drng 20 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `SHUTTLE-128` | KAT 日志（sha256 `b0dadc14b16b5c1f…`） | `kat/sign-23/SHUTTLE-128.log` |
| `SHUTTLE-128` | 密钥生成计时 | `records/sign-23/SHUTTLE-128__keygen.json` |
| `SHUTTLE-128` | 签名计时 | `records/sign-23/SHUTTLE-128__sign.json` |
| `SHUTTLE-128` | 验签计时 | `records/sign-23/SHUTTLE-128__verify.json` |
| `SHUTTLE-128` | 密钥生成哈希剖析 | `profile/sign-23/SHUTTLE-128__keygen.json` |
| `SHUTTLE-128` | 签名哈希剖析 | `profile/sign-23/SHUTTLE-128__sign.json` |
| `SHUTTLE-128` | 验签哈希剖析 | `profile/sign-23/SHUTTLE-128__verify.json` |
| `SHUTTLE-256` | KAT 日志（sha256 `e23c9ac1263bb8a4…`） | `kat/sign-23/SHUTTLE-256.log` |
| `SHUTTLE-256` | 密钥生成计时 | `records/sign-23/SHUTTLE-256__keygen.json` |
| `SHUTTLE-256` | 签名计时 | `records/sign-23/SHUTTLE-256__sign.json` |
| `SHUTTLE-256` | 验签计时 | `records/sign-23/SHUTTLE-256__verify.json` |
| `SHUTTLE-256` | 密钥生成哈希剖析 | `profile/sign-23/SHUTTLE-256__keygen.json` |
| `SHUTTLE-256` | 签名哈希剖析 | `profile/sign-23/SHUTTLE-256__sign.json` |
| `SHUTTLE-256` | 验签哈希剖析 | `profile/sign-23/SHUTTLE-256__verify.json` |
| `SHUTTLE-512` | KAT 日志（sha256 `5481f4e153835c12…`） | `kat/sign-23/SHUTTLE-512.log` |
| `SHUTTLE-512` | 密钥生成计时 | `records/sign-23/SHUTTLE-512__keygen.json` |
| `SHUTTLE-512` | 签名计时 | `records/sign-23/SHUTTLE-512__sign.json` |
| `SHUTTLE-512` | 验签计时 | `records/sign-23/SHUTTLE-512__verify.json` |
| `SHUTTLE-512` | 密钥生成哈希剖析 | `profile/sign-23/SHUTTLE-512__keygen.json` |
| `SHUTTLE-512` | 签名哈希剖析 | `profile/sign-23/SHUTTLE-512__sign.json` |
| `SHUTTLE-512` | 验签哈希剖析 | `profile/sign-23/SHUTTLE-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
