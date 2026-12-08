# kem-21 MAMBA-Viper：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-21` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560854052425728.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：MAMBA-Viper
- 测量的实现版本：参考实现
- 参数集：`MAMBA-Viper-128`, `MAMBA-Viper-192`, `MAMBA-Viper-256`, `MAMBA-Viper-384`, `MAMBA-Viper-512`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-21/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `MAMBA-Viper-128` | 指南 | PASS |
| `MAMBA-Viper-192` | 指南 | PASS |
| `MAMBA-Viper-256` | 指南 | PASS |
| `MAMBA-Viper-384` | 指南 | PASS |
| `MAMBA-Viper-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `MAMBA-Viper-128` | keygen | 225.5 k | 108 µs | 9.27e+03 | 108 µs | 41265 (5 × 8253) |
| `MAMBA-Viper-128` | enc | 349.4 k | 167 µs | 5.99e+03 | 167 µs | 28820 (5 × 5764) |
| `MAMBA-Viper-128` | dec | 422.5 k | 202 µs | 4.95e+03 | 202 µs | 23745 (5 × 4749) |
| `MAMBA-Viper-192` | keygen | 479.3 k | 229 µs | 4.36e+03 | 229 µs | 20505 (5 × 4101) |
| `MAMBA-Viper-192` | enc | 654.3 k | 313 µs | 3.2e+03 | 313 µs | 13615 (5 × 2723) |
| `MAMBA-Viper-192` | dec | 747.5 k | 358 µs | 2.8e+03 | 358 µs | 13695 (5 × 2739) |
| `MAMBA-Viper-256` | keygen | 798.2 k | 382 µs | 2.62e+03 | 382 µs | 12555 (5 × 2511) |
| `MAMBA-Viper-256` | enc | 1.01 M | 485 µs | 2.06e+03 | 485 µs | 10130 (5 × 2026) |
| `MAMBA-Viper-256` | dec | 1.12 M | 537 µs | 1.86e+03 | 537 µs | 9165 (5 × 1833) |
| `MAMBA-Viper-384` | keygen | 2.35 M | 1.12 ms | 891 | 1.12 ms | 4325 (5 × 865) |
| `MAMBA-Viper-384` | enc | 2.70 M | 1.29 ms | 774 | 1.29 ms | 3870 (5 × 774) |
| `MAMBA-Viper-384` | dec | 2.88 M | 1.38 ms | 727 | 1.38 ms | 3590 (5 × 718) |
| `MAMBA-Viper-512` | keygen | 3.79 M | 1.81 ms | 552 | 1.81 ms | 2705 (5 × 541) |
| `MAMBA-Viper-512` | enc | 4.24 M | 2.03 ms | 494 | 2.03 ms | 2460 (5 × 492) |
| `MAMBA-Viper-512` | dec | 4.45 M | 2.13 ms | 470 | 2.13 ms | 2290 (5 × 458) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `MAMBA-Viper-128` | keygen | 39025 | 1700 KiB | 1796 KiB |
| `MAMBA-Viper-128` | enc | 39025 | 1732 KiB | 1796 KiB |
| `MAMBA-Viper-128` | dec | 39025 | 1732 KiB | 1796 KiB |
| `MAMBA-Viper-192` | keygen | 38849 | 1700 KiB | 1780 KiB |
| `MAMBA-Viper-192` | enc | 38849 | 1736 KiB | 1804 KiB |
| `MAMBA-Viper-192` | dec | 38849 | 1740 KiB | 1808 KiB |
| `MAMBA-Viper-256` | keygen | 39025 | 1704 KiB | 1816 KiB |
| `MAMBA-Viper-256` | enc | 39025 | 1736 KiB | 1804 KiB |
| `MAMBA-Viper-256` | dec | 39025 | 1744 KiB | 1836 KiB |
| `MAMBA-Viper-384` | keygen | 39297 | 1708 KiB | 1832 KiB |
| `MAMBA-Viper-384` | enc | 39297 | 1768 KiB | 1888 KiB |
| `MAMBA-Viper-384` | dec | 39297 | 1784 KiB | 1884 KiB |
| `MAMBA-Viper-512` | keygen | 39425 | 1716 KiB | 1900 KiB |
| `MAMBA-Viper-512` | enc | 39425 | 1800 KiB | 1924 KiB |
| `MAMBA-Viper-512` | dec | 39425 | 1812 KiB | 1884 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `MAMBA-Viper-128` | 608 | 1424 | 736 | 16 |
| `MAMBA-Viper-192` | 992 | 2200 | 1088 | 24 |
| `MAMBA-Viper-256` | 1312 | 2912 | 1472 | 32 |
| `MAMBA-Viper-384` | 2496 | 5488 | 2656 | 48 |
| `MAMBA-Viper-512` | 3200 | 7040 | 3456 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only** — `shake*` 名称对应 pseudoXOF 的包装函数

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `MAMBA-Viper-128` | keygen | 46% | 6.1% | drng 3, pseudoXOF 8 |
| `MAMBA-Viper-128` | enc | 48% | 1.3% | drng 1, pseudoXOF 14 |
| `MAMBA-Viper-128` | dec | 46% | 0.0% | pseudoXOF 12 |
| `MAMBA-Viper-192` | keygen | 48% | 2.9% | drng 3, pseudoXOF 14 |
| `MAMBA-Viper-192` | enc | 47% | 0.7% | drng 1, pseudoXOF 20 |
| `MAMBA-Viper-192` | dec | 43% | 0.0% | pseudoXOF 18 |
| `MAMBA-Viper-256` | keygen | 47% | 1.7% | drng 3, pseudoXOF 22 |
| `MAMBA-Viper-256` | enc | 45% | 0.5% | drng 1, pseudoXOF 28 |
| `MAMBA-Viper-256` | dec | 42% | 0.0% | pseudoXOF 26 |
| `MAMBA-Viper-384` | keygen | 47% | 0.6% | drng 3, pseudoXOF 58 |
| `MAMBA-Viper-384` | enc | 46% | 0.2% | drng 1, pseudoXOF 64 |
| `MAMBA-Viper-384` | dec | 43% | 0.0% | pseudoXOF 62 |
| `MAMBA-Viper-512` | keygen | 46% | 0.4% | drng 3, pseudoXOF 92 |
| `MAMBA-Viper-512` | enc | 45% | 0.1% | drng 1, pseudoXOF 98 |
| `MAMBA-Viper-512` | dec | 43% | 0.0% | pseudoXOF 96 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `MAMBA-Viper-128` | KAT 日志（sha256 `c929a08da4556dde…`） | `kat/kem-21/MAMBA-Viper-128.log` |
| `MAMBA-Viper-128` | 解封装计时 | `records/kem-21/MAMBA-Viper-128__dec.json` |
| `MAMBA-Viper-128` | 封装计时 | `records/kem-21/MAMBA-Viper-128__enc.json` |
| `MAMBA-Viper-128` | 密钥生成计时 | `records/kem-21/MAMBA-Viper-128__keygen.json` |
| `MAMBA-Viper-128` | 解封装哈希剖析 | `profile/kem-21/MAMBA-Viper-128__dec.json` |
| `MAMBA-Viper-128` | 封装哈希剖析 | `profile/kem-21/MAMBA-Viper-128__enc.json` |
| `MAMBA-Viper-128` | 密钥生成哈希剖析 | `profile/kem-21/MAMBA-Viper-128__keygen.json` |
| `MAMBA-Viper-192` | KAT 日志（sha256 `7989ee0a5a1d29d4…`） | `kat/kem-21/MAMBA-Viper-192.log` |
| `MAMBA-Viper-192` | 解封装计时 | `records/kem-21/MAMBA-Viper-192__dec.json` |
| `MAMBA-Viper-192` | 封装计时 | `records/kem-21/MAMBA-Viper-192__enc.json` |
| `MAMBA-Viper-192` | 密钥生成计时 | `records/kem-21/MAMBA-Viper-192__keygen.json` |
| `MAMBA-Viper-192` | 解封装哈希剖析 | `profile/kem-21/MAMBA-Viper-192__dec.json` |
| `MAMBA-Viper-192` | 封装哈希剖析 | `profile/kem-21/MAMBA-Viper-192__enc.json` |
| `MAMBA-Viper-192` | 密钥生成哈希剖析 | `profile/kem-21/MAMBA-Viper-192__keygen.json` |
| `MAMBA-Viper-256` | KAT 日志（sha256 `4973cbbfe3b158d6…`） | `kat/kem-21/MAMBA-Viper-256.log` |
| `MAMBA-Viper-256` | 解封装计时 | `records/kem-21/MAMBA-Viper-256__dec.json` |
| `MAMBA-Viper-256` | 封装计时 | `records/kem-21/MAMBA-Viper-256__enc.json` |
| `MAMBA-Viper-256` | 密钥生成计时 | `records/kem-21/MAMBA-Viper-256__keygen.json` |
| `MAMBA-Viper-256` | 解封装哈希剖析 | `profile/kem-21/MAMBA-Viper-256__dec.json` |
| `MAMBA-Viper-256` | 封装哈希剖析 | `profile/kem-21/MAMBA-Viper-256__enc.json` |
| `MAMBA-Viper-256` | 密钥生成哈希剖析 | `profile/kem-21/MAMBA-Viper-256__keygen.json` |
| `MAMBA-Viper-384` | KAT 日志（sha256 `19a9309b0ce2dbaa…`） | `kat/kem-21/MAMBA-Viper-384.log` |
| `MAMBA-Viper-384` | 解封装计时 | `records/kem-21/MAMBA-Viper-384__dec.json` |
| `MAMBA-Viper-384` | 封装计时 | `records/kem-21/MAMBA-Viper-384__enc.json` |
| `MAMBA-Viper-384` | 密钥生成计时 | `records/kem-21/MAMBA-Viper-384__keygen.json` |
| `MAMBA-Viper-384` | 解封装哈希剖析 | `profile/kem-21/MAMBA-Viper-384__dec.json` |
| `MAMBA-Viper-384` | 封装哈希剖析 | `profile/kem-21/MAMBA-Viper-384__enc.json` |
| `MAMBA-Viper-384` | 密钥生成哈希剖析 | `profile/kem-21/MAMBA-Viper-384__keygen.json` |
| `MAMBA-Viper-512` | KAT 日志（sha256 `285cfc3817b9d9a8…`） | `kat/kem-21/MAMBA-Viper-512.log` |
| `MAMBA-Viper-512` | 解封装计时 | `records/kem-21/MAMBA-Viper-512__dec.json` |
| `MAMBA-Viper-512` | 封装计时 | `records/kem-21/MAMBA-Viper-512__enc.json` |
| `MAMBA-Viper-512` | 密钥生成计时 | `records/kem-21/MAMBA-Viper-512__keygen.json` |
| `MAMBA-Viper-512` | 解封装哈希剖析 | `profile/kem-21/MAMBA-Viper-512__dec.json` |
| `MAMBA-Viper-512` | 封装哈希剖析 | `profile/kem-21/MAMBA-Viper-512__enc.json` |
| `MAMBA-Viper-512` | 密钥生成哈希剖析 | `profile/kem-21/MAMBA-Viper-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
