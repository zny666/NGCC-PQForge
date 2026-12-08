# sign-24 Sigurd：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-24` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561096235732992.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Sigurd
- 测量的实现版本：参考实现
- 参数集：`Sigurd-128`, `Sigurd-256`, `Sigurd-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-24/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Sigurd-128` | 指南配置 | 通过 |
| `Sigurd-256` | 指南配置 | 通过 |
| `Sigurd-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Sigurd-128` | 密钥生成 | 21.21 M | 10.2 ms | 98.3 | 10.2 ms | 300 (5 × 60) |
| `Sigurd-128` | 签名 | 37.45 M | 18 ms | 55.4 | 18 ms | 280 (5 × 56) |
| `Sigurd-128` | 验签 | 15.26 M | 7.29 ms | 137 | 7.29 ms | 550 (5 × 110) |
| `Sigurd-256` | 密钥生成 | 113.63 M | 54.4 ms | 18.4 | 54.4 ms | 100 (5 × 20) |
| `Sigurd-256` | 签名 | 325.62 M | 156 ms | 6.42 | 156 ms | 100 (5 × 20) |
| `Sigurd-256` | 验签 | 110.82 M | 53.3 ms | 18.8 | 53.3 ms | 100 (5 × 20) |
| `Sigurd-512` | 密钥生成 | 564.66 M | 271 ms | 3.69 | 270 ms | 100 (5 × 20) |
| `Sigurd-512` | 签名 | 2.97 G | 1.43 s | 0.702 | 1.43 s | 100 (5 × 20) |
| `Sigurd-512` | 验签 | 931.31 M | 462 ms | 2.17 | 462 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Sigurd-128` | 密钥生成 | 777857 | 1776 KiB | 2944 KiB |
| `Sigurd-128` | 签名 | 777857 | 2692 KiB | 3252 KiB |
| `Sigurd-128` | 验签 | 777857 | 2888 KiB | 9052 KiB |
| `Sigurd-256` | 密钥生成 | 845041 | 1728 KiB | 4672 KiB |
| `Sigurd-256` | 签名 | 845041 | 2724 KiB | 6404 KiB |
| `Sigurd-256` | 验签 | 845041 | 4772 KiB | 30700 KiB |
| `Sigurd-512` | 密钥生成 | 1771257 | 1720 KiB | 15376 KiB |
| `Sigurd-512` | 签名 | 1771257 | 2840 KiB | 29580 KiB |
| `Sigurd-512` | 验签 | 1771257 | 16580 KiB | 129688 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Sigurd-128` | 112 | 80 | 25108 ≈ 标称值 |
| `Sigurd-256` | 212 | 128 | 74756 ≈ 标称值 |
| `Sigurd-512` | 435 | 256 | 282692 ≈ 标称值 |

提交的签名 API 报告缓冲区容量，而非固定传输长度；上述标称值是规范中的代表性尺寸，实际签名长度可变。

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Sigurd-128` | 密钥生成 | 21% | 0.1% | drng 2, pseudoXOF 2 |
| `Sigurd-128` | 签名 | 31% | 1.4% | drng 2, pseudoXOF 7, sm3hash 3.15e+03 |
| `Sigurd-128` | 验签 | 43% | 0.0% | pseudoXOF 6, sm3hash 743 |
| `Sigurd-256` | 密钥生成 | 32% | 0.0% | drng 2, pseudoXOF 2 |
| `Sigurd-256` | 签名 | 57% | 0.4% | drng 2, pseudoXOF 7, pseudohash 1.04e+04 |
| `Sigurd-256` | 验签 | 49% | 0.0% | pseudoXOF 6, pseudohash 1.05e+03 |
| `Sigurd-512` | 密钥生成 | 40% | 0.0% | drng 2, pseudoXOF 2 |
| `Sigurd-512` | 签名 | 62% | 0.2% | drng 2, pseudoXOF 7, pseudohash 3.97e+04 |
| `Sigurd-512` | 验签 | 34% | 0.0% | pseudoXOF 6, pseudohash 1.96e+03 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Sigurd-128` | KAT 日志（sha256 `4f7d471565795e18…`） | `kat/sign-24/Sigurd-128.log` |
| `Sigurd-128` | 密钥生成计时 | `records/sign-24/Sigurd-128__keygen.json` |
| `Sigurd-128` | 签名计时 | `records/sign-24/Sigurd-128__sign.json` |
| `Sigurd-128` | 验签计时 | `records/sign-24/Sigurd-128__verify.json` |
| `Sigurd-128` | 密钥生成哈希剖析 | `profile/sign-24/Sigurd-128__keygen.json` |
| `Sigurd-128` | 签名哈希剖析 | `profile/sign-24/Sigurd-128__sign.json` |
| `Sigurd-128` | 验签哈希剖析 | `profile/sign-24/Sigurd-128__verify.json` |
| `Sigurd-256` | KAT 日志（sha256 `77a1dbae1634047b…`） | `kat/sign-24/Sigurd-256.log` |
| `Sigurd-256` | 密钥生成计时 | `records/sign-24/Sigurd-256__keygen.json` |
| `Sigurd-256` | 签名计时 | `records/sign-24/Sigurd-256__sign.json` |
| `Sigurd-256` | 验签计时 | `records/sign-24/Sigurd-256__verify.json` |
| `Sigurd-256` | 密钥生成哈希剖析 | `profile/sign-24/Sigurd-256__keygen.json` |
| `Sigurd-256` | 签名哈希剖析 | `profile/sign-24/Sigurd-256__sign.json` |
| `Sigurd-256` | 验签哈希剖析 | `profile/sign-24/Sigurd-256__verify.json` |
| `Sigurd-512` | KAT 日志（sha256 `f41196b4557885ce…`） | `kat/sign-24/Sigurd-512.log` |
| `Sigurd-512` | 密钥生成计时 | `records/sign-24/Sigurd-512__keygen.json` |
| `Sigurd-512` | 签名计时 | `records/sign-24/Sigurd-512__sign.json` |
| `Sigurd-512` | 验签计时 | `records/sign-24/Sigurd-512__verify.json` |
| `Sigurd-512` | 密钥生成哈希剖析 | `profile/sign-24/Sigurd-512__keygen.json` |
| `Sigurd-512` | 签名哈希剖析 | `profile/sign-24/Sigurd-512__sign.json` |
| `Sigurd-512` | 验签哈希剖析 | `profile/sign-24/Sigurd-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
