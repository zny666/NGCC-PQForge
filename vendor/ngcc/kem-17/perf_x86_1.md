# kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-17` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560853532332032.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Hybrid Equivalent Punctured and Quasi-Cyclic
- 测量的实现版本：参考实现
- 参数集：`hep-qc-1`, `hep-qc-3`, `hep-qc-5`, `hep-qc-7`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | 12th Gen Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 频率 | 最高 2.10 GHz，调速器为 performance，关闭 turbo，关闭 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 测量活动开始 / 结束（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

## 3. 功能测试（KAT）

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-17/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `hep-qc-1` | 指南 | PASS |
| `hep-qc-3` | 指南 | PASS |
| `hep-qc-5` | 指南 | PASS |
| `hep-qc-7` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `hep-qc-1` | keygen | 232.07 M | 111 ms | 8.99 | 111 ms | 100 (5 × 20) |
| `hep-qc-1` | enc | 15.14 M | 7.34 ms | 136 | 7.34 ms | 675 (5 × 135) |
| `hep-qc-1` | dec | 246.18 M | 118 ms | 8.5 | 118 ms | 100 (5 × 20) |
| `hep-qc-3` | keygen | 504.91 M | 244 ms | 4.11 | 242 ms | 100 (5 × 20) |
| `hep-qc-3` | enc | 45.13 M | 21.9 ms | 45.8 | 21.8 ms | 230 (5 × 46) |
| `hep-qc-3` | dec | 482.18 M | 232 ms | 4.31 | 231 ms | 100 (5 × 20) |
| `hep-qc-5` | keygen | 883.58 M | 426 ms | 2.35 | 425 ms | 100 (5 × 20) |
| `hep-qc-5` | enc | 103.32 M | 50 ms | 20 | 50 ms | 100 (5 × 20) |
| `hep-qc-5` | dec | 814.49 M | 391 ms | 2.56 | 390 ms | 100 (5 × 20) |
| `hep-qc-7` | keygen | 4.22 G | 2.04 s | 0.49 | 2.01 s | 100 (5 × 20) |
| `hep-qc-7` | enc | 684.81 M | 331 ms | 3.03 | 329 ms | 100 (5 × 20) |
| `hep-qc-7` | dec | 3.39 G | 1.63 s | 0.614 | 1.63 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `hep-qc-1` | keygen | 327429 | 1732 KiB | 3788 KiB |
| `hep-qc-1` | enc | 327429 | 2972 KiB | 41272 KiB |
| `hep-qc-1` | dec | 327429 | 3520 KiB | 9680 KiB |
| `hep-qc-3` | keygen | 907557 | 1736 KiB | 7912 KiB |
| `hep-qc-3` | enc | 907557 | 5372 KiB | 46676 KiB |
| `hep-qc-3` | dec | 907557 | 7108 KiB | 25696 KiB |
| `hep-qc-5` | keygen | 1897637 | 1728 KiB | 14868 KiB |
| `hep-qc-5` | enc | 1897637 | 9388 KiB | 47344 KiB |
| `hep-qc-5` | dec | 1897637 | 13088 KiB | 51000 KiB |
| `hep-qc-7` | keygen | 12731229 | 1828 KiB | 89708 KiB |
| `hep-qc-7` | enc | 12731229 | 52688 KiB | 311616 KiB |
| `hep-qc-7` | dec | 12731229 | 77712 KiB | 336604 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `hep-qc-1` | 285889 | 285969 | 4433 | 32 |
| `hep-qc-3` | 866210 | 866298 | 8978 | 32 |
| `hep-qc-5` | 1852485 | 1852581 | 14421 | 32 |
| `hep-qc-7` | 12644449 | 12644577 | 49297 | 32 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only** — 从不调用 DRNG：使用零初始化 PRNG（已知问题 kem-17-1/-3）

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `hep-qc-1` | keygen | 87% | 0.0% | pseudoXOF 3.65e+04, pseudohash 1 |
| `hep-qc-1` | enc | 43% | 0.0% | pseudoXOF 14, pseudohash 1, sm3hash 1 |
| `hep-qc-1` | dec | 89% | 0.0% | pseudoXOF 3.83e+04, pseudohash 1, sm3hash 4 |
| `hep-qc-3` | keygen | 81% | 0.0% | pseudoXOF 7.31e+04, pseudohash 1 |
| `hep-qc-3` | enc | 42% | 0.0% | pseudoXOF 14, pseudohash 1, sm3hash 1 |
| `hep-qc-3` | dec | 88% | 0.0% | pseudoXOF 7.3e+04, pseudohash 1, sm3hash 4 |
| `hep-qc-5` | keygen | 74% | 0.0% | pseudoXOF 1.17e+05, pseudohash 1 |
| `hep-qc-5` | enc | 39% | 0.0% | pseudoXOF 14, pseudohash 1, sm3hash 1 |
| `hep-qc-5` | dec | 84% | 0.0% | pseudoXOF 1.16e+05, pseudohash 1, sm3hash 4 |
| `hep-qc-7` | keygen | 55% | 0.0% | pseudoXOF 4e+05, pseudohash 1 |
| `hep-qc-7` | enc | 39% | 0.0% | pseudoXOF 14, pseudohash 1, sm3hash 1 |
| `hep-qc-7` | dec | 73% | 0.0% | pseudoXOF 3.97e+05, pseudohash 1, sm3hash 4 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `hep-qc-1` | KAT 日志（sha256 `26da064f901ded5e…`） | `kat/kem-17/hep-qc-1.log` |
| `hep-qc-1` | 解封装计时 | `records/kem-17/hep-qc-1__dec.json` |
| `hep-qc-1` | 封装计时 | `records/kem-17/hep-qc-1__enc.json` |
| `hep-qc-1` | 密钥生成计时 | `records/kem-17/hep-qc-1__keygen.json` |
| `hep-qc-1` | 解封装哈希剖析 | `profile/kem-17/hep-qc-1__dec.json` |
| `hep-qc-1` | 封装哈希剖析 | `profile/kem-17/hep-qc-1__enc.json` |
| `hep-qc-1` | 密钥生成哈希剖析 | `profile/kem-17/hep-qc-1__keygen.json` |
| `hep-qc-3` | KAT 日志（sha256 `793a6b193df5b0a1…`） | `kat/kem-17/hep-qc-3.log` |
| `hep-qc-3` | 解封装计时 | `records/kem-17/hep-qc-3__dec.json` |
| `hep-qc-3` | 封装计时 | `records/kem-17/hep-qc-3__enc.json` |
| `hep-qc-3` | 密钥生成计时 | `records/kem-17/hep-qc-3__keygen.json` |
| `hep-qc-3` | 解封装哈希剖析 | `profile/kem-17/hep-qc-3__dec.json` |
| `hep-qc-3` | 封装哈希剖析 | `profile/kem-17/hep-qc-3__enc.json` |
| `hep-qc-3` | 密钥生成哈希剖析 | `profile/kem-17/hep-qc-3__keygen.json` |
| `hep-qc-5` | KAT 日志（sha256 `0df458797a12b3ce…`） | `kat/kem-17/hep-qc-5.log` |
| `hep-qc-5` | 解封装计时 | `records/kem-17/hep-qc-5__dec.json` |
| `hep-qc-5` | 封装计时 | `records/kem-17/hep-qc-5__enc.json` |
| `hep-qc-5` | 密钥生成计时 | `records/kem-17/hep-qc-5__keygen.json` |
| `hep-qc-5` | 解封装哈希剖析 | `profile/kem-17/hep-qc-5__dec.json` |
| `hep-qc-5` | 封装哈希剖析 | `profile/kem-17/hep-qc-5__enc.json` |
| `hep-qc-5` | 密钥生成哈希剖析 | `profile/kem-17/hep-qc-5__keygen.json` |
| `hep-qc-7` | KAT 日志（sha256 `076fda694e04f356…`） | `kat/kem-17/hep-qc-7.log` |
| `hep-qc-7` | 解封装计时 | `records/kem-17/hep-qc-7__dec.json` |
| `hep-qc-7` | 封装计时 | `records/kem-17/hep-qc-7__enc.json` |
| `hep-qc-7` | 密钥生成计时 | `records/kem-17/hep-qc-7__keygen.json` |
| `hep-qc-7` | 解封装哈希剖析 | `profile/kem-17/hep-qc-7__dec.json` |
| `hep-qc-7` | 封装哈希剖析 | `profile/kem-17/hep-qc-7__enc.json` |
| `hep-qc-7` | 密钥生成哈希剖析 | `profile/kem-17/hep-qc-7__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
