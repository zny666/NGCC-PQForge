# sign-08 DARTS：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-08` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077176815616.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：DARTS
- 测量的实现版本：参考实现
- 参数集：`DARTS128`, `DARTS256`, `DARTS512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-08/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `DARTS128` | 指南配置 | 通过 |
| `DARTS256` | 指南配置 | 通过 |
| `DARTS512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `DARTS128` | 密钥生成 | 953.3 k | 455 µs | 2.2e+03 | 455 µs | 17240 (5 × 3448) |
| `DARTS128` | 签名 | 45.51 M | 21.7 ms | 46 | 21.7 ms | 230 (5 × 46) |
| `DARTS128` | 验签 | 353.5 k | 169 µs | 5.92e+03 | 169 µs | 27380 (5 × 5476) |
| `DARTS256` | 密钥生成 | 1.24 M | 594 µs | 1.68e+03 | 594 µs | 9060 (5 × 1812) |
| `DARTS256` | 签名 | 33.85 M | 16.2 ms | 61.8 | 16.2 ms | 310 (5 × 62) |
| `DARTS256` | 验签 | 875.1 k | 418 µs | 2.39e+03 | 418 µs | 11530 (5 × 2306) |
| `DARTS512` | 密钥生成 | 2.08 M | 994 µs | 1.01e+03 | 993 µs | 4700 (5 × 940) |
| `DARTS512` | 签名 | 10.74 M | 5.15 ms | 194 | 5.15 ms | 975 (5 × 195) |
| `DARTS512` | 验签 | 1.64 M | 785 µs | 1.27e+03 | 785 µs | 6160 (5 × 1232) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `DARTS128` | 密钥生成 | 55669 | 1728 KiB | 1856 KiB |
| `DARTS128` | 签名 | 55669 | 1740 KiB | 1924 KiB |
| `DARTS128` | 验签 | 55669 | 1816 KiB | 1920 KiB |
| `DARTS256` | 密钥生成 | 58957 | 1696 KiB | 1876 KiB |
| `DARTS256` | 签名 | 58957 | 1788 KiB | 1948 KiB |
| `DARTS256` | 验签 | 58957 | 1880 KiB | 1960 KiB |
| `DARTS512` | 密钥生成 | 64709 | 1760 KiB | 1928 KiB |
| `DARTS512` | 签名 | 64709 | 1868 KiB | 2132 KiB |
| `DARTS512` | 验签 | 64709 | 2052 KiB | 2136 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `DARTS128` | 1120 | 1536 | 1449 |
| `DARTS256` | 2208 | 2880 | 2489 |
| `DARTS512` | 4672 | 6016 | 5851 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；名为 x4 shake 的函数循环调用 ICCS XOF。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `DARTS128` | 密钥生成 | 46% | 0.5% | drng 1, pseudoXOF 8.61, pseudohash 8.61 |
| `DARTS128` | 签名 | 88% | 0.0% | pseudoXOF 210, pseudohash 83 |
| `DARTS128` | 验签 | 64% | 0.0% | pseudoXOF 3, pseudohash 3 |
| `DARTS256` | 密钥生成 | 64% | 0.4% | drng 1, pseudoXOF 19.1, pseudohash 12 |
| `DARTS256` | 签名 | 87% | 0.0% | pseudoXOF 148, pseudohash 55 |
| `DARTS256` | 验签 | 72% | 0.0% | pseudoXOF 6, pseudohash 6 |
| `DARTS512` | 密钥生成 | 62% | 0.3% | drng 1, pseudoXOF 50, pseudohash 10 |
| `DARTS512` | 签名 | 87% | 0.0% | pseudoXOF 77, pseudohash 13 |
| `DARTS512` | 验签 | 77% | 0.0% | pseudoXOF 47, pseudohash 6 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `DARTS128` | KAT 日志（sha256 `4c3aba0cff37de07…`） | `kat/sign-08/DARTS128.log` |
| `DARTS128` | 密钥生成计时 | `records/sign-08/DARTS128__keygen.json` |
| `DARTS128` | 签名计时 | `records/sign-08/DARTS128__sign.json` |
| `DARTS128` | 验签计时 | `records/sign-08/DARTS128__verify.json` |
| `DARTS128` | 密钥生成哈希剖析 | `profile/sign-08/DARTS128__keygen.json` |
| `DARTS128` | 签名哈希剖析 | `profile/sign-08/DARTS128__sign.json` |
| `DARTS128` | 验签哈希剖析 | `profile/sign-08/DARTS128__verify.json` |
| `DARTS256` | KAT 日志（sha256 `1065552e8693eea5…`） | `kat/sign-08/DARTS256.log` |
| `DARTS256` | 密钥生成计时 | `records/sign-08/DARTS256__keygen.json` |
| `DARTS256` | 签名计时 | `records/sign-08/DARTS256__sign.json` |
| `DARTS256` | 验签计时 | `records/sign-08/DARTS256__verify.json` |
| `DARTS256` | 密钥生成哈希剖析 | `profile/sign-08/DARTS256__keygen.json` |
| `DARTS256` | 签名哈希剖析 | `profile/sign-08/DARTS256__sign.json` |
| `DARTS256` | 验签哈希剖析 | `profile/sign-08/DARTS256__verify.json` |
| `DARTS512` | KAT 日志（sha256 `0e8b13a8e44fe5d8…`） | `kat/sign-08/DARTS512.log` |
| `DARTS512` | 密钥生成计时 | `records/sign-08/DARTS512__keygen.json` |
| `DARTS512` | 签名计时 | `records/sign-08/DARTS512__sign.json` |
| `DARTS512` | 验签计时 | `records/sign-08/DARTS512__verify.json` |
| `DARTS512` | 密钥生成哈希剖析 | `profile/sign-08/DARTS512__keygen.json` |
| `DARTS512` | 签名哈希剖析 | `profile/sign-08/DARTS512__sign.json` |
| `DARTS512` | 验签哈希剖析 | `profile/sign-08/DARTS512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
