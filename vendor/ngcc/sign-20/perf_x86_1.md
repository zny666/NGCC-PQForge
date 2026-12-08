# sign-20 Qing Luan：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-20` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561087243145216.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Qing Luan
- 测量的实现版本：参考实现
- 参数集：`QingLuan-128`, `QingLuan-256`, `QingLuan-384`, `QingLuan-512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-20/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `QingLuan-128` | 指南配置 | 通过 |
| `QingLuan-256` | 指南配置 | 通过 |
| `QingLuan-384` | 指南配置 | 通过 |
| `QingLuan-512` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `QingLuan-128` | 密钥生成 | 272.2 k | 130 µs | 7.69e+03 | 130 µs | 35075 (5 × 7015) |
| `QingLuan-128` | 签名 | 16.41 M | 7.84 ms | 128 | 7.84 ms | 635 (5 × 127) |
| `QingLuan-128` | 验签 | 7.15 M | 3.42 ms | 293 | 3.42 ms | 1450 (5 × 290) |
| `QingLuan-256` | 密钥生成 | 1.67 M | 796 µs | 1.26e+03 | 796 µs | 5750 (5 × 1150) |
| `QingLuan-256` | 签名 | 103.95 M | 49.8 ms | 20.1 | 49.8 ms | 105 (5 × 21) |
| `QingLuan-256` | 验签 | 45.53 M | 21.8 ms | 46 | 21.8 ms | 230 (5 × 46) |
| `QingLuan-384` | 密钥生成 | 3.58 M | 1.71 ms | 585 | 1.71 ms | 2885 (5 × 577) |
| `QingLuan-384` | 签名 | 257.81 M | 123 ms | 8.1 | 123 ms | 100 (5 × 20) |
| `QingLuan-384` | 验签 | 115.85 M | 55.5 ms | 18 | 55.5 ms | 100 (5 × 20) |
| `QingLuan-512` | 密钥生成 | 8.80 M | 4.2 ms | 238 | 4.2 ms | 1170 (5 × 234) |
| `QingLuan-512` | 签名 | 612.04 M | 294 ms | 3.4 | 293 ms | 100 (5 × 20) |
| `QingLuan-512` | 验签 | 274.42 M | 131 ms | 7.61 | 131 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `QingLuan-128` | 密钥生成 | 34189 | 1712 KiB | 1824 KiB |
| `QingLuan-128` | 签名 | 34189 | 1724 KiB | 1940 KiB |
| `QingLuan-128` | 验签 | 34189 | 1832 KiB | 1928 KiB |
| `QingLuan-256` | 密钥生成 | 34789 | 1780 KiB | 1860 KiB |
| `QingLuan-256` | 签名 | 34789 | 1796 KiB | 2436 KiB |
| `QingLuan-256` | 验签 | 34789 | 2228 KiB | 2328 KiB |
| `QingLuan-384` | 密钥生成 | 34853 | 1684 KiB | 1824 KiB |
| `QingLuan-384` | 签名 | 34853 | 1732 KiB | 3184 KiB |
| `QingLuan-384` | 验签 | 34853 | 2308 KiB | 2920 KiB |
| `QingLuan-512` | 密钥生成 | 35285 | 1720 KiB | 1844 KiB |
| `QingLuan-512` | 签名 | 35285 | 1752 KiB | 4348 KiB |
| `QingLuan-512` | 验签 | 35285 | 2804 KiB | 3852 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `QingLuan-128` | 77 | 32 | 18720 |
| `QingLuan-256` | 153 | 64 | 74248 |
| `QingLuan-384` | 227 | 96 | 164940 |
| `QingLuan-512` | 302 | 128 | 292816 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；宽输出哈希与计数器 XOF 基于 sm3hash 构造，而非 pseudohash/pseudoXOF。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `QingLuan-128` | 密钥生成 | 69% | 1.6% | drng 1, sm3hash 133 |
| `QingLuan-128` | 签名 | 62% | 0.1% | drng 2, sm3hash 5.93e+03 |
| `QingLuan-128` | 验签 | 66% | 0.0% | sm3hash 2.54e+03 |
| `QingLuan-256` | 密钥生成 | 82% | 0.4% | drng 1, sm3hash 497 |
| `QingLuan-256` | 签名 | 72% | 0.0% | drng 2, sm3hash 2.28e+04 |
| `QingLuan-256` | 验签 | 77% | 0.0% | sm3hash 9.73e+03 |
| `QingLuan-384` | 密钥生成 | 82% | 0.2% | drng 1, sm3hash 1.07e+03 |
| `QingLuan-384` | 签名 | 72% | 0.0% | drng 2, sm3hash 5.01e+04 |
| `QingLuan-384` | 验签 | 79% | 0.0% | sm3hash 2.13e+04 |
| `QingLuan-512` | 密钥生成 | 88% | 0.1% | drng 1, sm3hash 1.87e+03 |
| `QingLuan-512` | 签名 | 77% | 0.0% | drng 2, sm3hash 8.85e+04 |
| `QingLuan-512` | 验签 | 83% | 0.0% | sm3hash 3.76e+04 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `QingLuan-128` | KAT 日志（sha256 `126aa127d1420623…`） | `kat/sign-20/QingLuan-128.log` |
| `QingLuan-128` | 密钥生成计时 | `records/sign-20/QingLuan-128__keygen.json` |
| `QingLuan-128` | 签名计时 | `records/sign-20/QingLuan-128__sign.json` |
| `QingLuan-128` | 验签计时 | `records/sign-20/QingLuan-128__verify.json` |
| `QingLuan-128` | 密钥生成哈希剖析 | `profile/sign-20/QingLuan-128__keygen.json` |
| `QingLuan-128` | 签名哈希剖析 | `profile/sign-20/QingLuan-128__sign.json` |
| `QingLuan-128` | 验签哈希剖析 | `profile/sign-20/QingLuan-128__verify.json` |
| `QingLuan-256` | KAT 日志（sha256 `654d932cf1d9afd7…`） | `kat/sign-20/QingLuan-256.log` |
| `QingLuan-256` | 密钥生成计时 | `records/sign-20/QingLuan-256__keygen.json` |
| `QingLuan-256` | 签名计时 | `records/sign-20/QingLuan-256__sign.json` |
| `QingLuan-256` | 验签计时 | `records/sign-20/QingLuan-256__verify.json` |
| `QingLuan-256` | 密钥生成哈希剖析 | `profile/sign-20/QingLuan-256__keygen.json` |
| `QingLuan-256` | 签名哈希剖析 | `profile/sign-20/QingLuan-256__sign.json` |
| `QingLuan-256` | 验签哈希剖析 | `profile/sign-20/QingLuan-256__verify.json` |
| `QingLuan-384` | KAT 日志（sha256 `b6444860391972e7…`） | `kat/sign-20/QingLuan-384.log` |
| `QingLuan-384` | 密钥生成计时 | `records/sign-20/QingLuan-384__keygen.json` |
| `QingLuan-384` | 签名计时 | `records/sign-20/QingLuan-384__sign.json` |
| `QingLuan-384` | 验签计时 | `records/sign-20/QingLuan-384__verify.json` |
| `QingLuan-384` | 密钥生成哈希剖析 | `profile/sign-20/QingLuan-384__keygen.json` |
| `QingLuan-384` | 签名哈希剖析 | `profile/sign-20/QingLuan-384__sign.json` |
| `QingLuan-384` | 验签哈希剖析 | `profile/sign-20/QingLuan-384__verify.json` |
| `QingLuan-512` | KAT 日志（sha256 `bc89409ddc7e6a7a…`） | `kat/sign-20/QingLuan-512.log` |
| `QingLuan-512` | 密钥生成计时 | `records/sign-20/QingLuan-512__keygen.json` |
| `QingLuan-512` | 签名计时 | `records/sign-20/QingLuan-512__sign.json` |
| `QingLuan-512` | 验签计时 | `records/sign-20/QingLuan-512__verify.json` |
| `QingLuan-512` | 密钥生成哈希剖析 | `profile/sign-20/QingLuan-512__keygen.json` |
| `QingLuan-512` | 签名哈希剖析 | `profile/sign-20/QingLuan-512__sign.json` |
| `QingLuan-512` | 验签哈希剖析 | `profile/sign-20/QingLuan-512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
