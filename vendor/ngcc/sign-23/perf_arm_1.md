# sign-23 Shuttle：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-23` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561096101515264.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Shuttle
- 测量的实现版本：参考实现
- 参数集：`SHUTTLE-128`, `SHUTTLE-256`, `SHUTTLE-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-23/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `SHUTTLE-128` | 指南配置 | 通过 |
| `SHUTTLE-256` | 指南配置 | 通过 |
| `SHUTTLE-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `SHUTTLE-128` | 密钥生成 | 8.29 M | 3.08 ms | 325 | 3.07 ms | 2590 (5 × 518) |
| `SHUTTLE-128` | 签名 | 4.31 M | 1.6 ms | 625 | 1.59 ms | 1890 (5 × 378) |
| `SHUTTLE-128` | 验签 | 1.05 M | 389 µs | 2.57e+03 | 389 µs | 7835 (5 × 1567) |
| `SHUTTLE-256` | 密钥生成 | 8.84 M | 3.28 ms | 305 | 3.28 ms | 645 (5 × 129) |
| `SHUTTLE-256` | 签名 | 6.85 M | 2.54 ms | 394 | 2.54 ms | 1195 (5 × 239) |
| `SHUTTLE-256` | 验签 | 1.43 M | 531 µs | 1.88e+03 | 531 µs | 5750 (5 × 1150) |
| `SHUTTLE-512` | 密钥生成 | 18.80 M | 6.98 ms | 143 | 6.96 ms | 1010 (5 × 202) |
| `SHUTTLE-512` | 签名 | 14.10 M | 5.23 ms | 191 | 5.23 ms | 595 (5 × 119) |
| `SHUTTLE-512` | 验签 | 2.60 M | 964 µs | 1.04e+03 | 964 µs | 3170 (5 × 634) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `SHUTTLE-128` | 密钥生成 | 77120 | 3488 KiB | 3592 KiB |
| `SHUTTLE-128` | 签名 | 77120 | 1488 KiB | 1628 KiB |
| `SHUTTLE-128` | 验签 | 77120 | 1564 KiB | 1648 KiB |
| `SHUTTLE-256` | 密钥生成 | 79348 | 1448 KiB | 1580 KiB |
| `SHUTTLE-256` | 签名 | 79348 | 3544 KiB | 3716 KiB |
| `SHUTTLE-256` | 验签 | 79348 | 1624 KiB | 1712 KiB |
| `SHUTTLE-512` | 密钥生成 | 80096 | 1460 KiB | 1656 KiB |
| `SHUTTLE-512` | 签名 | 80096 | 1588 KiB | 1860 KiB |
| `SHUTTLE-512` | 验签 | 80096 | 1796 KiB | 1884 KiB |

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
| `SHUTTLE-128` | 密钥生成 | 0.0% | 79% | drng 298 |
| `SHUTTLE-128` | 签名 | 0.0% | 67% | drng 89.9 |
| `SHUTTLE-128` | 验签 | 0.0% | 56% | drng 20 |
| `SHUTTLE-256` | 密钥生成 | 0.0% | 79% | drng 293 |
| `SHUTTLE-256` | 签名 | 0.0% | 66% | drng 135 |
| `SHUTTLE-256` | 验签 | 0.0% | 55% | drng 20 |
| `SHUTTLE-512` | 密钥生成 | 0.0% | 81% | drng 672 |
| `SHUTTLE-512` | 签名 | 0.0% | 62% | drng 230 |
| `SHUTTLE-512` | 验签 | 0.0% | 58% | drng 20 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `SHUTTLE-128` | KAT 日志（sha256 `8214034b6b4a3972…`） | `kat/sign-23/SHUTTLE-128.log` |
| `SHUTTLE-128` | 密钥生成计时 | `records/sign-23/SHUTTLE-128__keygen.json` |
| `SHUTTLE-128` | 签名计时 | `records/sign-23/SHUTTLE-128__sign.json` |
| `SHUTTLE-128` | 验签计时 | `records/sign-23/SHUTTLE-128__verify.json` |
| `SHUTTLE-128` | 密钥生成哈希剖析 | `profile/sign-23/SHUTTLE-128__keygen.json` |
| `SHUTTLE-128` | 签名哈希剖析 | `profile/sign-23/SHUTTLE-128__sign.json` |
| `SHUTTLE-128` | 验签哈希剖析 | `profile/sign-23/SHUTTLE-128__verify.json` |
| `SHUTTLE-256` | KAT 日志（sha256 `d0fd7283f3fd5396…`） | `kat/sign-23/SHUTTLE-256.log` |
| `SHUTTLE-256` | 密钥生成计时 | `records/sign-23/SHUTTLE-256__keygen.json` |
| `SHUTTLE-256` | 签名计时 | `records/sign-23/SHUTTLE-256__sign.json` |
| `SHUTTLE-256` | 验签计时 | `records/sign-23/SHUTTLE-256__verify.json` |
| `SHUTTLE-256` | 密钥生成哈希剖析 | `profile/sign-23/SHUTTLE-256__keygen.json` |
| `SHUTTLE-256` | 签名哈希剖析 | `profile/sign-23/SHUTTLE-256__sign.json` |
| `SHUTTLE-256` | 验签哈希剖析 | `profile/sign-23/SHUTTLE-256__verify.json` |
| `SHUTTLE-512` | KAT 日志（sha256 `175a53a5d59b424d…`） | `kat/sign-23/SHUTTLE-512.log` |
| `SHUTTLE-512` | 密钥生成计时 | `records/sign-23/SHUTTLE-512__keygen.json` |
| `SHUTTLE-512` | 签名计时 | `records/sign-23/SHUTTLE-512__sign.json` |
| `SHUTTLE-512` | 验签计时 | `records/sign-23/SHUTTLE-512__verify.json` |
| `SHUTTLE-512` | 密钥生成哈希剖析 | `profile/sign-23/SHUTTLE-512__keygen.json` |
| `SHUTTLE-512` | 签名哈希剖析 | `profile/sign-23/SHUTTLE-512__sign.json` |
| `SHUTTLE-512` | 验签哈希剖析 | `profile/sign-23/SHUTTLE-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
