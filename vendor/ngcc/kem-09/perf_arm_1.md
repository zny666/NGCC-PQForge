# kem-09 CheetahKEM：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-09` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844002873344.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：CheetahKEM
- 实测实现版本：参考实现
- 参数集：`Cheetah128`, `Cheetah256`, `Cheetah384`, `Cheetah512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 时钟 | 固定 2.71 GHz（调频策略为 performance，最低频率 = 最高频率），关闭加速，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 评测开始 / 结束时间（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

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
| `Cheetah128` | 密钥生成 | 243.4 k | 90.3 µs | 1.11e+04 | 90.2 µs | 30250 (5 × 6050) |
| `Cheetah128` | 封装 | 318.8 k | 118 µs | 8.45e+03 | 118 µs | 26090 (5 × 5218) |
| `Cheetah128` | 解封装 | 350.7 k | 130 µs | 7.69e+03 | 130 µs | 24100 (5 × 4820) |
| `Cheetah256` | 密钥生成 | 650.6 k | 241 µs | 4.14e+03 | 241 µs | 12135 (5 × 2427) |
| `Cheetah256` | 封装 | 749.3 k | 278 µs | 3.6e+03 | 278 µs | 11265 (5 × 2253) |
| `Cheetah256` | 解封装 | 820.0 k | 304 µs | 3.29e+03 | 304 µs | 10300 (5 × 2060) |
| `Cheetah384` | 密钥生成 | 2.03 M | 754 µs | 1.33e+03 | 752 µs | 4055 (5 × 811) |
| `Cheetah384` | 封装 | 2.16 M | 802 µs | 1.25e+03 | 800 µs | 3915 (5 × 783) |
| `Cheetah384` | 解封装 | 2.34 M | 867 µs | 1.15e+03 | 859 µs | 3655 (5 × 731) |
| `Cheetah512` | 密钥生成 | 3.26 M | 1.21 ms | 827 | 1.21 ms | 2530 (5 × 506) |
| `Cheetah512` | 封装 | 3.41 M | 1.26 ms | 791 | 1.26 ms | 2495 (5 × 499) |
| `Cheetah512` | 解封装 | 3.64 M | 1.35 ms | 741 | 1.35 ms | 2335 (5 × 467) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Cheetah128` | 密钥生成 | 29880 | 1420 KiB | 1500 KiB |
| `Cheetah128` | 封装 | 29880 | 1436 KiB | 1504 KiB |
| `Cheetah128` | 解封装 | 29880 | 1448 KiB | 1512 KiB |
| `Cheetah256` | 密钥生成 | 30256 | 1424 KiB | 1524 KiB |
| `Cheetah256` | 封装 | 30256 | 1464 KiB | 1532 KiB |
| `Cheetah256` | 解封装 | 30256 | 1480 KiB | 1548 KiB |
| `Cheetah384` | 密钥生成 | 30628 | 1428 KiB | 1560 KiB |
| `Cheetah384` | 封装 | 30628 | 1504 KiB | 1576 KiB |
| `Cheetah384` | 解封装 | 30628 | 1524 KiB | 1596 KiB |
| `Cheetah512` | 密钥生成 | 30752 | 1432 KiB | 3616 KiB |
| `Cheetah512` | 封装 | 30752 | 3564 KiB | 3628 KiB |
| `Cheetah512` | 解封装 | 30752 | 3564 KiB | 3628 KiB |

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
| `Cheetah128` | 密钥生成 | 70% | 4.6% | drng 2, pseudoXOF 3, sm3hash 1 |
| `Cheetah128` | 封装 | 66% | 1.4% | drng 1, pseudoXOF 5, sm3hash 1 |
| `Cheetah128` | 解封装 | 60% | 0.0% | pseudoXOF 6 |
| `Cheetah256` | 密钥生成 | 74% | 2.4% | drng 2, pseudoXOF 3, sm3hash 1 |
| `Cheetah256` | 封装 | 70% | 0.6% | drng 1, pseudoXOF 5, sm3hash 1 |
| `Cheetah256` | 解封装 | 64% | 0.0% | pseudoXOF 6 |
| `Cheetah384` | 密钥生成 | 85% | 0.8% | drng 2, pseudoXOF 3, sm3hash 1 |
| `Cheetah384` | 封装 | 83% | 0.3% | drng 1, pseudoXOF 5, sm3hash 1 |
| `Cheetah384` | 解封装 | 80% | 0.0% | pseudoXOF 6 |
| `Cheetah512` | 密钥生成 | 86% | 0.6% | drng 2, pseudoXOF 3, sm3hash 1 |
| `Cheetah512` | 封装 | 84% | 0.2% | drng 1, pseudoXOF 5, sm3hash 1 |
| `Cheetah512` | 解封装 | 82% | 0.0% | pseudoXOF 6 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Cheetah128` | KAT 日志（sha256 `a5fd7876557c6d8c…`） | `kat/kem-09/Cheetah128.log` |
| `Cheetah128` | 解封装计时 | `records/kem-09/Cheetah128__dec.json` |
| `Cheetah128` | 封装计时 | `records/kem-09/Cheetah128__enc.json` |
| `Cheetah128` | 密钥生成计时 | `records/kem-09/Cheetah128__keygen.json` |
| `Cheetah128` | 解封装哈希剖析 | `profile/kem-09/Cheetah128__dec.json` |
| `Cheetah128` | 封装哈希剖析 | `profile/kem-09/Cheetah128__enc.json` |
| `Cheetah128` | 密钥生成哈希剖析 | `profile/kem-09/Cheetah128__keygen.json` |
| `Cheetah256` | KAT 日志（sha256 `e7c36c385c9da71f…`） | `kat/kem-09/Cheetah256.log` |
| `Cheetah256` | 解封装计时 | `records/kem-09/Cheetah256__dec.json` |
| `Cheetah256` | 封装计时 | `records/kem-09/Cheetah256__enc.json` |
| `Cheetah256` | 密钥生成计时 | `records/kem-09/Cheetah256__keygen.json` |
| `Cheetah256` | 解封装哈希剖析 | `profile/kem-09/Cheetah256__dec.json` |
| `Cheetah256` | 封装哈希剖析 | `profile/kem-09/Cheetah256__enc.json` |
| `Cheetah256` | 密钥生成哈希剖析 | `profile/kem-09/Cheetah256__keygen.json` |
| `Cheetah384` | KAT 日志（sha256 `70219eb970296033…`） | `kat/kem-09/Cheetah384.log` |
| `Cheetah384` | 解封装计时 | `records/kem-09/Cheetah384__dec.json` |
| `Cheetah384` | 封装计时 | `records/kem-09/Cheetah384__enc.json` |
| `Cheetah384` | 密钥生成计时 | `records/kem-09/Cheetah384__keygen.json` |
| `Cheetah384` | 解封装哈希剖析 | `profile/kem-09/Cheetah384__dec.json` |
| `Cheetah384` | 封装哈希剖析 | `profile/kem-09/Cheetah384__enc.json` |
| `Cheetah384` | 密钥生成哈希剖析 | `profile/kem-09/Cheetah384__keygen.json` |
| `Cheetah512` | KAT 日志（sha256 `a9a15762e21cbe12…`） | `kat/kem-09/Cheetah512.log` |
| `Cheetah512` | 解封装计时 | `records/kem-09/Cheetah512__dec.json` |
| `Cheetah512` | 封装计时 | `records/kem-09/Cheetah512__enc.json` |
| `Cheetah512` | 密钥生成计时 | `records/kem-09/Cheetah512__keygen.json` |
| `Cheetah512` | 解封装哈希剖析 | `profile/kem-09/Cheetah512__dec.json` |
| `Cheetah512` | 封装哈希剖析 | `profile/kem-09/Cheetah512__enc.json` |
| `Cheetah512` | 密钥生成哈希剖析 | `profile/kem-09/Cheetah512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
