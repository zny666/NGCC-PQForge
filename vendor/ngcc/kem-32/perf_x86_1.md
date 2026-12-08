# kem-32 Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-32` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560872431865856.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism
- 测量的实现版本：参考实现
- 参数集：`QCTM128`, `QCTM256`, `QCTM512`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-32/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `QCTM128` | 指南 | PASS |
| `QCTM256` | 指南 | PASS |
| `QCTM512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `QCTM128` | keygen | 53.85 G | 25.9 s | 0.0387 | 25.9 s | 65 (5 × 13) |
| `QCTM128` | enc | 18.43 M | 8.83 ms | 113 | 8.83 ms | 675 (5 × 135) |
| `QCTM128` | dec | 5.90 G | 2.83 s | 0.354 | 2.83 s | 100 (5 × 20) |
| `QCTM256` | keygen | 132.38 G | 63.8 s | 0.0157 | 64.1 s | 10 (5 × 2) |
| `QCTM256` | enc | 53.10 M | 25.4 ms | 39.4 | 25.3 ms | 210 (5 × 42) |
| `QCTM256` | dec | 29.11 G | 14 s | 0.0714 | 14 s | 60 (5 × 12) |
| `QCTM512` | keygen | 793.78 G | 382 s | 0.00262 | 382 s | 2 (2 × 1) |
| `QCTM512` | enc | 211.05 M | 101 ms | 9.92 | 99 ms | 100 (5 × 20) |
| `QCTM512` | dec | 204.27 G | 98.5 s | 0.0102 | 98.5 s | 5 (5 × 1) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `QCTM128` | keygen | 94153 | 3772 KiB | 148244 KiB |
| `QCTM128` | enc | 94153 | 10372 KiB | 148096 KiB |
| `QCTM128` | dec | 94153 | 13368 KiB | 148036 KiB |
| `QCTM256` | keygen | 92073 | 3724 KiB | 473396 KiB |
| `QCTM256` | enc | 92073 | 11836 KiB | 472748 KiB |
| `QCTM256` | dec | 92073 | 22128 KiB | 472772 KiB |
| `QCTM512` | keygen | 93385 | 3680 KiB | 1828216 KiB |
| `QCTM512` | enc | 93385 | 17344 KiB | 1825844 KiB |
| `QCTM512` | dec | 93385 | 17336 KiB | 1828260 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `QCTM128` | 167987 | 192545 | 640 | 32 |
| `QCTM256` | 595662 | 641942 | 1153 | 32 |
| `QCTM512` | 2374727 | 2467243 | 2264 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**bypass** — 会话密钥与密钥生成扩展使用自带 SHAKE256；OpenSSL AES-256-CTR-DRBG 由 ICCS DRNG 播种；未链接 auxfunc

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `QCTM128` | keygen | 0.0% | 0.0% | drng 1 |
| `QCTM128` | enc | 0.0% | 0.0% | – |
| `QCTM128` | dec | 0.0% | 0.0% | – |
| `QCTM256` | keygen | 0.0% | 0.0% | drng 1 |
| `QCTM256` | enc | 0.0% | 0.0% | – |
| `QCTM256` | dec | 0.0% | 0.0% | – |
| `QCTM512` | keygen | 0.0% | 0.0% | drng 1 |
| `QCTM512` | enc | 0.0% | 0.0% | – |
| `QCTM512` | dec | 0.0% | 0.0% | – |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `QCTM128` | KAT 日志（sha256 `0d5002621bfae766…`） | `kat/kem-32/QCTM128.log` |
| `QCTM128` | 解封装计时 | `records/kem-32/QCTM128__dec.json` |
| `QCTM128` | 封装计时 | `records/kem-32/QCTM128__enc.json` |
| `QCTM128` | 密钥生成计时 | `records/kem-32/QCTM128__keygen.json` |
| `QCTM128` | 解封装哈希剖析 | `profile/kem-32/QCTM128__dec.json` |
| `QCTM128` | 封装哈希剖析 | `profile/kem-32/QCTM128__enc.json` |
| `QCTM128` | 密钥生成哈希剖析 | `profile/kem-32/QCTM128__keygen.json` |
| `QCTM256` | KAT 日志（sha256 `ac7d307c4f89faa6…`） | `kat/kem-32/QCTM256.log` |
| `QCTM256` | 解封装计时 | `records/kem-32/QCTM256__dec.json` |
| `QCTM256` | 封装计时 | `records/kem-32/QCTM256__enc.json` |
| `QCTM256` | 密钥生成计时 | `records/kem-32/QCTM256__keygen.json` |
| `QCTM256` | 解封装哈希剖析 | `profile/kem-32/QCTM256__dec.json` |
| `QCTM256` | 封装哈希剖析 | `profile/kem-32/QCTM256__enc.json` |
| `QCTM256` | 密钥生成哈希剖析 | `profile/kem-32/QCTM256__keygen.json` |
| `QCTM512` | KAT 日志（sha256 `d556ba96fa877051…`） | `kat/kem-32/QCTM512.log` |
| `QCTM512` | 解封装计时 | `records/kem-32/QCTM512__dec.json` |
| `QCTM512` | 封装计时 | `records/kem-32/QCTM512__enc.json` |
| `QCTM512` | 密钥生成计时 | `records/kem-32/QCTM512__keygen.json` |
| `QCTM512` | 解封装哈希剖析 | `profile/kem-32/QCTM512__dec.json` |
| `QCTM512` | 封装哈希剖析 | `profile/kem-32/QCTM512__enc.json` |
| `QCTM512` | 密钥生成哈希剖析 | `profile/kem-32/QCTM512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
