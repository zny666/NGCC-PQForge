# kem-10 C-Multi-UR-AG：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-10` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844149673984.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：C-Multi-UR-AG
- 实测实现版本：参考实现
- 参数集：`CMultiURAG-128`, `CMultiURAG-256`, `CMultiURAG-512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-10/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `CMultiURAG-128` | 指南 | PASS |
| `CMultiURAG-256` | 指南 | PASS |
| `CMultiURAG-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `CMultiURAG-128` | 密钥生成 | 12.19 M | 5.82 ms | 172 | 5.82 ms | 850 (5 × 170) |
| `CMultiURAG-128` | 封装 | 23.60 M | 11.3 ms | 88.7 | 11.3 ms | 445 (5 × 89) |
| `CMultiURAG-128` | 解封装 | 128.36 M | 61.3 ms | 16.3 | 61.3 ms | 100 (5 × 20) |
| `CMultiURAG-256` | 密钥生成 | 37.54 M | 17.9 ms | 55.7 | 17.9 ms | 280 (5 × 56) |
| `CMultiURAG-256` | 封装 | 55.27 M | 26.4 ms | 37.9 | 26.4 ms | 190 (5 × 38) |
| `CMultiURAG-256` | 解封装 | 339.59 M | 164 ms | 6.12 | 162 ms | 100 (5 × 20) |
| `CMultiURAG-512` | 密钥生成 | 165.29 M | 79 ms | 12.7 | 79 ms | 100 (5 × 20) |
| `CMultiURAG-512` | 封装 | 240.27 M | 115 ms | 8.71 | 115 ms | 100 (5 × 20) |
| `CMultiURAG-512` | 解封装 | 1.45 G | 693 ms | 1.44 | 693 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CMultiURAG-128` | 密钥生成 | 142445 | 1732 KiB | 1944 KiB |
| `CMultiURAG-128` | 封装 | 142445 | 1940 KiB | 2032 KiB |
| `CMultiURAG-128` | 解封装 | 142445 | 1948 KiB | 2024 KiB |
| `CMultiURAG-256` | 密钥生成 | 142273 | 1776 KiB | 2012 KiB |
| `CMultiURAG-256` | 封装 | 142273 | 2032 KiB | 2140 KiB |
| `CMultiURAG-256` | 解封装 | 142273 | 2088 KiB | 2196 KiB |
| `CMultiURAG-512` | 密钥生成 | 143369 | 1836 KiB | 2236 KiB |
| `CMultiURAG-512` | 封装 | 143369 | 2376 KiB | 2496 KiB |
| `CMultiURAG-512` | 解封装 | 143369 | 2476 KiB | 2628 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `CMultiURAG-128` | 3866 | 3960 | 7332 | 64 |
| `CMultiURAG-256` | 10780 | 10892 | 15304 | 64 |
| `CMultiURAG-512` | 28866 | 29021 | 40926 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**，自带 fips202.c 已编译，但 API 无法到达该代码

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `CMultiURAG-128` | 密钥生成 | 0.0% | 6.8% | drng 44 |
| `CMultiURAG-128` | 封装 | 2.8% | 3.7% | drng 45, pseudohash 2 |
| `CMultiURAG-128` | 解封装 | 0.5% | 1.4% | drng 85, pseudohash 2 |
| `CMultiURAG-256` | 密钥生成 | 0.0% | 5.2% | drng 54 |
| `CMultiURAG-256` | 封装 | 2.9% | 3.6% | drng 55, pseudohash 2 |
| `CMultiURAG-256` | 解封装 | 0.5% | 1.2% | drng 105, pseudohash 2 |
| `CMultiURAG-512` | 密钥生成 | 0.0% | 3.4% | drng 76 |
| `CMultiURAG-512` | 封装 | 1.8% | 2.4% | drng 77, pseudohash 2 |
| `CMultiURAG-512` | 解封装 | 0.3% | 0.8% | drng 149, pseudohash 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CMultiURAG-128` | KAT 日志（sha256 `b9d9f1686a50cd41…`） | `kat/kem-10/CMultiURAG-128.log` |
| `CMultiURAG-128` | 解封装计时 | `records/kem-10/CMultiURAG-128__dec.json` |
| `CMultiURAG-128` | 封装计时 | `records/kem-10/CMultiURAG-128__enc.json` |
| `CMultiURAG-128` | 密钥生成计时 | `records/kem-10/CMultiURAG-128__keygen.json` |
| `CMultiURAG-128` | 解封装哈希剖析 | `profile/kem-10/CMultiURAG-128__dec.json` |
| `CMultiURAG-128` | 封装哈希剖析 | `profile/kem-10/CMultiURAG-128__enc.json` |
| `CMultiURAG-128` | 密钥生成哈希剖析 | `profile/kem-10/CMultiURAG-128__keygen.json` |
| `CMultiURAG-256` | KAT 日志（sha256 `e4dbd28c00cff934…`） | `kat/kem-10/CMultiURAG-256.log` |
| `CMultiURAG-256` | 解封装计时 | `records/kem-10/CMultiURAG-256__dec.json` |
| `CMultiURAG-256` | 封装计时 | `records/kem-10/CMultiURAG-256__enc.json` |
| `CMultiURAG-256` | 密钥生成计时 | `records/kem-10/CMultiURAG-256__keygen.json` |
| `CMultiURAG-256` | 解封装哈希剖析 | `profile/kem-10/CMultiURAG-256__dec.json` |
| `CMultiURAG-256` | 封装哈希剖析 | `profile/kem-10/CMultiURAG-256__enc.json` |
| `CMultiURAG-256` | 密钥生成哈希剖析 | `profile/kem-10/CMultiURAG-256__keygen.json` |
| `CMultiURAG-512` | KAT 日志（sha256 `1e04ca9f582e5fc1…`） | `kat/kem-10/CMultiURAG-512.log` |
| `CMultiURAG-512` | 解封装计时 | `records/kem-10/CMultiURAG-512__dec.json` |
| `CMultiURAG-512` | 封装计时 | `records/kem-10/CMultiURAG-512__enc.json` |
| `CMultiURAG-512` | 密钥生成计时 | `records/kem-10/CMultiURAG-512__keygen.json` |
| `CMultiURAG-512` | 解封装哈希剖析 | `profile/kem-10/CMultiURAG-512__dec.json` |
| `CMultiURAG-512` | 封装哈希剖析 | `profile/kem-10/CMultiURAG-512__enc.json` |
| `CMultiURAG-512` | 密钥生成哈希剖析 | `profile/kem-10/CMultiURAG-512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
