# kem-30 PolarLAC：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-30` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560872180207616.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：PolarLAC
- 测量的实现版本：参考实现
- 参数集：`POLARLAC-128`, `POLARLAC-256`, `POLARLAC-512`, `POLARLAC-512-Star`, `POLARLAC-Light`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-30/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `POLARLAC-128` | 指南 | PASS |
| `POLARLAC-256` | 指南 | PASS |
| `POLARLAC-512` | 指南 | PASS |
| `POLARLAC-512-Star` | 指南 | PASS |
| `POLARLAC-Light` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `POLARLAC-128` | keygen | 134.8 k | 50 µs | 2e+04 | 50 µs | 51560 (5 × 10312) |
| `POLARLAC-128` | enc | 176.6 k | 65.5 µs | 1.53e+04 | 65.2 µs | 46605 (5 × 9321) |
| `POLARLAC-128` | dec | 213.3 k | 79.2 µs | 1.26e+04 | 79.1 µs | 38070 (5 × 7614) |
| `POLARLAC-256` | keygen | 236.6 k | 87.8 µs | 1.14e+04 | 87 µs | 31190 (5 × 6238) |
| `POLARLAC-256` | enc | 327.6 k | 122 µs | 8.23e+03 | 121 µs | 25290 (5 × 5058) |
| `POLARLAC-256` | dec | 407.6 k | 151 µs | 6.61e+03 | 151 µs | 20325 (5 × 4065) |
| `POLARLAC-512` | keygen | 826.9 k | 307 µs | 3.26e+03 | 307 µs | 9820 (5 × 1964) |
| `POLARLAC-512` | enc | 1.12 M | 415 µs | 2.41e+03 | 414 µs | 7595 (5 × 1519) |
| `POLARLAC-512` | dec | 1.34 M | 498 µs | 2.01e+03 | 498 µs | 5915 (5 × 1183) |
| `POLARLAC-512-Star` | keygen | 809.2 k | 300 µs | 3.33e+03 | 300 µs | 9930 (5 × 1986) |
| `POLARLAC-512-Star` | enc | 1.10 M | 407 µs | 2.46e+03 | 406 µs | 7285 (5 × 1457) |
| `POLARLAC-512-Star` | dec | 1.31 M | 487 µs | 2.06e+03 | 487 µs | 6440 (5 × 1288) |
| `POLARLAC-Light` | keygen | 124.4 k | 46.2 µs | 2.17e+04 | 46 µs | 56940 (5 × 11388) |
| `POLARLAC-Light` | enc | 162.8 k | 60.4 µs | 1.66e+04 | 60.2 µs | 50745 (5 × 10149) |
| `POLARLAC-Light` | dec | 197.7 k | 73.3 µs | 1.36e+04 | 73.3 µs | 41135 (5 × 8227) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `POLARLAC-128` | keygen | 49940 | 1440 KiB | 1512 KiB |
| `POLARLAC-128` | enc | 49940 | 1448 KiB | 1512 KiB |
| `POLARLAC-128` | dec | 49940 | 1452 KiB | 1516 KiB |
| `POLARLAC-256` | keygen | 57692 | 1452 KiB | 1532 KiB |
| `POLARLAC-256` | enc | 57692 | 1472 KiB | 1536 KiB |
| `POLARLAC-256` | dec | 57692 | 1472 KiB | 1536 KiB |
| `POLARLAC-512` | keygen | 69020 | 1464 KiB | 1568 KiB |
| `POLARLAC-512` | enc | 69020 | 1504 KiB | 1572 KiB |
| `POLARLAC-512` | dec | 69020 | 1512 KiB | 1576 KiB |
| `POLARLAC-512-Star` | keygen | 73764 | 1464 KiB | 1572 KiB |
| `POLARLAC-512-Star` | enc | 73764 | 1516 KiB | 1580 KiB |
| `POLARLAC-512-Star` | dec | 73764 | 1516 KiB | 1584 KiB |
| `POLARLAC-Light` | keygen | 50116 | 1440 KiB | 1512 KiB |
| `POLARLAC-Light` | enc | 50116 | 1448 KiB | 1512 KiB |
| `POLARLAC-Light` | dec | 50116 | 1448 KiB | 1512 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `POLARLAC-128` | 530 | 1570 | 640 | 16 |
| `POLARLAC-256` | 1060 | 3140 | 1280 | 32 |
| `POLARLAC-512` | 2116 | 6276 | 2560 | 64 |
| `POLARLAC-512-Star` | 2522 | 6682 | 2970 | 64 |
| `POLARLAC-Light` | 530 | 1570 | 608 | 16 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only** — 默认 BIT_USE_SHAKE=0

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `POLARLAC-128` | keygen | 71% | 7.2% | drng 2, pseudoXOF 9.05 |
| `POLARLAC-128` | enc | 76% | 2.4% | drng 1, pseudoXOF 10 |
| `POLARLAC-128` | dec | 69% | 0.0% | pseudoXOF 11 |
| `POLARLAC-256` | keygen | 70% | 4.2% | drng 2, pseudoXOF 9.06 |
| `POLARLAC-256` | enc | 73% | 1.3% | drng 1, pseudoXOF 10 |
| `POLARLAC-256` | dec | 65% | 0.0% | pseudoXOF 11 |
| `POLARLAC-512` | keygen | 81% | 1.4% | drng 2, pseudoXOF 9.1 |
| `POLARLAC-512` | enc | 81% | 0.5% | drng 1, pseudoXOF 10.1 |
| `POLARLAC-512` | dec | 75% | 0.0% | pseudoXOF 11 |
| `POLARLAC-512-Star` | keygen | 82% | 1.4% | drng 2, pseudoXOF 13.1 |
| `POLARLAC-512-Star` | enc | 83% | 0.5% | drng 1, pseudoXOF 14.1 |
| `POLARLAC-512-Star` | dec | 78% | 0.0% | pseudoXOF 15 |
| `POLARLAC-Light` | keygen | 69% | 7.8% | drng 2, pseudoXOF 9.07 |
| `POLARLAC-Light` | enc | 74% | 2.6% | drng 1, pseudoXOF 10.1 |
| `POLARLAC-Light` | dec | 67% | 0.0% | pseudoXOF 11 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `POLARLAC-128` | KAT 日志（sha256 `f1b545b1d65e1726…`） | `kat/kem-30/POLARLAC-128.log` |
| `POLARLAC-128` | 解封装计时 | `records/kem-30/POLARLAC-128__dec.json` |
| `POLARLAC-128` | 封装计时 | `records/kem-30/POLARLAC-128__enc.json` |
| `POLARLAC-128` | 密钥生成计时 | `records/kem-30/POLARLAC-128__keygen.json` |
| `POLARLAC-128` | 解封装哈希剖析 | `profile/kem-30/POLARLAC-128__dec.json` |
| `POLARLAC-128` | 封装哈希剖析 | `profile/kem-30/POLARLAC-128__enc.json` |
| `POLARLAC-128` | 密钥生成哈希剖析 | `profile/kem-30/POLARLAC-128__keygen.json` |
| `POLARLAC-256` | KAT 日志（sha256 `8cee581f35067201…`） | `kat/kem-30/POLARLAC-256.log` |
| `POLARLAC-256` | 解封装计时 | `records/kem-30/POLARLAC-256__dec.json` |
| `POLARLAC-256` | 封装计时 | `records/kem-30/POLARLAC-256__enc.json` |
| `POLARLAC-256` | 密钥生成计时 | `records/kem-30/POLARLAC-256__keygen.json` |
| `POLARLAC-256` | 解封装哈希剖析 | `profile/kem-30/POLARLAC-256__dec.json` |
| `POLARLAC-256` | 封装哈希剖析 | `profile/kem-30/POLARLAC-256__enc.json` |
| `POLARLAC-256` | 密钥生成哈希剖析 | `profile/kem-30/POLARLAC-256__keygen.json` |
| `POLARLAC-512` | KAT 日志（sha256 `9ddba137c1b066df…`） | `kat/kem-30/POLARLAC-512.log` |
| `POLARLAC-512` | 解封装计时 | `records/kem-30/POLARLAC-512__dec.json` |
| `POLARLAC-512` | 封装计时 | `records/kem-30/POLARLAC-512__enc.json` |
| `POLARLAC-512` | 密钥生成计时 | `records/kem-30/POLARLAC-512__keygen.json` |
| `POLARLAC-512` | 解封装哈希剖析 | `profile/kem-30/POLARLAC-512__dec.json` |
| `POLARLAC-512` | 封装哈希剖析 | `profile/kem-30/POLARLAC-512__enc.json` |
| `POLARLAC-512` | 密钥生成哈希剖析 | `profile/kem-30/POLARLAC-512__keygen.json` |
| `POLARLAC-512-Star` | KAT 日志（sha256 `e542bf2d1e4c1da0…`） | `kat/kem-30/POLARLAC-512-Star.log` |
| `POLARLAC-512-Star` | 解封装计时 | `records/kem-30/POLARLAC-512-Star__dec.json` |
| `POLARLAC-512-Star` | 封装计时 | `records/kem-30/POLARLAC-512-Star__enc.json` |
| `POLARLAC-512-Star` | 密钥生成计时 | `records/kem-30/POLARLAC-512-Star__keygen.json` |
| `POLARLAC-512-Star` | 解封装哈希剖析 | `profile/kem-30/POLARLAC-512-Star__dec.json` |
| `POLARLAC-512-Star` | 封装哈希剖析 | `profile/kem-30/POLARLAC-512-Star__enc.json` |
| `POLARLAC-512-Star` | 密钥生成哈希剖析 | `profile/kem-30/POLARLAC-512-Star__keygen.json` |
| `POLARLAC-Light` | KAT 日志（sha256 `b06e208be907c37a…`） | `kat/kem-30/POLARLAC-Light.log` |
| `POLARLAC-Light` | 解封装计时 | `records/kem-30/POLARLAC-Light__dec.json` |
| `POLARLAC-Light` | 封装计时 | `records/kem-30/POLARLAC-Light__enc.json` |
| `POLARLAC-Light` | 密钥生成计时 | `records/kem-30/POLARLAC-Light__keygen.json` |
| `POLARLAC-Light` | 解封装哈希剖析 | `profile/kem-30/POLARLAC-Light__dec.json` |
| `POLARLAC-Light` | 封装哈希剖析 | `profile/kem-30/POLARLAC-Light__enc.json` |
| `POLARLAC-Light` | 密钥生成哈希剖析 | `profile/kem-30/POLARLAC-Light__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
