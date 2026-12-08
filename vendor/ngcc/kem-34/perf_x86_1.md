# kem-34 Rudraksh2：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-34` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560881139240960.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Rudraksh2
- 实测实现版本：参考实现
- 参数集：`lwekem128`, `lwekem256`, `lwekem512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | 第 12 代 Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 时钟 | 最高 2.10 GHz，调频策略为 performance，关闭睿频和 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 评测开始 / 结束时间（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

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
| `lwekem128` | 密钥生成 | 3.19 M | 1.52 ms | 657 | 1.52 ms | 3215 (5 × 643) |
| `lwekem128` | 封装 | 3.13 M | 1.5 ms | 669 | 1.49 ms | 3290 (5 × 658) |
| `lwekem128` | 解封装 | 3.17 M | 1.51 ms | 660 | 1.51 ms | 3225 (5 × 645) |
| `lwekem256` | 密钥生成 | 6.31 M | 3.01 ms | 332 | 3.01 ms | 1650 (5 × 330) |
| `lwekem256` | 封装 | 6.25 M | 3.01 ms | 332 | 2.98 ms | 1660 (5 × 332) |
| `lwekem256` | 解封装 | 6.33 M | 3.02 ms | 331 | 3.02 ms | 1655 (5 × 331) |
| `lwekem512` | 密钥生成 | 19.96 M | 9.53 ms | 105 | 9.53 ms | 520 (5 × 104) |
| `lwekem512` | 封装 | 19.99 M | 9.55 ms | 105 | 9.55 ms | 525 (5 × 105) |
| `lwekem512` | 解封装 | 20.15 M | 9.63 ms | 104 | 9.63 ms | 520 (5 × 104) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `lwekem128` | 密钥生成 | 27929 | 1696 KiB | 1804 KiB |
| `lwekem128` | 封装 | 27929 | 1708 KiB | 1772 KiB |
| `lwekem128` | 解封装 | 27929 | 1700 KiB | 1800 KiB |
| `lwekem256` | 密钥生成 | 29217 | 1716 KiB | 1828 KiB |
| `lwekem256` | 封装 | 29217 | 1720 KiB | 1832 KiB |
| `lwekem256` | 解封装 | 29217 | 1708 KiB | 1832 KiB |
| `lwekem512` | 密钥生成 | 31193 | 1708 KiB | 1820 KiB |
| `lwekem512` | 封装 | 31193 | 1772 KiB | 1868 KiB |
| `lwekem512` | 解封装 | 31193 | 1776 KiB | 1860 KiB |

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
| `lwekem128` | 密钥生成 | 92% | 0.3% | drng 2, pseudoXOF 101 |
| `lwekem128` | 封装 | 93% | 0.1% | drng 1, pseudoXOF 102 |
| `lwekem128` | 解封装 | 91% | 0.0% | pseudoXOF 102 |
| `lwekem256` | 密钥生成 | 92% | 0.1% | drng 2, pseudoXOF 101 |
| `lwekem256` | 封装 | 93% | 0.1% | drng 1, pseudoXOF 102 |
| `lwekem256` | 解封装 | 92% | 0.0% | pseudoXOF 102 |
| `lwekem512` | 密钥生成 | 96% | 0.1% | drng 2, pseudoXOF 82 |
| `lwekem512` | 封装 | 96% | 0.0% | drng 1, pseudoXOF 83 |
| `lwekem512` | 解封装 | 95% | 0.0% | pseudoXOF 83 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `lwekem128` | KAT 日志（sha256 `377d59381a43b118…`） | `kat/kem-34/lwekem128.log` |
| `lwekem128` | 解封装计时 | `records/kem-34/lwekem128__dec.json` |
| `lwekem128` | 封装计时 | `records/kem-34/lwekem128__enc.json` |
| `lwekem128` | 密钥生成计时 | `records/kem-34/lwekem128__keygen.json` |
| `lwekem128` | 解封装哈希剖析 | `profile/kem-34/lwekem128__dec.json` |
| `lwekem128` | 封装哈希剖析 | `profile/kem-34/lwekem128__enc.json` |
| `lwekem128` | 密钥生成哈希剖析 | `profile/kem-34/lwekem128__keygen.json` |
| `lwekem256` | KAT 日志（sha256 `e6a8535cd995e1f3…`） | `kat/kem-34/lwekem256.log` |
| `lwekem256` | 解封装计时 | `records/kem-34/lwekem256__dec.json` |
| `lwekem256` | 封装计时 | `records/kem-34/lwekem256__enc.json` |
| `lwekem256` | 密钥生成计时 | `records/kem-34/lwekem256__keygen.json` |
| `lwekem256` | 解封装哈希剖析 | `profile/kem-34/lwekem256__dec.json` |
| `lwekem256` | 封装哈希剖析 | `profile/kem-34/lwekem256__enc.json` |
| `lwekem256` | 密钥生成哈希剖析 | `profile/kem-34/lwekem256__keygen.json` |
| `lwekem512` | KAT 日志（sha256 `cc8c40eebda05c93…`） | `kat/kem-34/lwekem512.log` |
| `lwekem512` | 解封装计时 | `records/kem-34/lwekem512__dec.json` |
| `lwekem512` | 封装计时 | `records/kem-34/lwekem512__enc.json` |
| `lwekem512` | 密钥生成计时 | `records/kem-34/lwekem512__keygen.json` |
| `lwekem512` | 解封装哈希剖析 | `profile/kem-34/lwekem512__dec.json` |
| `lwekem512` | 封装哈希剖析 | `profile/kem-34/lwekem512__enc.json` |
| `lwekem512` | 密钥生成哈希剖析 | `profile/kem-34/lwekem512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
