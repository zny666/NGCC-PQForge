# sign-17 OPS Digital Signature Algorithm：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-17` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561086848880640.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：OPS Digital Signature Algorithm
- 测量的实现版本：参考实现
- 参数集：`OPSsig-128`, `OPSsig-256`, `OPSsig-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-17/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `OPSsig-128` | 指南配置 | 通过 |
| `OPSsig-256` | 指南配置 | 通过 |
| `OPSsig-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `OPSsig-128` | 密钥生成 | 2.31 M | 1.1 ms | 906 | 1.1 ms | 4460 (5 × 892) |
| `OPSsig-128` | 签名 | 2.63 M | 1.26 ms | 793 | 1.26 ms | 3165 (5 × 633) |
| `OPSsig-128` | 验签 | 2.16 M | 1.03 ms | 969 | 1.03 ms | 4800 (5 × 960) |
| `OPSsig-256` | 密钥生成 | 3.90 M | 1.86 ms | 537 | 1.86 ms | 2600 (5 × 520) |
| `OPSsig-256` | 签名 | 5.14 M | 2.46 ms | 406 | 2.46 ms | 2525 (5 × 505) |
| `OPSsig-256` | 验签 | 3.64 M | 1.74 ms | 575 | 1.74 ms | 2845 (5 × 569) |
| `OPSsig-512` | 密钥生成 | 7.56 M | 3.61 ms | 277 | 3.61 ms | 1370 (5 × 274) |
| `OPSsig-512` | 签名 | 10.68 M | 5.11 ms | 196 | 5.11 ms | 1240 (5 × 248) |
| `OPSsig-512` | 验签 | 7.14 M | 3.41 ms | 293 | 3.41 ms | 1445 (5 × 289) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `OPSsig-128` | 密钥生成 | 38121 | 1720 KiB | 1880 KiB |
| `OPSsig-128` | 签名 | 38121 | 1756 KiB | 1868 KiB |
| `OPSsig-128` | 验签 | 38121 | 1816 KiB | 1912 KiB |
| `OPSsig-256` | 密钥生成 | 39145 | 1728 KiB | 1888 KiB |
| `OPSsig-256` | 签名 | 39145 | 1804 KiB | 1964 KiB |
| `OPSsig-256` | 验签 | 39145 | 1856 KiB | 1956 KiB |
| `OPSsig-512` | 密钥生成 | 41641 | 1744 KiB | 1980 KiB |
| `OPSsig-512` | 签名 | 41641 | 1900 KiB | 2108 KiB |
| `OPSsig-512` | 验签 | 41641 | 2024 KiB | 2152 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `OPSsig-128` | 2560 | 3840 | 4349 |
| `OPSsig-256` | 3392 | 5056 | 5540 |
| `OPSsig-512` | 6720 | 9920 | 12021 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；优化版 AVX2 auxfunc.c 增加 sm3x4 / pseudoXOF_4x。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `OPSsig-128` | 密钥生成 | 91% | 0.7% | drng 2, pseudoXOF 17, pseudohash 1 |
| `OPSsig-128` | 签名 | 89% | 0.4% | drng 1, pseudoXOF 15.8, pseudohash 1, sm3hash 1.13 |
| `OPSsig-128` | 验签 | 86% | 0.0% | pseudoXOF 12, pseudohash 2, sm3hash 1 |
| `OPSsig-256` | 密钥生成 | 92% | 0.4% | drng 2, pseudoXOF 27.5, pseudohash 1 |
| `OPSsig-256` | 签名 | 88% | 0.2% | drng 1, pseudoXOF 27.7, pseudohash 2.95 |
| `OPSsig-256` | 验签 | 89% | 0.0% | pseudoXOF 18, pseudohash 3 |
| `OPSsig-512` | 密钥生成 | 92% | 0.2% | drng 2, pseudoXOF 27.1, pseudohash 1 |
| `OPSsig-512` | 签名 | 87% | 0.1% | drng 1, pseudoXOF 27.9, pseudohash 2.98 |
| `OPSsig-512` | 验签 | 89% | 0.0% | pseudoXOF 18, pseudohash 3 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `OPSsig-128` | KAT 日志（sha256 `1f09becd73a347df…`） | `kat/sign-17/OPSsig-128.log` |
| `OPSsig-128` | 密钥生成计时 | `records/sign-17/OPSsig-128__keygen.json` |
| `OPSsig-128` | 签名计时 | `records/sign-17/OPSsig-128__sign.json` |
| `OPSsig-128` | 验签计时 | `records/sign-17/OPSsig-128__verify.json` |
| `OPSsig-128` | 密钥生成哈希剖析 | `profile/sign-17/OPSsig-128__keygen.json` |
| `OPSsig-128` | 签名哈希剖析 | `profile/sign-17/OPSsig-128__sign.json` |
| `OPSsig-128` | 验签哈希剖析 | `profile/sign-17/OPSsig-128__verify.json` |
| `OPSsig-256` | KAT 日志（sha256 `87e11e7f8d4fcff8…`） | `kat/sign-17/OPSsig-256.log` |
| `OPSsig-256` | 密钥生成计时 | `records/sign-17/OPSsig-256__keygen.json` |
| `OPSsig-256` | 签名计时 | `records/sign-17/OPSsig-256__sign.json` |
| `OPSsig-256` | 验签计时 | `records/sign-17/OPSsig-256__verify.json` |
| `OPSsig-256` | 密钥生成哈希剖析 | `profile/sign-17/OPSsig-256__keygen.json` |
| `OPSsig-256` | 签名哈希剖析 | `profile/sign-17/OPSsig-256__sign.json` |
| `OPSsig-256` | 验签哈希剖析 | `profile/sign-17/OPSsig-256__verify.json` |
| `OPSsig-512` | KAT 日志（sha256 `018fcafd6513eeb6…`） | `kat/sign-17/OPSsig-512.log` |
| `OPSsig-512` | 密钥生成计时 | `records/sign-17/OPSsig-512__keygen.json` |
| `OPSsig-512` | 签名计时 | `records/sign-17/OPSsig-512__sign.json` |
| `OPSsig-512` | 验签计时 | `records/sign-17/OPSsig-512__verify.json` |
| `OPSsig-512` | 密钥生成哈希剖析 | `profile/sign-17/OPSsig-512__keygen.json` |
| `OPSsig-512` | 签名哈希剖析 | `profile/sign-17/OPSsig-512__sign.json` |
| `OPSsig-512` | 验签哈希剖析 | `profile/sign-17/OPSsig-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
