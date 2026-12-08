# kem-09 CheetahKEM：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-09` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844002873344.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：CheetahKEM
- 实测实现版本：参考实现
- 参数集：`Cheetah128`, `Cheetah256`, `Cheetah384`, `Cheetah512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-09/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Cheetah128` | 指南 | PASS |
| `Cheetah256` | 指南 | PASS |
| `Cheetah384` | 指南 | PASS |
| `Cheetah512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `Cheetah128` | 密钥生成 | 283.6 k | 135 µs | 7.38e+03 | 136 µs | 22335 (5 × 4467) |
| `Cheetah128` | 封装 | 367.7 k | 176 µs | 5.69e+03 | 176 µs | 27265 (5 × 5453) |
| `Cheetah128` | 解封装 | 425.3 k | 203 µs | 4.92e+03 | 203 µs | 23000 (5 × 4600) |
| `Cheetah256` | 密钥生成 | 748.1 k | 357 µs | 2.8e+03 | 357 µs | 13295 (5 × 2659) |
| `Cheetah256` | 封装 | 859.1 k | 410 µs | 2.44e+03 | 410 µs | 12045 (5 × 2409) |
| `Cheetah256` | 解封装 | 973.5 k | 465 µs | 2.15e+03 | 465 µs | 10615 (5 × 2123) |
| `Cheetah384` | 密钥生成 | 2.25 M | 1.08 ms | 930 | 1.08 ms | 4555 (5 × 911) |
| `Cheetah384` | 封装 | 2.39 M | 1.14 ms | 875 | 1.14 ms | 4315 (5 × 863) |
| `Cheetah384` | 解封装 | 2.63 M | 1.26 ms | 797 | 1.26 ms | 3960 (5 × 792) |
| `Cheetah512` | 密钥生成 | 3.60 M | 1.72 ms | 582 | 1.72 ms | 2835 (5 × 567) |
| `Cheetah512` | 封装 | 3.77 M | 1.8 ms | 555 | 1.8 ms | 2775 (5 × 555) |
| `Cheetah512` | 解封装 | 4.09 M | 1.96 ms | 511 | 1.96 ms | 2555 (5 × 511) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Cheetah128` | 密钥生成 | 38029 | 1712 KiB | 1788 KiB |
| `Cheetah128` | 封装 | 38029 | 1728 KiB | 1796 KiB |
| `Cheetah128` | 解封装 | 38029 | 1728 KiB | 1792 KiB |
| `Cheetah256` | 密钥生成 | 38445 | 1716 KiB | 1816 KiB |
| `Cheetah256` | 封装 | 38445 | 1756 KiB | 1824 KiB |
| `Cheetah256` | 解封装 | 38445 | 1764 KiB | 1832 KiB |
| `Cheetah384` | 密钥生成 | 39293 | 1724 KiB | 1880 KiB |
| `Cheetah384` | 封装 | 39293 | 1796 KiB | 1884 KiB |
| `Cheetah384` | 解封装 | 39293 | 1800 KiB | 1912 KiB |
| `Cheetah512` | 密钥生成 | 39585 | 1732 KiB | 1908 KiB |
| `Cheetah512` | 封装 | 39585 | 1836 KiB | 1940 KiB |
| `Cheetah512` | 解封装 | 39585 | 1776 KiB | 1912 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `Cheetah128` | 832 | 1936 | 864 | 16 |
| `Cheetah256` | 1648 | 3808 | 1728 | 32 |
| `Cheetah384` | 2704 | 5920 | 2832 | 48 |
| `Cheetah512` | 3600 | 7872 | 4032 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `Cheetah128` | 密钥生成 | 64% | 4.3% | drng 2, pseudoXOF 3, sm3hash 1 |
| `Cheetah128` | 封装 | 61% | 1.3% | drng 1, pseudoXOF 5, sm3hash 1 |
| `Cheetah128` | 解封装 | 54% | 0.0% | pseudoXOF 6 |
| `Cheetah256` | 密钥生成 | 68% | 2.3% | drng 2, pseudoXOF 3, sm3hash 1 |
| `Cheetah256` | 封装 | 65% | 0.6% | drng 1, pseudoXOF 5, sm3hash 1 |
| `Cheetah256` | 解封装 | 57% | 0.0% | pseudoXOF 6 |
| `Cheetah384` | 密钥生成 | 82% | 0.8% | drng 2, pseudoXOF 3, sm3hash 1 |
| `Cheetah384` | 封装 | 79% | 0.3% | drng 1, pseudoXOF 5, sm3hash 1 |
| `Cheetah384` | 解封装 | 74% | 0.0% | pseudoXOF 6 |
| `Cheetah512` | 密钥生成 | 83% | 0.6% | drng 2, pseudoXOF 3, sm3hash 1 |
| `Cheetah512` | 封装 | 81% | 0.2% | drng 1, pseudoXOF 5, sm3hash 1 |
| `Cheetah512` | 解封装 | 76% | 0.0% | pseudoXOF 6 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Cheetah128` | KAT 日志（sha256 `958ef11f017bbe68…`） | `kat/kem-09/Cheetah128.log` |
| `Cheetah128` | 解封装计时 | `records/kem-09/Cheetah128__dec.json` |
| `Cheetah128` | 封装计时 | `records/kem-09/Cheetah128__enc.json` |
| `Cheetah128` | 密钥生成计时 | `records/kem-09/Cheetah128__keygen.json` |
| `Cheetah128` | 解封装哈希剖析 | `profile/kem-09/Cheetah128__dec.json` |
| `Cheetah128` | 封装哈希剖析 | `profile/kem-09/Cheetah128__enc.json` |
| `Cheetah128` | 密钥生成哈希剖析 | `profile/kem-09/Cheetah128__keygen.json` |
| `Cheetah256` | KAT 日志（sha256 `eb289ad531491e44…`） | `kat/kem-09/Cheetah256.log` |
| `Cheetah256` | 解封装计时 | `records/kem-09/Cheetah256__dec.json` |
| `Cheetah256` | 封装计时 | `records/kem-09/Cheetah256__enc.json` |
| `Cheetah256` | 密钥生成计时 | `records/kem-09/Cheetah256__keygen.json` |
| `Cheetah256` | 解封装哈希剖析 | `profile/kem-09/Cheetah256__dec.json` |
| `Cheetah256` | 封装哈希剖析 | `profile/kem-09/Cheetah256__enc.json` |
| `Cheetah256` | 密钥生成哈希剖析 | `profile/kem-09/Cheetah256__keygen.json` |
| `Cheetah384` | KAT 日志（sha256 `253b3a9cf85a3563…`） | `kat/kem-09/Cheetah384.log` |
| `Cheetah384` | 解封装计时 | `records/kem-09/Cheetah384__dec.json` |
| `Cheetah384` | 封装计时 | `records/kem-09/Cheetah384__enc.json` |
| `Cheetah384` | 密钥生成计时 | `records/kem-09/Cheetah384__keygen.json` |
| `Cheetah384` | 解封装哈希剖析 | `profile/kem-09/Cheetah384__dec.json` |
| `Cheetah384` | 封装哈希剖析 | `profile/kem-09/Cheetah384__enc.json` |
| `Cheetah384` | 密钥生成哈希剖析 | `profile/kem-09/Cheetah384__keygen.json` |
| `Cheetah512` | KAT 日志（sha256 `272ca8b8f7831b9b…`） | `kat/kem-09/Cheetah512.log` |
| `Cheetah512` | 解封装计时 | `records/kem-09/Cheetah512__dec.json` |
| `Cheetah512` | 封装计时 | `records/kem-09/Cheetah512__enc.json` |
| `Cheetah512` | 密钥生成计时 | `records/kem-09/Cheetah512__keygen.json` |
| `Cheetah512` | 解封装哈希剖析 | `profile/kem-09/Cheetah512__dec.json` |
| `Cheetah512` | 封装哈希剖析 | `profile/kem-09/Cheetah512__enc.json` |
| `Cheetah512` | 密钥生成哈希剖析 | `profile/kem-09/Cheetah512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
