# kem-18 LoongKEM：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-18` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560853666549760.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：LoongKEM
- 实测实现版本：参考实现
- 参数集：`Loong128`, `Loong256`, `Loong384`, `Loong512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 时钟 | 固定 2.71 GHz（调频策略为 performance，最低频率 = 最高频率），关闭加速，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 评测开始 / 结束时间（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-18/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Loong128` | 指南 | PASS |
| `Loong256` | 指南 | PASS |
| `Loong384` | 指南 | PASS |
| `Loong512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `Loong128` | 密钥生成 | 5.81 M | 2.16 ms | 464 | 2.05 ms | 1480 (5 × 296) |
| `Loong128` | 封装 | 5.56 M | 2.06 ms | 485 | 2.06 ms | 1525 (5 × 305) |
| `Loong128` | 解封装 | 5.64 M | 2.09 ms | 478 | 2.08 ms | 1480 (5 × 296) |
| `Loong256` | 密钥生成 | 13.73 M | 5.09 ms | 196 | 5.09 ms | 490 (5 × 98) |
| `Loong256` | 封装 | 13.82 M | 5.13 ms | 195 | 5.13 ms | 615 (5 × 123) |
| `Loong256` | 解封装 | 14.08 M | 5.23 ms | 191 | 5.19 ms | 610 (5 × 122) |
| `Loong384` | 密钥生成 | 43.04 M | 16 ms | 62.6 | 16 ms | 195 (5 × 39) |
| `Loong384` | 封装 | 43.53 M | 16.1 ms | 61.9 | 16 ms | 200 (5 × 40) |
| `Loong384` | 解封装 | 43.73 M | 16.2 ms | 61.6 | 16.2 ms | 190 (5 × 38) |
| `Loong512` | 密钥生成 | 71.33 M | 26.5 ms | 37.8 | 26.4 ms | 120 (5 × 24) |
| `Loong512` | 封装 | 71.52 M | 26.5 ms | 37.7 | 26.5 ms | 115 (5 × 23) |
| `Loong512` | 解封装 | 72.30 M | 26.8 ms | 37.3 | 26.8 ms | 120 (5 × 24) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Loong128` | 密钥生成 | 29272 | 1424 KiB | 1768 KiB |
| `Loong128` | 封装 | 29272 | 1708 KiB | 1776 KiB |
| `Loong128` | 解封装 | 29272 | 1716 KiB | 1784 KiB |
| `Loong256` | 密钥生成 | 24580 | 1424 KiB | 2200 KiB |
| `Loong256` | 封装 | 24580 | 2140 KiB | 2212 KiB |
| `Loong256` | 解封装 | 24580 | 2164 KiB | 2236 KiB |
| `Loong384` | 密钥生成 | 25844 | 3452 KiB | 4616 KiB |
| `Loong384` | 封装 | 25844 | 4280 KiB | 4344 KiB |
| `Loong384` | 解封装 | 25844 | 4308 KiB | 4764 KiB |
| `Loong512` | 密钥生成 | 25568 | 1444 KiB | 5368 KiB |
| `Loong512` | 封装 | 25568 | 3528 KiB | 5508 KiB |
| `Loong512` | 解封装 | 25568 | 3588 KiB | 5516 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `Loong128` | 1472 | 1848 | 1512 | 16 |
| `Loong256` | 3248 | 3888 | 3520 | 32 |
| `Loong384` | 6444 | 7340 | 6680 | 48 |
| `Loong512` | 10640 | 11832 | 10848 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `Loong128` | 密钥生成 | 83% | 0.2% | drng 2, pseudoXOF 3, sm3hash 1 |
| `Loong128` | 封装 | 83% | 0.1% | drng 1, pseudoXOF 5, sm3hash 1 |
| `Loong128` | 解封装 | 82% | 0.0% | pseudoXOF 6 |
| `Loong256` | 密钥生成 | 73% | 0.1% | drng 2, pseudoXOF 3, sm3hash 1 |
| `Loong256` | 封装 | 84% | 0.0% | drng 1, pseudoXOF 5, sm3hash 1 |
| `Loong256` | 解封装 | 83% | 0.0% | pseudoXOF 6 |
| `Loong384` | 密钥生成 | 89% | 0.0% | drng 2, pseudoXOF 3, sm3hash 1 |
| `Loong384` | 封装 | 88% | 0.0% | drng 1, pseudoXOF 5, sm3hash 1 |
| `Loong384` | 解封装 | 88% | 0.0% | pseudoXOF 6 |
| `Loong512` | 密钥生成 | 88% | 0.0% | drng 2, pseudoXOF 3, sm3hash 1 |
| `Loong512` | 封装 | 87% | 0.0% | drng 1, pseudoXOF 5, sm3hash 1 |
| `Loong512` | 解封装 | 86% | 0.0% | pseudoXOF 6 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Loong128` | KAT 日志（sha256 `beb359f015e9c806…`） | `kat/kem-18/Loong128.log` |
| `Loong128` | 解封装计时 | `records/kem-18/Loong128__dec.json` |
| `Loong128` | 封装计时 | `records/kem-18/Loong128__enc.json` |
| `Loong128` | 密钥生成计时 | `records/kem-18/Loong128__keygen.json` |
| `Loong128` | 解封装哈希剖析 | `profile/kem-18/Loong128__dec.json` |
| `Loong128` | 封装哈希剖析 | `profile/kem-18/Loong128__enc.json` |
| `Loong128` | 密钥生成哈希剖析 | `profile/kem-18/Loong128__keygen.json` |
| `Loong256` | KAT 日志（sha256 `df131a2c805665fa…`） | `kat/kem-18/Loong256.log` |
| `Loong256` | 解封装计时 | `records/kem-18/Loong256__dec.json` |
| `Loong256` | 封装计时 | `records/kem-18/Loong256__enc.json` |
| `Loong256` | 密钥生成计时 | `records/kem-18/Loong256__keygen.json` |
| `Loong256` | 解封装哈希剖析 | `profile/kem-18/Loong256__dec.json` |
| `Loong256` | 封装哈希剖析 | `profile/kem-18/Loong256__enc.json` |
| `Loong256` | 密钥生成哈希剖析 | `profile/kem-18/Loong256__keygen.json` |
| `Loong384` | KAT 日志（sha256 `3934679dc0b28256…`） | `kat/kem-18/Loong384.log` |
| `Loong384` | 解封装计时 | `records/kem-18/Loong384__dec.json` |
| `Loong384` | 封装计时 | `records/kem-18/Loong384__enc.json` |
| `Loong384` | 密钥生成计时 | `records/kem-18/Loong384__keygen.json` |
| `Loong384` | 解封装哈希剖析 | `profile/kem-18/Loong384__dec.json` |
| `Loong384` | 封装哈希剖析 | `profile/kem-18/Loong384__enc.json` |
| `Loong384` | 密钥生成哈希剖析 | `profile/kem-18/Loong384__keygen.json` |
| `Loong512` | KAT 日志（sha256 `3b88498cfd76a96f…`） | `kat/kem-18/Loong512.log` |
| `Loong512` | 解封装计时 | `records/kem-18/Loong512__dec.json` |
| `Loong512` | 封装计时 | `records/kem-18/Loong512__enc.json` |
| `Loong512` | 密钥生成计时 | `records/kem-18/Loong512__keygen.json` |
| `Loong512` | 解封装哈希剖析 | `profile/kem-18/Loong512__dec.json` |
| `Loong512` | 封装哈希剖析 | `profile/kem-18/Loong512__enc.json` |
| `Loong512` | 密钥生成哈希剖析 | `profile/kem-18/Loong512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
