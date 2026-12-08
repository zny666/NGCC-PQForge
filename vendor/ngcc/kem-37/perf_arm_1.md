# kem-37 TriQ-KEM：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-37` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560881558671360.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：TriQ-KEM
- 实测实现版本：参考实现
- 参数集：`TriQ-KEM-128`, `TriQ-KEM-256`, `TriQ-KEM-384`, `TriQ-KEM-512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-37/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `TriQ-KEM-128` | 指南 | PASS |
| `TriQ-KEM-256` | 指南 | PASS |
| `TriQ-KEM-384` | 指南 | PASS |
| `TriQ-KEM-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `TriQ-KEM-128` | 密钥生成 | 2.51 M | 932 µs | 1.07e+03 | 931 µs | 3285 (5 × 657) |
| `TriQ-KEM-128` | 封装 | 4.59 M | 1.7 ms | 587 | 1.7 ms | 1850 (5 × 370) |
| `TriQ-KEM-128` | 解封装 | 6.85 M | 2.54 ms | 394 | 2.54 ms | 1240 (5 × 248) |
| `TriQ-KEM-256` | 密钥生成 | 13.68 M | 5.07 ms | 197 | 5.07 ms | 620 (5 × 124) |
| `TriQ-KEM-256` | 封装 | 26.90 M | 9.98 ms | 100 | 9.98 ms | 320 (5 × 64) |
| `TriQ-KEM-256` | 解封装 | 39.89 M | 14.8 ms | 67.6 | 14.8 ms | 215 (5 × 43) |
| `TriQ-KEM-384` | 密钥生成 | 36.83 M | 13.7 ms | 73.2 | 13.7 ms | 230 (5 × 46) |
| `TriQ-KEM-384` | 封装 | 72.73 M | 27 ms | 37.1 | 27 ms | 120 (5 × 24) |
| `TriQ-KEM-384` | 解封装 | 108.65 M | 40.3 ms | 24.8 | 40.3 ms | 100 (5 × 20) |
| `TriQ-KEM-512` | 密钥生成 | 80.05 M | 29.7 ms | 33.7 | 29.7 ms | 110 (5 × 22) |
| `TriQ-KEM-512` | 封装 | 157.68 M | 58.5 ms | 17.1 | 58.5 ms | 100 (5 × 20) |
| `TriQ-KEM-512` | 解封装 | 233.75 M | 86.7 ms | 11.5 | 86.7 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `TriQ-KEM-128` | 密钥生成 | 40680 | 3448 KiB | 3560 KiB |
| `TriQ-KEM-128` | 封装 | 40680 | 1492 KiB | 1556 KiB |
| `TriQ-KEM-128` | 解封装 | 40680 | 1496 KiB | 1560 KiB |
| `TriQ-KEM-256` | 密钥生成 | 43644 | 1452 KiB | 1664 KiB |
| `TriQ-KEM-256` | 封装 | 43644 | 1616 KiB | 1688 KiB |
| `TriQ-KEM-256` | 解封装 | 43644 | 3644 KiB | 3708 KiB |
| `TriQ-KEM-384` | 密钥生成 | 53736 | 3480 KiB | 3784 KiB |
| `TriQ-KEM-384` | 封装 | 53736 | 1808 KiB | 1876 KiB |
| `TriQ-KEM-384` | 解封装 | 53736 | 1852 KiB | 1924 KiB |
| `TriQ-KEM-512` | 密钥生成 | 60448 | 1528 KiB | 1980 KiB |
| `TriQ-KEM-512` | 封装 | 60448 | 2028 KiB | 2096 KiB |
| `TriQ-KEM-512` | 解封装 | 60448 | 2112 KiB | 2184 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `TriQ-KEM-128` | 2054 | 2102 | 4086 | 16 |
| `TriQ-KEM-256` | 6328 | 6424 | 12472 | 32 |
| `TriQ-KEM-384` | 12255 | 12399 | 24335 | 48 |
| `TriQ-KEM-512` | 19768 | 19960 | 39320 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `TriQ-KEM-128` | 密钥生成 | 17% | 0.5% | drng 2, pseudoXOF 8, sm3hash 1 |
| `TriQ-KEM-128` | 封装 | 9.3% | 0.2% | drng 2, pseudoXOF 6.01, sm3hash 2 |
| `TriQ-KEM-128` | 解封装 | 7.0% | 0.0% | pseudoXOF 6, sm3hash 3 |
| `TriQ-KEM-256` | 密钥生成 | 6.1% | 0.1% | drng 2, pseudoXOF 9.09 |
| `TriQ-KEM-256` | 封装 | 4.3% | 0.0% | drng 2, pseudoXOF 8, pseudohash 1, sm3hash 1 |
| `TriQ-KEM-256` | 解封装 | 3.5% | 0.0% | pseudoXOF 8, pseudohash 1, sm3hash 2 |
| `TriQ-KEM-384` | 密钥生成 | 4.2% | 0.0% | drng 2, pseudoXOF 10.8 |
| `TriQ-KEM-384` | 封装 | 2.9% | 0.0% | drng 2, pseudoXOF 9, pseudohash 1 |
| `TriQ-KEM-384` | 解封装 | 2.8% | 0.0% | pseudoXOF 10, pseudohash 1 |
| `TriQ-KEM-512` | 密钥生成 | 5.4% | 0.0% | drng 2, pseudoXOF 10.9 |
| `TriQ-KEM-512` | 封装 | 3.8% | 0.0% | drng 2, pseudoXOF 11.1, pseudohash 1 |
| `TriQ-KEM-512` | 解封装 | 3.3% | 0.0% | pseudoXOF 12, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `TriQ-KEM-128` | KAT 日志（sha256 `71a372f47b434569…`） | `kat/kem-37/TriQ-KEM-128.log` |
| `TriQ-KEM-128` | 解封装计时 | `records/kem-37/TriQ-KEM-128__dec.json` |
| `TriQ-KEM-128` | 封装计时 | `records/kem-37/TriQ-KEM-128__enc.json` |
| `TriQ-KEM-128` | 密钥生成计时 | `records/kem-37/TriQ-KEM-128__keygen.json` |
| `TriQ-KEM-128` | 解封装哈希剖析 | `profile/kem-37/TriQ-KEM-128__dec.json` |
| `TriQ-KEM-128` | 封装哈希剖析 | `profile/kem-37/TriQ-KEM-128__enc.json` |
| `TriQ-KEM-128` | 密钥生成哈希剖析 | `profile/kem-37/TriQ-KEM-128__keygen.json` |
| `TriQ-KEM-256` | KAT 日志（sha256 `e3883e15b4f965e1…`） | `kat/kem-37/TriQ-KEM-256.log` |
| `TriQ-KEM-256` | 解封装计时 | `records/kem-37/TriQ-KEM-256__dec.json` |
| `TriQ-KEM-256` | 封装计时 | `records/kem-37/TriQ-KEM-256__enc.json` |
| `TriQ-KEM-256` | 密钥生成计时 | `records/kem-37/TriQ-KEM-256__keygen.json` |
| `TriQ-KEM-256` | 解封装哈希剖析 | `profile/kem-37/TriQ-KEM-256__dec.json` |
| `TriQ-KEM-256` | 封装哈希剖析 | `profile/kem-37/TriQ-KEM-256__enc.json` |
| `TriQ-KEM-256` | 密钥生成哈希剖析 | `profile/kem-37/TriQ-KEM-256__keygen.json` |
| `TriQ-KEM-384` | KAT 日志（sha256 `923fa5f947db944c…`） | `kat/kem-37/TriQ-KEM-384.log` |
| `TriQ-KEM-384` | 解封装计时 | `records/kem-37/TriQ-KEM-384__dec.json` |
| `TriQ-KEM-384` | 封装计时 | `records/kem-37/TriQ-KEM-384__enc.json` |
| `TriQ-KEM-384` | 密钥生成计时 | `records/kem-37/TriQ-KEM-384__keygen.json` |
| `TriQ-KEM-384` | 解封装哈希剖析 | `profile/kem-37/TriQ-KEM-384__dec.json` |
| `TriQ-KEM-384` | 封装哈希剖析 | `profile/kem-37/TriQ-KEM-384__enc.json` |
| `TriQ-KEM-384` | 密钥生成哈希剖析 | `profile/kem-37/TriQ-KEM-384__keygen.json` |
| `TriQ-KEM-512` | KAT 日志（sha256 `a234f5860365b710…`） | `kat/kem-37/TriQ-KEM-512.log` |
| `TriQ-KEM-512` | 解封装计时 | `records/kem-37/TriQ-KEM-512__dec.json` |
| `TriQ-KEM-512` | 封装计时 | `records/kem-37/TriQ-KEM-512__enc.json` |
| `TriQ-KEM-512` | 密钥生成计时 | `records/kem-37/TriQ-KEM-512__keygen.json` |
| `TriQ-KEM-512` | 解封装哈希剖析 | `profile/kem-37/TriQ-KEM-512__dec.json` |
| `TriQ-KEM-512` | 封装哈希剖析 | `profile/kem-37/TriQ-KEM-512__enc.json` |
| `TriQ-KEM-512` | 密钥生成哈希剖析 | `profile/kem-37/TriQ-KEM-512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
