# sign-02 BIT: Bimodal Triangular distribution based lattice signatures：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-02` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561076358926336.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：BIT: Bimodal Triangular distribution based lattice signatures
- 测量的实现版本：优化实现（AVX2）、参考实现
- 参数集：`BiT-128`, `BiT-128-avx2`, `BiT-256`, `BiT-256-avx2`, `BiT-512`, `BiT-512-avx2`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-02/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `BiT-128` | 指南配置 | 通过 |
| `BiT-128-avx2` | 指南性能配置 | 通过 |
| `BiT-256` | 指南配置 | 通过 |
| `BiT-256-avx2` | 指南性能配置 | 通过 |
| `BiT-512` | 指南配置 | 通过 |
| `BiT-512-avx2` | 指南性能配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `BiT-128` | 密钥生成 | 460.7 k | 220 µs | 4.54e+03 | 220 µs | 20975 (5 × 4195) |
| `BiT-128` | 签名 | 2.25 M | 1.07 ms | 931 | 1.07 ms | 4125 (5 × 825) |
| `BiT-128` | 验签 | 443.8 k | 212 µs | 4.72e+03 | 212 µs | 22870 (5 × 4574) |
| `BiT-128-avx2` | 密钥生成 | 383.4 k | 183 µs | 5.46e+03 | 183 µs | 24345 (5 × 4869) |
| `BiT-128-avx2` | 签名 | 1.60 M | 764 µs | 1.31e+03 | 764 µs | 11880 (5 × 2376) |
| `BiT-128-avx2` | 验签 | 340.5 k | 163 µs | 6.12e+03 | 162 µs | 29505 (5 × 5901) |
| `BiT-256` | 密钥生成 | 1.24 M | 594 µs | 1.68e+03 | 594 µs | 7940 (5 × 1588) |
| `BiT-256` | 签名 | 2.71 M | 1.29 ms | 774 | 1.29 ms | 4855 (5 × 971) |
| `BiT-256` | 验签 | 1.28 M | 609 µs | 1.64e+03 | 609 µs | 7910 (5 × 1582) |
| `BiT-256-avx2` | 密钥生成 | 1.07 M | 513 µs | 1.95e+03 | 513 µs | 9070 (5 × 1814) |
| `BiT-256-avx2` | 签名 | 2.12 M | 1.02 ms | 984 | 1.02 ms | 3865 (5 × 773) |
| `BiT-256-avx2` | 验签 | 1.07 M | 511 µs | 1.96e+03 | 511 µs | 9175 (5 × 1835) |
| `BiT-512` | 密钥生成 | 3.59 M | 1.71 ms | 583 | 1.71 ms | 2815 (5 × 563) |
| `BiT-512` | 签名 | 10.97 M | 5.24 ms | 191 | 5.24 ms | 1480 (5 × 296) |
| `BiT-512` | 验签 | 3.54 M | 1.69 ms | 591 | 1.69 ms | 2900 (5 × 580) |
| `BiT-512-avx2` | 密钥生成 | 3.28 M | 1.57 ms | 637 | 1.57 ms | 2960 (5 × 592) |
| `BiT-512-avx2` | 签名 | 9.37 M | 4.48 ms | 223 | 4.48 ms | 1255 (5 × 251) |
| `BiT-512-avx2` | 验签 | 3.16 M | 1.51 ms | 663 | 1.51 ms | 3240 (5 × 648) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `BiT-128` | 密钥生成 | 54005 | 1744 KiB | 1832 KiB |
| `BiT-128` | 签名 | 54005 | 1752 KiB | 1844 KiB |
| `BiT-128` | 验签 | 54005 | 1768 KiB | 1864 KiB |
| `BiT-128-avx2` | 密钥生成 | 107801 | 1760 KiB | 1880 KiB |
| `BiT-128-avx2` | 签名 | 107801 | 1776 KiB | 1872 KiB |
| `BiT-128-avx2` | 验签 | 107801 | 1832 KiB | 1896 KiB |
| `BiT-256` | 密钥生成 | 54253 | 1740 KiB | 1896 KiB |
| `BiT-256` | 签名 | 54253 | 1780 KiB | 1976 KiB |
| `BiT-256` | 验签 | 54253 | 1892 KiB | 1976 KiB |
| `BiT-256-avx2` | 密钥生成 | 124845 | 1760 KiB | 1952 KiB |
| `BiT-256-avx2` | 签名 | 124845 | 1860 KiB | 2044 KiB |
| `BiT-256-avx2` | 验签 | 124845 | 1960 KiB | 2048 KiB |
| `BiT-512` | 密钥生成 | 61237 | 1740 KiB | 1960 KiB |
| `BiT-512` | 签名 | 61237 | 1888 KiB | 2132 KiB |
| `BiT-512` | 验签 | 61237 | 2056 KiB | 2144 KiB |
| `BiT-512-avx2` | 密钥生成 | 228521 | 1788 KiB | 2124 KiB |
| `BiT-512-avx2` | 签名 | 228521 | 2008 KiB | 2316 KiB |
| `BiT-512-avx2` | 验签 | 228521 | 2212 KiB | 2312 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `BiT-128` | 1048 | 1864 | 1504 |
| `BiT-128-avx2` | 1048 | 1864 | 1504 |
| `BiT-256` | 2144 | 4160 | 3456 |
| `BiT-256-avx2` | 2144 | 4160 | 3456 |
| `BiT-512` | 5056 | 9024 | 6695 |
| `BiT-512-avx2` | 5056 | 9024 | 6695 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；自带的 fips202.c 已编译，但无法到达（BIT_USE_SHAKE=0）。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `BiT-128` | 密钥生成 | 74% | 2.0% | drng 2, pseudoXOF 15, sm3hash 1 |
| `BiT-128` | 签名 | 58% | 0.4% | drng 2, pseudoXOF 69.6, sm3hash 6.91 |
| `BiT-128` | 验签 | 72% | 0.0% | pseudoXOF 10, sm3hash 3 |
| `BiT-256` | 密钥生成 | 81% | 0.7% | drng 2, pseudoXOF 33, pseudohash 1 |
| `BiT-256` | 签名 | 65% | 0.4% | drng 2, pseudoXOF 56.3, pseudohash 2.89 |
| `BiT-256` | 验签 | 79% | 0.0% | pseudoXOF 31, pseudohash 3 |
| `BiT-512` | 密钥生成 | 88% | 0.3% | drng 2, pseudoXOF 51, pseudohash 1 |
| `BiT-512` | 签名 | 70% | 0.1% | drng 2, pseudoXOF 95.9, pseudohash 3.87 |
| `BiT-512` | 验签 | 85% | 0.0% | pseudoXOF 53, pseudohash 3 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `BiT-128` | KAT 日志（sha256 `981ff634de76dcf0…`） | `kat/sign-02/BiT-128.log` |
| `BiT-128` | 密钥生成计时 | `records/sign-02/BiT-128__keygen.json` |
| `BiT-128` | 签名计时 | `records/sign-02/BiT-128__sign.json` |
| `BiT-128` | 验签计时 | `records/sign-02/BiT-128__verify.json` |
| `BiT-128` | 密钥生成哈希剖析 | `profile/sign-02/BiT-128__keygen.json` |
| `BiT-128` | 签名哈希剖析 | `profile/sign-02/BiT-128__sign.json` |
| `BiT-128` | 验签哈希剖析 | `profile/sign-02/BiT-128__verify.json` |
| `BiT-128-avx2` | KAT 日志（sha256 `715ad5e8e3ae186a…`） | `kat/sign-02/BiT-128-avx2.log` |
| `BiT-128-avx2` | 密钥生成计时 | `records/sign-02/BiT-128-avx2__keygen.json` |
| `BiT-128-avx2` | 签名计时 | `records/sign-02/BiT-128-avx2__sign.json` |
| `BiT-128-avx2` | 验签计时 | `records/sign-02/BiT-128-avx2__verify.json` |
| `BiT-256` | KAT 日志（sha256 `73f254a612d9d300…`） | `kat/sign-02/BiT-256.log` |
| `BiT-256` | 密钥生成计时 | `records/sign-02/BiT-256__keygen.json` |
| `BiT-256` | 签名计时 | `records/sign-02/BiT-256__sign.json` |
| `BiT-256` | 验签计时 | `records/sign-02/BiT-256__verify.json` |
| `BiT-256` | 密钥生成哈希剖析 | `profile/sign-02/BiT-256__keygen.json` |
| `BiT-256` | 签名哈希剖析 | `profile/sign-02/BiT-256__sign.json` |
| `BiT-256` | 验签哈希剖析 | `profile/sign-02/BiT-256__verify.json` |
| `BiT-256-avx2` | KAT 日志（sha256 `4bda1004f13b1d1b…`） | `kat/sign-02/BiT-256-avx2.log` |
| `BiT-256-avx2` | 密钥生成计时 | `records/sign-02/BiT-256-avx2__keygen.json` |
| `BiT-256-avx2` | 签名计时 | `records/sign-02/BiT-256-avx2__sign.json` |
| `BiT-256-avx2` | 验签计时 | `records/sign-02/BiT-256-avx2__verify.json` |
| `BiT-512` | KAT 日志（sha256 `81e635e7d76ec82d…`） | `kat/sign-02/BiT-512.log` |
| `BiT-512` | 密钥生成计时 | `records/sign-02/BiT-512__keygen.json` |
| `BiT-512` | 签名计时 | `records/sign-02/BiT-512__sign.json` |
| `BiT-512` | 验签计时 | `records/sign-02/BiT-512__verify.json` |
| `BiT-512` | 密钥生成哈希剖析 | `profile/sign-02/BiT-512__keygen.json` |
| `BiT-512` | 签名哈希剖析 | `profile/sign-02/BiT-512__sign.json` |
| `BiT-512` | 验签哈希剖析 | `profile/sign-02/BiT-512__verify.json` |
| `BiT-512-avx2` | KAT 日志（sha256 `1f5d42f73645ad9f…`） | `kat/sign-02/BiT-512-avx2.log` |
| `BiT-512-avx2` | 密钥生成计时 | `records/sign-02/BiT-512-avx2__keygen.json` |
| `BiT-512-avx2` | 签名计时 | `records/sign-02/BiT-512-avx2__sign.json` |
| `BiT-512-avx2` | 验签计时 | `records/sign-02/BiT-512-avx2__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
