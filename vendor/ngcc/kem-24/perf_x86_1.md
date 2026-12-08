# kem-24 MORNING-Scabbard：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-24` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560862906601472.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：MORNING-Scabbard
- 实测实现版本：参考实现
- 参数集：`scabbard128`, `scabbard256`, `scabbard512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-24/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `scabbard128` | 指南 | PASS |
| `scabbard256` | 指南 | PASS |
| `scabbard512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `scabbard128` | 密钥生成 | 741.6 k | 355 µs | 2.82e+03 | 355 µs | 13510 (5 × 2702) |
| `scabbard128` | 封装 | 775.8 k | 371 µs | 2.69e+03 | 371 µs | 13215 (5 × 2643) |
| `scabbard128` | 解封装 | 779.7 k | 373 µs | 2.68e+03 | 373 µs | 13150 (5 × 2630) |
| `scabbard256` | 密钥生成 | 1.72 M | 825 µs | 1.21e+03 | 825 µs | 5955 (5 × 1191) |
| `scabbard256` | 封装 | 1.84 M | 882 µs | 1.13e+03 | 880 µs | 5625 (5 × 1125) |
| `scabbard256` | 解封装 | 1.89 M | 906 µs | 1.1e+03 | 906 µs | 5450 (5 × 1090) |
| `scabbard512` | 密钥生成 | 5.12 M | 2.45 ms | 409 | 2.45 ms | 2010 (5 × 402) |
| `scabbard512` | 封装 | 5.57 M | 2.66 ms | 375 | 2.66 ms | 1875 (5 × 375) |
| `scabbard512` | 解封装 | 5.77 M | 2.76 ms | 363 | 2.76 ms | 1810 (5 × 362) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `scabbard128` | 密钥生成 | 26213 | 1684 KiB | 1800 KiB |
| `scabbard128` | 封装 | 26213 | 1704 KiB | 1808 KiB |
| `scabbard128` | 解封装 | 26213 | 1716 KiB | 1792 KiB |
| `scabbard256` | 密钥生成 | 26577 | 1712 KiB | 1808 KiB |
| `scabbard256` | 封装 | 26577 | 1652 KiB | 1780 KiB |
| `scabbard256` | 解封装 | 26577 | 1740 KiB | 1804 KiB |
| `scabbard512` | 密钥生成 | 26733 | 1692 KiB | 1844 KiB |
| `scabbard512` | 封装 | 26733 | 1756 KiB | 1868 KiB |
| `scabbard512` | 解封装 | 26733 | 1748 KiB | 1816 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `scabbard128` | 736 | 1056 | 760 | 16 |
| `scabbard256` | 1616 | 2256 | 1648 | 32 |
| `scabbard512` | 2880 | 4032 | 3072 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `scabbard128` | 密钥生成 | 70% | 1.8% | drng 3, pseudoXOF 92 |
| `scabbard128` | 封装 | 69% | 0.6% | drng 1, pseudoXOF 95 |
| `scabbard128` | 解封装 | 67% | 0.0% | pseudoXOF 93 |
| `scabbard256` | 密钥生成 | 53% | 0.8% | drng 3, pseudoXOF 92 |
| `scabbard256` | 封装 | 52% | 0.3% | drng 1, pseudoXOF 95 |
| `scabbard256` | 解封装 | 49% | 0.0% | pseudoXOF 93 |
| `scabbard512` | 密钥生成 | 51% | 0.4% | drng 3, pseudoXOF 74 |
| `scabbard512` | 封装 | 49% | 0.1% | drng 1, pseudoXOF 77 |
| `scabbard512` | 解封装 | 45% | 0.0% | pseudoXOF 75 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `scabbard128` | KAT 日志（sha256 `aed56a053af9471c…`） | `kat/kem-24/scabbard128.log` |
| `scabbard128` | 解封装计时 | `records/kem-24/scabbard128__dec.json` |
| `scabbard128` | 封装计时 | `records/kem-24/scabbard128__enc.json` |
| `scabbard128` | 密钥生成计时 | `records/kem-24/scabbard128__keygen.json` |
| `scabbard128` | 解封装哈希剖析 | `profile/kem-24/scabbard128__dec.json` |
| `scabbard128` | 封装哈希剖析 | `profile/kem-24/scabbard128__enc.json` |
| `scabbard128` | 密钥生成哈希剖析 | `profile/kem-24/scabbard128__keygen.json` |
| `scabbard256` | KAT 日志（sha256 `cad16277ac56bc8f…`） | `kat/kem-24/scabbard256.log` |
| `scabbard256` | 解封装计时 | `records/kem-24/scabbard256__dec.json` |
| `scabbard256` | 封装计时 | `records/kem-24/scabbard256__enc.json` |
| `scabbard256` | 密钥生成计时 | `records/kem-24/scabbard256__keygen.json` |
| `scabbard256` | 解封装哈希剖析 | `profile/kem-24/scabbard256__dec.json` |
| `scabbard256` | 封装哈希剖析 | `profile/kem-24/scabbard256__enc.json` |
| `scabbard256` | 密钥生成哈希剖析 | `profile/kem-24/scabbard256__keygen.json` |
| `scabbard512` | KAT 日志（sha256 `e92c5a159bb1f547…`） | `kat/kem-24/scabbard512.log` |
| `scabbard512` | 解封装计时 | `records/kem-24/scabbard512__dec.json` |
| `scabbard512` | 封装计时 | `records/kem-24/scabbard512__enc.json` |
| `scabbard512` | 密钥生成计时 | `records/kem-24/scabbard512__keygen.json` |
| `scabbard512` | 解封装哈希剖析 | `profile/kem-24/scabbard512__dec.json` |
| `scabbard512` | 封装哈希剖析 | `profile/kem-24/scabbard512__enc.json` |
| `scabbard512` | 密钥生成哈希剖析 | `profile/kem-24/scabbard512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
