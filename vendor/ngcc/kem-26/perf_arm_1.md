# kem-26 NSS-HQC：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-26` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560863191814144.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：NSS-HQC
- 测量的实现版本：参考实现
- 参数集：`HQC-128`, `HQC-256`, `HQC-384`, `HQC-512`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-26/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `HQC-128` | 指南 | PASS |
| `HQC-256` | 指南 | PASS |
| `HQC-384` | 指南 | PASS |
| `HQC-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `HQC-128` | keygen | 26.00 M | 9.65 ms | 104 | 9.65 ms | 345 (5 × 69) |
| `HQC-128` | enc | 46.47 M | 17.2 ms | 58 | 17.3 ms | 185 (5 × 37) |
| `HQC-128` | dec | 92.01 M | 34.1 ms | 29.3 | 34.1 ms | 100 (5 × 20) |
| `HQC-256` | keygen | 76.97 M | 28.6 ms | 35 | 28.6 ms | 115 (5 × 23) |
| `HQC-256` | enc | 139.39 M | 51.7 ms | 19.3 | 51.8 ms | 100 (5 × 20) |
| `HQC-256` | dec | 246.34 M | 91.4 ms | 10.9 | 91.4 ms | 100 (5 × 20) |
| `HQC-384` | keygen | 258.98 M | 96.1 ms | 10.4 | 96.1 ms | 100 (5 × 20) |
| `HQC-384` | enc | 469.63 M | 174 ms | 5.74 | 174 ms | 100 (5 × 20) |
| `HQC-384` | dec | 775.08 M | 288 ms | 3.48 | 288 ms | 100 (5 × 20) |
| `HQC-512` | keygen | 614.26 M | 228 ms | 4.39 | 228 ms | 100 (5 × 20) |
| `HQC-512` | enc | 1.12 G | 416 ms | 2.4 | 416 ms | 100 (5 × 20) |
| `HQC-512` | dec | 1.80 G | 667 ms | 1.5 | 667 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `HQC-128` | keygen | 39852 | 3468 KiB | 3532 KiB |
| `HQC-128` | enc | 39852 | 3484 KiB | 3548 KiB |
| `HQC-128` | dec | 39852 | 3584 KiB | 3648 KiB |
| `HQC-256` | keygen | 44408 | 1452 KiB | 3680 KiB |
| `HQC-256` | enc | 44408 | 1708 KiB | 3760 KiB |
| `HQC-256` | dec | 44408 | 1740 KiB | 1804 KiB |
| `HQC-384` | keygen | 40932 | 1472 KiB | 4004 KiB |
| `HQC-384` | enc | 40932 | 3688 KiB | 3976 KiB |
| `HQC-384` | dec | 40932 | 3548 KiB | 3924 KiB |
| `HQC-512` | keygen | 41076 | 1508 KiB | 3888 KiB |
| `HQC-512` | enc | 41076 | 2516 KiB | 4456 KiB |
| `HQC-512` | dec | 41076 | 3680 KiB | 4604 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `HQC-128` | 3713 | 3777 | 5185 | 32 |
| `HQC-256` | 6844 | 6908 | 9084 | 32 |
| `HQC-384` | 15371 | 15467 | 18571 | 48 |
| `HQC-512` | 27302 | 27430 | 31462 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**bypass** — 全部使用自带内联 Keccak（SHA3-512、SHAKE256）；随机性来自 DRNG

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `HQC-128` | keygen | 0.0% | 0.0% | drng 3 |
| `HQC-128` | enc | 0.0% | 0.0% | drng 2 |
| `HQC-128` | dec | 0.0% | 0.0% | – |
| `HQC-256` | keygen | 0.0% | 0.0% | drng 3 |
| `HQC-256` | enc | 0.0% | 0.0% | drng 2 |
| `HQC-256` | dec | 0.0% | 0.0% | – |
| `HQC-384` | keygen | 0.0% | 0.0% | drng 3 |
| `HQC-384` | enc | 0.0% | 0.0% | drng 2 |
| `HQC-384` | dec | 0.0% | 0.0% | – |
| `HQC-512` | keygen | 0.0% | 0.0% | drng 3 |
| `HQC-512` | enc | 0.0% | 0.0% | drng 2 |
| `HQC-512` | dec | 0.0% | 0.0% | – |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `HQC-128` | KAT 日志（sha256 `c620e4db85598389…`） | `kat/kem-26/HQC-128.log` |
| `HQC-128` | 解封装计时 | `records/kem-26/HQC-128__dec.json` |
| `HQC-128` | 封装计时 | `records/kem-26/HQC-128__enc.json` |
| `HQC-128` | 密钥生成计时 | `records/kem-26/HQC-128__keygen.json` |
| `HQC-128` | 解封装哈希剖析 | `profile/kem-26/HQC-128__dec.json` |
| `HQC-128` | 封装哈希剖析 | `profile/kem-26/HQC-128__enc.json` |
| `HQC-128` | 密钥生成哈希剖析 | `profile/kem-26/HQC-128__keygen.json` |
| `HQC-256` | KAT 日志（sha256 `5db1c6724d4a0538…`） | `kat/kem-26/HQC-256.log` |
| `HQC-256` | 解封装计时 | `records/kem-26/HQC-256__dec.json` |
| `HQC-256` | 封装计时 | `records/kem-26/HQC-256__enc.json` |
| `HQC-256` | 密钥生成计时 | `records/kem-26/HQC-256__keygen.json` |
| `HQC-256` | 解封装哈希剖析 | `profile/kem-26/HQC-256__dec.json` |
| `HQC-256` | 封装哈希剖析 | `profile/kem-26/HQC-256__enc.json` |
| `HQC-256` | 密钥生成哈希剖析 | `profile/kem-26/HQC-256__keygen.json` |
| `HQC-384` | KAT 日志（sha256 `2d5f3b2fd30882ea…`） | `kat/kem-26/HQC-384.log` |
| `HQC-384` | 解封装计时 | `records/kem-26/HQC-384__dec.json` |
| `HQC-384` | 封装计时 | `records/kem-26/HQC-384__enc.json` |
| `HQC-384` | 密钥生成计时 | `records/kem-26/HQC-384__keygen.json` |
| `HQC-384` | 解封装哈希剖析 | `profile/kem-26/HQC-384__dec.json` |
| `HQC-384` | 封装哈希剖析 | `profile/kem-26/HQC-384__enc.json` |
| `HQC-384` | 密钥生成哈希剖析 | `profile/kem-26/HQC-384__keygen.json` |
| `HQC-512` | KAT 日志（sha256 `d581449c9afccafb…`） | `kat/kem-26/HQC-512.log` |
| `HQC-512` | 解封装计时 | `records/kem-26/HQC-512__dec.json` |
| `HQC-512` | 封装计时 | `records/kem-26/HQC-512__enc.json` |
| `HQC-512` | 密钥生成计时 | `records/kem-26/HQC-512__keygen.json` |
| `HQC-512` | 解封装哈希剖析 | `profile/kem-26/HQC-512__dec.json` |
| `HQC-512` | 封装哈希剖析 | `profile/kem-26/HQC-512__enc.json` |
| `HQC-512` | 密钥生成哈希剖析 | `profile/kem-26/HQC-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
