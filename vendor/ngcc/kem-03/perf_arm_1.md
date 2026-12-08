# kem-03 BAG-Loong：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-03` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560843247898624.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：BAG-Loong
- 实测实现版本：参考实现
- 参数集：`BAG-Loong-128`, `BAG-Loong-256`, `BAG-Loong-384`, `BAG-Loong-512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-03/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `BAG-Loong-128` | 指南 | PASS |
| `BAG-Loong-256` | 指南 | PASS |
| `BAG-Loong-384` | 指南 | PASS |
| `BAG-Loong-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `BAG-Loong-128` | 密钥生成 | 48.72 M | 18.1 ms | 55.3 | 18 ms | 170 (5 × 34) |
| `BAG-Loong-128` | 封装 | 49.37 M | 18.3 ms | 54.5 | 18.3 ms | 175 (5 × 35) |
| `BAG-Loong-128` | 解封装 | 88.21 M | 32.7 ms | 30.6 | 32.5 ms | 100 (5 × 20) |
| `BAG-Loong-256` | 密钥生成 | 125.94 M | 46.7 ms | 21.4 | 46.5 ms | 100 (5 × 20) |
| `BAG-Loong-256` | 封装 | 111.06 M | 41.2 ms | 24.3 | 41.2 ms | 100 (5 × 20) |
| `BAG-Loong-256` | 解封装 | 214.51 M | 79.6 ms | 12.6 | 79.5 ms | 100 (5 × 20) |
| `BAG-Loong-384` | 密钥生成 | 279.28 M | 104 ms | 9.65 | 103 ms | 100 (5 × 20) |
| `BAG-Loong-384` | 封装 | 228.43 M | 84.8 ms | 11.8 | 84.6 ms | 100 (5 × 20) |
| `BAG-Loong-384` | 解封装 | 438.21 M | 163 ms | 6.15 | 162 ms | 100 (5 × 20) |
| `BAG-Loong-512` | 密钥生成 | 468.28 M | 174 ms | 5.76 | 174 ms | 100 (5 × 20) |
| `BAG-Loong-512` | 封装 | 337.55 M | 125 ms | 7.98 | 125 ms | 100 (5 × 20) |
| `BAG-Loong-512` | 解封装 | 637.67 M | 237 ms | 4.23 | 236 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `BAG-Loong-128` | 密钥生成 | 50348 | 1448 KiB | 4324 KiB |
| `BAG-Loong-128` | 封装 | 50348 | 3748 KiB | 4316 KiB |
| `BAG-Loong-128` | 解封装 | 50348 | 2324 KiB | 2388 KiB |
| `BAG-Loong-256` | 密钥生成 | 50580 | 1460 KiB | 5320 KiB |
| `BAG-Loong-256` | 封装 | 50580 | 4372 KiB | 5128 KiB |
| `BAG-Loong-256` | 解封装 | 50580 | 3808 KiB | 5332 KiB |
| `BAG-Loong-384` | 密钥生成 | 50660 | 1484 KiB | 5844 KiB |
| `BAG-Loong-384` | 封装 | 50660 | 4740 KiB | 5880 KiB |
| `BAG-Loong-384` | 解封装 | 50660 | 4708 KiB | 5868 KiB |
| `BAG-Loong-512` | 密钥生成 | 50540 | 1516 KiB | 6708 KiB |
| `BAG-Loong-512` | 封装 | 50540 | 5704 KiB | 7752 KiB |
| `BAG-Loong-512` | 解封装 | 50540 | 4340 KiB | 6388 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `BAG-Loong-128` | 2500 | 5064 | 3071 | 16 |
| `BAG-Loong-256` | 6597 | 13258 | 8400 | 32 |
| `BAG-Loong-384` | 12152 | 24368 | 15112 | 48 |
| `BAG-Loong-512` | 19043 | 38150 | 21660 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**，`loong_hash_tagged_sm3_256` 包装 sm3hash

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `BAG-Loong-128` | 密钥生成 | 78% | 0.0% | drng 3, pseudoXOF 2 |
| `BAG-Loong-128` | 封装 | 82% | 0.0% | drng 2, pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `BAG-Loong-128` | 解封装 | 75% | 0.0% | pseudoXOF 4, pseudohash 1, sm3hash 1 |
| `BAG-Loong-256` | 密钥生成 | 55% | 0.0% | drng 3, pseudoXOF 2 |
| `BAG-Loong-256` | 封装 | 66% | 0.0% | drng 2, pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `BAG-Loong-256` | 解封装 | 60% | 0.0% | pseudoXOF 4, pseudohash 1, sm3hash 1 |
| `BAG-Loong-384` | 密钥生成 | 52% | 0.0% | drng 3, pseudoXOF 2 |
| `BAG-Loong-384` | 封装 | 63% | 0.0% | drng 2, pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `BAG-Loong-384` | 解封装 | 61% | 0.0% | pseudoXOF 4, pseudohash 1, sm3hash 1 |
| `BAG-Loong-512` | 密钥生成 | 42% | 0.0% | drng 3, pseudoXOF 2 |
| `BAG-Loong-512` | 封装 | 58% | 0.0% | drng 2, pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `BAG-Loong-512` | 解封装 | 58% | 0.0% | pseudoXOF 4, pseudohash 1, sm3hash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `BAG-Loong-128` | KAT 日志（sha256 `9676867b0011052d…`） | `kat/kem-03/BAG-Loong-128.log` |
| `BAG-Loong-128` | 解封装计时 | `records/kem-03/BAG-Loong-128__dec.json` |
| `BAG-Loong-128` | 封装计时 | `records/kem-03/BAG-Loong-128__enc.json` |
| `BAG-Loong-128` | 密钥生成计时 | `records/kem-03/BAG-Loong-128__keygen.json` |
| `BAG-Loong-128` | 解封装哈希剖析 | `profile/kem-03/BAG-Loong-128__dec.json` |
| `BAG-Loong-128` | 封装哈希剖析 | `profile/kem-03/BAG-Loong-128__enc.json` |
| `BAG-Loong-128` | 密钥生成哈希剖析 | `profile/kem-03/BAG-Loong-128__keygen.json` |
| `BAG-Loong-256` | KAT 日志（sha256 `492a5418cad31b79…`） | `kat/kem-03/BAG-Loong-256.log` |
| `BAG-Loong-256` | 解封装计时 | `records/kem-03/BAG-Loong-256__dec.json` |
| `BAG-Loong-256` | 封装计时 | `records/kem-03/BAG-Loong-256__enc.json` |
| `BAG-Loong-256` | 密钥生成计时 | `records/kem-03/BAG-Loong-256__keygen.json` |
| `BAG-Loong-256` | 解封装哈希剖析 | `profile/kem-03/BAG-Loong-256__dec.json` |
| `BAG-Loong-256` | 封装哈希剖析 | `profile/kem-03/BAG-Loong-256__enc.json` |
| `BAG-Loong-256` | 密钥生成哈希剖析 | `profile/kem-03/BAG-Loong-256__keygen.json` |
| `BAG-Loong-384` | KAT 日志（sha256 `d6d0af3b3a3039d8…`） | `kat/kem-03/BAG-Loong-384.log` |
| `BAG-Loong-384` | 解封装计时 | `records/kem-03/BAG-Loong-384__dec.json` |
| `BAG-Loong-384` | 封装计时 | `records/kem-03/BAG-Loong-384__enc.json` |
| `BAG-Loong-384` | 密钥生成计时 | `records/kem-03/BAG-Loong-384__keygen.json` |
| `BAG-Loong-384` | 解封装哈希剖析 | `profile/kem-03/BAG-Loong-384__dec.json` |
| `BAG-Loong-384` | 封装哈希剖析 | `profile/kem-03/BAG-Loong-384__enc.json` |
| `BAG-Loong-384` | 密钥生成哈希剖析 | `profile/kem-03/BAG-Loong-384__keygen.json` |
| `BAG-Loong-512` | KAT 日志（sha256 `933fdc21732ef6e5…`） | `kat/kem-03/BAG-Loong-512.log` |
| `BAG-Loong-512` | 解封装计时 | `records/kem-03/BAG-Loong-512__dec.json` |
| `BAG-Loong-512` | 封装计时 | `records/kem-03/BAG-Loong-512__enc.json` |
| `BAG-Loong-512` | 密钥生成计时 | `records/kem-03/BAG-Loong-512__keygen.json` |
| `BAG-Loong-512` | 解封装哈希剖析 | `profile/kem-03/BAG-Loong-512__dec.json` |
| `BAG-Loong-512` | 封装哈希剖析 | `profile/kem-03/BAG-Loong-512__enc.json` |
| `BAG-Loong-512` | 密钥生成哈希剖析 | `profile/kem-03/BAG-Loong-512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
