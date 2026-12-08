# kem-36 TRIKE：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-36` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560881424453632.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：TRIKE
- 实测实现版本：参考实现
- 参数集：`TRIKE-2`, `TRIKE-5`, `TRIKE-7`, `TRIKE-9`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 时钟 | 固定 2.71 GHz（调频策略为 performance，最低频率 = 最高频率），关闭加速，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 评测开始 / 结束时间（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-36/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `TRIKE-2` | 指南 | PASS |
| `TRIKE-5` | 指南 | PASS |
| `TRIKE-7` | 指南 | PASS |
| `TRIKE-9` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `TRIKE-2` | 密钥生成 | 63.90 M | 23.7 ms | 42.2 | 23.5 ms | 135 (5 × 27) |
| `TRIKE-2` | 封装 | 6.65 M | 2.47 ms | 405 | 2.46 ms | 1285 (5 × 257) |
| `TRIKE-2` | 解封装 | 35.18 M | 13.1 ms | 76.6 | 13.1 ms | 245 (5 × 49) |
| `TRIKE-5` | 密钥生成 | 474.51 M | 176 ms | 5.68 | 176 ms | 100 (5 × 20) |
| `TRIKE-5` | 封装 | 45.93 M | 17 ms | 58.7 | 17 ms | 190 (5 × 38) |
| `TRIKE-5` | 解封装 | 133.26 M | 49.4 ms | 20.2 | 49.4 ms | 100 (5 × 20) |
| `TRIKE-7` | 密钥生成 | 1.54 G | 572 ms | 1.75 | 572 ms | 100 (5 × 20) |
| `TRIKE-7` | 封装 | 133.31 M | 49.5 ms | 20.2 | 49.5 ms | 100 (5 × 20) |
| `TRIKE-7` | 解封装 | 405.06 M | 150 ms | 6.65 | 150 ms | 100 (5 × 20) |
| `TRIKE-9` | 密钥生成 | 1.94 G | 720 ms | 1.39 | 720 ms | 100 (5 × 20) |
| `TRIKE-9` | 封装 | 136.51 M | 50.6 ms | 19.7 | 50.6 ms | 100 (5 × 20) |
| `TRIKE-9` | 解封装 | 796.85 M | 296 ms | 3.38 | 296 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `TRIKE-2` | 密钥生成 | 27408 | 1424 KiB | 1548 KiB |
| `TRIKE-2` | 封装 | 27408 | 1492 KiB | 1560 KiB |
| `TRIKE-2` | 解封装 | 27408 | 1660 KiB | 3840 KiB |
| `TRIKE-5` | 密钥生成 | 27840 | 1444 KiB | 3740 KiB |
| `TRIKE-5` | 封装 | 27840 | 3556 KiB | 3620 KiB |
| `TRIKE-5` | 解封装 | 27840 | 3656 KiB | 3996 KiB |
| `TRIKE-7` | 密钥生成 | 27736 | 3468 KiB | 3848 KiB |
| `TRIKE-7` | 封装 | 27736 | 3648 KiB | 3712 KiB |
| `TRIKE-7` | 解封装 | 27736 | 3600 KiB | 4028 KiB |
| `TRIKE-9` | 密钥生成 | 27576 | 1504 KiB | 3772 KiB |
| `TRIKE-9` | 封装 | 27576 | 3848 KiB | 3912 KiB |
| `TRIKE-9` | 解封装 | 27576 | 3900 KiB | 5592 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `TRIKE-2` | 1980 | 6328 | 3928 | 32 |
| `TRIKE-5` | 4453 | 13988 | 8874 | 32 |
| `TRIKE-7` | 8776 | 27260 | 17488 | 64 |
| `TRIKE-9` | 14320 | 44228 | 28576 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `TRIKE-2` | 密钥生成 | 0.0% | 1.2% | drng 113 |
| `TRIKE-2` | 封装 | 6.3% | 21% | drng 267, pseudohash 2 |
| `TRIKE-2` | 解封装 | 1.2% | 3.9% | drng 266, pseudohash 2 |
| `TRIKE-5` | 密钥生成 | 0.0% | 0.3% | drng 171 |
| `TRIKE-5` | 封装 | 2.0% | 5.3% | drng 433, pseudohash 2 |
| `TRIKE-5` | 解封装 | 0.7% | 1.8% | drng 432, pseudohash 2 |
| `TRIKE-7` | 密钥生成 | 0.0% | 0.1% | drng 255 |
| `TRIKE-7` | 封装 | 1.3% | 3.0% | drng 663, pseudohash 2 |
| `TRIKE-7` | 解封装 | 0.4% | 1.0% | drng 662, pseudohash 2 |
| `TRIKE-9` | 密钥生成 | 0.0% | 0.2% | drng 339 |
| `TRIKE-9` | 封装 | 2.1% | 4.1% | drng 881, pseudohash 2 |
| `TRIKE-9` | 解封装 | 0.4% | 0.7% | drng 880, pseudohash 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `TRIKE-2` | KAT 日志（sha256 `45ce672140b72918…`） | `kat/kem-36/TRIKE-2.log` |
| `TRIKE-2` | 解封装计时 | `records/kem-36/TRIKE-2__dec.json` |
| `TRIKE-2` | 封装计时 | `records/kem-36/TRIKE-2__enc.json` |
| `TRIKE-2` | 密钥生成计时 | `records/kem-36/TRIKE-2__keygen.json` |
| `TRIKE-2` | 解封装哈希剖析 | `profile/kem-36/TRIKE-2__dec.json` |
| `TRIKE-2` | 封装哈希剖析 | `profile/kem-36/TRIKE-2__enc.json` |
| `TRIKE-2` | 密钥生成哈希剖析 | `profile/kem-36/TRIKE-2__keygen.json` |
| `TRIKE-5` | KAT 日志（sha256 `f03ad615d441c702…`） | `kat/kem-36/TRIKE-5.log` |
| `TRIKE-5` | 解封装计时 | `records/kem-36/TRIKE-5__dec.json` |
| `TRIKE-5` | 封装计时 | `records/kem-36/TRIKE-5__enc.json` |
| `TRIKE-5` | 密钥生成计时 | `records/kem-36/TRIKE-5__keygen.json` |
| `TRIKE-5` | 解封装哈希剖析 | `profile/kem-36/TRIKE-5__dec.json` |
| `TRIKE-5` | 封装哈希剖析 | `profile/kem-36/TRIKE-5__enc.json` |
| `TRIKE-5` | 密钥生成哈希剖析 | `profile/kem-36/TRIKE-5__keygen.json` |
| `TRIKE-7` | KAT 日志（sha256 `62cc4313b653022e…`） | `kat/kem-36/TRIKE-7.log` |
| `TRIKE-7` | 解封装计时 | `records/kem-36/TRIKE-7__dec.json` |
| `TRIKE-7` | 封装计时 | `records/kem-36/TRIKE-7__enc.json` |
| `TRIKE-7` | 密钥生成计时 | `records/kem-36/TRIKE-7__keygen.json` |
| `TRIKE-7` | 解封装哈希剖析 | `profile/kem-36/TRIKE-7__dec.json` |
| `TRIKE-7` | 封装哈希剖析 | `profile/kem-36/TRIKE-7__enc.json` |
| `TRIKE-7` | 密钥生成哈希剖析 | `profile/kem-36/TRIKE-7__keygen.json` |
| `TRIKE-9` | KAT 日志（sha256 `ca06ad9161d1d573…`） | `kat/kem-36/TRIKE-9.log` |
| `TRIKE-9` | 解封装计时 | `records/kem-36/TRIKE-9__dec.json` |
| `TRIKE-9` | 封装计时 | `records/kem-36/TRIKE-9__enc.json` |
| `TRIKE-9` | 密钥生成计时 | `records/kem-36/TRIKE-9__keygen.json` |
| `TRIKE-9` | 解封装哈希剖析 | `profile/kem-36/TRIKE-9__dec.json` |
| `TRIKE-9` | 封装哈希剖析 | `profile/kem-36/TRIKE-9__enc.json` |
| `TRIKE-9` | 密钥生成哈希剖析 | `profile/kem-36/TRIKE-9__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
