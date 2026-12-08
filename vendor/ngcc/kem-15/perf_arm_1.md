# kem-15 FLIT：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-15` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844812374016.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：FLIT
- 实测实现版本：参考实现
- 参数集：`FLIT128_REF`, `FLIT256_REF`, `FLIT512_REF`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-15/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `FLIT128_REF` | 指南 | PASS |
| `FLIT256_REF` | 指南 | PASS |
| `FLIT512_REF` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `FLIT128_REF` | 密钥生成 | 107.1 k | 39.7 µs | 2.52e+04 | 39.7 µs | 70485 (5 × 14097) |
| `FLIT128_REF` | 封装 | 100.3 k | 37.2 µs | 2.69e+04 | 37.2 µs | 80810 (5 × 16162) |
| `FLIT128_REF` | 解封装 | 122.4 k | 45.4 µs | 2.2e+04 | 45.4 µs | 66395 (5 × 13279) |
| `FLIT256_REF` | 密钥生成 | 260.5 k | 96.6 µs | 1.03e+04 | 96.5 µs | 33380 (5 × 6676) |
| `FLIT256_REF` | 封装 | 203.9 k | 75.6 µs | 1.32e+04 | 75.6 µs | 40270 (5 × 8054) |
| `FLIT256_REF` | 解封装 | 272.4 k | 101 µs | 9.89e+03 | 101 µs | 30535 (5 × 6107) |
| `FLIT512_REF` | 密钥生成 | 1.07 M | 396 µs | 2.52e+03 | 396 µs | 8300 (5 × 1660) |
| `FLIT512_REF` | 封装 | 766.5 k | 284 µs | 3.52e+03 | 284 µs | 11040 (5 × 2208) |
| `FLIT512_REF` | 解封装 | 928.3 k | 344 µs | 2.9e+03 | 344 µs | 9090 (5 × 1818) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `FLIT128_REF` | 密钥生成 | 29904 | 3428 KiB | 3496 KiB |
| `FLIT128_REF` | 封装 | 29904 | 1424 KiB | 1488 KiB |
| `FLIT128_REF` | 解封装 | 29904 | 1420 KiB | 1484 KiB |
| `FLIT256_REF` | 密钥生成 | 30096 | 1420 KiB | 1492 KiB |
| `FLIT256_REF` | 封装 | 30096 | 1432 KiB | 1496 KiB |
| `FLIT256_REF` | 解封装 | 30096 | 1436 KiB | 1500 KiB |
| `FLIT512_REF` | 密钥生成 | 27472 | 1428 KiB | 1516 KiB |
| `FLIT512_REF` | 封装 | 27472 | 1448 KiB | 1520 KiB |
| `FLIT512_REF` | 解封装 | 27472 | 1452 KiB | 1524 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `FLIT128_REF` | 615 | 1351 | 512 | 32 |
| `FLIT256_REF` | 1229 | 2605 | 1024 | 32 |
| `FLIT512_REF` | 3072 | 6336 | 2304 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `FLIT128_REF` | 密钥生成 | 38% | 7.9% | drng 2, pseudoXOF 2.98, sm3hash 1 |
| `FLIT128_REF` | 封装 | 60% | 4.2% | drng 1, pseudoXOF 3, pseudohash 1, sm3hash 3 |
| `FLIT128_REF` | 解封装 | 38% | 0.0% | pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `FLIT256_REF` | 密钥生成 | 36% | 3.3% | drng 2, pseudoXOF 3.01, sm3hash 1 |
| `FLIT256_REF` | 封装 | 50% | 2.1% | drng 1, pseudoXOF 3, pseudohash 1, sm3hash 3 |
| `FLIT256_REF` | 解封装 | 28% | 0.0% | pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `FLIT512_REF` | 密钥生成 | 37% | 1.0% | drng 2, pseudoXOF 3.03, pseudohash 1 |
| `FLIT512_REF` | 封装 | 61% | 0.8% | drng 1, pseudoXOF 3, pseudohash 4 |
| `FLIT512_REF` | 解封装 | 34% | 0.0% | pseudoXOF 3, pseudohash 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `FLIT128_REF` | KAT 日志（sha256 `bb801e99741d0972…`） | `kat/kem-15/FLIT128_REF.log` |
| `FLIT128_REF` | 解封装计时 | `records/kem-15/FLIT128_REF__dec.json` |
| `FLIT128_REF` | 封装计时 | `records/kem-15/FLIT128_REF__enc.json` |
| `FLIT128_REF` | 密钥生成计时 | `records/kem-15/FLIT128_REF__keygen.json` |
| `FLIT128_REF` | 解封装哈希剖析 | `profile/kem-15/FLIT128_REF__dec.json` |
| `FLIT128_REF` | 封装哈希剖析 | `profile/kem-15/FLIT128_REF__enc.json` |
| `FLIT128_REF` | 密钥生成哈希剖析 | `profile/kem-15/FLIT128_REF__keygen.json` |
| `FLIT256_REF` | KAT 日志（sha256 `3bffd869ee3e5ae8…`） | `kat/kem-15/FLIT256_REF.log` |
| `FLIT256_REF` | 解封装计时 | `records/kem-15/FLIT256_REF__dec.json` |
| `FLIT256_REF` | 封装计时 | `records/kem-15/FLIT256_REF__enc.json` |
| `FLIT256_REF` | 密钥生成计时 | `records/kem-15/FLIT256_REF__keygen.json` |
| `FLIT256_REF` | 解封装哈希剖析 | `profile/kem-15/FLIT256_REF__dec.json` |
| `FLIT256_REF` | 封装哈希剖析 | `profile/kem-15/FLIT256_REF__enc.json` |
| `FLIT256_REF` | 密钥生成哈希剖析 | `profile/kem-15/FLIT256_REF__keygen.json` |
| `FLIT512_REF` | KAT 日志（sha256 `aaec32954d4dc5ce…`） | `kat/kem-15/FLIT512_REF.log` |
| `FLIT512_REF` | 解封装计时 | `records/kem-15/FLIT512_REF__dec.json` |
| `FLIT512_REF` | 封装计时 | `records/kem-15/FLIT512_REF__enc.json` |
| `FLIT512_REF` | 密钥生成计时 | `records/kem-15/FLIT512_REF__keygen.json` |
| `FLIT512_REF` | 解封装哈希剖析 | `profile/kem-15/FLIT512_REF__dec.json` |
| `FLIT512_REF` | 封装哈希剖析 | `profile/kem-15/FLIT512_REF__enc.json` |
| `FLIT512_REF` | 密钥生成哈希剖析 | `profile/kem-15/FLIT512_REF__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
