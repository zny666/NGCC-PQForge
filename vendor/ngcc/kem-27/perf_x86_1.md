# kem-27 NTRE Key Encapsulation Mechanism：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-27` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560863326031872.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：NTRE Key Encapsulation Mechanism
- 实测实现版本：参考实现
- 参数集：`NTRE-128`, `NTRE-256`, `NTRE-512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-27/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `NTRE-128` | 指南 | PASS |
| `NTRE-256` | 指南 | PASS |
| `NTRE-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `NTRE-128` | 密钥生成 | 142.3 k | 68 µs | 1.47e+04 | 67.9 µs | 63495 (5 × 12699) |
| `NTRE-128` | 封装 | 113.7 k | 54.3 µs | 1.84e+04 | 54.3 µs | 80195 (5 × 16039) |
| `NTRE-128` | 解封装 | 113.2 k | 54.1 µs | 1.85e+04 | 54.1 µs | 80620 (5 × 16124) |
| `NTRE-256` | 密钥生成 | 261.1 k | 125 µs | 8.02e+03 | 125 µs | 36490 (5 × 7298) |
| `NTRE-256` | 封装 | 220.1 k | 105 µs | 9.51e+03 | 105 µs | 44055 (5 × 8811) |
| `NTRE-256` | 解封装 | 230.7 k | 110 µs | 9.07e+03 | 110 µs | 42380 (5 × 8476) |
| `NTRE-512` | 密钥生成 | 574.5 k | 274 µs | 3.64e+03 | 274 µs | 17400 (5 × 3480) |
| `NTRE-512` | 封装 | 535.8 k | 256 µs | 3.91e+03 | 256 µs | 18895 (5 × 3779) |
| `NTRE-512` | 解封装 | 541.9 k | 259 µs | 3.86e+03 | 259 µs | 18455 (5 × 3691) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `NTRE-128` | 密钥生成 | 26833 | 1696 KiB | 1788 KiB |
| `NTRE-128` | 封装 | 26833 | 1708 KiB | 1780 KiB |
| `NTRE-128` | 解封装 | 26833 | 1704 KiB | 1792 KiB |
| `NTRE-256` | 密钥生成 | 27625 | 1712 KiB | 1788 KiB |
| `NTRE-256` | 封装 | 27625 | 1704 KiB | 1808 KiB |
| `NTRE-256` | 解封装 | 27625 | 1680 KiB | 1808 KiB |
| `NTRE-512` | 密钥生成 | 28753 | 1700 KiB | 1780 KiB |
| `NTRE-512` | 封装 | 28753 | 1736 KiB | 1800 KiB |
| `NTRE-512` | 解封装 | 28753 | 1732 KiB | 1796 KiB |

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
| `NTRE-128` | 密钥生成 | 28% | 6.6% | drng 2, pseudoXOF 2, sm3hash 1 |
| `NTRE-128` | 封装 | 49% | 5.4% | drng 1, pseudoXOF 2, sm3hash 1 |
| `NTRE-128` | 解封装 | 30% | 0.0% | pseudoXOF 2 |
| `NTRE-256` | 密钥生成 | 29% | 3.5% | drng 2, pseudoXOF 2, sm3hash 1 |
| `NTRE-256` | 封装 | 49% | 3.4% | drng 1, pseudoXOF 2, sm3hash 1 |
| `NTRE-256` | 解封装 | 28% | 0.0% | pseudoXOF 2 |
| `NTRE-512` | 密钥生成 | 22% | 1.6% | drng 2, pseudoXOF 2, sm3hash 1 |
| `NTRE-512` | 封装 | 44% | 2.0% | drng 1, pseudoXOF 2, sm3hash 1 |
| `NTRE-512` | 解封装 | 30% | 0.0% | pseudoXOF 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `NTRE-128` | KAT 日志（sha256 `ab39c026e265dc9c…`） | `kat/kem-27/NTRE-128.log` |
| `NTRE-128` | 解封装计时 | `records/kem-27/NTRE-128__dec.json` |
| `NTRE-128` | 封装计时 | `records/kem-27/NTRE-128__enc.json` |
| `NTRE-128` | 密钥生成计时 | `records/kem-27/NTRE-128__keygen.json` |
| `NTRE-128` | 解封装哈希剖析 | `profile/kem-27/NTRE-128__dec.json` |
| `NTRE-128` | 封装哈希剖析 | `profile/kem-27/NTRE-128__enc.json` |
| `NTRE-128` | 密钥生成哈希剖析 | `profile/kem-27/NTRE-128__keygen.json` |
| `NTRE-256` | KAT 日志（sha256 `22af84c4f0f20a40…`） | `kat/kem-27/NTRE-256.log` |
| `NTRE-256` | 解封装计时 | `records/kem-27/NTRE-256__dec.json` |
| `NTRE-256` | 封装计时 | `records/kem-27/NTRE-256__enc.json` |
| `NTRE-256` | 密钥生成计时 | `records/kem-27/NTRE-256__keygen.json` |
| `NTRE-256` | 解封装哈希剖析 | `profile/kem-27/NTRE-256__dec.json` |
| `NTRE-256` | 封装哈希剖析 | `profile/kem-27/NTRE-256__enc.json` |
| `NTRE-256` | 密钥生成哈希剖析 | `profile/kem-27/NTRE-256__keygen.json` |
| `NTRE-512` | KAT 日志（sha256 `70b4df4abed55279…`） | `kat/kem-27/NTRE-512.log` |
| `NTRE-512` | 解封装计时 | `records/kem-27/NTRE-512__dec.json` |
| `NTRE-512` | 封装计时 | `records/kem-27/NTRE-512__enc.json` |
| `NTRE-512` | 密钥生成计时 | `records/kem-27/NTRE-512__keygen.json` |
| `NTRE-512` | 解封装哈希剖析 | `profile/kem-27/NTRE-512__dec.json` |
| `NTRE-512` | 封装哈希剖析 | `profile/kem-27/NTRE-512__enc.json` |
| `NTRE-512` | 密钥生成哈希剖析 | `profile/kem-27/NTRE-512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
