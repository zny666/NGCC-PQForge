# kem-16 HARE：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-16` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844942397440.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：HARE
- 测量的实现版本：参考实现
- 参数集：`HARE-128-kr`, `HARE-256-kr`, `HARE-384-kr`, `HARE-512-kr`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-16/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `HARE-128-kr` | 指南 | PASS |
| `HARE-256-kr` | 指南 | PASS |
| `HARE-384-kr` | 指南 | PASS |
| `HARE-512-kr` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `HARE-128-kr` | keygen | 5.89 M | 2.82 ms | 355 | 2.82 ms | 1740 (5 × 348) |
| `HARE-128-kr` | enc | 12.93 M | 6.18 ms | 162 | 6.18 ms | 810 (5 × 162) |
| `HARE-128-kr` | dec | 19.48 M | 9.3 ms | 107 | 9.3 ms | 535 (5 × 107) |
| `HARE-256-kr` | keygen | 26.13 M | 12.5 ms | 80.1 | 12.5 ms | 400 (5 × 80) |
| `HARE-256-kr` | enc | 55.20 M | 26.4 ms | 37.9 | 26.4 ms | 190 (5 × 38) |
| `HARE-256-kr` | dec | 84.79 M | 40.5 ms | 24.7 | 40.5 ms | 125 (5 × 25) |
| `HARE-384-kr` | keygen | 78.03 M | 37.3 ms | 26.8 | 37.3 ms | 135 (5 × 27) |
| `HARE-384-kr` | enc | 161.95 M | 77.4 ms | 12.9 | 77.4 ms | 100 (5 × 20) |
| `HARE-384-kr` | dec | 244.38 M | 117 ms | 8.56 | 117 ms | 100 (5 × 20) |
| `HARE-512-kr` | keygen | 166.96 M | 79.8 ms | 12.5 | 79.8 ms | 100 (5 × 20) |
| `HARE-512-kr` | enc | 342.73 M | 164 ms | 6.11 | 164 ms | 100 (5 × 20) |
| `HARE-512-kr` | dec | 519.62 M | 250 ms | 4.01 | 248 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `HARE-128-kr` | keygen | 50013 | 1724 KiB | 1852 KiB |
| `HARE-128-kr` | enc | 50013 | 1804 KiB | 1872 KiB |
| `HARE-128-kr` | dec | 50013 | 1824 KiB | 1892 KiB |
| `HARE-256-kr` | keygen | 50661 | 1748 KiB | 1992 KiB |
| `HARE-256-kr` | enc | 50661 | 1928 KiB | 2028 KiB |
| `HARE-256-kr` | dec | 50661 | 1960 KiB | 2048 KiB |
| `HARE-384-kr` | keygen | 51013 | 1748 KiB | 2096 KiB |
| `HARE-384-kr` | enc | 51013 | 2124 KiB | 2196 KiB |
| `HARE-384-kr` | dec | 51013 | 2204 KiB | 2272 KiB |
| `HARE-512-kr` | keygen | 51917 | 1804 KiB | 2336 KiB |
| `HARE-512-kr` | enc | 51917 | 2376 KiB | 2448 KiB |
| `HARE-512-kr` | dec | 51917 | 2540 KiB | 2624 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `HARE-128-kr` | 2629 | 2677 | 4688 | 16 |
| `HARE-256-kr` | 6580 | 6676 | 11790 | 32 |
| `HARE-384-kr` | 13157 | 13301 | 23693 | 48 |
| `HARE-512-kr` | 21812 | 22004 | 39294 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only** — 仅使用 pseudoXOF（每次调用重新计算前缀）；位于 _shared/

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `HARE-128-kr` | keygen | 3.0% | 0.1% | drng 1, pseudoXOF 6.41 |
| `HARE-128-kr` | enc | 2.3% | 0.1% | drng 2, pseudoXOF 6 |
| `HARE-128-kr` | dec | 2.1% | 0.0% | pseudoXOF 8 |
| `HARE-256-kr` | keygen | 1.5% | 0.0% | drng 1, pseudoXOF 6.47 |
| `HARE-256-kr` | enc | 1.1% | 0.0% | drng 2, pseudoXOF 6 |
| `HARE-256-kr` | dec | 1.1% | 0.0% | pseudoXOF 8 |
| `HARE-384-kr` | keygen | 1.1% | 0.0% | drng 1, pseudoXOF 7.52 |
| `HARE-384-kr` | enc | 0.9% | 0.0% | drng 2, pseudoXOF 6 |
| `HARE-384-kr` | dec | 1.0% | 0.0% | pseudoXOF 9 |
| `HARE-512-kr` | keygen | 1.5% | 0.0% | drng 1, pseudoXOF 7.54 |
| `HARE-512-kr` | enc | 1.0% | 0.0% | drng 2, pseudoXOF 6 |
| `HARE-512-kr` | dec | 1.0% | 0.0% | pseudoXOF 9 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `HARE-128-kr` | KAT 日志（sha256 `bf17fa8aef5af610…`） | `kat/kem-16/HARE-128-kr.log` |
| `HARE-128-kr` | 解封装计时 | `records/kem-16/HARE-128-kr__dec.json` |
| `HARE-128-kr` | 封装计时 | `records/kem-16/HARE-128-kr__enc.json` |
| `HARE-128-kr` | 密钥生成计时 | `records/kem-16/HARE-128-kr__keygen.json` |
| `HARE-128-kr` | 解封装哈希剖析 | `profile/kem-16/HARE-128-kr__dec.json` |
| `HARE-128-kr` | 封装哈希剖析 | `profile/kem-16/HARE-128-kr__enc.json` |
| `HARE-128-kr` | 密钥生成哈希剖析 | `profile/kem-16/HARE-128-kr__keygen.json` |
| `HARE-256-kr` | KAT 日志（sha256 `64fea5eaebf9c25a…`） | `kat/kem-16/HARE-256-kr.log` |
| `HARE-256-kr` | 解封装计时 | `records/kem-16/HARE-256-kr__dec.json` |
| `HARE-256-kr` | 封装计时 | `records/kem-16/HARE-256-kr__enc.json` |
| `HARE-256-kr` | 密钥生成计时 | `records/kem-16/HARE-256-kr__keygen.json` |
| `HARE-256-kr` | 解封装哈希剖析 | `profile/kem-16/HARE-256-kr__dec.json` |
| `HARE-256-kr` | 封装哈希剖析 | `profile/kem-16/HARE-256-kr__enc.json` |
| `HARE-256-kr` | 密钥生成哈希剖析 | `profile/kem-16/HARE-256-kr__keygen.json` |
| `HARE-384-kr` | KAT 日志（sha256 `be4e5f21f7c669ff…`） | `kat/kem-16/HARE-384-kr.log` |
| `HARE-384-kr` | 解封装计时 | `records/kem-16/HARE-384-kr__dec.json` |
| `HARE-384-kr` | 封装计时 | `records/kem-16/HARE-384-kr__enc.json` |
| `HARE-384-kr` | 密钥生成计时 | `records/kem-16/HARE-384-kr__keygen.json` |
| `HARE-384-kr` | 解封装哈希剖析 | `profile/kem-16/HARE-384-kr__dec.json` |
| `HARE-384-kr` | 封装哈希剖析 | `profile/kem-16/HARE-384-kr__enc.json` |
| `HARE-384-kr` | 密钥生成哈希剖析 | `profile/kem-16/HARE-384-kr__keygen.json` |
| `HARE-512-kr` | KAT 日志（sha256 `ef300357ea81be4a…`） | `kat/kem-16/HARE-512-kr.log` |
| `HARE-512-kr` | 解封装计时 | `records/kem-16/HARE-512-kr__dec.json` |
| `HARE-512-kr` | 封装计时 | `records/kem-16/HARE-512-kr__enc.json` |
| `HARE-512-kr` | 密钥生成计时 | `records/kem-16/HARE-512-kr__keygen.json` |
| `HARE-512-kr` | 解封装哈希剖析 | `profile/kem-16/HARE-512-kr__dec.json` |
| `HARE-512-kr` | 封装哈希剖析 | `profile/kem-16/HARE-512-kr__enc.json` |
| `HARE-512-kr` | 密钥生成哈希剖析 | `profile/kem-16/HARE-512-kr__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
