# sign-33 VDOO: Vinegar-Diagonal-Oil-Oil：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-33` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561114325766144.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：VDOO: Vinegar-Diagonal-Oil-Oil
- 测量的实现版本：参考实现
- 参数集：`vdoo_128`, `vdoo_256`, `vdoo_512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-33/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `vdoo_128` | 指南配置 | 通过 |
| `vdoo_256` | 指南配置 | 通过 |
| `vdoo_512` | 测试框架默认配置 | 超时 [1] |

[1] 仅 KAT 超时：公钥达 20 MB，十条 KAT 记录超过测试框架的 900 s 时限（VDOO-128/256 通过）。单独进行的单记录运行采用 4 小时时限，逐字节复现首条官方 KAT 记录（81,408,662 字节，与已核验归档比较）；因此记录 0 的正确性已确认（performance/data/x86_1/katcheck/vdoo_512-record0.log）。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `vdoo_128` | 密钥生成 | 1.20 G | 574 ms | 1.74 | 572 ms | 100 (5 × 20) |
| `vdoo_128` | 签名 | 219.78 M | 105 ms | 9.49 | 105 ms | 190 (5 × 38) |
| `vdoo_128` | 验签 | 2.36 M | 1.13 ms | 886 | 1.13 ms | 4390 (5 × 878) |
| `vdoo_256` | 密钥生成 | 39.28 G | 18.9 s | 0.053 | 18.8 s | 45 (5 × 9) |
| `vdoo_256` | 签名 | 271.44 M | 130 ms | 7.7 | 130 ms | 100 (5 × 20) |
| `vdoo_256` | 验签 | 7.77 M | 3.74 ms | 267 | 3.74 ms | 1335 (5 × 267) |
| `vdoo_512` | 密钥生成 | 308.01 G | 148 s | 0.00677 | 148 s | 5 (5 × 1) |
| `vdoo_512` | 签名 | 1.69 G | 813 ms | 1.23 | 787 ms | 100 (5 × 20) |
| `vdoo_512` | 验签 | 28.78 M | 13.8 ms | 72.5 | 13.8 ms | 365 (5 × 73) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `vdoo_128` | 密钥生成 | 2024705 | 1736 KiB | 4460 KiB |
| `vdoo_128` | 签名 | 2024705 | 4352 KiB | 4416 KiB |
| `vdoo_128` | 验签 | 2024705 | 4368 KiB | 4452 KiB |
| `vdoo_256` | 密钥生成 | 25742425 | 1720 KiB | 35756 KiB |
| `vdoo_256` | 签名 | 25742425 | 35664 KiB | 35728 KiB |
| `vdoo_256` | 验签 | 25742425 | 35640 KiB | 35752 KiB |
| `vdoo_512` | 密钥生成 | – | 1736 KiB | 160780 KiB |
| `vdoo_512` | 签名 | – | 160700 KiB | 160824 KiB |
| `vdoo_512` | 验签 | – | 160704 KiB | 160768 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `vdoo_128` | 330855 | 342790 | 85 |
| `vdoo_256` | 4289250 | 4388307 | 316 |
| `vdoo_512` | 20229300 | 20474382 | 471 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `vdoo_128` | 密钥生成 | 0.0% | 10% | drng 2.39e+04 |
| `vdoo_128` | 签名 | 0.0% | 10% | drng 4.92e+03, pseudoXOF 2.37 |
| `vdoo_128` | 验签 | 0.3% | 0.0% | pseudoXOF 2 |
| `vdoo_256` | 密钥生成 | 0.0% | 1.7% | drng 9.94e+04 |
| `vdoo_256` | 签名 | 0.0% | 0.5% | drng 247, pseudoXOF 2 |
| `vdoo_256` | 验签 | 0.1% | 0.0% | pseudoXOF 2 |
| `vdoo_512` | 密钥生成 | 0.0% | 0.7% | drng 2.46e+05 |
| `vdoo_512` | 签名 | 0.0% | 0.2% | drng 434, pseudoXOF 2 |
| `vdoo_512` | 验签 | 0.1% | 0.0% | pseudoXOF 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `vdoo_128` | KAT 日志（sha256 `444ccd23bec52d2d…`） | `kat/sign-33/vdoo_128.log` |
| `vdoo_128` | 密钥生成计时 | `records/sign-33/vdoo_128__keygen.json` |
| `vdoo_128` | 签名计时 | `records/sign-33/vdoo_128__sign.json` |
| `vdoo_128` | 验签计时 | `records/sign-33/vdoo_128__verify.json` |
| `vdoo_128` | 密钥生成哈希剖析 | `profile/sign-33/vdoo_128__keygen.json` |
| `vdoo_128` | 签名哈希剖析 | `profile/sign-33/vdoo_128__sign.json` |
| `vdoo_128` | 验签哈希剖析 | `profile/sign-33/vdoo_128__verify.json` |
| `vdoo_256` | KAT 日志（sha256 `8d2c14b2ffacd1ec…`） | `kat/sign-33/vdoo_256.log` |
| `vdoo_256` | 密钥生成计时 | `records/sign-33/vdoo_256__keygen.json` |
| `vdoo_256` | 签名计时 | `records/sign-33/vdoo_256__sign.json` |
| `vdoo_256` | 验签计时 | `records/sign-33/vdoo_256__verify.json` |
| `vdoo_256` | 密钥生成哈希剖析 | `profile/sign-33/vdoo_256__keygen.json` |
| `vdoo_256` | 签名哈希剖析 | `profile/sign-33/vdoo_256__sign.json` |
| `vdoo_256` | 验签哈希剖析 | `profile/sign-33/vdoo_256__verify.json` |
| `vdoo_512` | KAT 日志（sha256 `0984f1d1cb098f94…`） | `kat/sign-33/vdoo_512.log` |
| `vdoo_512` | 密钥生成计时 | `records/sign-33/vdoo_512__keygen.json` |
| `vdoo_512` | 签名计时 | `records/sign-33/vdoo_512__sign.json` |
| `vdoo_512` | 验签计时 | `records/sign-33/vdoo_512__verify.json` |
| `vdoo_512` | 密钥生成哈希剖析 | `profile/sign-33/vdoo_512__keygen.json` |
| `vdoo_512` | 签名哈希剖析 | `profile/sign-33/vdoo_512__sign.json` |
| `vdoo_512` | 验签哈希剖析 | `profile/sign-33/vdoo_512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
