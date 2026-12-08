# kem-31 QIMEN-PIKE：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-31` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560872306036736.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：QIMEN-PIKE
- 测量的实现版本：参考实现
- 参数集：`NGCC-1`, `NGCC-2`, `NGCC-3`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-31/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `NGCC-1` | harness-default | PASS |
| `NGCC-2` | harness-default | PASS |
| `NGCC-3` | harness-default | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `NGCC-1` | keygen | 348.67 M | 130 ms | 7.7 | 130 ms | 100 (5 × 20) |
| `NGCC-1` | enc | 112.40 M | 41.7 ms | 24 | 41.6 ms | 100 (5 × 20) |
| `NGCC-1` | dec | 173.12 M | 64.5 ms | 15.5 | 64.3 ms | 100 (5 × 20) |
| `NGCC-2` | keygen | 1.13 G | 419 ms | 2.38 | 413 ms | 100 (5 × 20) |
| `NGCC-2` | enc | 354.46 M | 131 ms | 7.6 | 131 ms | 100 (5 × 20) |
| `NGCC-2` | dec | 551.85 M | 205 ms | 4.87 | 205 ms | 100 (5 × 20) |
| `NGCC-3` | keygen | 7.20 G | 2.67 s | 0.374 | 2.67 s | 100 (5 × 20) |
| `NGCC-3` | enc | 2.69 G | 997 ms | 1 | 997 ms | 100 (5 × 20) |
| `NGCC-3` | dec | 4.12 G | 1.53 s | 0.655 | 1.53 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `NGCC-1` | keygen | 380256 | 1656 KiB | 32732 KiB |
| `NGCC-1` | enc | 380256 | 3856 KiB | 3920 KiB |
| `NGCC-1` | dec | 380256 | 4608 KiB | 19792 KiB |
| `NGCC-2` | keygen | 500220 | 1660 KiB | 81844 KiB |
| `NGCC-2` | enc | 500220 | 6396 KiB | 6460 KiB |
| `NGCC-2` | dec | 500220 | 8388 KiB | 48016 KiB |
| `NGCC-3` | keygen | 1013136 | 1668 KiB | 317640 KiB |
| `NGCC-3` | enc | 1013136 | 18148 KiB | 18220 KiB |
| `NGCC-3` | dec | 1013136 | 25976 KiB | 183216 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `NGCC-1` | 389 | 472 | 602 | 32 |
| `NGCC-2` | 592 | 734 | 882 | 32 |
| `NGCC-3` | 1198 | 1497 | 1746 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**bypass** — G、KDF 和流生成使用自带 SM3 + 计数器 XOF（pike_hash.c）；仅随机性使用 DRNG

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `NGCC-1` | keygen | 0.0% | 2.2% | drng 1.93e+03 |
| `NGCC-1` | enc | 0.0% | 0.0% | drng 1 |
| `NGCC-1` | dec | 0.0% | 0.0% | – |
| `NGCC-2` | keygen | 0.0% | 0.4% | drng 1.04e+03 |
| `NGCC-2` | enc | 0.0% | 0.0% | drng 1 |
| `NGCC-2` | dec | 0.0% | 0.0% | – |
| `NGCC-3` | keygen | 0.0% | 0.1% | drng 1.18e+03 |
| `NGCC-3` | enc | 0.0% | 0.0% | drng 1 |
| `NGCC-3` | dec | 0.0% | 0.0% | – |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `NGCC-1` | KAT 日志（sha256 `88c74f0596728d5c…`） | `kat/kem-31/NGCC-1.log` |
| `NGCC-1` | 解封装计时 | `records/kem-31/NGCC-1__dec.json` |
| `NGCC-1` | 封装计时 | `records/kem-31/NGCC-1__enc.json` |
| `NGCC-1` | 密钥生成计时 | `records/kem-31/NGCC-1__keygen.json` |
| `NGCC-1` | 解封装哈希剖析 | `profile/kem-31/NGCC-1__dec.json` |
| `NGCC-1` | 封装哈希剖析 | `profile/kem-31/NGCC-1__enc.json` |
| `NGCC-1` | 密钥生成哈希剖析 | `profile/kem-31/NGCC-1__keygen.json` |
| `NGCC-2` | KAT 日志（sha256 `05901ebe10c60488…`） | `kat/kem-31/NGCC-2.log` |
| `NGCC-2` | 解封装计时 | `records/kem-31/NGCC-2__dec.json` |
| `NGCC-2` | 封装计时 | `records/kem-31/NGCC-2__enc.json` |
| `NGCC-2` | 密钥生成计时 | `records/kem-31/NGCC-2__keygen.json` |
| `NGCC-2` | 解封装哈希剖析 | `profile/kem-31/NGCC-2__dec.json` |
| `NGCC-2` | 封装哈希剖析 | `profile/kem-31/NGCC-2__enc.json` |
| `NGCC-2` | 密钥生成哈希剖析 | `profile/kem-31/NGCC-2__keygen.json` |
| `NGCC-3` | KAT 日志（sha256 `566d6f919997e696…`） | `kat/kem-31/NGCC-3.log` |
| `NGCC-3` | 解封装计时 | `records/kem-31/NGCC-3__dec.json` |
| `NGCC-3` | 封装计时 | `records/kem-31/NGCC-3__enc.json` |
| `NGCC-3` | 密钥生成计时 | `records/kem-31/NGCC-3__keygen.json` |
| `NGCC-3` | 解封装哈希剖析 | `profile/kem-31/NGCC-3__dec.json` |
| `NGCC-3` | 封装哈希剖析 | `profile/kem-31/NGCC-3__enc.json` |
| `NGCC-3` | 密钥生成哈希剖析 | `profile/kem-31/NGCC-3__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
