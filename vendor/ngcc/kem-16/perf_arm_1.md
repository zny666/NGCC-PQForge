# kem-16 HARE：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-16` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844942397440.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：HARE
- 测量的实现版本：参考实现
- 参数集：`HARE-128-kr`, `HARE-256-kr`, `HARE-384-kr`, `HARE-512-kr`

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
| `HARE-128-kr` | keygen | 4.13 M | 1.53 ms | 652 | 1.53 ms | 1905 (5 × 381) |
| `HARE-128-kr` | enc | 9.54 M | 3.54 ms | 283 | 3.54 ms | 875 (5 × 175) |
| `HARE-128-kr` | dec | 14.16 M | 5.25 ms | 190 | 5.25 ms | 600 (5 × 120) |
| `HARE-256-kr` | keygen | 15.89 M | 5.9 ms | 170 | 5.89 ms | 530 (5 × 106) |
| `HARE-256-kr` | enc | 34.95 M | 13 ms | 77.1 | 13 ms | 245 (5 × 49) |
| `HARE-256-kr` | dec | 53.12 M | 19.7 ms | 50.7 | 19.7 ms | 165 (5 × 33) |
| `HARE-384-kr` | keygen | 47.23 M | 17.5 ms | 57.1 | 17.5 ms | 180 (5 × 36) |
| `HARE-384-kr` | enc | 100.50 M | 37.3 ms | 26.8 | 37.3 ms | 100 (5 × 20) |
| `HARE-384-kr` | dec | 150.39 M | 55.8 ms | 17.9 | 55.8 ms | 100 (5 × 20) |
| `HARE-512-kr` | keygen | 100.69 M | 37.4 ms | 26.8 | 37.4 ms | 100 (5 × 20) |
| `HARE-512-kr` | enc | 210.06 M | 77.9 ms | 12.8 | 77.9 ms | 100 (5 × 20) |
| `HARE-512-kr` | dec | 316.46 M | 117 ms | 8.52 | 117 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `HARE-128-kr` | keygen | 46944 | 1448 KiB | 1576 KiB |
| `HARE-128-kr` | enc | 46944 | 1516 KiB | 1584 KiB |
| `HARE-128-kr` | dec | 46944 | 1532 KiB | 1600 KiB |
| `HARE-256-kr` | keygen | 51664 | 1464 KiB | 1684 KiB |
| `HARE-256-kr` | enc | 51664 | 1644 KiB | 3756 KiB |
| `HARE-256-kr` | dec | 51664 | 1684 KiB | 1752 KiB |
| `HARE-384-kr` | keygen | 52304 | 1492 KiB | 1836 KiB |
| `HARE-384-kr` | enc | 52304 | 1844 KiB | 1916 KiB |
| `HARE-384-kr` | dec | 52304 | 1932 KiB | 2000 KiB |
| `HARE-512-kr` | keygen | 52824 | 3488 KiB | 4032 KiB |
| `HARE-512-kr` | enc | 52824 | 4080 KiB | 4144 KiB |
| `HARE-512-kr` | dec | 52824 | 4232 KiB | 4296 KiB |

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
| `HARE-128-kr` | keygen | 4.5% | 0.1% | drng 1, pseudoXOF 6.39 |
| `HARE-128-kr` | enc | 3.2% | 0.1% | drng 2, pseudoXOF 6 |
| `HARE-128-kr` | dec | 3.0% | 0.0% | pseudoXOF 8 |
| `HARE-256-kr` | keygen | 2.4% | 0.0% | drng 1, pseudoXOF 6.55 |
| `HARE-256-kr` | enc | 1.7% | 0.0% | drng 2, pseudoXOF 6 |
| `HARE-256-kr` | dec | 1.6% | 0.0% | pseudoXOF 8 |
| `HARE-384-kr` | keygen | 1.7% | 0.0% | drng 1, pseudoXOF 7.58 |
| `HARE-384-kr` | enc | 1.4% | 0.0% | drng 2, pseudoXOF 6 |
| `HARE-384-kr` | dec | 1.6% | 0.0% | pseudoXOF 9 |
| `HARE-512-kr` | keygen | 2.4% | 0.0% | drng 1, pseudoXOF 7.53 |
| `HARE-512-kr` | enc | 1.6% | 0.0% | drng 2, pseudoXOF 6 |
| `HARE-512-kr` | dec | 1.6% | 0.0% | pseudoXOF 9 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `HARE-128-kr` | KAT 日志（sha256 `6e3ec02996e97149…`） | `kat/kem-16/HARE-128-kr.log` |
| `HARE-128-kr` | 解封装计时 | `records/kem-16/HARE-128-kr__dec.json` |
| `HARE-128-kr` | 封装计时 | `records/kem-16/HARE-128-kr__enc.json` |
| `HARE-128-kr` | 密钥生成计时 | `records/kem-16/HARE-128-kr__keygen.json` |
| `HARE-128-kr` | 解封装哈希剖析 | `profile/kem-16/HARE-128-kr__dec.json` |
| `HARE-128-kr` | 封装哈希剖析 | `profile/kem-16/HARE-128-kr__enc.json` |
| `HARE-128-kr` | 密钥生成哈希剖析 | `profile/kem-16/HARE-128-kr__keygen.json` |
| `HARE-256-kr` | KAT 日志（sha256 `9c49f57f0f59e50d…`） | `kat/kem-16/HARE-256-kr.log` |
| `HARE-256-kr` | 解封装计时 | `records/kem-16/HARE-256-kr__dec.json` |
| `HARE-256-kr` | 封装计时 | `records/kem-16/HARE-256-kr__enc.json` |
| `HARE-256-kr` | 密钥生成计时 | `records/kem-16/HARE-256-kr__keygen.json` |
| `HARE-256-kr` | 解封装哈希剖析 | `profile/kem-16/HARE-256-kr__dec.json` |
| `HARE-256-kr` | 封装哈希剖析 | `profile/kem-16/HARE-256-kr__enc.json` |
| `HARE-256-kr` | 密钥生成哈希剖析 | `profile/kem-16/HARE-256-kr__keygen.json` |
| `HARE-384-kr` | KAT 日志（sha256 `c8b7e261ad1aea7b…`） | `kat/kem-16/HARE-384-kr.log` |
| `HARE-384-kr` | 解封装计时 | `records/kem-16/HARE-384-kr__dec.json` |
| `HARE-384-kr` | 封装计时 | `records/kem-16/HARE-384-kr__enc.json` |
| `HARE-384-kr` | 密钥生成计时 | `records/kem-16/HARE-384-kr__keygen.json` |
| `HARE-384-kr` | 解封装哈希剖析 | `profile/kem-16/HARE-384-kr__dec.json` |
| `HARE-384-kr` | 封装哈希剖析 | `profile/kem-16/HARE-384-kr__enc.json` |
| `HARE-384-kr` | 密钥生成哈希剖析 | `profile/kem-16/HARE-384-kr__keygen.json` |
| `HARE-512-kr` | KAT 日志（sha256 `5378649b0f3e29f7…`） | `kat/kem-16/HARE-512-kr.log` |
| `HARE-512-kr` | 解封装计时 | `records/kem-16/HARE-512-kr__dec.json` |
| `HARE-512-kr` | 封装计时 | `records/kem-16/HARE-512-kr__enc.json` |
| `HARE-512-kr` | 密钥生成计时 | `records/kem-16/HARE-512-kr__keygen.json` |
| `HARE-512-kr` | 解封装哈希剖析 | `profile/kem-16/HARE-512-kr__dec.json` |
| `HARE-512-kr` | 封装哈希剖析 | `profile/kem-16/HARE-512-kr__enc.json` |
| `HARE-512-kr` | 密钥生成哈希剖析 | `profile/kem-16/HARE-512-kr__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
