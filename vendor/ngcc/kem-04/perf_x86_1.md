# kem-04 BAG-Piglet：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-04` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560843373727744.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：BAG-Piglet
- 实测实现版本：参考实现
- 参数集：`bag_piglet_128`, `bag_piglet_256`, `bag_piglet_384`, `bag_piglet_512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-04/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `bag_piglet_128` | 指南 | PASS |
| `bag_piglet_256` | 指南 | PASS |
| `bag_piglet_384` | 指南 | PASS |
| `bag_piglet_512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `bag_piglet_128` | 密钥生成 | 1.61 M | 770 µs | 1.3e+03 | 770 µs | 6190 (5 × 1238) |
| `bag_piglet_128` | 封装 | 3.45 M | 1.65 ms | 607 | 1.65 ms | 3015 (5 × 603) |
| `bag_piglet_128` | 解封装 | 12.12 M | 5.79 ms | 173 | 5.79 ms | 865 (5 × 173) |
| `bag_piglet_256` | 密钥生成 | 7.19 M | 3.45 ms | 290 | 3.44 ms | 1310 (5 × 262) |
| `bag_piglet_256` | 封装 | 22.75 M | 10.9 ms | 91.9 | 10.9 ms | 460 (5 × 92) |
| `bag_piglet_256` | 解封装 | 81.52 M | 39 ms | 25.6 | 39 ms | 130 (5 × 26) |
| `bag_piglet_384` | 密钥生成 | 20.60 M | 9.86 ms | 101 | 9.86 ms | 520 (5 × 104) |
| `bag_piglet_384` | 封装 | 55.27 M | 26.4 ms | 37.9 | 26.4 ms | 190 (5 × 38) |
| `bag_piglet_384` | 解封装 | 221.57 M | 106 ms | 9.44 | 106 ms | 100 (5 × 20) |
| `bag_piglet_512` | 密钥生成 | 92.32 M | 44.2 ms | 22.6 | 44.2 ms | 115 (5 × 23) |
| `bag_piglet_512` | 封装 | 193.81 M | 92.6 ms | 10.8 | 92.6 ms | 100 (5 × 20) |
| `bag_piglet_512` | 解封装 | 725.11 M | 348 ms | 2.87 | 347 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `bag_piglet_128` | 密钥生成 | 72473 | 1744 KiB | 1876 KiB |
| `bag_piglet_128` | 封装 | 72473 | 1776 KiB | 1880 KiB |
| `bag_piglet_128` | 解封装 | 72473 | 1804 KiB | 1896 KiB |
| `bag_piglet_256` | 密钥生成 | 73905 | 1784 KiB | 1900 KiB |
| `bag_piglet_256` | 封装 | 73905 | 1792 KiB | 1860 KiB |
| `bag_piglet_256` | 解封装 | 73905 | 1932 KiB | 2000 KiB |
| `bag_piglet_384` | 密钥生成 | 74385 | 1756 KiB | 2000 KiB |
| `bag_piglet_384` | 封装 | 74385 | 1896 KiB | 1960 KiB |
| `bag_piglet_384` | 解封装 | 74385 | 1972 KiB | 2088 KiB |
| `bag_piglet_512` | 密钥生成 | 78705 | 1768 KiB | 2444 KiB |
| `bag_piglet_512` | 封装 | 78705 | 2168 KiB | 2236 KiB |
| `bag_piglet_512` | 解封装 | 78705 | 2276 KiB | 2552 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `bag_piglet_128` | 522 | 16 | 1027 | 16 |
| `bag_piglet_256` | 1573 | 32 | 3097 | 32 |
| `bag_piglet_384` | 2778 | 48 | 5475 | 48 |
| `bag_piglet_512` | 4158 | 64 | 8204 | 64 |

