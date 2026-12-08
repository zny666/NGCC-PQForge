# kem-20 MAMBA-Frost：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-20` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560853918208000.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：MAMBA-Frost
- 测量的实现版本：参考实现
- 参数集：`MAMBA-Frost-128`, `MAMBA-Frost-192`, `MAMBA-Frost-256`, `MAMBA-Frost-384`, `MAMBA-Frost-512`, `MAMBA-Frost-CC-128`, `MAMBA-Frost-CC-192`, `MAMBA-Frost-CC-256`, `MAMBA-Frost-CC-384`, `MAMBA-Frost-CC-512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 频率 | 固定 2.71 GHz（调速器为 performance，最低 = 最高），关闭 boost，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 测量活动开始 / 结束（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-20/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `MAMBA-Frost-128` | 指南 | PASS |
| `MAMBA-Frost-192` | 指南 | PASS |
| `MAMBA-Frost-256` | 指南 | PASS |
| `MAMBA-Frost-384` | 指南 | PASS |
| `MAMBA-Frost-512` | 指南 | PASS |
| `MAMBA-Frost-CC-128` | 指南 | PASS |
| `MAMBA-Frost-CC-192` | 指南 | PASS |
| `MAMBA-Frost-CC-256` | 指南 | PASS |
| `MAMBA-Frost-CC-384` | 指南 | PASS |
| `MAMBA-Frost-CC-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `MAMBA-Frost-128` | keygen | 29.13 M | 10.8 ms | 92.5 | 10.8 ms | 285 (5 × 57) |
| `MAMBA-Frost-128` | enc | 34.64 M | 12.9 ms | 77.8 | 12.9 ms | 245 (5 × 49) |
| `MAMBA-Frost-128` | dec | 35.07 M | 13 ms | 76.9 | 13 ms | 245 (5 × 49) |
| `MAMBA-Frost-192` | keygen | 85.02 M | 31.5 ms | 31.7 | 31.5 ms | 100 (5 × 20) |
| `MAMBA-Frost-192` | enc | 88.78 M | 32.9 ms | 30.4 | 32.9 ms | 100 (5 × 20) |
| `MAMBA-Frost-192` | dec | 89.54 M | 33.2 ms | 30.1 | 33.2 ms | 100 (5 × 20) |
| `MAMBA-Frost-256` | keygen | 182.50 M | 67.7 ms | 14.8 | 67.8 ms | 100 (5 × 20) |
| `MAMBA-Frost-256` | enc | 195.71 M | 72.6 ms | 13.8 | 72.6 ms | 100 (5 × 20) |
| `MAMBA-Frost-256` | dec | 196.76 M | 73 ms | 13.7 | 73 ms | 100 (5 × 20) |
| `MAMBA-Frost-384` | keygen | 407.04 M | 151 ms | 6.62 | 151 ms | 100 (5 × 20) |
| `MAMBA-Frost-384` | enc | 485.86 M | 180 ms | 5.55 | 180 ms | 100 (5 × 20) |
| `MAMBA-Frost-384` | dec | 488.43 M | 181 ms | 5.52 | 181 ms | 100 (5 × 20) |
| `MAMBA-Frost-512` | keygen | 742.05 M | 275 ms | 3.63 | 275 ms | 100 (5 × 20) |
| `MAMBA-Frost-512` | enc | 741.58 M | 275 ms | 3.63 | 275 ms | 100 (5 × 20) |
| `MAMBA-Frost-512` | dec | 745.51 M | 277 ms | 3.62 | 277 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-128` | keygen | 29.07 M | 10.8 ms | 92.7 | 10.8 ms | 290 (5 × 58) |
| `MAMBA-Frost-CC-128` | enc | 34.67 M | 12.9 ms | 77.7 | 12.9 ms | 245 (5 × 49) |
| `MAMBA-Frost-CC-128` | dec | 35.10 M | 13 ms | 76.8 | 13 ms | 245 (5 × 49) |
| `MAMBA-Frost-CC-192` | keygen | 85.03 M | 31.6 ms | 31.7 | 31.6 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-192` | enc | 88.88 M | 33 ms | 30.3 | 33 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-192` | dec | 89.58 M | 33.2 ms | 30.1 | 33.2 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-256` | keygen | 182.58 M | 67.8 ms | 14.8 | 67.8 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-256` | enc | 195.74 M | 72.6 ms | 13.8 | 72.6 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-256` | dec | 196.85 M | 73 ms | 13.7 | 73 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-384` | keygen | 414.77 M | 154 ms | 6.5 | 154 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-384` | enc | 454.92 M | 169 ms | 5.92 | 169 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-384` | dec | 456.61 M | 169 ms | 5.9 | 169 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-512` | keygen | 767.15 M | 285 ms | 3.51 | 285 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-512` | enc | 729.13 M | 270 ms | 3.7 | 270 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-512` | dec | 730.34 M | 271 ms | 3.69 | 271 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `MAMBA-Frost-128` | keygen | 28856 | 1436 KiB | 2040 KiB |
| `MAMBA-Frost-128` | enc | 28856 | 2504 KiB | 2568 KiB |
| `MAMBA-Frost-128` | dec | 28856 | 4088 KiB | 4152 KiB |
| `MAMBA-Frost-192` | keygen | 29080 | 3452 KiB | 4156 KiB |
| `MAMBA-Frost-192` | enc | 29080 | 4556 KiB | 4620 KiB |
| `MAMBA-Frost-192` | dec | 29080 | 3112 KiB | 3180 KiB |
| `MAMBA-Frost-256` | keygen | 29168 | 1464 KiB | 6888 KiB |
| `MAMBA-Frost-256` | enc | 29168 | 6832 KiB | 6896 KiB |
| `MAMBA-Frost-256` | dec | 29168 | 4936 KiB | 5004 KiB |
| `MAMBA-Frost-384` | keygen | 29512 | 1508 KiB | 10988 KiB |
| `MAMBA-Frost-384` | enc | 29512 | 11144 KiB | 11208 KiB |
| `MAMBA-Frost-384` | dec | 29512 | 9284 KiB | 9348 KiB |
| `MAMBA-Frost-512` | keygen | 30944 | 1568 KiB | 16456 KiB |
| `MAMBA-Frost-512` | enc | 30944 | 4132 KiB | 14840 KiB |
| `MAMBA-Frost-512` | dec | 30944 | 2484 KiB | 14840 KiB |
| `MAMBA-Frost-CC-128` | keygen | 28888 | 1436 KiB | 3804 KiB |
| `MAMBA-Frost-CC-128` | enc | 28888 | 4136 KiB | 4200 KiB |
| `MAMBA-Frost-CC-128` | dec | 28888 | 2524 KiB | 2588 KiB |
| `MAMBA-Frost-CC-192` | keygen | 29112 | 1444 KiB | 3992 KiB |
| `MAMBA-Frost-CC-192` | enc | 29112 | 5128 KiB | 5192 KiB |
| `MAMBA-Frost-CC-192` | dec | 29112 | 4580 KiB | 4644 KiB |
| `MAMBA-Frost-CC-256` | keygen | 29200 | 1468 KiB | 6840 KiB |
| `MAMBA-Frost-CC-256` | enc | 29200 | 4876 KiB | 4944 KiB |
| `MAMBA-Frost-CC-256` | dec | 29200 | 4940 KiB | 5008 KiB |
| `MAMBA-Frost-CC-384` | keygen | 33848 | 1524 KiB | 11000 KiB |
| `MAMBA-Frost-CC-384` | enc | 33848 | 9104 KiB | 9192 KiB |
| `MAMBA-Frost-CC-384` | dec | 33848 | 9236 KiB | 9300 KiB |
| `MAMBA-Frost-CC-512` | keygen | 29920 | 3624 KiB | 17216 KiB |
| `MAMBA-Frost-CC-512` | enc | 29920 | 3840 KiB | 16784 KiB |
| `MAMBA-Frost-CC-512` | dec | 29920 | 4128 KiB | 16936 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `MAMBA-Frost-128` | 5152 | 6736 | 5192 | 16 |
| `MAMBA-Frost-192` | 9712 | 11528 | 9760 | 24 |
| `MAMBA-Frost-256` | 16776 | 19416 | 15552 | 32 |
| `MAMBA-Frost-384` | 25096 | 29032 | 37736 | 48 |
| `MAMBA-Frost-512` | 36432 | 41728 | 72944 | 64 |
| `MAMBA-Frost-CC-128` | 5152 | 6736 | 5192 | 16 |
| `MAMBA-Frost-CC-192` | 9712 | 11528 | 9760 | 24 |
| `MAMBA-Frost-CC-256` | 16776 | 19416 | 15552 | 32 |
| `MAMBA-Frost-CC-384` | 37628 | 43492 | 25204 | 48 |
| `MAMBA-Frost-CC-512` | 72832 | 83328 | 36544 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**mixed** — 全部 SHAKE 调用均为 pseudoXOF 包装函数；矩阵 A 使用带 -D_AES128_FOR_A_ 的自带 AES-128

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `MAMBA-Frost-128` | keygen | 2.8% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-128` | enc | 3.7% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-128` | dec | 4.4% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-192` | keygen | 1.7% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-192` | enc | 2.5% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-192` | dec | 3.0% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-256` | keygen | 1.6% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-256` | enc | 2.1% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-256` | dec | 2.4% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-384` | keygen | 1.1% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-384` | enc | 2.0% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-384` | dec | 2.2% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-512` | keygen | 1.0% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-512` | enc | 2.6% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-512` | dec | 3.0% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-CC-128` | keygen | 2.8% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-CC-128` | enc | 3.7% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-CC-128` | dec | 4.4% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-CC-192` | keygen | 1.7% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-CC-192` | enc | 2.5% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-CC-192` | dec | 3.0% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-CC-256` | keygen | 1.7% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-CC-256` | enc | 2.1% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-CC-256` | dec | 2.4% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-CC-384` | keygen | 1.6% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-CC-384` | enc | 1.7% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-CC-384` | dec | 1.8% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-CC-512` | keygen | 2.0% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-CC-512` | enc | 1.9% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-CC-512` | dec | 1.9% | 0.0% | pseudoXOF 8 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `MAMBA-Frost-128` | KAT 日志（sha256 `a0181e4c74257514…`） | `kat/kem-20/MAMBA-Frost-128.log` |
| `MAMBA-Frost-128` | 解封装计时 | `records/kem-20/MAMBA-Frost-128__dec.json` |
| `MAMBA-Frost-128` | 封装计时 | `records/kem-20/MAMBA-Frost-128__enc.json` |
| `MAMBA-Frost-128` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-128__keygen.json` |
| `MAMBA-Frost-128` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-128__dec.json` |
| `MAMBA-Frost-128` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-128__enc.json` |
| `MAMBA-Frost-128` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-128__keygen.json` |
| `MAMBA-Frost-192` | KAT 日志（sha256 `e2b266a519c7f08a…`） | `kat/kem-20/MAMBA-Frost-192.log` |
| `MAMBA-Frost-192` | 解封装计时 | `records/kem-20/MAMBA-Frost-192__dec.json` |
| `MAMBA-Frost-192` | 封装计时 | `records/kem-20/MAMBA-Frost-192__enc.json` |
| `MAMBA-Frost-192` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-192__keygen.json` |
| `MAMBA-Frost-192` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-192__dec.json` |
| `MAMBA-Frost-192` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-192__enc.json` |
| `MAMBA-Frost-192` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-192__keygen.json` |
| `MAMBA-Frost-256` | KAT 日志（sha256 `7b6f9ad7f27ad951…`） | `kat/kem-20/MAMBA-Frost-256.log` |
| `MAMBA-Frost-256` | 解封装计时 | `records/kem-20/MAMBA-Frost-256__dec.json` |
| `MAMBA-Frost-256` | 封装计时 | `records/kem-20/MAMBA-Frost-256__enc.json` |
| `MAMBA-Frost-256` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-256__keygen.json` |
| `MAMBA-Frost-256` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-256__dec.json` |
| `MAMBA-Frost-256` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-256__enc.json` |
| `MAMBA-Frost-256` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-256__keygen.json` |
| `MAMBA-Frost-384` | KAT 日志（sha256 `9151d36d7553f9a2…`） | `kat/kem-20/MAMBA-Frost-384.log` |
| `MAMBA-Frost-384` | 解封装计时 | `records/kem-20/MAMBA-Frost-384__dec.json` |
| `MAMBA-Frost-384` | 封装计时 | `records/kem-20/MAMBA-Frost-384__enc.json` |
| `MAMBA-Frost-384` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-384__keygen.json` |
| `MAMBA-Frost-384` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-384__dec.json` |
| `MAMBA-Frost-384` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-384__enc.json` |
| `MAMBA-Frost-384` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-384__keygen.json` |
| `MAMBA-Frost-512` | KAT 日志（sha256 `da260aaff809e0e8…`） | `kat/kem-20/MAMBA-Frost-512.log` |
| `MAMBA-Frost-512` | 解封装计时 | `records/kem-20/MAMBA-Frost-512__dec.json` |
| `MAMBA-Frost-512` | 封装计时 | `records/kem-20/MAMBA-Frost-512__enc.json` |
| `MAMBA-Frost-512` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-512__keygen.json` |
| `MAMBA-Frost-512` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-512__dec.json` |
| `MAMBA-Frost-512` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-512__enc.json` |
| `MAMBA-Frost-512` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-512__keygen.json` |
| `MAMBA-Frost-CC-128` | KAT 日志（sha256 `1ca55a17eb22c090…`） | `kat/kem-20/MAMBA-Frost-CC-128.log` |
| `MAMBA-Frost-CC-128` | 解封装计时 | `records/kem-20/MAMBA-Frost-CC-128__dec.json` |
| `MAMBA-Frost-CC-128` | 封装计时 | `records/kem-20/MAMBA-Frost-CC-128__enc.json` |
| `MAMBA-Frost-CC-128` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-CC-128__keygen.json` |
| `MAMBA-Frost-CC-128` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-128__dec.json` |
| `MAMBA-Frost-CC-128` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-128__enc.json` |
| `MAMBA-Frost-CC-128` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-128__keygen.json` |
| `MAMBA-Frost-CC-192` | KAT 日志（sha256 `744d516f834716cd…`） | `kat/kem-20/MAMBA-Frost-CC-192.log` |
| `MAMBA-Frost-CC-192` | 解封装计时 | `records/kem-20/MAMBA-Frost-CC-192__dec.json` |
| `MAMBA-Frost-CC-192` | 封装计时 | `records/kem-20/MAMBA-Frost-CC-192__enc.json` |
| `MAMBA-Frost-CC-192` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-CC-192__keygen.json` |
| `MAMBA-Frost-CC-192` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-192__dec.json` |
| `MAMBA-Frost-CC-192` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-192__enc.json` |
| `MAMBA-Frost-CC-192` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-192__keygen.json` |
| `MAMBA-Frost-CC-256` | KAT 日志（sha256 `c40927b6852d2571…`） | `kat/kem-20/MAMBA-Frost-CC-256.log` |
| `MAMBA-Frost-CC-256` | 解封装计时 | `records/kem-20/MAMBA-Frost-CC-256__dec.json` |
| `MAMBA-Frost-CC-256` | 封装计时 | `records/kem-20/MAMBA-Frost-CC-256__enc.json` |
| `MAMBA-Frost-CC-256` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-CC-256__keygen.json` |
| `MAMBA-Frost-CC-256` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-256__dec.json` |
| `MAMBA-Frost-CC-256` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-256__enc.json` |
| `MAMBA-Frost-CC-256` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-256__keygen.json` |
| `MAMBA-Frost-CC-384` | KAT 日志（sha256 `d9da2a8a8ea88de0…`） | `kat/kem-20/MAMBA-Frost-CC-384.log` |
| `MAMBA-Frost-CC-384` | 解封装计时 | `records/kem-20/MAMBA-Frost-CC-384__dec.json` |
| `MAMBA-Frost-CC-384` | 封装计时 | `records/kem-20/MAMBA-Frost-CC-384__enc.json` |
| `MAMBA-Frost-CC-384` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-CC-384__keygen.json` |
| `MAMBA-Frost-CC-384` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-384__dec.json` |
| `MAMBA-Frost-CC-384` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-384__enc.json` |
| `MAMBA-Frost-CC-384` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-384__keygen.json` |
| `MAMBA-Frost-CC-512` | KAT 日志（sha256 `373ce1303f91ebef…`） | `kat/kem-20/MAMBA-Frost-CC-512.log` |
| `MAMBA-Frost-CC-512` | 解封装计时 | `records/kem-20/MAMBA-Frost-CC-512__dec.json` |
| `MAMBA-Frost-CC-512` | 封装计时 | `records/kem-20/MAMBA-Frost-CC-512__enc.json` |
| `MAMBA-Frost-CC-512` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-CC-512__keygen.json` |
| `MAMBA-Frost-CC-512` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-512__dec.json` |
| `MAMBA-Frost-CC-512` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-512__enc.json` |
| `MAMBA-Frost-CC-512` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
