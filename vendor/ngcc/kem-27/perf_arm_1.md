# kem-27 NTRE Key Encapsulation Mechanism：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-27` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560863326031872.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：NTRE Key Encapsulation Mechanism
- 实测实现版本：参考实现
- 参数集：`NTRE-128`, `NTRE-256`, `NTRE-512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-27/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `NTRE-128` | 指南 | PASS |
| `NTRE-256` | 指南 | PASS |
| `NTRE-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `NTRE-128` | 密钥生成 | 109.4 k | 40.6 µs | 2.46e+04 | 40.6 µs | 62665 (5 × 12533) |
| `NTRE-128` | 封装 | 82.1 k | 30.5 µs | 3.28e+04 | 30.4 µs | 96385 (5 × 19277) |
| `NTRE-128` | 解封装 | 73.4 k | 27.2 µs | 3.67e+04 | 27.2 µs | 100000 (5 × 20000) |
| `NTRE-256` | 密钥生成 | 188.4 k | 69.9 µs | 1.43e+04 | 69.6 µs | 38930 (5 × 7786) |
| `NTRE-256` | 封装 | 150.4 k | 55.9 µs | 1.79e+04 | 55.9 µs | 54860 (5 × 10972) |
| `NTRE-256` | 解封装 | 136.9 k | 50.8 µs | 1.97e+04 | 50.8 µs | 59260 (5 × 11852) |
| `NTRE-512` | 密钥生成 | 374.5 k | 139 µs | 7.2e+03 | 138 µs | 21685 (5 × 4337) |
| `NTRE-512` | 封装 | 339.0 k | 126 µs | 7.95e+03 | 126 µs | 24810 (5 × 4962) |
| `NTRE-512` | 解封装 | 326.6 k | 121 µs | 8.25e+03 | 121 µs | 25670 (5 × 5134) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `NTRE-128` | 密钥生成 | 23548 | 1416 KiB | 1480 KiB |
| `NTRE-128` | 封装 | 23548 | 1420 KiB | 1484 KiB |
| `NTRE-128` | 解封装 | 23548 | 1424 KiB | 1488 KiB |
| `NTRE-256` | 密钥生成 | 24020 | 1420 KiB | 1492 KiB |
| `NTRE-256` | 封装 | 24020 | 1432 KiB | 1496 KiB |
| `NTRE-256` | 解封装 | 24020 | 1440 KiB | 1504 KiB |
| `NTRE-512` | 密钥生成 | 24964 | 1428 KiB | 1508 KiB |
| `NTRE-512` | 封装 | 24964 | 1444 KiB | 1508 KiB |
| `NTRE-512` | 解封装 | 24964 | 1460 KiB | 1524 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `NTRE-128` | 972 | 1976 | 972 | 64 |
| `NTRE-256` | 1944 | 3920 | 1944 | 64 |
| `NTRE-512` | 3456 | 6944 | 3456 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `NTRE-128` | 密钥生成 | 34% | 7.8% | drng 2, pseudoXOF 2, sm3hash 1 |
| `NTRE-128` | 封装 | 65% | 6.8% | drng 1, pseudoXOF 2, sm3hash 1 |
| `NTRE-128` | 解封装 | 44% | 0.0% | pseudoXOF 2 |
| `NTRE-256` | 密钥生成 | 37% | 4.5% | drng 2, pseudoXOF 2, sm3hash 1 |
| `NTRE-256` | 封装 | 67% | 4.7% | drng 1, pseudoXOF 2, sm3hash 1 |
| `NTRE-256` | 解封装 | 45% | 0.0% | pseudoXOF 2 |
| `NTRE-512` | 密钥生成 | 32% | 2.3% | drng 2, pseudoXOF 2, sm3hash 1 |
| `NTRE-512` | 封装 | 66% | 2.9% | drng 1, pseudoXOF 2, sm3hash 1 |
| `NTRE-512` | 解封装 | 47% | 0.0% | pseudoXOF 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `NTRE-128` | KAT 日志（sha256 `5c01aec457cb0a2b…`） | `kat/kem-27/NTRE-128.log` |
| `NTRE-128` | 解封装计时 | `records/kem-27/NTRE-128__dec.json` |
| `NTRE-128` | 封装计时 | `records/kem-27/NTRE-128__enc.json` |
| `NTRE-128` | 密钥生成计时 | `records/kem-27/NTRE-128__keygen.json` |
| `NTRE-128` | 解封装哈希剖析 | `profile/kem-27/NTRE-128__dec.json` |
| `NTRE-128` | 封装哈希剖析 | `profile/kem-27/NTRE-128__enc.json` |
| `NTRE-128` | 密钥生成哈希剖析 | `profile/kem-27/NTRE-128__keygen.json` |
| `NTRE-256` | KAT 日志（sha256 `50a6d0699b3eaf08…`） | `kat/kem-27/NTRE-256.log` |
| `NTRE-256` | 解封装计时 | `records/kem-27/NTRE-256__dec.json` |
| `NTRE-256` | 封装计时 | `records/kem-27/NTRE-256__enc.json` |
| `NTRE-256` | 密钥生成计时 | `records/kem-27/NTRE-256__keygen.json` |
| `NTRE-256` | 解封装哈希剖析 | `profile/kem-27/NTRE-256__dec.json` |
| `NTRE-256` | 封装哈希剖析 | `profile/kem-27/NTRE-256__enc.json` |
| `NTRE-256` | 密钥生成哈希剖析 | `profile/kem-27/NTRE-256__keygen.json` |
| `NTRE-512` | KAT 日志（sha256 `9550a28fa1c2998d…`） | `kat/kem-27/NTRE-512.log` |
| `NTRE-512` | 解封装计时 | `records/kem-27/NTRE-512__dec.json` |
| `NTRE-512` | 封装计时 | `records/kem-27/NTRE-512__enc.json` |
| `NTRE-512` | 密钥生成计时 | `records/kem-27/NTRE-512__keygen.json` |
| `NTRE-512` | 解封装哈希剖析 | `profile/kem-27/NTRE-512__dec.json` |
| `NTRE-512` | 封装哈希剖析 | `profile/kem-27/NTRE-512__enc.json` |
| `NTRE-512` | 密钥生成哈希剖析 | `profile/kem-27/NTRE-512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