## 对称密码原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；`*_using_shake` 名称实际解析 pseudoXOF 输出；AES-256-CTR 不可达；DRNG 仅在 -DBAG_PIGLET_KAT 下使用

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `bag_piglet_128` | 密钥生成 | 53% | 0.3% | drng 1, pseudoXOF 4 |
| `bag_piglet_128` | 封装 | 17% | 0.5% | drng 4, pseudoXOF 5 |
| `bag_piglet_128` | 解封装 | 14% | 0.0% | pseudoXOF 10 |
| `bag_piglet_256` | 密钥生成 | 24% | 0.1% | drng 1, pseudoXOF 4 |
| `bag_piglet_256` | 封装 | 5.6% | 0.1% | drng 5, pseudoXOF 5 |
| `bag_piglet_256` | 解封装 | 4.4% | 0.0% | pseudoXOF 10 |
| `bag_piglet_384` | 密钥生成 | 33% | 0.0% | drng 1, pseudoXOF 4 |
| `bag_piglet_384` | 封装 | 8.9% | 0.0% | drng 5, pseudoXOF 5 |
| `bag_piglet_384` | 解封装 | 6.3% | 0.0% | pseudoXOF 10 |
| `bag_piglet_512` | 密钥生成 | 56% | 0.0% | drng 1, pseudoXOF 4 |
| `bag_piglet_512` | 封装 | 18% | 0.0% | drng 5, pseudoXOF 5 |
| `bag_piglet_512` | 解封装 | 14% | 0.0% | pseudoXOF 10 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `bag_piglet_128` | KAT 日志（sha256 `dc96d9827839f937…`） | `kat/kem-04/bag_piglet_128.log` |
| `bag_piglet_128` | 解封装计时 | `records/kem-04/bag_piglet_128__dec.json` |
| `bag_piglet_128` | 封装计时 | `records/kem-04/bag_piglet_128__enc.json` |
| `bag_piglet_128` | 密钥生成计时 | `records/kem-04/bag_piglet_128__keygen.json` |
| `bag_piglet_128` | 解封装哈希剖析 | `profile/kem-04/bag_piglet_128__dec.json` |
| `bag_piglet_128` | 封装哈希剖析 | `profile/kem-04/bag_piglet_128__enc.json` |
| `bag_piglet_128` | 密钥生成哈希剖析 | `profile/kem-04/bag_piglet_128__keygen.json` |
| `bag_piglet_256` | KAT 日志（sha256 `98dcd2b80e466788…`） | `kat/kem-04/bag_piglet_256.log` |
| `bag_piglet_256` | 解封装计时 | `records/kem-04/bag_piglet_256__dec.json` |
| `bag_piglet_256` | 封装计时 | `records/kem-04/bag_piglet_256__enc.json` |
| `bag_piglet_256` | 密钥生成计时 | `records/kem-04/bag_piglet_256__keygen.json` |
| `bag_piglet_256` | 解封装哈希剖析 | `profile/kem-04/bag_piglet_256__dec.json` |
| `bag_piglet_256` | 封装哈希剖析 | `profile/kem-04/bag_piglet_256__enc.json` |
| `bag_piglet_256` | 密钥生成哈希剖析 | `profile/kem-04/bag_piglet_256__keygen.json` |
| `bag_piglet_384` | KAT 日志（sha256 `6fe1b7d17156c860…`） | `kat/kem-04/bag_piglet_384.log` |
| `bag_piglet_384` | 解封装计时 | `records/kem-04/bag_piglet_384__dec.json` |
| `bag_piglet_384` | 封装计时 | `records/kem-04/bag_piglet_384__enc.json` |
| `bag_piglet_384` | 密钥生成计时 | `records/kem-04/bag_piglet_384__keygen.json` |
| `bag_piglet_384` | 解封装哈希剖析 | `profile/kem-04/bag_piglet_384__dec.json` |
| `bag_piglet_384` | 封装哈希剖析 | `profile/kem-04/bag_piglet_384__enc.json` |
| `bag_piglet_384` | 密钥生成哈希剖析 | `profile/kem-04/bag_piglet_384__keygen.json` |
| `bag_piglet_512` | KAT 日志（sha256 `43dad9934e0dc8c5…`） | `kat/kem-04/bag_piglet_512.log` |
| `bag_piglet_512` | 解封装计时 | `records/kem-04/bag_piglet_512__dec.json` |
| `bag_piglet_512` | 封装计时 | `records/kem-04/bag_piglet_512__enc.json` |
| `bag_piglet_512` | 密钥生成计时 | `records/kem-04/bag_piglet_512__keygen.json` |
| `bag_piglet_512` | 解封装哈希剖析 | `profile/kem-04/bag_piglet_512__dec.json` |
| `bag_piglet_512` | 封装哈希剖析 | `profile/kem-04/bag_piglet_512__enc.json` |
| `bag_piglet_512` | 密钥生成哈希剖析 | `profile/kem-04/bag_piglet_512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
