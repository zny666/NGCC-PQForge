# kem-37 TriQ-KEM：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-37` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560881558671360.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：TriQ-KEM
- 实测实现版本：参考实现
- 参数集：`TriQ-KEM-128`, `TriQ-KEM-256`, `TriQ-KEM-384`, `TriQ-KEM-512`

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
| `TriQ-KEM-128` | 密钥生成 | 3.92 M | 1.87 ms | 534 | 1.87 ms | 2625 (5 × 525) |
| `TriQ-KEM-128` | 封装 | 7.41 M | 3.54 ms | 282 | 3.54 ms | 1400 (5 × 280) |
| `TriQ-KEM-128` | 解封装 | 11.21 M | 5.35 ms | 187 | 5.35 ms | 930 (5 × 186) |
| `TriQ-KEM-256` | 密钥生成 | 21.48 M | 10.3 ms | 97.5 | 10.3 ms | 485 (5 × 97) |
| `TriQ-KEM-256` | 封装 | 42.49 M | 20.3 ms | 49.3 | 20.3 ms | 250 (5 × 50) |
| `TriQ-KEM-256` | 解封装 | 63.63 M | 30.4 ms | 32.9 | 30.4 ms | 165 (5 × 33) |
| `TriQ-KEM-384` | 密钥生成 | 57.31 M | 27.4 ms | 36.5 | 27.4 ms | 185 (5 × 37) |
| `TriQ-KEM-384` | 封装 | 113.81 M | 54.4 ms | 18.4 | 54.4 ms | 100 (5 × 20) |
| `TriQ-KEM-384` | 解封装 | 171.18 M | 81.8 ms | 12.2 | 81.8 ms | 100 (5 × 20) |
| `TriQ-KEM-512` | 密钥生成 | 122.30 M | 58.4 ms | 17.1 | 58.4 ms | 100 (5 × 20) |
| `TriQ-KEM-512` | 封装 | 242.32 M | 116 ms | 8.64 | 116 ms | 100 (5 × 20) |
| `TriQ-KEM-512` | 解封装 | 362.24 M | 173 ms | 5.78 | 173 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `TriQ-KEM-128` | 密钥生成 | 42477 | 1724 KiB | 1840 KiB |
| `TriQ-KEM-128` | 封装 | 42477 | 1776 KiB | 1844 KiB |
| `TriQ-KEM-128` | 解封装 | 42477 | 1780 KiB | 1872 KiB |
| `TriQ-KEM-256` | 密钥生成 | 45957 | 1736 KiB | 1972 KiB |
| `TriQ-KEM-256` | 封装 | 45957 | 1892 KiB | 2004 KiB |
| `TriQ-KEM-256` | 解封装 | 45957 | 1916 KiB | 2004 KiB |
| `TriQ-KEM-384` | 密钥生成 | 54893 | 1768 KiB | 2100 KiB |
| `TriQ-KEM-384` | 封装 | 54893 | 2064 KiB | 2184 KiB |
| `TriQ-KEM-384` | 解封装 | 54893 | 2144 KiB | 2228 KiB |
| `TriQ-KEM-512` | 密钥生成 | 62041 | 1808 KiB | 2272 KiB |
| `TriQ-KEM-512` | 封装 | 62041 | 2300 KiB | 2408 KiB |
| `TriQ-KEM-512` | 解封装 | 62041 | 2384 KiB | 2480 KiB |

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
| `TriQ-KEM-128` | 密钥生成 | 12% | 0.3% | drng 2, pseudoXOF 8, sm3hash 1 |
| `TriQ-KEM-128` | 封装 | 6.1% | 0.2% | drng 2, pseudoXOF 6.02, sm3hash 2 |
| `TriQ-KEM-128` | 解封装 | 4.6% | 0.0% | pseudoXOF 6, sm3hash 3 |
| `TriQ-KEM-256` | 密钥生成 | 4.1% | 0.1% | drng 2, pseudoXOF 9.1 |
| `TriQ-KEM-256` | 封装 | 2.9% | 0.0% | drng 2, pseudoXOF 8, pseudohash 1, sm3hash 1 |
| `TriQ-KEM-256` | 解封装 | 2.3% | 0.0% | pseudoXOF 8, pseudohash 1, sm3hash 2 |
| `TriQ-KEM-384` | 密钥生成 | 2.9% | 0.0% | drng 2, pseudoXOF 10.9 |
| `TriQ-KEM-384` | 封装 | 2.0% | 0.0% | drng 2, pseudoXOF 9, pseudohash 1 |
| `TriQ-KEM-384` | 解封装 | 1.9% | 0.0% | pseudoXOF 10, pseudohash 1 |
| `TriQ-KEM-512` | 密钥生成 | 3.7% | 0.0% | drng 2, pseudoXOF 10.9 |
| `TriQ-KEM-512` | 封装 | 2.6% | 0.0% | drng 2, pseudoXOF 11.2, pseudohash 1 |
| `TriQ-KEM-512` | 解封装 | 2.2% | 0.0% | pseudoXOF 12, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `TriQ-KEM-128` | KAT 日志（sha256 `440a979fa2a19c57…`） | `kat/kem-37/TriQ-KEM-128.log` |
| `TriQ-KEM-128` | 解封装计时 | `records/kem-37/TriQ-KEM-128__dec.json` |
| `TriQ-KEM-128` | 封装计时 | `records/kem-37/TriQ-KEM-128__enc.json` |
| `TriQ-KEM-128` | 密钥生成计时 | `records/kem-37/TriQ-KEM-128__keygen.json` |
| `TriQ-KEM-128` | 解封装哈希剖析 | `profile/kem-37/TriQ-KEM-128__dec.json` |
| `TriQ-KEM-128` | 封装哈希剖析 | `profile/kem-37/TriQ-KEM-128__enc.json` |
| `TriQ-KEM-128` | 密钥生成哈希剖析 | `profile/kem-37/TriQ-KEM-128__keygen.json` |
| `TriQ-KEM-256` | KAT 日志（sha256 `10b6c7648cd3bbb5…`） | `kat/kem-37/TriQ-KEM-256.log` |
| `TriQ-KEM-256` | 解封装计时 | `records/kem-37/TriQ-KEM-256__dec.json` |
| `TriQ-KEM-256` | 封装计时 | `records/kem-37/TriQ-KEM-256__enc.json` |
| `TriQ-KEM-256` | 密钥生成计时 | `records/kem-37/TriQ-KEM-256__keygen.json` |
| `TriQ-KEM-256` | 解封装哈希剖析 | `profile/kem-37/TriQ-KEM-256__dec.json` |
| `TriQ-KEM-256` | 封装哈希剖析 | `profile/kem-37/TriQ-KEM-256__enc.json` |
| `TriQ-KEM-256` | 密钥生成哈希剖析 | `profile/kem-37/TriQ-KEM-256__keygen.json` |
| `TriQ-KEM-384` | KAT 日志（sha256 `bbf322220cf9be79…`） | `kat/kem-37/TriQ-KEM-384.log` |
| `TriQ-KEM-384` | 解封装计时 | `records/kem-37/TriQ-KEM-384__dec.json` |
| `TriQ-KEM-384` | 封装计时 | `records/kem-37/TriQ-KEM-384__enc.json` |
| `TriQ-KEM-384` | 密钥生成计时 | `records/kem-37/TriQ-KEM-384__keygen.json` |
| `TriQ-KEM-384` | 解封装哈希剖析 | `profile/kem-37/TriQ-KEM-384__dec.json` |
| `TriQ-KEM-384` | 封装哈希剖析 | `profile/kem-37/TriQ-KEM-384__enc.json` |
| `TriQ-KEM-384` | 密钥生成哈希剖析 | `profile/kem-37/TriQ-KEM-384__keygen.json` |
| `TriQ-KEM-512` | KAT 日志（sha256 `5894523014ae0d3b…`） | `kat/kem-37/TriQ-KEM-512.log` |
| `TriQ-KEM-512` | 解封装计时 | `records/kem-37/TriQ-KEM-512__dec.json` |
| `TriQ-KEM-512` | 封装计时 | `records/kem-37/TriQ-KEM-512__enc.json` |
| `TriQ-KEM-512` | 密钥生成计时 | `records/kem-37/TriQ-KEM-512__keygen.json` |
| `TriQ-KEM-512` | 解封装哈希剖析 | `profile/kem-37/TriQ-KEM-512__dec.json` |
| `TriQ-KEM-512` | 封装哈希剖析 | `profile/kem-37/TriQ-KEM-512__enc.json` |
| `TriQ-KEM-512` | 密钥生成哈希剖析 | `profile/kem-37/TriQ-KEM-512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
