# kem-32 Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-32` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560872431865856.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism
- 测量的实现版本：参考实现
- 参数集：`QCTM128`, `QCTM256`, `QCTM512`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-32/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `QCTM128` | 指南 | PASS |
| `QCTM256` | 指南 | PASS |
| `QCTM512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `QCTM128` | keygen | 55.69 G | 20.7 s | 0.0484 | 20.8 s | 40 (5 × 8) |
| `QCTM128` | enc | 13.43 M | 4.98 ms | 201 | 4.97 ms | 850 (5 × 170) |
| `QCTM128` | dec | 4.98 G | 1.85 s | 0.542 | 1.85 s | 100 (5 × 20) |
| `QCTM256` | keygen | 119.50 G | 44.4 s | 0.0225 | 44.7 s | 5 (5 × 1) |
| `QCTM256` | enc | 43.27 M | 16.1 ms | 62.3 | 16.1 ms | 205 (5 × 41) |
| `QCTM256` | dec | 29.85 G | 11.1 s | 0.0902 | 11.1 s | 30 (5 × 6) |
| `QCTM512` | keygen | 697.86 G | 259 s | 0.00386 | 259 s | 1 (1 × 1) |
| `QCTM512` | enc | 163.01 M | 60.5 ms | 16.5 | 60.3 ms | 100 (5 × 20) |
| `QCTM512` | dec | 201.48 G | 74.8 s | 0.0134 | 75.2 s | 4 (4 × 1) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `QCTM128` | keygen | 92252 | 3612 KiB | 148700 KiB |
| `QCTM128` | enc | 92252 | 11392 KiB | 148560 KiB |
| `QCTM128` | dec | 92252 | 14620 KiB | 148848 KiB |
| `QCTM256` | keygen | 90508 | 5352 KiB | 474076 KiB |
| `QCTM256` | enc | 90508 | 13580 KiB | 474248 KiB |
| `QCTM256` | dec | 90508 | 23852 KiB | 474344 KiB |
| `QCTM512` | keygen | 91716 | 3272 KiB | 1827828 KiB |
| `QCTM512` | enc | 91716 | 15324 KiB | 1827592 KiB |
| `QCTM512` | dec | 91716 | 15896 KiB | 1826112 KiB |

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

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `QCTM128` | KAT 日志（sha256 `2a8169ca8ae22343…`） | `kat/kem-32/QCTM128.log` |
| `QCTM128` | 解封装计时 | `records/kem-32/QCTM128__dec.json` |
| `QCTM128` | 封装计时 | `records/kem-32/QCTM128__enc.json` |
| `QCTM128` | 密钥生成计时 | `records/kem-32/QCTM128__keygen.json` |
| `QCTM128` | 解封装哈希剖析 | `profile/kem-32/QCTM128__dec.json` |
| `QCTM128` | 封装哈希剖析 | `profile/kem-32/QCTM128__enc.json` |
| `QCTM128` | 密钥生成哈希剖析 | `profile/kem-32/QCTM128__keygen.json` |
| `QCTM256` | KAT 日志（sha256 `aa2c8443858ae876…`） | `kat/kem-32/QCTM256.log` |
| `QCTM256` | 解封装计时 | `records/kem-32/QCTM256__dec.json` |
| `QCTM256` | 封装计时 | `records/kem-32/QCTM256__enc.json` |
| `QCTM256` | 密钥生成计时 | `records/kem-32/QCTM256__keygen.json` |
| `QCTM256` | 解封装哈希剖析 | `profile/kem-32/QCTM256__dec.json` |
| `QCTM256` | 封装哈希剖析 | `profile/kem-32/QCTM256__enc.json` |
| `QCTM256` | 密钥生成哈希剖析 | `profile/kem-32/QCTM256__keygen.json` |
| `QCTM512` | KAT 日志（sha256 `8162573769a321d8…`） | `kat/kem-32/QCTM512.log` |
| `QCTM512` | 解封装计时 | `records/kem-32/QCTM512__dec.json` |
| `QCTM512` | 封装计时 | `records/kem-32/QCTM512__enc.json` |
| `QCTM512` | 密钥生成计时 | `records/kem-32/QCTM512__keygen.json` |
| `QCTM512` | 解封装哈希剖析 | `profile/kem-32/QCTM512__dec.json` |
| `QCTM512` | 封装哈希剖析 | `profile/kem-32/QCTM512__enc.json` |
| `QCTM512` | 密钥生成哈希剖析 | `profile/kem-32/QCTM512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
