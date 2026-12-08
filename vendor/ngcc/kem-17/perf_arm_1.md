# kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-17` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560853532332032.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Hybrid Equivalent Punctured and Quasi-Cyclic
- 测量的实现版本：参考实现
- 参数集：`hep-qc-1`, `hep-qc-3`, `hep-qc-5`, `hep-qc-7`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 频率 | 固定 2.71 GHz（调速器为 performance，最低 = 最高），关闭 boost，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 测量活动开始 / 结束（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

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
| `hep-qc-1` | keygen | 213.62 M | 79.3 ms | 12.6 | 79.3 ms | 100 (5 × 20) |
| `hep-qc-1` | enc | 11.24 M | 4.19 ms | 239 | 4.17 ms | 600 (5 × 120) |
| `hep-qc-1` | dec | 227.93 M | 84.6 ms | 11.8 | 84.6 ms | 100 (5 × 20) |
| `hep-qc-3` | keygen | 454.79 M | 169 ms | 5.93 | 169 ms | 100 (5 × 20) |
| `hep-qc-3` | enc | 33.33 M | 12.4 ms | 80.8 | 12.4 ms | 205 (5 × 41) |
| `hep-qc-3` | dec | 443.20 M | 164 ms | 6.08 | 164 ms | 100 (5 × 20) |
| `hep-qc-5` | keygen | 775.55 M | 288 ms | 3.47 | 288 ms | 100 (5 × 20) |
| `hep-qc-5` | enc | 75.81 M | 28.2 ms | 35.5 | 28.2 ms | 100 (5 × 20) |
| `hep-qc-5` | dec | 751.25 M | 279 ms | 3.59 | 276 ms | 100 (5 × 20) |
| `hep-qc-7` | keygen | 3.57 G | 1.32 s | 0.755 | 1.32 s | 100 (5 × 20) |
| `hep-qc-7` | enc | 501.64 M | 186 ms | 5.37 | 186 ms | 100 (5 × 20) |
| `hep-qc-7` | dec | 3.04 G | 1.13 s | 0.887 | 1.13 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `hep-qc-1` | keygen | 325320 | 1992 KiB | 5012 KiB |
| `hep-qc-1` | enc | 325320 | 4692 KiB | 37524 KiB |
| `hep-qc-1` | dec | 325320 | 5164 KiB | 11372 KiB |
| `hep-qc-3` | keygen | 905272 | 3136 KiB | 8804 KiB |
| `hep-qc-3` | enc | 905272 | 7052 KiB | 43980 KiB |
| `hep-qc-3` | dec | 905272 | 8836 KiB | 27332 KiB |
| `hep-qc-5` | keygen | 1896344 | 1464 KiB | 16600 KiB |
| `hep-qc-5` | enc | 1896344 | 11052 KiB | 52548 KiB |
| `hep-qc-5` | dec | 1896344 | 14472 KiB | 52180 KiB |
| `hep-qc-7` | keygen | 12729648 | 3500 KiB | 91248 KiB |
| `hep-qc-7` | enc | 12729648 | 54456 KiB | 312844 KiB |
| `hep-qc-7` | dec | 12729648 | 79036 KiB | 338324 KiB |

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
| `hep-qc-1` | keygen | 90% | 0.0% | pseudoXOF 3.67e+04, pseudohash 1 |
| `hep-qc-1` | enc | 55% | 0.0% | pseudoXOF 14, pseudohash 1, sm3hash 1 |
| `hep-qc-1` | dec | 90% | 0.0% | pseudoXOF 3.83e+04, pseudohash 1, sm3hash 4 |
| `hep-qc-3` | keygen | 85% | 0.0% | pseudoXOF 7.32e+04, pseudohash 1 |
| `hep-qc-3` | enc | 54% | 0.0% | pseudoXOF 14, pseudohash 1, sm3hash 1 |
| `hep-qc-3` | dec | 90% | 0.0% | pseudoXOF 7.3e+04, pseudohash 1, sm3hash 4 |
| `hep-qc-5` | keygen | 80% | 0.0% | pseudoXOF 1.17e+05, pseudohash 1 |
| `hep-qc-5` | enc | 50% | 0.0% | pseudoXOF 14, pseudohash 1, sm3hash 1 |
| `hep-qc-5` | dec | 87% | 0.0% | pseudoXOF 1.16e+05, pseudohash 1, sm3hash 4 |
| `hep-qc-7` | keygen | 55% | 0.0% | pseudoXOF 4e+05, pseudohash 1 |
| `hep-qc-7` | enc | 51% | 0.0% | pseudoXOF 14, pseudohash 1, sm3hash 1 |
| `hep-qc-7` | dec | 77% | 0.0% | pseudoXOF 3.97e+05, pseudohash 1, sm3hash 4 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `hep-qc-1` | KAT 日志（sha256 `6eea8465b3c7593f…`） | `kat/kem-17/hep-qc-1.log` |
| `hep-qc-1` | 解封装计时 | `records/kem-17/hep-qc-1__dec.json` |
| `hep-qc-1` | 封装计时 | `records/kem-17/hep-qc-1__enc.json` |
| `hep-qc-1` | 密钥生成计时 | `records/kem-17/hep-qc-1__keygen.json` |
| `hep-qc-1` | 解封装哈希剖析 | `profile/kem-17/hep-qc-1__dec.json` |
| `hep-qc-1` | 封装哈希剖析 | `profile/kem-17/hep-qc-1__enc.json` |
| `hep-qc-1` | 密钥生成哈希剖析 | `profile/kem-17/hep-qc-1__keygen.json` |
| `hep-qc-3` | KAT 日志（sha256 `a798e2f658d341fd…`） | `kat/kem-17/hep-qc-3.log` |
| `hep-qc-3` | 解封装计时 | `records/kem-17/hep-qc-3__dec.json` |
| `hep-qc-3` | 封装计时 | `records/kem-17/hep-qc-3__enc.json` |
| `hep-qc-3` | 密钥生成计时 | `records/kem-17/hep-qc-3__keygen.json` |
| `hep-qc-3` | 解封装哈希剖析 | `profile/kem-17/hep-qc-3__dec.json` |
| `hep-qc-3` | 封装哈希剖析 | `profile/kem-17/hep-qc-3__enc.json` |
| `hep-qc-3` | 密钥生成哈希剖析 | `profile/kem-17/hep-qc-3__keygen.json` |
| `hep-qc-5` | KAT 日志（sha256 `73aad6621f7563f6…`） | `kat/kem-17/hep-qc-5.log` |
| `hep-qc-5` | 解封装计时 | `records/kem-17/hep-qc-5__dec.json` |
| `hep-qc-5` | 封装计时 | `records/kem-17/hep-qc-5__enc.json` |
| `hep-qc-5` | 密钥生成计时 | `records/kem-17/hep-qc-5__keygen.json` |
| `hep-qc-5` | 解封装哈希剖析 | `profile/kem-17/hep-qc-5__dec.json` |
| `hep-qc-5` | 封装哈希剖析 | `profile/kem-17/hep-qc-5__enc.json` |
| `hep-qc-5` | 密钥生成哈希剖析 | `profile/kem-17/hep-qc-5__keygen.json` |
| `hep-qc-7` | KAT 日志（sha256 `f96dd5e83553d464…`） | `kat/kem-17/hep-qc-7.log` |
| `hep-qc-7` | 解封装计时 | `records/kem-17/hep-qc-7__dec.json` |
| `hep-qc-7` | 封装计时 | `records/kem-17/hep-qc-7__enc.json` |
| `hep-qc-7` | 密钥生成计时 | `records/kem-17/hep-qc-7__keygen.json` |
| `hep-qc-7` | 解封装哈希剖析 | `profile/kem-17/hep-qc-7__dec.json` |
| `hep-qc-7` | 封装哈希剖析 | `profile/kem-17/hep-qc-7__enc.json` |
| `hep-qc-7` | 密钥生成哈希剖析 | `profile/kem-17/hep-qc-7__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
