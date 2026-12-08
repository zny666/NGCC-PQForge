# kem-41 ZEN：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-41` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560890563842048.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：ZEN
- 实测实现版本：参考实现
- 参数集：`ZEN_128`, `ZEN_256`, `ZEN_512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-41/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `ZEN_128` | 指南 | PASS |
| `ZEN_256` | 指南 | PASS |
| `ZEN_512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `ZEN_128` | 密钥生成 | 222.8 k | 106 µs | 9.4e+03 | 106 µs | 38060 (5 × 7612) |
| `ZEN_128` | 封装 | 143.8 k | 68.7 µs | 1.46e+04 | 68.7 µs | 65455 (5 × 13091) |
| `ZEN_128` | 解封装 | 191.9 k | 91.6 µs | 1.09e+04 | 91.6 µs | 50210 (5 × 10042) |
| `ZEN_256` | 密钥生成 | 391.5 k | 187 µs | 5.35e+03 | 187 µs | 24105 (5 × 4821) |
| `ZEN_256` | 封装 | 200.6 k | 95.8 µs | 1.04e+04 | 95.9 µs | 48975 (5 × 9795) |
| `ZEN_256` | 解封装 | 327.4 k | 156 µs | 6.39e+03 | 156 µs | 30765 (5 × 6153) |
| `ZEN_512` | 密钥生成 | 970.2 k | 463 µs | 2.16e+03 | 463 µs | 11600 (5 × 2320) |
| `ZEN_512` | 封装 | 501.9 k | 240 µs | 4.17e+03 | 240 µs | 19830 (5 × 3966) |
| `ZEN_512` | 解封装 | 788.0 k | 376 µs | 2.66e+03 | 377 µs | 12735 (5 × 2547) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `ZEN_128` | 密钥生成 | 37285 | 1720 KiB | 1812 KiB |
| `ZEN_128` | 封装 | 37285 | 1712 KiB | 1776 KiB |
| `ZEN_128` | 解封装 | 37285 | 1728 KiB | 1792 KiB |
| `ZEN_256` | 密钥生成 | 43773 | 1716 KiB | 1832 KiB |
| `ZEN_256` | 封装 | 43773 | 1712 KiB | 1776 KiB |
| `ZEN_256` | 解封装 | 43773 | 1716 KiB | 1832 KiB |
| `ZEN_512` | 密钥生成 | 54309 | 1728 KiB | 1860 KiB |
| `ZEN_512` | 封装 | 54309 | 1768 KiB | 1848 KiB |
| `ZEN_512` | 解封装 | 54309 | 1776 KiB | 1840 KiB |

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
| `ZEN_128` | 密钥生成 | 29% | 4.8% | drng 2, pseudoXOF 3.05, sm3hash 1 |
| `ZEN_128` | 封装 | 67% | 3.2% | drng 1, pseudoXOF 2, pseudohash 1, sm3hash 1 |
| `ZEN_128` | 解封装 | 49% | 0.0% | pseudoXOF 2, pseudohash 1, sm3hash 1 |
| `ZEN_256` | 密钥生成 | 36% | 2.8% | drng 2, pseudoXOF 3.02, sm3hash 1 |
| `ZEN_256` | 封装 | 47% | 2.3% | drng 1, pseudoXOF 2, pseudohash 1, sm3hash 1 |
| `ZEN_256` | 解封装 | 28% | 0.0% | pseudoXOF 2, pseudohash 1, sm3hash 1 |
| `ZEN_512` | 密钥生成 | 46% | 1.3% | drng 2, pseudoXOF 2.93, pseudohash 1 |
| `ZEN_512` | 封装 | 57% | 1.2% | drng 1, pseudoXOF 2, pseudohash 2 |
| `ZEN_512` | 解封装 | 34% | 0.0% | pseudoXOF 3, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `ZEN_128` | KAT 日志（sha256 `8a3a3eca0c641b15…`） | `kat/kem-41/ZEN_128.log` |
| `ZEN_128` | 解封装计时 | `records/kem-41/ZEN_128__dec.json` |
| `ZEN_128` | 封装计时 | `records/kem-41/ZEN_128__enc.json` |
| `ZEN_128` | 密钥生成计时 | `records/kem-41/ZEN_128__keygen.json` |
| `ZEN_128` | 解封装哈希剖析 | `profile/kem-41/ZEN_128__dec.json` |
| `ZEN_128` | 封装哈希剖析 | `profile/kem-41/ZEN_128__enc.json` |
| `ZEN_128` | 密钥生成哈希剖析 | `profile/kem-41/ZEN_128__keygen.json` |
| `ZEN_256` | KAT 日志（sha256 `1845f0d8c0b37b47…`） | `kat/kem-41/ZEN_256.log` |
| `ZEN_256` | 解封装计时 | `records/kem-41/ZEN_256__dec.json` |
| `ZEN_256` | 封装计时 | `records/kem-41/ZEN_256__enc.json` |
| `ZEN_256` | 密钥生成计时 | `records/kem-41/ZEN_256__keygen.json` |
| `ZEN_256` | 解封装哈希剖析 | `profile/kem-41/ZEN_256__dec.json` |
| `ZEN_256` | 封装哈希剖析 | `profile/kem-41/ZEN_256__enc.json` |
| `ZEN_256` | 密钥生成哈希剖析 | `profile/kem-41/ZEN_256__keygen.json` |
| `ZEN_512` | KAT 日志（sha256 `1cf6340204719a3f…`） | `kat/kem-41/ZEN_512.log` |
| `ZEN_512` | 解封装计时 | `records/kem-41/ZEN_512__dec.json` |
| `ZEN_512` | 封装计时 | `records/kem-41/ZEN_512__enc.json` |
| `ZEN_512` | 密钥生成计时 | `records/kem-41/ZEN_512__keygen.json` |
| `ZEN_512` | 解封装哈希剖析 | `profile/kem-41/ZEN_512__dec.json` |
| `ZEN_512` | 封装哈希剖析 | `profile/kem-41/ZEN_512__enc.json` |
| `ZEN_512` | 密钥生成哈希剖析 | `profile/kem-41/ZEN_512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
