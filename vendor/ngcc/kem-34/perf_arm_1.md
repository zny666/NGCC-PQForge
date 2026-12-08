# kem-34 Rudraksh2：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-34` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560881139240960.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Rudraksh2
- 实测实现版本：参考实现
- 参数集：`lwekem128`, `lwekem256`, `lwekem512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-34/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `lwekem128` | 指南 | PASS |
| `lwekem256` | 指南 | PASS |
| `lwekem512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `lwekem128` | 密钥生成 | 2.89 M | 1.07 ms | 932 | 1.07 ms | 2860 (5 × 572) |
| `lwekem128` | 封装 | 2.87 M | 1.07 ms | 938 | 1.07 ms | 2960 (5 × 592) |
| `lwekem128` | 解封装 | 2.92 M | 1.08 ms | 922 | 1.08 ms | 2920 (5 × 584) |
| `lwekem256` | 密钥生成 | 5.84 M | 2.16 ms | 462 | 2.17 ms | 1440 (5 × 288) |
| `lwekem256` | 封装 | 5.82 M | 2.16 ms | 463 | 2.16 ms | 1455 (5 × 291) |
| `lwekem256` | 解封装 | 5.94 M | 2.21 ms | 453 | 2.18 ms | 1420 (5 × 284) |
| `lwekem512` | 密钥生成 | 18.83 M | 6.99 ms | 143 | 6.98 ms | 450 (5 × 90) |
| `lwekem512` | 封装 | 18.80 M | 6.97 ms | 143 | 6.97 ms | 455 (5 × 91) |
| `lwekem512` | 解封装 | 18.94 M | 7.03 ms | 142 | 7.03 ms | 450 (5 × 90) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `lwekem128` | 密钥生成 | 25396 | 1416 KiB | 1496 KiB |
| `lwekem128` | 封装 | 25396 | 1432 KiB | 1500 KiB |
| `lwekem128` | 解封装 | 25396 | 1432 KiB | 1496 KiB |
| `lwekem256` | 密钥生成 | 26068 | 1420 KiB | 1516 KiB |
| `lwekem256` | 封装 | 26068 | 1452 KiB | 1520 KiB |
| `lwekem256` | 解封装 | 26068 | 1452 KiB | 1520 KiB |
| `lwekem512` | 密钥生成 | 28076 | 3448 KiB | 3560 KiB |
| `lwekem512` | 封装 | 28076 | 1484 KiB | 1552 KiB |
| `lwekem512` | 解封装 | 28076 | 1492 KiB | 1560 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `lwekem128` | 880 | 1776 | 912 | 16 |
| `lwekem256` | 1760 | 3552 | 1728 | 32 |
| `lwekem512` | 3392 | 6848 | 3552 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `lwekem128` | 密钥生成 | 94% | 0.3% | drng 2, pseudoXOF 101 |
| `lwekem128` | 封装 | 94% | 0.1% | drng 1, pseudoXOF 102 |
| `lwekem128` | 解封装 | 93% | 0.0% | pseudoXOF 102 |
| `lwekem256` | 密钥生成 | 94% | 0.1% | drng 2, pseudoXOF 101 |
| `lwekem256` | 封装 | 94% | 0.1% | drng 1, pseudoXOF 102 |
| `lwekem256` | 解封装 | 93% | 0.0% | pseudoXOF 102 |
| `lwekem512` | 密钥生成 | 97% | 0.1% | drng 2, pseudoXOF 82 |
| `lwekem512` | 封装 | 98% | 0.0% | drng 1, pseudoXOF 83 |
| `lwekem512` | 解封装 | 97% | 0.0% | pseudoXOF 83 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `lwekem128` | KAT 日志（sha256 `0b425f13e606a2ad…`） | `kat/kem-34/lwekem128.log` |
| `lwekem128` | 解封装计时 | `records/kem-34/lwekem128__dec.json` |
| `lwekem128` | 封装计时 | `records/kem-34/lwekem128__enc.json` |
| `lwekem128` | 密钥生成计时 | `records/kem-34/lwekem128__keygen.json` |
| `lwekem128` | 解封装哈希剖析 | `profile/kem-34/lwekem128__dec.json` |
| `lwekem128` | 封装哈希剖析 | `profile/kem-34/lwekem128__enc.json` |
| `lwekem128` | 密钥生成哈希剖析 | `profile/kem-34/lwekem128__keygen.json` |
| `lwekem256` | KAT 日志（sha256 `f08edc3b80b3fc15…`） | `kat/kem-34/lwekem256.log` |
| `lwekem256` | 解封装计时 | `records/kem-34/lwekem256__dec.json` |
| `lwekem256` | 封装计时 | `records/kem-34/lwekem256__enc.json` |
| `lwekem256` | 密钥生成计时 | `records/kem-34/lwekem256__keygen.json` |
| `lwekem256` | 解封装哈希剖析 | `profile/kem-34/lwekem256__dec.json` |
| `lwekem256` | 封装哈希剖析 | `profile/kem-34/lwekem256__enc.json` |
| `lwekem256` | 密钥生成哈希剖析 | `profile/kem-34/lwekem256__keygen.json` |
| `lwekem512` | KAT 日志（sha256 `40c58106c46a7c47…`） | `kat/kem-34/lwekem512.log` |
| `lwekem512` | 解封装计时 | `records/kem-34/lwekem512__dec.json` |
| `lwekem512` | 封装计时 | `records/kem-34/lwekem512__enc.json` |
| `lwekem512` | 密钥生成计时 | `records/kem-34/lwekem512__keygen.json` |
| `lwekem512` | 解封装哈希剖析 | `profile/kem-34/lwekem512__dec.json` |
| `lwekem512` | 封装哈希剖析 | `profile/kem-34/lwekem512__enc.json` |
| `lwekem512` | 密钥生成哈希剖析 | `profile/kem-34/lwekem512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
