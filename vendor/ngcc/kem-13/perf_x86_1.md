# kem-13 DKEM (Ding Key Encapsulation)：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-13` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844552327168.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：DKEM (Ding Key Encapsulation)
- 测量的实现版本：参考实现
- 参数集：`DKEM-128`, `DKEM-256`, `DKEM-512`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-13/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `DKEM-128` | 指南 | PASS |
| `DKEM-256` | 指南 | PASS |
| `DKEM-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `DKEM-128` | keygen | 199.1 k | 95.1 µs | 1.05e+04 | 95.1 µs | 46600 (5 × 9320) |
| `DKEM-128` | enc | 226.9 k | 108 µs | 9.23e+03 | 108 µs | 42680 (5 × 8536) |
| `DKEM-128` | dec | 254.3 k | 121 µs | 8.23e+03 | 121 µs | 38045 (5 × 7609) |
| `DKEM-256` | keygen | 594.4 k | 284 µs | 3.52e+03 | 284 µs | 16560 (5 × 3312) |
| `DKEM-256` | enc | 606.5 k | 290 µs | 3.45e+03 | 290 µs | 16495 (5 × 3299) |
| `DKEM-256` | dec | 653.3 k | 312 µs | 3.2e+03 | 312 µs | 15280 (5 × 3056) |
| `DKEM-512` | keygen | 2.04 M | 974 µs | 1.03e+03 | 973 µs | 4950 (5 × 990) |
| `DKEM-512` | enc | 2.12 M | 1.01 ms | 988 | 1.01 ms | 4795 (5 × 959) |
| `DKEM-512` | dec | 2.23 M | 1.07 ms | 938 | 1.07 ms | 4585 (5 × 917) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `DKEM-128` | keygen | 32573 | 1712 KiB | 1800 KiB |
| `DKEM-128` | enc | 32573 | 1708 KiB | 1808 KiB |
| `DKEM-128` | dec | 32573 | 1720 KiB | 1812 KiB |
| `DKEM-256` | keygen | 33637 | 1692 KiB | 1816 KiB |
| `DKEM-256` | enc | 33637 | 1720 KiB | 1808 KiB |
| `DKEM-256` | dec | 33637 | 1736 KiB | 1820 KiB |
| `DKEM-512` | keygen | 34957 | 1716 KiB | 1836 KiB |
| `DKEM-512` | enc | 34957 | 1764 KiB | 1852 KiB |
| `DKEM-512` | dec | 34957 | 1720 KiB | 1844 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `DKEM-128` | 800 | 1600 | 800 | 32 |
| `DKEM-256` | 1568 | 3136 | 1600 | 32 |
| `DKEM-512` | 3392 | 6784 | 3136 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only** — 默认 DKE_HASH=0；自带 SM3/HMAC 已编译但不可达；DKE_HASH=2 将切换至 SHAKE

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `DKEM-128` | keygen | 65% | 3.0% | drng 1, pseudoXOF 1, sm3hash 88.2 |
| `DKEM-128` | enc | 62% | 2.0% | drng 1, pseudoXOF 1, sm3hash 95 |
| `DKEM-128` | dec | 56% | 0.0% | pseudoXOF 1, sm3hash 96 |
| `DKEM-256` | keygen | 70% | 1.0% | drng 1, pseudoXOF 1, sm3hash 289 |
| `DKEM-256` | enc | 69% | 0.8% | drng 1, pseudoXOF 1, sm3hash 293 |
| `DKEM-256` | dec | 64% | 0.0% | pseudoXOF 1, sm3hash 294 |
| `DKEM-512` | keygen | 82% | 0.4% | drng 1, pseudoXOF 1, sm3hash 608 |
| `DKEM-512` | enc | 82% | 0.3% | drng 1, pseudoXOF 1, pseudohash 1, sm3hash 620 |
| `DKEM-512` | dec | 77% | 0.0% | pseudoXOF 1, pseudohash 2, sm3hash 620 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `DKEM-128` | KAT 日志（sha256 `5d562c75d5e0e73f…`） | `kat/kem-13/DKEM-128.log` |
| `DKEM-128` | 解封装计时 | `records/kem-13/DKEM-128__dec.json` |
| `DKEM-128` | 封装计时 | `records/kem-13/DKEM-128__enc.json` |
| `DKEM-128` | 密钥生成计时 | `records/kem-13/DKEM-128__keygen.json` |
| `DKEM-128` | 解封装哈希剖析 | `profile/kem-13/DKEM-128__dec.json` |
| `DKEM-128` | 封装哈希剖析 | `profile/kem-13/DKEM-128__enc.json` |
| `DKEM-128` | 密钥生成哈希剖析 | `profile/kem-13/DKEM-128__keygen.json` |
| `DKEM-256` | KAT 日志（sha256 `4d40d7612360bd24…`） | `kat/kem-13/DKEM-256.log` |
| `DKEM-256` | 解封装计时 | `records/kem-13/DKEM-256__dec.json` |
| `DKEM-256` | 封装计时 | `records/kem-13/DKEM-256__enc.json` |
| `DKEM-256` | 密钥生成计时 | `records/kem-13/DKEM-256__keygen.json` |
| `DKEM-256` | 解封装哈希剖析 | `profile/kem-13/DKEM-256__dec.json` |
| `DKEM-256` | 封装哈希剖析 | `profile/kem-13/DKEM-256__enc.json` |
| `DKEM-256` | 密钥生成哈希剖析 | `profile/kem-13/DKEM-256__keygen.json` |
| `DKEM-512` | KAT 日志（sha256 `d5f1e14ee51a703e…`） | `kat/kem-13/DKEM-512.log` |
| `DKEM-512` | 解封装计时 | `records/kem-13/DKEM-512__dec.json` |
| `DKEM-512` | 封装计时 | `records/kem-13/DKEM-512__enc.json` |
| `DKEM-512` | 密钥生成计时 | `records/kem-13/DKEM-512__keygen.json` |
| `DKEM-512` | 解封装哈希剖析 | `profile/kem-13/DKEM-512__dec.json` |
| `DKEM-512` | 封装哈希剖析 | `profile/kem-13/DKEM-512__enc.json` |
| `DKEM-512` | 密钥生成哈希剖析 | `profile/kem-13/DKEM-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
