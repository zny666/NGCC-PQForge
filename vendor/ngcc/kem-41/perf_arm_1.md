# kem-41 ZEN：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-41` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560890563842048.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：ZEN
- 实测实现版本：参考实现
- 参数集：`ZEN_128`, `ZEN_256`, `ZEN_512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-41/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `ZEN_128` | 指南 | PASS |
| `ZEN_256` | 指南 | PASS |
| `ZEN_512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `ZEN_128` | 密钥生成 | 153.2 k | 56.8 µs | 1.76e+04 | 56.8 µs | 43720 (5 × 8744) |
| `ZEN_128` | 封装 | 122.1 k | 45.3 µs | 2.21e+04 | 45.2 µs | 66950 (5 × 13390) |
| `ZEN_128` | 解封装 | 145.3 k | 53.9 µs | 1.85e+04 | 53.9 µs | 56540 (5 × 11308) |
| `ZEN_256` | 密钥生成 | 263.3 k | 97.7 µs | 1.02e+04 | 97.5 µs | 27925 (5 × 5585) |
| `ZEN_256` | 封装 | 152.4 k | 56.6 µs | 1.77e+04 | 56.5 µs | 53040 (5 × 10608) |
| `ZEN_256` | 解封装 | 211.2 k | 78.4 µs | 1.28e+04 | 78.4 µs | 36145 (5 × 7229) |
| `ZEN_512` | 密钥生成 | 735.6 k | 273 µs | 3.66e+03 | 273 µs | 12330 (5 × 2466) |
| `ZEN_512` | 封装 | 425.3 k | 158 µs | 6.34e+03 | 158 µs | 19600 (5 × 3920) |
| `ZEN_512` | 解封装 | 569.0 k | 211 µs | 4.74e+03 | 211 µs | 14825 (5 × 2965) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `ZEN_128` | 密钥生成 | 34372 | 1428 KiB | 1496 KiB |
| `ZEN_128` | 封装 | 34372 | 1436 KiB | 1500 KiB |
| `ZEN_128` | 解封装 | 34372 | 1440 KiB | 1504 KiB |
| `ZEN_256` | 密钥生成 | 39768 | 1436 KiB | 1512 KiB |
| `ZEN_256` | 封装 | 39768 | 1448 KiB | 1512 KiB |
| `ZEN_256` | 解封装 | 39768 | 1448 KiB | 1512 KiB |
| `ZEN_512` | 密钥生成 | 46376 | 1444 KiB | 1544 KiB |
| `ZEN_512` | 封装 | 46376 | 1480 KiB | 1548 KiB |
| `ZEN_512` | 解封装 | 46376 | 1480 KiB | 1548 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `ZEN_128` | 615 | 1303 | 512 | 16 |
| `ZEN_256` | 1229 | 2605 | 1024 | 32 |
| `ZEN_512` | 2458 | 5210 | 2048 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `ZEN_128` | 密钥生成 | 41% | 6.5% | drng 2, pseudoXOF 3.05, sm3hash 1 |
| `ZEN_128` | 封装 | 74% | 3.5% | drng 1, pseudoXOF 2, pseudohash 1, sm3hash 1 |
| `ZEN_128` | 解封装 | 62% | 0.0% | pseudoXOF 2, pseudohash 1, sm3hash 1 |
| `ZEN_256` | 密钥生成 | 50% | 3.7% | drng 2, pseudoXOF 3.02, sm3hash 1 |
| `ZEN_256` | 封装 | 58% | 2.8% | drng 1, pseudoXOF 2, pseudohash 1, sm3hash 1 |
| `ZEN_256` | 解封装 | 40% | 0.0% | pseudoXOF 2, pseudohash 1, sm3hash 1 |
| `ZEN_512` | 密钥生成 | 58% | 1.5% | drng 2, pseudoXOF 2.93, pseudohash 1 |
| `ZEN_512` | 封装 | 64% | 1.3% | drng 1, pseudoXOF 2, pseudohash 2 |
| `ZEN_512` | 解封装 | 45% | 0.0% | pseudoXOF 3, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `ZEN_128` | KAT 日志（sha256 `d512ed6722630117…`） | `kat/kem-41/ZEN_128.log` |
| `ZEN_128` | 解封装计时 | `records/kem-41/ZEN_128__dec.json` |
| `ZEN_128` | 封装计时 | `records/kem-41/ZEN_128__enc.json` |
| `ZEN_128` | 密钥生成计时 | `records/kem-41/ZEN_128__keygen.json` |
| `ZEN_128` | 解封装哈希剖析 | `profile/kem-41/ZEN_128__dec.json` |
| `ZEN_128` | 封装哈希剖析 | `profile/kem-41/ZEN_128__enc.json` |
| `ZEN_128` | 密钥生成哈希剖析 | `profile/kem-41/ZEN_128__keygen.json` |
| `ZEN_256` | KAT 日志（sha256 `8581e6db3ce27bc6…`） | `kat/kem-41/ZEN_256.log` |
| `ZEN_256` | 解封装计时 | `records/kem-41/ZEN_256__dec.json` |
| `ZEN_256` | 封装计时 | `records/kem-41/ZEN_256__enc.json` |
| `ZEN_256` | 密钥生成计时 | `records/kem-41/ZEN_256__keygen.json` |
| `ZEN_256` | 解封装哈希剖析 | `profile/kem-41/ZEN_256__dec.json` |
| `ZEN_256` | 封装哈希剖析 | `profile/kem-41/ZEN_256__enc.json` |
| `ZEN_256` | 密钥生成哈希剖析 | `profile/kem-41/ZEN_256__keygen.json` |
| `ZEN_512` | KAT 日志（sha256 `ffab40d5a99ad40d…`） | `kat/kem-41/ZEN_512.log` |
| `ZEN_512` | 解封装计时 | `records/kem-41/ZEN_512__dec.json` |
| `ZEN_512` | 封装计时 | `records/kem-41/ZEN_512__enc.json` |
| `ZEN_512` | 密钥生成计时 | `records/kem-41/ZEN_512__keygen.json` |
| `ZEN_512` | 解封装哈希剖析 | `profile/kem-41/ZEN_512__dec.json` |
| `ZEN_512` | 封装哈希剖析 | `profile/kem-41/ZEN_512__enc.json` |
| `ZEN_512` | 密钥生成哈希剖析 | `profile/kem-41/ZEN_512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
