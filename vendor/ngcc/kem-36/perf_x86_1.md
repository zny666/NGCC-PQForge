# kem-36 TRIKE：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-36` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560881424453632.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：TRIKE
- 实测实现版本：参考实现
- 参数集：`TRIKE-2`, `TRIKE-5`, `TRIKE-7`, `TRIKE-9`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-36/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `TRIKE-2` | 指南 | PASS |
| `TRIKE-5` | 指南 | PASS |
| `TRIKE-7` | 指南 | PASS |
| `TRIKE-9` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `TRIKE-2` | 密钥生成 | 101.46 M | 48.5 ms | 20.6 | 48.5 ms | 105 (5 × 21) |
| `TRIKE-2` | 封装 | 9.36 M | 4.47 ms | 224 | 4.47 ms | 1120 (5 × 224) |
| `TRIKE-2` | 解封装 | 51.33 M | 24.7 ms | 40.4 | 24.7 ms | 205 (5 × 41) |
| `TRIKE-5` | 密钥生成 | 740.74 M | 355 ms | 2.82 | 354 ms | 100 (5 × 20) |
| `TRIKE-5` | 封装 | 69.36 M | 33.2 ms | 30.2 | 33.2 ms | 155 (5 × 31) |
| `TRIKE-5` | 解封装 | 203.28 M | 97.3 ms | 10.3 | 97.3 ms | 100 (5 × 20) |
| `TRIKE-7` | 密钥生成 | 2.41 G | 1.15 s | 0.868 | 1.15 s | 100 (5 × 20) |
| `TRIKE-7` | 封装 | 203.56 M | 97.3 ms | 10.3 | 97.3 ms | 100 (5 × 20) |
| `TRIKE-7` | 解封装 | 598.79 M | 286 ms | 3.49 | 286 ms | 100 (5 × 20) |
| `TRIKE-9` | 密钥生成 | 3.04 G | 1.46 s | 0.685 | 1.46 s | 100 (5 × 20) |
| `TRIKE-9` | 封装 | 206.80 M | 98.9 ms | 10.1 | 98.9 ms | 100 (5 × 20) |
| `TRIKE-9` | 解封装 | 1.17 G | 559 ms | 1.79 | 559 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `TRIKE-2` | 密钥生成 | 32473 | 1700 KiB | 1868 KiB |
| `TRIKE-2` | 封装 | 32473 | 1780 KiB | 1856 KiB |
| `TRIKE-2` | 解封装 | 32473 | 1756 KiB | 2140 KiB |
| `TRIKE-5` | 密钥生成 | 33105 | 1732 KiB | 2056 KiB |
| `TRIKE-5` | 封装 | 33105 | 1940 KiB | 2056 KiB |
| `TRIKE-5` | 解封装 | 33105 | 1900 KiB | 2532 KiB |
| `TRIKE-7` | 密钥生成 | 32417 | 1736 KiB | 2196 KiB |
| `TRIKE-7` | 封装 | 32417 | 2116 KiB | 2180 KiB |
| `TRIKE-7` | 解封装 | 32417 | 2128 KiB | 3268 KiB |
| `TRIKE-9` | 密钥生成 | 32033 | 1796 KiB | 2232 KiB |
| `TRIKE-9` | 封装 | 32033 | 2156 KiB | 2308 KiB |
| `TRIKE-9` | 解封装 | 32033 | 2196 KiB | 3836 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `TRIKE-2` | 1980 | 6328 | 3928 | 32 |
| `TRIKE-5` | 4453 | 13988 | 8874 | 32 |
| `TRIKE-7` | 8776 | 27260 | 17488 | 64 |
| `TRIKE-9` | 14320 | 44228 | 28576 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `TRIKE-2` | 密钥生成 | 0.0% | 0.8% | drng 111 |
| `TRIKE-2` | 封装 | 4.7% | 16% | drng 267, pseudohash 2 |
| `TRIKE-2` | 解封装 | 0.8% | 2.8% | drng 266, pseudohash 2 |
| `TRIKE-5` | 密钥生成 | 0.0% | 0.2% | drng 171 |
| `TRIKE-5` | 封装 | 1.4% | 3.7% | drng 433, pseudohash 2 |
| `TRIKE-5` | 解封装 | 0.5% | 1.2% | drng 432, pseudohash 2 |
| `TRIKE-7` | 密钥生成 | 0.0% | 0.1% | drng 255 |
| `TRIKE-7` | 封装 | 0.9% | 2.1% | drng 663, pseudohash 2 |
| `TRIKE-7` | 解封装 | 0.3% | 0.7% | drng 662, pseudohash 2 |
| `TRIKE-9` | 密钥生成 | 0.0% | 0.1% | drng 339 |
| `TRIKE-9` | 封装 | 1.5% | 2.9% | drng 881, pseudohash 2 |
| `TRIKE-9` | 解封装 | 0.3% | 0.5% | drng 880, pseudohash 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `TRIKE-2` | KAT 日志（sha256 `f6274d9cafb268a9…`） | `kat/kem-36/TRIKE-2.log` |
| `TRIKE-2` | 解封装计时 | `records/kem-36/TRIKE-2__dec.json` |
| `TRIKE-2` | 封装计时 | `records/kem-36/TRIKE-2__enc.json` |
| `TRIKE-2` | 密钥生成计时 | `records/kem-36/TRIKE-2__keygen.json` |
| `TRIKE-2` | 解封装哈希剖析 | `profile/kem-36/TRIKE-2__dec.json` |
| `TRIKE-2` | 封装哈希剖析 | `profile/kem-36/TRIKE-2__enc.json` |
| `TRIKE-2` | 密钥生成哈希剖析 | `profile/kem-36/TRIKE-2__keygen.json` |
| `TRIKE-5` | KAT 日志（sha256 `cfb1dfb374afbab0…`） | `kat/kem-36/TRIKE-5.log` |
| `TRIKE-5` | 解封装计时 | `records/kem-36/TRIKE-5__dec.json` |
| `TRIKE-5` | 封装计时 | `records/kem-36/TRIKE-5__enc.json` |
| `TRIKE-5` | 密钥生成计时 | `records/kem-36/TRIKE-5__keygen.json` |
| `TRIKE-5` | 解封装哈希剖析 | `profile/kem-36/TRIKE-5__dec.json` |
| `TRIKE-5` | 封装哈希剖析 | `profile/kem-36/TRIKE-5__enc.json` |
| `TRIKE-5` | 密钥生成哈希剖析 | `profile/kem-36/TRIKE-5__keygen.json` |
| `TRIKE-7` | KAT 日志（sha256 `4602e1ee0e81d100…`） | `kat/kem-36/TRIKE-7.log` |
| `TRIKE-7` | 解封装计时 | `records/kem-36/TRIKE-7__dec.json` |
| `TRIKE-7` | 封装计时 | `records/kem-36/TRIKE-7__enc.json` |
| `TRIKE-7` | 密钥生成计时 | `records/kem-36/TRIKE-7__keygen.json` |
| `TRIKE-7` | 解封装哈希剖析 | `profile/kem-36/TRIKE-7__dec.json` |
| `TRIKE-7` | 封装哈希剖析 | `profile/kem-36/TRIKE-7__enc.json` |
| `TRIKE-7` | 密钥生成哈希剖析 | `profile/kem-36/TRIKE-7__keygen.json` |
| `TRIKE-9` | KAT 日志（sha256 `bcf110980810c047…`） | `kat/kem-36/TRIKE-9.log` |
| `TRIKE-9` | 解封装计时 | `records/kem-36/TRIKE-9__dec.json` |
| `TRIKE-9` | 封装计时 | `records/kem-36/TRIKE-9__enc.json` |
| `TRIKE-9` | 密钥生成计时 | `records/kem-36/TRIKE-9__keygen.json` |
| `TRIKE-9` | 解封装哈希剖析 | `profile/kem-36/TRIKE-9__dec.json` |
| `TRIKE-9` | 封装哈希剖析 | `profile/kem-36/TRIKE-9__enc.json` |
| `TRIKE-9` | 密钥生成哈希剖析 | `profile/kem-36/TRIKE-9__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
