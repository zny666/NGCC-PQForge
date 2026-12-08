# kem-39 Weaver：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-39` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560890312183808.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Weaver
- 测量的实现版本：参考实现
- 参数集：`WeaverKEM-128`, `WeaverKEM-256`, `WeaverKEM-512`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-39/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `WeaverKEM-128` | 指南 | PASS |
| `WeaverKEM-256` | 指南 | PASS |
| `WeaverKEM-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `WeaverKEM-128` | keygen | 496.5 k | 184 µs | 5.43e+03 | 184 µs | 16230 (5 × 3246) |
| `WeaverKEM-128` | enc | 533.0 k | 198 µs | 5.06e+03 | 198 µs | 15205 (5 × 3041) |
| `WeaverKEM-128` | dec | 548.2 k | 203 µs | 4.92e+03 | 204 µs | 15295 (5 × 3059) |
| `WeaverKEM-256` | keygen | 756.7 k | 281 µs | 3.56e+03 | 280 µs | 10405 (5 × 2081) |
| `WeaverKEM-256` | enc | 837.3 k | 311 µs | 3.22e+03 | 308 µs | 10085 (5 × 2017) |
| `WeaverKEM-256` | dec | 838.4 k | 311 µs | 3.21e+03 | 310 µs | 9810 (5 × 1962) |
| `WeaverKEM-512` | keygen | 2.53 M | 938 µs | 1.07e+03 | 932 µs | 3310 (5 × 662) |
| `WeaverKEM-512` | enc | 2.90 M | 1.07 ms | 930 | 1.07 ms | 2930 (5 × 586) |
| `WeaverKEM-512` | dec | 2.95 M | 1.1 ms | 912 | 1.1 ms | 2775 (5 × 555) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `WeaverKEM-128` | keygen | 33776 | 1424 KiB | 1504 KiB |
| `WeaverKEM-128` | enc | 33776 | 1440 KiB | 1504 KiB |
| `WeaverKEM-128` | dec | 33776 | 1444 KiB | 1508 KiB |
| `WeaverKEM-256` | keygen | 38448 | 1432 KiB | 1516 KiB |
| `WeaverKEM-256` | enc | 38448 | 1452 KiB | 1520 KiB |
| `WeaverKEM-256` | dec | 38448 | 1456 KiB | 1524 KiB |
| `WeaverKEM-512` | keygen | 43000 | 1444 KiB | 1552 KiB |
| `WeaverKEM-512` | enc | 43000 | 1484 KiB | 1552 KiB |
| `WeaverKEM-512` | dec | 43000 | 1488 KiB | 3600 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `WeaverKEM-128` | 752 | 1776 | 816 | 16 |
| `WeaverKEM-256` | 1312 | 3072 | 1536 | 32 |
| `WeaverKEM-512` | 2880 | 6400 | 3392 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only** — grep 匹配到的 AES/Keccak/OpenSSL 在构建库中不可达

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `WeaverKEM-128` | keygen | 85% | 1.1% | drng 1, pseudoXOF 31, sm3hash 1 |
| `WeaverKEM-128` | enc | 84% | 0.8% | drng 1, pseudoXOF 36, sm3hash 1 |
| `WeaverKEM-128` | dec | 82% | 0.0% | pseudoXOF 37 |
| `WeaverKEM-256` | keygen | 80% | 0.7% | drng 1, pseudoXOF 21, pseudohash 1 |
| `WeaverKEM-256` | enc | 77% | 0.5% | drng 1, pseudoXOF 25, pseudohash 1 |
| `WeaverKEM-256` | dec | 74% | 0.0% | pseudoXOF 26 |
| `WeaverKEM-512` | keygen | 86% | 0.3% | drng 1, pseudoXOF 21, pseudohash 1 |
| `WeaverKEM-512` | enc | 82% | 0.2% | drng 1, pseudoXOF 29, pseudohash 1 |
| `WeaverKEM-512` | dec | 79% | 0.0% | pseudoXOF 30 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `WeaverKEM-128` | KAT 日志（sha256 `455a06fbce9cf697…`） | `kat/kem-39/WeaverKEM-128.log` |
| `WeaverKEM-128` | 解封装计时 | `records/kem-39/WeaverKEM-128__dec.json` |
| `WeaverKEM-128` | 封装计时 | `records/kem-39/WeaverKEM-128__enc.json` |
| `WeaverKEM-128` | 密钥生成计时 | `records/kem-39/WeaverKEM-128__keygen.json` |
| `WeaverKEM-128` | 解封装哈希剖析 | `profile/kem-39/WeaverKEM-128__dec.json` |
| `WeaverKEM-128` | 封装哈希剖析 | `profile/kem-39/WeaverKEM-128__enc.json` |
| `WeaverKEM-128` | 密钥生成哈希剖析 | `profile/kem-39/WeaverKEM-128__keygen.json` |
| `WeaverKEM-256` | KAT 日志（sha256 `047ff53b100fcc37…`） | `kat/kem-39/WeaverKEM-256.log` |
| `WeaverKEM-256` | 解封装计时 | `records/kem-39/WeaverKEM-256__dec.json` |
| `WeaverKEM-256` | 封装计时 | `records/kem-39/WeaverKEM-256__enc.json` |
| `WeaverKEM-256` | 密钥生成计时 | `records/kem-39/WeaverKEM-256__keygen.json` |
| `WeaverKEM-256` | 解封装哈希剖析 | `profile/kem-39/WeaverKEM-256__dec.json` |
| `WeaverKEM-256` | 封装哈希剖析 | `profile/kem-39/WeaverKEM-256__enc.json` |
| `WeaverKEM-256` | 密钥生成哈希剖析 | `profile/kem-39/WeaverKEM-256__keygen.json` |
| `WeaverKEM-512` | KAT 日志（sha256 `401bb7284209f9a7…`） | `kat/kem-39/WeaverKEM-512.log` |
| `WeaverKEM-512` | 解封装计时 | `records/kem-39/WeaverKEM-512__dec.json` |
| `WeaverKEM-512` | 封装计时 | `records/kem-39/WeaverKEM-512__enc.json` |
| `WeaverKEM-512` | 密钥生成计时 | `records/kem-39/WeaverKEM-512__keygen.json` |
| `WeaverKEM-512` | 解封装哈希剖析 | `profile/kem-39/WeaverKEM-512__dec.json` |
| `WeaverKEM-512` | 封装哈希剖析 | `profile/kem-39/WeaverKEM-512__enc.json` |
| `WeaverKEM-512` | 密钥生成哈希剖析 | `profile/kem-39/WeaverKEM-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
