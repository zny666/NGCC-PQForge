# kem-38 UVW Key Encapsulation Mechanism：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-38` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560881697083392.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：UVW Key Encapsulation Mechanism
- 测量的实现版本：参考实现
- 参数集：`UVW-KEM-128`, `UVW-KEM-256`, `UVW-KEM-512`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-38/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `UVW-KEM-128` | 指南 | PASS |
| `UVW-KEM-256` | 指南 | PASS |
| `UVW-KEM-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `UVW-KEM-128` | keygen | 627.34 M | 301 ms | 3.33 | 300 ms | 100 (5 × 20) |
| `UVW-KEM-128` | enc | 987.6 k | 472 µs | 2.12e+03 | 471 µs | 11280 (5 × 2256) |
| `UVW-KEM-128` | dec | 1.36 G | 650 ms | 1.54 | 650 ms | 100 (5 × 20) |
| `UVW-KEM-256` | keygen | 4.82 G | 2.32 s | 0.431 | 2.32 s | 100 (5 × 20) |
| `UVW-KEM-256` | enc | 2.88 M | 1.38 ms | 727 | 1.38 ms | 3950 (5 × 790) |
| `UVW-KEM-256` | dec | 9.76 G | 4.69 s | 0.213 | 4.69 s | 100 (5 × 20) |
| `UVW-KEM-512` | keygen | 37.96 G | 18.2 s | 0.0549 | 18.2 s | 45 (5 × 9) |
| `UVW-KEM-512` | enc | 18.93 M | 9.08 ms | 110 | 9.08 ms | 555 (5 × 111) |
| `UVW-KEM-512` | dec | 62.33 G | 29.8 s | 0.0336 | 29.8 s | 30 (5 × 6) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `UVW-KEM-128` | keygen | 225041 | 1772 KiB | 4804 KiB |
| `UVW-KEM-128` | enc | 225041 | 2440 KiB | 4088 KiB |
| `UVW-KEM-128` | dec | 225041 | 7300 KiB | 7400 KiB |
| `UVW-KEM-256` | keygen | 769869 | 1760 KiB | 13988 KiB |
| `UVW-KEM-256` | enc | 769869 | 4732 KiB | 12176 KiB |
| `UVW-KEM-256` | dec | 769869 | 10728 KiB | 43984 KiB |
| `UVW-KEM-512` | keygen | 2952809 | 1784 KiB | 51212 KiB |
| `UVW-KEM-512` | enc | 2952809 | 14180 KiB | 44204 KiB |
| `UVW-KEM-512` | dec | 2952809 | 32464 KiB | 117524 KiB |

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
| `UVW-KEM-128` | keygen | 0.0% | 3.4% | drng 218 |
| `UVW-KEM-128` | enc | 14% | 21% | drng 3, pseudoXOF 4 |
| `UVW-KEM-128` | dec | 0.0% | 3.1% | drng 437, pseudoXOF 5 |
| `UVW-KEM-256` | keygen | 0.0% | 1.6% | drng 858 |
| `UVW-KEM-256` | enc | 9.5% | 8.6% | drng 3.4, pseudoXOF 4 |
| `UVW-KEM-256` | dec | 0.0% | 1.7% | drng 1.72e+03, pseudoXOF 5 |
| `UVW-KEM-512` | keygen | 0.0% | 0.8% | drng 3.42e+03 |
| `UVW-KEM-512` | enc | 3.9% | 2.3% | drng 5.37, pseudoXOF 4 |
| `UVW-KEM-512` | dec | 0.0% | 1.1% | drng 6.84e+03, pseudoXOF 5 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `UVW-KEM-128` | KAT 日志（sha256 `2c07ed6cab2aeb5e…`） | `kat/kem-38/UVW-KEM-128.log` |
| `UVW-KEM-128` | 解封装计时 | `records/kem-38/UVW-KEM-128__dec.json` |
| `UVW-KEM-128` | 封装计时 | `records/kem-38/UVW-KEM-128__enc.json` |
| `UVW-KEM-128` | 密钥生成计时 | `records/kem-38/UVW-KEM-128__keygen.json` |
| `UVW-KEM-128` | 解封装哈希剖析 | `profile/kem-38/UVW-KEM-128__dec.json` |
| `UVW-KEM-128` | 封装哈希剖析 | `profile/kem-38/UVW-KEM-128__enc.json` |
| `UVW-KEM-128` | 密钥生成哈希剖析 | `profile/kem-38/UVW-KEM-128__keygen.json` |
| `UVW-KEM-256` | KAT 日志（sha256 `67212b8474761006…`） | `kat/kem-38/UVW-KEM-256.log` |
| `UVW-KEM-256` | 解封装计时 | `records/kem-38/UVW-KEM-256__dec.json` |
| `UVW-KEM-256` | 封装计时 | `records/kem-38/UVW-KEM-256__enc.json` |
| `UVW-KEM-256` | 密钥生成计时 | `records/kem-38/UVW-KEM-256__keygen.json` |
| `UVW-KEM-256` | 解封装哈希剖析 | `profile/kem-38/UVW-KEM-256__dec.json` |
| `UVW-KEM-256` | 封装哈希剖析 | `profile/kem-38/UVW-KEM-256__enc.json` |
| `UVW-KEM-256` | 密钥生成哈希剖析 | `profile/kem-38/UVW-KEM-256__keygen.json` |
| `UVW-KEM-512` | KAT 日志（sha256 `7407063586e93524…`） | `kat/kem-38/UVW-KEM-512.log` |
| `UVW-KEM-512` | 解封装计时 | `records/kem-38/UVW-KEM-512__dec.json` |
| `UVW-KEM-512` | 封装计时 | `records/kem-38/UVW-KEM-512__enc.json` |
| `UVW-KEM-512` | 密钥生成计时 | `records/kem-38/UVW-KEM-512__keygen.json` |
| `UVW-KEM-512` | 解封装哈希剖析 | `profile/kem-38/UVW-KEM-512__dec.json` |
| `UVW-KEM-512` | 封装哈希剖析 | `profile/kem-38/UVW-KEM-512__enc.json` |
| `UVW-KEM-512` | 密钥生成哈希剖析 | `profile/kem-38/UVW-KEM-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
