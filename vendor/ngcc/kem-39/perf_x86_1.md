# kem-39 Weaver：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-39` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560890312183808.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Weaver
- 测量的实现版本：参考实现
- 参数集：`WeaverKEM-128`, `WeaverKEM-256`, `WeaverKEM-512`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-39/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `WeaverKEM-128` | 指南 | PASS |
| `WeaverKEM-256` | 指南 | PASS |
| `WeaverKEM-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `WeaverKEM-128` | keygen | 545.1 k | 260 µs | 3.84e+03 | 260 µs | 17140 (5 × 3428) |
| `WeaverKEM-128` | enc | 585.8 k | 280 µs | 3.57e+03 | 280 µs | 17000 (5 × 3400) |
| `WeaverKEM-128` | dec | 610.9 k | 292 µs | 3.43e+03 | 292 µs | 16635 (5 × 3327) |
| `WeaverKEM-256` | keygen | 845.7 k | 404 µs | 2.48e+03 | 404 µs | 11670 (5 × 2334) |
| `WeaverKEM-256` | enc | 952.3 k | 455 µs | 2.2e+03 | 455 µs | 10645 (5 × 2129) |
| `WeaverKEM-256` | dec | 956.1 k | 457 µs | 2.19e+03 | 457 µs | 10465 (5 × 2093) |
| `WeaverKEM-512` | keygen | 2.74 M | 1.31 ms | 763 | 1.31 ms | 3710 (5 × 742) |
| `WeaverKEM-512` | enc | 3.18 M | 1.52 ms | 658 | 1.52 ms | 3225 (5 × 645) |
| `WeaverKEM-512` | dec | 3.23 M | 1.54 ms | 649 | 1.54 ms | 3135 (5 × 627) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `WeaverKEM-128` | keygen | 37173 | 1712 KiB | 1804 KiB |
| `WeaverKEM-128` | enc | 37173 | 1728 KiB | 1820 KiB |
| `WeaverKEM-128` | dec | 37173 | 1716 KiB | 1828 KiB |
| `WeaverKEM-256` | keygen | 42149 | 1704 KiB | 1816 KiB |
| `WeaverKEM-256` | enc | 42149 | 1748 KiB | 1816 KiB |
| `WeaverKEM-256` | dec | 42149 | 1736 KiB | 1812 KiB |
| `WeaverKEM-512` | keygen | 47821 | 1720 KiB | 1848 KiB |
| `WeaverKEM-512` | enc | 47821 | 1776 KiB | 1856 KiB |
| `WeaverKEM-512` | dec | 47821 | 1756 KiB | 1872 KiB |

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
| `WeaverKEM-128` | keygen | 82% | 1.1% | drng 1, pseudoXOF 31, sm3hash 1 |
| `WeaverKEM-128` | enc | 81% | 0.8% | drng 1, pseudoXOF 36, sm3hash 1 |
| `WeaverKEM-128` | dec | 78% | 0.0% | pseudoXOF 37 |
| `WeaverKEM-256` | keygen | 76% | 0.7% | drng 1, pseudoXOF 21, pseudohash 1 |
| `WeaverKEM-256` | enc | 71% | 0.5% | drng 1, pseudoXOF 25, pseudohash 1 |
| `WeaverKEM-256` | dec | 68% | 0.0% | pseudoXOF 26 |
| `WeaverKEM-512` | keygen | 82% | 0.3% | drng 1, pseudoXOF 21, pseudohash 1 |
| `WeaverKEM-512` | enc | 77% | 0.2% | drng 1, pseudoXOF 29, pseudohash 1 |
| `WeaverKEM-512` | dec | 76% | 0.0% | pseudoXOF 30 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `WeaverKEM-128` | KAT 日志（sha256 `4c6584c21c5804b2…`） | `kat/kem-39/WeaverKEM-128.log` |
| `WeaverKEM-128` | 解封装计时 | `records/kem-39/WeaverKEM-128__dec.json` |
| `WeaverKEM-128` | 封装计时 | `records/kem-39/WeaverKEM-128__enc.json` |
| `WeaverKEM-128` | 密钥生成计时 | `records/kem-39/WeaverKEM-128__keygen.json` |
| `WeaverKEM-128` | 解封装哈希剖析 | `profile/kem-39/WeaverKEM-128__dec.json` |
| `WeaverKEM-128` | 封装哈希剖析 | `profile/kem-39/WeaverKEM-128__enc.json` |
| `WeaverKEM-128` | 密钥生成哈希剖析 | `profile/kem-39/WeaverKEM-128__keygen.json` |
| `WeaverKEM-256` | KAT 日志（sha256 `414608167f012e68…`） | `kat/kem-39/WeaverKEM-256.log` |
| `WeaverKEM-256` | 解封装计时 | `records/kem-39/WeaverKEM-256__dec.json` |
| `WeaverKEM-256` | 封装计时 | `records/kem-39/WeaverKEM-256__enc.json` |
| `WeaverKEM-256` | 密钥生成计时 | `records/kem-39/WeaverKEM-256__keygen.json` |
| `WeaverKEM-256` | 解封装哈希剖析 | `profile/kem-39/WeaverKEM-256__dec.json` |
| `WeaverKEM-256` | 封装哈希剖析 | `profile/kem-39/WeaverKEM-256__enc.json` |
| `WeaverKEM-256` | 密钥生成哈希剖析 | `profile/kem-39/WeaverKEM-256__keygen.json` |
| `WeaverKEM-512` | KAT 日志（sha256 `4571a836057380ec…`） | `kat/kem-39/WeaverKEM-512.log` |
| `WeaverKEM-512` | 解封装计时 | `records/kem-39/WeaverKEM-512__dec.json` |
| `WeaverKEM-512` | 封装计时 | `records/kem-39/WeaverKEM-512__enc.json` |
| `WeaverKEM-512` | 密钥生成计时 | `records/kem-39/WeaverKEM-512__keygen.json` |
| `WeaverKEM-512` | 解封装哈希剖析 | `profile/kem-39/WeaverKEM-512__dec.json` |
| `WeaverKEM-512` | 封装哈希剖析 | `profile/kem-39/WeaverKEM-512__enc.json` |
| `WeaverKEM-512` | 密钥生成哈希剖析 | `profile/kem-39/WeaverKEM-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
