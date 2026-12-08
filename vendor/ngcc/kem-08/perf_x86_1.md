# kem-08 BW-KEM：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-08` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560843877044224.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：BW-KEM
- 实测实现版本：参考实现
- 参数集：`BW_KEM_C128`, `BW_KEM_C256`, `BW_KEM_C512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | 第 12 代 Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 时钟 | 最高 2.10 GHz，调频策略为 performance，关闭睿频和 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 评测开始 / 结束时间（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

## 3. 功能测试（KAT）

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-08/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `BW_KEM_C128` | 指南 | PASS |
| `BW_KEM_C256` | 指南 | PASS |
| `BW_KEM_C512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `BW_KEM_C128` | 密钥生成 | 256.8 k | 123 µs | 8.15e+03 | 123 µs | 36695 (5 × 7339) |
| `BW_KEM_C128` | 封装 | 288.5 k | 138 µs | 7.25e+03 | 138 µs | 34045 (5 × 6809) |
| `BW_KEM_C128` | 解封装 | 338.7 k | 162 µs | 6.18e+03 | 162 µs | 28755 (5 × 5751) |
| `BW_KEM_C256` | 密钥生成 | 645.6 k | 308 µs | 3.24e+03 | 308 µs | 15405 (5 × 3081) |
| `BW_KEM_C256` | 封装 | 664.0 k | 317 µs | 3.15e+03 | 317 µs | 15235 (5 × 3047) |
| `BW_KEM_C256` | 解封装 | 793.0 k | 379 µs | 2.64e+03 | 379 µs | 12960 (5 × 2592) |
| `BW_KEM_C512` | 密钥生成 | 2.14 M | 1.02 ms | 978 | 1.02 ms | 4780 (5 × 956) |
| `BW_KEM_C512` | 封装 | 2.16 M | 1.03 ms | 970 | 1.03 ms | 4760 (5 × 952) |
| `BW_KEM_C512` | 解封装 | 2.51 M | 1.2 ms | 835 | 1.2 ms | 4115 (5 × 823) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `BW_KEM_C128` | 密钥生成 | 29209 | 1704 KiB | 1768 KiB |
| `BW_KEM_C128` | 封装 | 29209 | 1688 KiB | 1808 KiB |
| `BW_KEM_C128` | 解封装 | 29209 | 1628 KiB | 1756 KiB |
| `BW_KEM_C256` | 密钥生成 | 37177 | 1724 KiB | 1812 KiB |
| `BW_KEM_C256` | 封装 | 37177 | 1728 KiB | 1792 KiB |
| `BW_KEM_C256` | 解封装 | 37177 | 1740 KiB | 1828 KiB |
| `BW_KEM_C512` | 密钥生成 | 37761 | 1700 KiB | 1824 KiB |
| `BW_KEM_C512` | 封装 | 37761 | 1732 KiB | 1800 KiB |
| `BW_KEM_C512` | 解封装 | 37761 | 1764 KiB | 1832 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `BW_KEM_C128` | 784 | 1585 | 768 | 16 |
| `BW_KEM_C256` | 1568 | 3169 | 1440 | 32 |
| `BW_KEM_C512` | 3136 | 6337 | 2944 | 64 |

## 对称密码原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；优化 AVX2 auxfunc.c 增加了 SM3 计数器块快速路径

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `BW_KEM_C128` | 密钥生成 | 65% | 1.8% | drng 1, pseudoXOF 8.02, sm3hash 1 |
| `BW_KEM_C128` | 封装 | 63% | 1.6% | drng 1, pseudoXOF 9, sm3hash 1 |
| `BW_KEM_C128` | 解封装 | 59% | 0.0% | pseudoXOF 10, sm3hash 1 |
| `BW_KEM_C256` | 密钥生成 | 72% | 1.0% | drng 1, pseudoXOF 24.1, pseudohash 1 |
| `BW_KEM_C256` | 封装 | 71% | 0.7% | drng 1, pseudoXOF 25, pseudohash 1 |
| `BW_KEM_C256` | 解封装 | 64% | 0.0% | pseudoXOF 26, pseudohash 1 |
| `BW_KEM_C512` | 密钥生成 | 77% | 0.4% | drng 1, pseudoXOF 24, pseudohash 1 |
| `BW_KEM_C512` | 封装 | 78% | 0.3% | drng 1, pseudoXOF 25, pseudohash 1 |
| `BW_KEM_C512` | 解封装 | 72% | 0.0% | pseudoXOF 26, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `BW_KEM_C128` | KAT 日志（sha256 `2cac5db0705e2b71…`） | `kat/kem-08/BW_KEM_C128.log` |
| `BW_KEM_C128` | 解封装计时 | `records/kem-08/BW_KEM_C128__dec.json` |
| `BW_KEM_C128` | 封装计时 | `records/kem-08/BW_KEM_C128__enc.json` |
| `BW_KEM_C128` | 密钥生成计时 | `records/kem-08/BW_KEM_C128__keygen.json` |
| `BW_KEM_C128` | 解封装哈希剖析 | `profile/kem-08/BW_KEM_C128__dec.json` |
| `BW_KEM_C128` | 封装哈希剖析 | `profile/kem-08/BW_KEM_C128__enc.json` |
| `BW_KEM_C128` | 密钥生成哈希剖析 | `profile/kem-08/BW_KEM_C128__keygen.json` |
| `BW_KEM_C256` | KAT 日志（sha256 `73dc5b29806dd55c…`） | `kat/kem-08/BW_KEM_C256.log` |
| `BW_KEM_C256` | 解封装计时 | `records/kem-08/BW_KEM_C256__dec.json` |
| `BW_KEM_C256` | 封装计时 | `records/kem-08/BW_KEM_C256__enc.json` |
| `BW_KEM_C256` | 密钥生成计时 | `records/kem-08/BW_KEM_C256__keygen.json` |
| `BW_KEM_C256` | 解封装哈希剖析 | `profile/kem-08/BW_KEM_C256__dec.json` |
| `BW_KEM_C256` | 封装哈希剖析 | `profile/kem-08/BW_KEM_C256__enc.json` |
| `BW_KEM_C256` | 密钥生成哈希剖析 | `profile/kem-08/BW_KEM_C256__keygen.json` |
| `BW_KEM_C512` | KAT 日志（sha256 `7dae74ef633306b0…`） | `kat/kem-08/BW_KEM_C512.log` |
| `BW_KEM_C512` | 解封装计时 | `records/kem-08/BW_KEM_C512__dec.json` |
| `BW_KEM_C512` | 封装计时 | `records/kem-08/BW_KEM_C512__enc.json` |
| `BW_KEM_C512` | 密钥生成计时 | `records/kem-08/BW_KEM_C512__keygen.json` |
| `BW_KEM_C512` | 解封装哈希剖析 | `profile/kem-08/BW_KEM_C512__dec.json` |
| `BW_KEM_C512` | 封装哈希剖析 | `profile/kem-08/BW_KEM_C512__enc.json` |
| `BW_KEM_C512` | 密钥生成哈希剖析 | `profile/kem-08/BW_KEM_C512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
