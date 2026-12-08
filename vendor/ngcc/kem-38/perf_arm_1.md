# kem-38 UVW Key Encapsulation Mechanism：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-38` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560881697083392.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：UVW Key Encapsulation Mechanism
- 测量的实现版本：参考实现
- 参数集：`UVW-KEM-128`, `UVW-KEM-256`, `UVW-KEM-512`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-38/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `UVW-KEM-128` | 指南 | PASS |
| `UVW-KEM-256` | 指南 | PASS |
| `UVW-KEM-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `UVW-KEM-128` | keygen | 677.81 M | 252 ms | 3.98 | 252 ms | 100 (5 × 20) |
| `UVW-KEM-128` | enc | 534.0 k | 198 µs | 5.05e+03 | 198 µs | 15535 (5 × 3107) |
| `UVW-KEM-128` | dec | 1.47 G | 546 ms | 1.83 | 546 ms | 100 (5 × 20) |
| `UVW-KEM-256` | keygen | 5.22 G | 1.94 s | 0.516 | 1.94 s | 100 (5 × 20) |
| `UVW-KEM-256` | enc | 1.27 M | 471 µs | 2.12e+03 | 470 µs | 6640 (5 × 1328) |
| `UVW-KEM-256` | dec | 9.49 G | 3.52 s | 0.284 | 3.52 s | 100 (5 × 20) |
| `UVW-KEM-512` | keygen | 41.20 G | 15.3 s | 0.0654 | 15.3 s | 20 (5 × 4) |
| `UVW-KEM-512` | enc | 19.79 M | 7.35 ms | 136 | 7.35 ms | 430 (5 × 86) |
| `UVW-KEM-512` | dec | 66.64 G | 24.7 s | 0.0404 | 24.7 s | 15 (5 × 3) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `UVW-KEM-128` | keygen | 221720 | 1656 KiB | 6480 KiB |
| `UVW-KEM-128` | enc | 221720 | 4312 KiB | 4984 KiB |
| `UVW-KEM-128` | dec | 221720 | 7976 KiB | 8040 KiB |
| `UVW-KEM-256` | keygen | 765244 | 3596 KiB | 15464 KiB |
| `UVW-KEM-256` | enc | 765244 | 6320 KiB | 14076 KiB |
| `UVW-KEM-256` | dec | 765244 | 14068 KiB | 44852 KiB |
| `UVW-KEM-512` | keygen | 2948436 | 1464 KiB | 52248 KiB |
| `UVW-KEM-512` | enc | 2948436 | 15856 KiB | 45512 KiB |
| `UVW-KEM-512` | dec | 2948436 | 33880 KiB | 110160 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `UVW-KEM-128` | 208013 | 35 | 1032 | 64 |
| `UVW-KEM-256` | 911645 | 35 | 2199 | 64 |
| `UVW-KEM-512` | 4001850 | 67 | 4820 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `UVW-KEM-128` | keygen | 0.0% | 2.9% | drng 218 |
| `UVW-KEM-128` | enc | 25% | 35% | drng 3, pseudoXOF 4 |
| `UVW-KEM-128` | dec | 0.0% | 2.7% | drng 437, pseudoXOF 5 |
| `UVW-KEM-256` | keygen | 0.0% | 1.5% | drng 858 |
| `UVW-KEM-256` | enc | 19% | 18% | drng 3.41, pseudoXOF 4 |
| `UVW-KEM-256` | dec | 0.0% | 1.6% | drng 1.72e+03, pseudoXOF 5 |
| `UVW-KEM-512` | keygen | 0.0% | 0.7% | drng 3.42e+03 |
| `UVW-KEM-512` | enc | 3.5% | 2.0% | drng 5.37, pseudoXOF 4 |
| `UVW-KEM-512` | dec | 0.0% | 0.9% | drng 6.84e+03, pseudoXOF 5 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `UVW-KEM-128` | KAT 日志（sha256 `8ca83c17d929f4cd…`） | `kat/kem-38/UVW-KEM-128.log` |
| `UVW-KEM-128` | 解封装计时 | `records/kem-38/UVW-KEM-128__dec.json` |
| `UVW-KEM-128` | 封装计时 | `records/kem-38/UVW-KEM-128__enc.json` |
| `UVW-KEM-128` | 密钥生成计时 | `records/kem-38/UVW-KEM-128__keygen.json` |
| `UVW-KEM-128` | 解封装哈希剖析 | `profile/kem-38/UVW-KEM-128__dec.json` |
| `UVW-KEM-128` | 封装哈希剖析 | `profile/kem-38/UVW-KEM-128__enc.json` |
| `UVW-KEM-128` | 密钥生成哈希剖析 | `profile/kem-38/UVW-KEM-128__keygen.json` |
| `UVW-KEM-256` | KAT 日志（sha256 `bc3cf9b29dccd627…`） | `kat/kem-38/UVW-KEM-256.log` |
| `UVW-KEM-256` | 解封装计时 | `records/kem-38/UVW-KEM-256__dec.json` |
| `UVW-KEM-256` | 封装计时 | `records/kem-38/UVW-KEM-256__enc.json` |
| `UVW-KEM-256` | 密钥生成计时 | `records/kem-38/UVW-KEM-256__keygen.json` |
| `UVW-KEM-256` | 解封装哈希剖析 | `profile/kem-38/UVW-KEM-256__dec.json` |
| `UVW-KEM-256` | 封装哈希剖析 | `profile/kem-38/UVW-KEM-256__enc.json` |
| `UVW-KEM-256` | 密钥生成哈希剖析 | `profile/kem-38/UVW-KEM-256__keygen.json` |
| `UVW-KEM-512` | KAT 日志（sha256 `b98f468328ace035…`） | `kat/kem-38/UVW-KEM-512.log` |
| `UVW-KEM-512` | 解封装计时 | `records/kem-38/UVW-KEM-512__dec.json` |
| `UVW-KEM-512` | 封装计时 | `records/kem-38/UVW-KEM-512__enc.json` |
| `UVW-KEM-512` | 密钥生成计时 | `records/kem-38/UVW-KEM-512__keygen.json` |
| `UVW-KEM-512` | 解封装哈希剖析 | `profile/kem-38/UVW-KEM-512__dec.json` |
| `UVW-KEM-512` | 封装哈希剖析 | `profile/kem-38/UVW-KEM-512__enc.json` |
| `UVW-KEM-512` | 密钥生成哈希剖析 | `profile/kem-38/UVW-KEM-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
