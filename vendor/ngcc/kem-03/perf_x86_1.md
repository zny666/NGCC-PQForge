# kem-03 BAG-Loong：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-03` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560843247898624.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：BAG-Loong
- 实测实现版本：参考实现
- 参数集：`BAG-Loong-128`, `BAG-Loong-256`, `BAG-Loong-384`, `BAG-Loong-512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-03/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `BAG-Loong-128` | 指南 | PASS |
| `BAG-Loong-256` | 指南 | PASS |
| `BAG-Loong-384` | 指南 | PASS |
| `BAG-Loong-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `BAG-Loong-128` | 密钥生成 | 57.12 M | 27.4 ms | 36.5 | 27.4 ms | 185 (5 × 37) |
| `BAG-Loong-128` | 封装 | 54.70 M | 26.3 ms | 38.1 | 26.3 ms | 190 (5 × 38) |
| `BAG-Loong-128` | 解封装 | 99.48 M | 47.8 ms | 20.9 | 47.8 ms | 105 (5 × 21) |
| `BAG-Loong-256` | 密钥生成 | 149.90 M | 72 ms | 13.9 | 71.9 ms | 100 (5 × 20) |
| `BAG-Loong-256` | 封装 | 128.42 M | 61.7 ms | 16.2 | 61.7 ms | 100 (5 × 20) |
| `BAG-Loong-256` | 解封装 | 251.28 M | 121 ms | 8.28 | 121 ms | 100 (5 × 20) |
| `BAG-Loong-384` | 密钥生成 | 347.64 M | 167 ms | 6 | 167 ms | 100 (5 × 20) |
| `BAG-Loong-384` | 封装 | 264.60 M | 127 ms | 7.87 | 127 ms | 100 (5 × 20) |
| `BAG-Loong-384` | 解封装 | 514.28 M | 247 ms | 4.05 | 247 ms | 100 (5 × 20) |
| `BAG-Loong-512` | 密钥生成 | 589.88 M | 284 ms | 3.52 | 282 ms | 100 (5 × 20) |
| `BAG-Loong-512` | 封装 | 391.51 M | 188 ms | 5.32 | 188 ms | 100 (5 × 20) |
| `BAG-Loong-512` | 解封装 | 749.64 M | 363 ms | 2.76 | 360 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `BAG-Loong-128` | 密钥生成 | 51185 | 1648 KiB | 2464 KiB |
| `BAG-Loong-128` | 封装 | 51185 | 2280 KiB | 2472 KiB |
| `BAG-Loong-128` | 解封装 | 51185 | 2268 KiB | 2508 KiB |
| `BAG-Loong-256` | 密钥生成 | 51505 | 1748 KiB | 3364 KiB |
| `BAG-Loong-256` | 封装 | 51505 | 2452 KiB | 3356 KiB |
| `BAG-Loong-256` | 解封装 | 51505 | 2440 KiB | 3360 KiB |
| `BAG-Loong-384` | 密钥生成 | 51473 | 1760 KiB | 4104 KiB |
| `BAG-Loong-384` | 封装 | 51473 | 2608 KiB | 4140 KiB |
| `BAG-Loong-384` | 解封装 | 51473 | 2596 KiB | 4108 KiB |
| `BAG-Loong-512` | 密钥生成 | 51473 | 1804 KiB | 4876 KiB |
| `BAG-Loong-512` | 封装 | 51473 | 2580 KiB | 4864 KiB |
| `BAG-Loong-512` | 解封装 | 51473 | 2600 KiB | 4924 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `BAG-Loong-128` | 2500 | 5064 | 3071 | 16 |
| `BAG-Loong-256` | 6597 | 13258 | 8400 | 32 |
| `BAG-Loong-384` | 12152 | 24368 | 15112 | 48 |
| `BAG-Loong-512` | 19043 | 38150 | 21660 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**，`loong_hash_tagged_sm3_256` 包装 sm3hash

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `BAG-Loong-128` | 密钥生成 | 69% | 0.0% | drng 3, pseudoXOF 2 |
| `BAG-Loong-128` | 封装 | 79% | 0.0% | drng 2, pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `BAG-Loong-128` | 解封装 | 69% | 0.0% | pseudoXOF 4, pseudohash 1, sm3hash 1 |
| `BAG-Loong-256` | 密钥生成 | 49% | 0.0% | drng 3, pseudoXOF 2 |
| `BAG-Loong-256` | 封装 | 61% | 0.0% | drng 2, pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `BAG-Loong-256` | 解封装 | 54% | 0.0% | pseudoXOF 4, pseudohash 1, sm3hash 1 |
| `BAG-Loong-384` | 密钥生成 | 45% | 0.0% | drng 3, pseudoXOF 2 |
| `BAG-Loong-384` | 封装 | 59% | 0.0% | drng 2, pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `BAG-Loong-384` | 解封装 | 56% | 0.0% | pseudoXOF 4, pseudohash 1, sm3hash 1 |
| `BAG-Loong-512` | 密钥生成 | 36% | 0.0% | drng 3, pseudoXOF 2 |
| `BAG-Loong-512` | 封装 | 54% | 0.0% | drng 2, pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `BAG-Loong-512` | 解封装 | 53% | 0.0% | pseudoXOF 4, pseudohash 1, sm3hash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `BAG-Loong-128` | KAT 日志（sha256 `c98ec3233f7913ec…`） | `kat/kem-03/BAG-Loong-128.log` |
| `BAG-Loong-128` | 解封装计时 | `records/kem-03/BAG-Loong-128__dec.json` |
| `BAG-Loong-128` | 封装计时 | `records/kem-03/BAG-Loong-128__enc.json` |
| `BAG-Loong-128` | 密钥生成计时 | `records/kem-03/BAG-Loong-128__keygen.json` |
| `BAG-Loong-128` | 解封装哈希剖析 | `profile/kem-03/BAG-Loong-128__dec.json` |
| `BAG-Loong-128` | 封装哈希剖析 | `profile/kem-03/BAG-Loong-128__enc.json` |
| `BAG-Loong-128` | 密钥生成哈希剖析 | `profile/kem-03/BAG-Loong-128__keygen.json` |
| `BAG-Loong-256` | KAT 日志（sha256 `2ca0e09af3be45af…`） | `kat/kem-03/BAG-Loong-256.log` |
| `BAG-Loong-256` | 解封装计时 | `records/kem-03/BAG-Loong-256__dec.json` |
| `BAG-Loong-256` | 封装计时 | `records/kem-03/BAG-Loong-256__enc.json` |
| `BAG-Loong-256` | 密钥生成计时 | `records/kem-03/BAG-Loong-256__keygen.json` |
| `BAG-Loong-256` | 解封装哈希剖析 | `profile/kem-03/BAG-Loong-256__dec.json` |
| `BAG-Loong-256` | 封装哈希剖析 | `profile/kem-03/BAG-Loong-256__enc.json` |
| `BAG-Loong-256` | 密钥生成哈希剖析 | `profile/kem-03/BAG-Loong-256__keygen.json` |
| `BAG-Loong-384` | KAT 日志（sha256 `67bbb75e76ca31b1…`） | `kat/kem-03/BAG-Loong-384.log` |
| `BAG-Loong-384` | 解封装计时 | `records/kem-03/BAG-Loong-384__dec.json` |
| `BAG-Loong-384` | 封装计时 | `records/kem-03/BAG-Loong-384__enc.json` |
| `BAG-Loong-384` | 密钥生成计时 | `records/kem-03/BAG-Loong-384__keygen.json` |
| `BAG-Loong-384` | 解封装哈希剖析 | `profile/kem-03/BAG-Loong-384__dec.json` |
| `BAG-Loong-384` | 封装哈希剖析 | `profile/kem-03/BAG-Loong-384__enc.json` |
| `BAG-Loong-384` | 密钥生成哈希剖析 | `profile/kem-03/BAG-Loong-384__keygen.json` |
| `BAG-Loong-512` | KAT 日志（sha256 `71329a98dd7d4ffd…`） | `kat/kem-03/BAG-Loong-512.log` |
| `BAG-Loong-512` | 解封装计时 | `records/kem-03/BAG-Loong-512__dec.json` |
| `BAG-Loong-512` | 封装计时 | `records/kem-03/BAG-Loong-512__enc.json` |
| `BAG-Loong-512` | 密钥生成计时 | `records/kem-03/BAG-Loong-512__keygen.json` |
| `BAG-Loong-512` | 解封装哈希剖析 | `profile/kem-03/BAG-Loong-512__dec.json` |
| `BAG-Loong-512` | 封装哈希剖析 | `profile/kem-03/BAG-Loong-512__enc.json` |
| `BAG-Loong-512` | 密钥生成哈希剖析 | `profile/kem-03/BAG-Loong-512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
