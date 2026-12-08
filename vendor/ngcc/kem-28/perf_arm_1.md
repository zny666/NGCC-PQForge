# kem-28 OAEP-NTRU：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-28` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560871911772160.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：OAEP-NTRU
- 实测实现版本：参考实现
- 参数集：`OAEP-NTRU-648`, `OAEP-NTRU-1296`, `OAEP-NTRU-2592`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-28/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `OAEP-NTRU-648` | 指南 | PASS |
| `OAEP-NTRU-1296` | 指南 | PASS |
| `OAEP-NTRU-2592` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `OAEP-NTRU-648` | 密钥生成 | 138.5 k | 51.4 µs | 1.95e+04 | 51.4 µs | 54795 (5 × 10959) |
| `OAEP-NTRU-648` | 封装 | 96.2 k | 35.7 µs | 2.8e+04 | 35.6 µs | 83335 (5 × 16667) |
| `OAEP-NTRU-648` | 解封装 | 74.9 k | 27.8 µs | 3.6e+04 | 27.8 µs | 100000 (5 × 20000) |
| `OAEP-NTRU-1296` | 密钥生成 | 359.4 k | 133 µs | 7.5e+03 | 133 µs | 22400 (5 × 4480) |
| `OAEP-NTRU-1296` | 封装 | 321.7 k | 119 µs | 8.37e+03 | 119 µs | 25935 (5 × 5187) |
| `OAEP-NTRU-1296` | 解封装 | 216.0 k | 80.2 µs | 1.25e+04 | 80.2 µs | 38370 (5 × 7674) |
| `OAEP-NTRU-2592` | 密钥生成 | 872.7 k | 324 µs | 3.09e+03 | 323 µs | 9130 (5 × 1826) |
| `OAEP-NTRU-2592` | 封装 | 873.4 k | 324 µs | 3.09e+03 | 323 µs | 9725 (5 × 1945) |
| `OAEP-NTRU-2592` | 解封装 | 661.7 k | 246 µs | 4.07e+03 | 246 µs | 12780 (5 × 2556) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `OAEP-NTRU-648` | 密钥生成 | 27736 | 1420 KiB | 1488 KiB |
| `OAEP-NTRU-648` | 封装 | 27736 | 1428 KiB | 1492 KiB |
| `OAEP-NTRU-648` | 解封装 | 27736 | 1428 KiB | 1492 KiB |
| `OAEP-NTRU-1296` | 密钥生成 | 27328 | 1428 KiB | 1508 KiB |
| `OAEP-NTRU-1296` | 封装 | 27328 | 1440 KiB | 1508 KiB |
| `OAEP-NTRU-1296` | 解封装 | 27328 | 1444 KiB | 1508 KiB |
| `OAEP-NTRU-2592` | 密钥生成 | 28980 | 1432 KiB | 1544 KiB |
| `OAEP-NTRU-2592` | 封装 | 28980 | 1472 KiB | 1544 KiB |
| `OAEP-NTRU-2592` | 解封装 | 28980 | 1476 KiB | 1540 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `OAEP-NTRU-648` | 1053 | 2138 | 1085 | 32 |
| `OAEP-NTRU-1296` | 2430 | 4924 | 2494 | 32 |
| `OAEP-NTRU-2592` | 4860 | 9848 | 4988 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `OAEP-NTRU-648` | 密钥生成 | 16% | 16% | drng 2, sm3hash 1 |
| `OAEP-NTRU-648` | 封装 | 63% | 12% | drng 1, pseudoXOF 2, sm3hash 1 |
| `OAEP-NTRU-648` | 解封装 | 52% | 0.0% | pseudoXOF 2 |
| `OAEP-NTRU-1296` | 密钥生成 | 30% | 10% | drng 2, pseudohash 1 |
| `OAEP-NTRU-1296` | 封装 | 74% | 5.6% | drng 1, pseudoXOF 2, pseudohash 1 |
| `OAEP-NTRU-1296` | 解封装 | 61% | 0.0% | pseudoXOF 2 |
| `OAEP-NTRU-2592` | 密钥生成 | 26% | 7.3% | drng 2, pseudohash 1 |
| `OAEP-NTRU-2592` | 封装 | 80% | 3.7% | drng 1, pseudoXOF 2, pseudohash 1 |
| `OAEP-NTRU-2592` | 解封装 | 71% | 0.0% | pseudoXOF 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `OAEP-NTRU-648` | KAT 日志（sha256 `9fe3f4bb99d56fe5…`） | `kat/kem-28/OAEP-NTRU-648.log` |
| `OAEP-NTRU-648` | 解封装计时 | `records/kem-28/OAEP-NTRU-648__dec.json` |
| `OAEP-NTRU-648` | 封装计时 | `records/kem-28/OAEP-NTRU-648__enc.json` |
| `OAEP-NTRU-648` | 密钥生成计时 | `records/kem-28/OAEP-NTRU-648__keygen.json` |
| `OAEP-NTRU-648` | 解封装哈希剖析 | `profile/kem-28/OAEP-NTRU-648__dec.json` |
| `OAEP-NTRU-648` | 封装哈希剖析 | `profile/kem-28/OAEP-NTRU-648__enc.json` |
| `OAEP-NTRU-648` | 密钥生成哈希剖析 | `profile/kem-28/OAEP-NTRU-648__keygen.json` |
| `OAEP-NTRU-1296` | KAT 日志（sha256 `7116950926d4b7bb…`） | `kat/kem-28/OAEP-NTRU-1296.log` |
| `OAEP-NTRU-1296` | 解封装计时 | `records/kem-28/OAEP-NTRU-1296__dec.json` |
| `OAEP-NTRU-1296` | 封装计时 | `records/kem-28/OAEP-NTRU-1296__enc.json` |
| `OAEP-NTRU-1296` | 密钥生成计时 | `records/kem-28/OAEP-NTRU-1296__keygen.json` |
| `OAEP-NTRU-1296` | 解封装哈希剖析 | `profile/kem-28/OAEP-NTRU-1296__dec.json` |
| `OAEP-NTRU-1296` | 封装哈希剖析 | `profile/kem-28/OAEP-NTRU-1296__enc.json` |
| `OAEP-NTRU-1296` | 密钥生成哈希剖析 | `profile/kem-28/OAEP-NTRU-1296__keygen.json` |
| `OAEP-NTRU-2592` | KAT 日志（sha256 `e9d8de109288ad8a…`） | `kat/kem-28/OAEP-NTRU-2592.log` |
| `OAEP-NTRU-2592` | 解封装计时 | `records/kem-28/OAEP-NTRU-2592__dec.json` |
| `OAEP-NTRU-2592` | 封装计时 | `records/kem-28/OAEP-NTRU-2592__enc.json` |
| `OAEP-NTRU-2592` | 密钥生成计时 | `records/kem-28/OAEP-NTRU-2592__keygen.json` |
| `OAEP-NTRU-2592` | 解封装哈希剖析 | `profile/kem-28/OAEP-NTRU-2592__dec.json` |
| `OAEP-NTRU-2592` | 封装哈希剖析 | `profile/kem-28/OAEP-NTRU-2592__enc.json` |
| `OAEP-NTRU-2592` | 密钥生成哈希剖析 | `profile/kem-28/OAEP-NTRU-2592__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
