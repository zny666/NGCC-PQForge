# kem-29 Polar-KEM：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-29` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560872041795584.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Polar-KEM
- 实测实现版本：参考实现
- 参数集：`PolarKEM-128`, `PolarKEM-256`, `PolarKEM-512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-29/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `PolarKEM-128` | 指南 | PASS |
| `PolarKEM-256` | 指南 | PASS |
| `PolarKEM-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `PolarKEM-128` | 密钥生成 | 166.5 k | 79.6 µs | 1.26e+04 | 79.5 µs | 57380 (5 × 11476) |
| `PolarKEM-128` | 封装 | 532.3 k | 254 µs | 3.93e+03 | 254 µs | 19005 (5 × 3801) |
| `PolarKEM-128` | 解封装 | 1.04 M | 496 µs | 2.02e+03 | 496 µs | 9880 (5 × 1976) |
| `PolarKEM-256` | 密钥生成 | 325.7 k | 156 µs | 6.43e+03 | 155 µs | 30260 (5 × 6052) |
| `PolarKEM-256` | 封装 | 678.8 k | 324 µs | 3.08e+03 | 324 µs | 11520 (5 × 2304) |
| `PolarKEM-256` | 解封装 | 1.32 M | 633 µs | 1.58e+03 | 633 µs | 7675 (5 × 1535) |
| `PolarKEM-512` | 密钥生成 | 644.7 k | 308 µs | 3.25e+03 | 308 µs | 15750 (5 × 3150) |
| `PolarKEM-512` | 封装 | 1.33 M | 637 µs | 1.57e+03 | 637 µs | 7680 (5 × 1536) |
| `PolarKEM-512` | 解封装 | 2.61 M | 1.25 ms | 800 | 1.25 ms | 3935 (5 × 787) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `PolarKEM-128` | 密钥生成 | 26873 | 1680 KiB | 1744 KiB |
| `PolarKEM-128` | 封装 | 26873 | 1696 KiB | 1792 KiB |
| `PolarKEM-128` | 解封装 | 26873 | 1720 KiB | 1788 KiB |
| `PolarKEM-256` | 密钥生成 | 27321 | 1692 KiB | 1784 KiB |
| `PolarKEM-256` | 封装 | 27321 | 1716 KiB | 1808 KiB |
| `PolarKEM-256` | 解封装 | 27321 | 1724 KiB | 1796 KiB |
| `PolarKEM-512` | 密钥生成 | 27689 | 1696 KiB | 1764 KiB |
| `PolarKEM-512` | 封装 | 27689 | 1712 KiB | 1812 KiB |
| `PolarKEM-512` | 解封装 | 27689 | 1744 KiB | 1812 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `PolarKEM-128` | 1024 | 2048 | 768 | 16 |
| `PolarKEM-256` | 2048 | 4096 | 1280 | 32 |
| `PolarKEM-512` | 4096 | 8192 | 2304 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `PolarKEM-128` | 密钥生成 | 94% | 5.5% | drng 2, pseudoXOF 2, sm3hash 1 |
| `PolarKEM-128` | 封装 | 91% | 0.9% | drng 1, pseudoXOF 6, sm3hash 3 |
| `PolarKEM-128` | 解封装 | 95% | 0.0% | pseudoXOF 10, sm3hash 5 |
| `PolarKEM-256` | 密钥生成 | 97% | 2.8% | drng 2, pseudoXOF 2, sm3hash 1 |
| `PolarKEM-256` | 封装 | 88% | 0.7% | drng 1, pseudoXOF 6, sm3hash 3 |
| `PolarKEM-256` | 解封装 | 92% | 0.0% | pseudoXOF 10, sm3hash 5 |
| `PolarKEM-512` | 密钥生成 | 98% | 1.4% | drng 2, pseudoXOF 2, sm3hash 1 |
| `PolarKEM-512` | 封装 | 88% | 0.5% | drng 1, pseudoXOF 7, sm3hash 3 |
| `PolarKEM-512` | 解封装 | 93% | 0.0% | pseudoXOF 12, sm3hash 5 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `PolarKEM-128` | KAT 日志（sha256 `bd2bab0113c45032…`） | `kat/kem-29/PolarKEM-128.log` |
| `PolarKEM-128` | 解封装计时 | `records/kem-29/PolarKEM-128__dec.json` |
| `PolarKEM-128` | 封装计时 | `records/kem-29/PolarKEM-128__enc.json` |
| `PolarKEM-128` | 密钥生成计时 | `records/kem-29/PolarKEM-128__keygen.json` |
| `PolarKEM-128` | 解封装哈希剖析 | `profile/kem-29/PolarKEM-128__dec.json` |
| `PolarKEM-128` | 封装哈希剖析 | `profile/kem-29/PolarKEM-128__enc.json` |
| `PolarKEM-128` | 密钥生成哈希剖析 | `profile/kem-29/PolarKEM-128__keygen.json` |
| `PolarKEM-256` | KAT 日志（sha256 `f5d59e6dbf416b27…`） | `kat/kem-29/PolarKEM-256.log` |
| `PolarKEM-256` | 解封装计时 | `records/kem-29/PolarKEM-256__dec.json` |
| `PolarKEM-256` | 封装计时 | `records/kem-29/PolarKEM-256__enc.json` |
| `PolarKEM-256` | 密钥生成计时 | `records/kem-29/PolarKEM-256__keygen.json` |
| `PolarKEM-256` | 解封装哈希剖析 | `profile/kem-29/PolarKEM-256__dec.json` |
| `PolarKEM-256` | 封装哈希剖析 | `profile/kem-29/PolarKEM-256__enc.json` |
| `PolarKEM-256` | 密钥生成哈希剖析 | `profile/kem-29/PolarKEM-256__keygen.json` |
| `PolarKEM-512` | KAT 日志（sha256 `2c1bce2b649fc15f…`） | `kat/kem-29/PolarKEM-512.log` |
| `PolarKEM-512` | 解封装计时 | `records/kem-29/PolarKEM-512__dec.json` |
| `PolarKEM-512` | 封装计时 | `records/kem-29/PolarKEM-512__enc.json` |
| `PolarKEM-512` | 密钥生成计时 | `records/kem-29/PolarKEM-512__keygen.json` |
| `PolarKEM-512` | 解封装哈希剖析 | `profile/kem-29/PolarKEM-512__dec.json` |
| `PolarKEM-512` | 封装哈希剖析 | `profile/kem-29/PolarKEM-512__enc.json` |
| `PolarKEM-512` | 密钥生成哈希剖析 | `profile/kem-29/PolarKEM-512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
