# kem-20 MAMBA-Frost：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-20` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560853918208000.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：MAMBA-Frost
- 测量的实现版本：参考实现
- 参数集：`MAMBA-Frost-128`, `MAMBA-Frost-192`, `MAMBA-Frost-256`, `MAMBA-Frost-384`, `MAMBA-Frost-512`, `MAMBA-Frost-CC-128`, `MAMBA-Frost-CC-192`, `MAMBA-Frost-CC-256`, `MAMBA-Frost-CC-384`, `MAMBA-Frost-CC-512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | 12th Gen Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 频率 | 最高 2.10 GHz，调速器为 performance，关闭 turbo，关闭 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 测量活动开始 / 结束（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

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
| `MAMBA-Frost-128` | keygen | 38.49 M | 18.4 ms | 54.4 | 18.4 ms | 275 (5 × 55) |
| `MAMBA-Frost-128` | enc | 43.04 M | 20.6 ms | 48.6 | 20.5 ms | 245 (5 × 49) |
| `MAMBA-Frost-128` | dec | 43.47 M | 20.8 ms | 48.1 | 20.8 ms | 240 (5 × 48) |
| `MAMBA-Frost-192` | keygen | 112.69 M | 53.8 ms | 18.6 | 53.8 ms | 100 (5 × 20) |
| `MAMBA-Frost-192` | enc | 119.72 M | 57.2 ms | 17.5 | 57.3 ms | 100 (5 × 20) |
| `MAMBA-Frost-192` | dec | 120.24 M | 57.4 ms | 17.4 | 57.4 ms | 100 (5 × 20) |
| `MAMBA-Frost-256` | keygen | 241.73 M | 116 ms | 8.66 | 116 ms | 100 (5 × 20) |
| `MAMBA-Frost-256` | enc | 257.78 M | 123 ms | 8.12 | 123 ms | 100 (5 × 20) |
| `MAMBA-Frost-256` | dec | 258.75 M | 124 ms | 8.09 | 124 ms | 100 (5 × 20) |
| `MAMBA-Frost-384` | keygen | 538.40 M | 259 ms | 3.87 | 258 ms | 100 (5 × 20) |
| `MAMBA-Frost-384` | enc | 593.01 M | 283 ms | 3.53 | 282 ms | 100 (5 × 20) |
| `MAMBA-Frost-384` | dec | 595.55 M | 286 ms | 3.5 | 285 ms | 100 (5 × 20) |
| `MAMBA-Frost-512` | keygen | 972.04 M | 467 ms | 2.14 | 469 ms | 100 (5 × 20) |
| `MAMBA-Frost-512` | enc | 990.48 M | 476 ms | 2.1 | 477 ms | 100 (5 × 20) |
| `MAMBA-Frost-512` | dec | 992.50 M | 477 ms | 2.1 | 474 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-128` | keygen | 38.45 M | 18.4 ms | 54.4 | 18.4 ms | 270 (5 × 54) |
| `MAMBA-Frost-CC-128` | enc | 43.00 M | 20.6 ms | 48.7 | 20.6 ms | 245 (5 × 49) |
| `MAMBA-Frost-CC-128` | dec | 43.36 M | 20.7 ms | 48.3 | 20.7 ms | 245 (5 × 49) |
| `MAMBA-Frost-CC-192` | keygen | 111.68 M | 53.4 ms | 18.7 | 53.5 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-192` | enc | 118.93 M | 56.8 ms | 17.6 | 56.8 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-192` | dec | 120.02 M | 57.3 ms | 17.4 | 57.4 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-256` | keygen | 241.47 M | 115 ms | 8.67 | 115 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-256` | enc | 255.32 M | 122 ms | 8.2 | 122 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-256` | dec | 258.07 M | 123 ms | 8.11 | 123 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-384` | keygen | 541.61 M | 260 ms | 3.84 | 259 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-384` | enc | 571.29 M | 274 ms | 3.64 | 275 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-384` | dec | 572.50 M | 275 ms | 3.64 | 274 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-512` | keygen | 998.62 M | 477 ms | 2.1 | 477 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-512` | enc | 972.28 M | 464 ms | 2.15 | 465 ms | 100 (5 × 20) |
| `MAMBA-Frost-CC-512` | dec | 973.29 M | 465 ms | 2.15 | 466 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `MAMBA-Frost-128` | keygen | 33973 | 1668 KiB | 2336 KiB |
| `MAMBA-Frost-128` | enc | 33973 | 2288 KiB | 2392 KiB |
| `MAMBA-Frost-128` | dec | 33973 | 2328 KiB | 2400 KiB |
| `MAMBA-Frost-192` | keygen | 34101 | 1736 KiB | 3400 KiB |
| `MAMBA-Frost-192` | enc | 34101 | 3368 KiB | 3452 KiB |
| `MAMBA-Frost-192` | dec | 34101 | 3384 KiB | 3456 KiB |
| `MAMBA-Frost-256` | keygen | 34101 | 1768 KiB | 5148 KiB |
| `MAMBA-Frost-256` | enc | 34101 | 5152 KiB | 5220 KiB |
| `MAMBA-Frost-256` | dec | 34101 | 5216 KiB | 5328 KiB |
| `MAMBA-Frost-384` | keygen | 34349 | 1796 KiB | 9264 KiB |
| `MAMBA-Frost-384` | enc | 34349 | 9412 KiB | 9516 KiB |
| `MAMBA-Frost-384` | dec | 34349 | 9576 KiB | 9652 KiB |
| `MAMBA-Frost-512` | keygen | 34285 | 1784 KiB | 15276 KiB |
| `MAMBA-Frost-512` | enc | 34285 | 2488 KiB | 15028 KiB |
| `MAMBA-Frost-512` | dec | 34285 | 2764 KiB | 14964 KiB |
| `MAMBA-Frost-CC-128` | keygen | 34109 | 1708 KiB | 2360 KiB |
| `MAMBA-Frost-CC-128` | enc | 34109 | 2300 KiB | 2388 KiB |
| `MAMBA-Frost-CC-128` | dec | 34109 | 2328 KiB | 2412 KiB |
| `MAMBA-Frost-CC-192` | keygen | 34237 | 1720 KiB | 3376 KiB |
| `MAMBA-Frost-CC-192` | enc | 34237 | 3352 KiB | 3424 KiB |
| `MAMBA-Frost-CC-192` | dec | 34237 | 3400 KiB | 3484 KiB |
| `MAMBA-Frost-CC-256` | keygen | 34237 | 1756 KiB | 5256 KiB |
| `MAMBA-Frost-CC-256` | enc | 34237 | 5176 KiB | 5264 KiB |
| `MAMBA-Frost-CC-256` | dec | 34237 | 5200 KiB | 5328 KiB |
| `MAMBA-Frost-CC-384` | keygen | 34677 | 1800 KiB | 9344 KiB |
| `MAMBA-Frost-CC-384` | enc | 34677 | 9392 KiB | 9480 KiB |
| `MAMBA-Frost-CC-384` | dec | 34677 | 9524 KiB | 9588 KiB |
| `MAMBA-Frost-CC-512` | keygen | 34677 | 1872 KiB | 15524 KiB |
| `MAMBA-Frost-CC-512` | enc | 34677 | 2400 KiB | 15172 KiB |
| `MAMBA-Frost-CC-512` | dec | 34677 | 2616 KiB | 15204 KiB |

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
| `MAMBA-Frost-128` | keygen | 2.2% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-128` | enc | 3.2% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-128` | dec | 3.8% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-192` | keygen | 1.3% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-192` | enc | 2.0% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-192` | dec | 2.4% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-256` | keygen | 1.3% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-256` | enc | 1.7% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-256` | dec | 2.0% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-384` | keygen | 0.9% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-384` | enc | 1.6% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-384` | dec | 1.9% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-512` | keygen | 0.9% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-512` | enc | 2.1% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-512` | dec | 2.4% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-CC-128` | keygen | 2.2% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-CC-128` | enc | 3.2% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-CC-128` | dec | 3.8% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-CC-192` | keygen | 1.3% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-CC-192` | enc | 2.0% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-CC-192` | dec | 2.4% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-CC-256` | keygen | 1.3% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-CC-256` | enc | 1.7% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-CC-256` | dec | 2.0% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-CC-384` | keygen | 1.3% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-CC-384` | enc | 1.4% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-CC-384` | dec | 1.5% | 0.0% | pseudoXOF 8 |
| `MAMBA-Frost-CC-512` | keygen | 1.6% | 0.0% | drng 1, pseudoXOF 4 |
| `MAMBA-Frost-CC-512` | enc | 1.5% | 0.0% | drng 1, pseudoXOF 7 |
| `MAMBA-Frost-CC-512` | dec | 1.5% | 0.0% | pseudoXOF 8 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `MAMBA-Frost-128` | KAT 日志（sha256 `8090bcff3acb2f59…`） | `kat/kem-20/MAMBA-Frost-128.log` |
| `MAMBA-Frost-128` | 解封装计时 | `records/kem-20/MAMBA-Frost-128__dec.json` |
| `MAMBA-Frost-128` | 封装计时 | `records/kem-20/MAMBA-Frost-128__enc.json` |
| `MAMBA-Frost-128` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-128__keygen.json` |
| `MAMBA-Frost-128` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-128__dec.json` |
| `MAMBA-Frost-128` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-128__enc.json` |
| `MAMBA-Frost-128` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-128__keygen.json` |
| `MAMBA-Frost-192` | KAT 日志（sha256 `b2f9fb067a588cd9…`） | `kat/kem-20/MAMBA-Frost-192.log` |
| `MAMBA-Frost-192` | 解封装计时 | `records/kem-20/MAMBA-Frost-192__dec.json` |
| `MAMBA-Frost-192` | 封装计时 | `records/kem-20/MAMBA-Frost-192__enc.json` |
| `MAMBA-Frost-192` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-192__keygen.json` |
| `MAMBA-Frost-192` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-192__dec.json` |
| `MAMBA-Frost-192` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-192__enc.json` |
| `MAMBA-Frost-192` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-192__keygen.json` |
| `MAMBA-Frost-256` | KAT 日志（sha256 `f390adac33d822c8…`） | `kat/kem-20/MAMBA-Frost-256.log` |
| `MAMBA-Frost-256` | 解封装计时 | `records/kem-20/MAMBA-Frost-256__dec.json` |
| `MAMBA-Frost-256` | 封装计时 | `records/kem-20/MAMBA-Frost-256__enc.json` |
| `MAMBA-Frost-256` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-256__keygen.json` |
| `MAMBA-Frost-256` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-256__dec.json` |
| `MAMBA-Frost-256` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-256__enc.json` |
| `MAMBA-Frost-256` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-256__keygen.json` |
| `MAMBA-Frost-384` | KAT 日志（sha256 `39a1ff58781834b2…`） | `kat/kem-20/MAMBA-Frost-384.log` |
| `MAMBA-Frost-384` | 解封装计时 | `records/kem-20/MAMBA-Frost-384__dec.json` |
| `MAMBA-Frost-384` | 封装计时 | `records/kem-20/MAMBA-Frost-384__enc.json` |
| `MAMBA-Frost-384` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-384__keygen.json` |
| `MAMBA-Frost-384` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-384__dec.json` |
| `MAMBA-Frost-384` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-384__enc.json` |
| `MAMBA-Frost-384` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-384__keygen.json` |
| `MAMBA-Frost-512` | KAT 日志（sha256 `8c24563da71c0fcf…`） | `kat/kem-20/MAMBA-Frost-512.log` |
| `MAMBA-Frost-512` | 解封装计时 | `records/kem-20/MAMBA-Frost-512__dec.json` |
| `MAMBA-Frost-512` | 封装计时 | `records/kem-20/MAMBA-Frost-512__enc.json` |
| `MAMBA-Frost-512` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-512__keygen.json` |
| `MAMBA-Frost-512` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-512__dec.json` |
| `MAMBA-Frost-512` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-512__enc.json` |
| `MAMBA-Frost-512` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-512__keygen.json` |
| `MAMBA-Frost-CC-128` | KAT 日志（sha256 `76270eca0e7383ee…`） | `kat/kem-20/MAMBA-Frost-CC-128.log` |
| `MAMBA-Frost-CC-128` | 解封装计时 | `records/kem-20/MAMBA-Frost-CC-128__dec.json` |
| `MAMBA-Frost-CC-128` | 封装计时 | `records/kem-20/MAMBA-Frost-CC-128__enc.json` |
| `MAMBA-Frost-CC-128` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-CC-128__keygen.json` |
| `MAMBA-Frost-CC-128` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-128__dec.json` |
| `MAMBA-Frost-CC-128` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-128__enc.json` |
| `MAMBA-Frost-CC-128` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-128__keygen.json` |
| `MAMBA-Frost-CC-192` | KAT 日志（sha256 `fb9fd18fb53a9e95…`） | `kat/kem-20/MAMBA-Frost-CC-192.log` |
| `MAMBA-Frost-CC-192` | 解封装计时 | `records/kem-20/MAMBA-Frost-CC-192__dec.json` |
| `MAMBA-Frost-CC-192` | 封装计时 | `records/kem-20/MAMBA-Frost-CC-192__enc.json` |
| `MAMBA-Frost-CC-192` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-CC-192__keygen.json` |
| `MAMBA-Frost-CC-192` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-192__dec.json` |
| `MAMBA-Frost-CC-192` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-192__enc.json` |
| `MAMBA-Frost-CC-192` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-192__keygen.json` |
| `MAMBA-Frost-CC-256` | KAT 日志（sha256 `e8028e5741692f04…`） | `kat/kem-20/MAMBA-Frost-CC-256.log` |
| `MAMBA-Frost-CC-256` | 解封装计时 | `records/kem-20/MAMBA-Frost-CC-256__dec.json` |
| `MAMBA-Frost-CC-256` | 封装计时 | `records/kem-20/MAMBA-Frost-CC-256__enc.json` |
| `MAMBA-Frost-CC-256` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-CC-256__keygen.json` |
| `MAMBA-Frost-CC-256` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-256__dec.json` |
| `MAMBA-Frost-CC-256` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-256__enc.json` |
| `MAMBA-Frost-CC-256` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-256__keygen.json` |
| `MAMBA-Frost-CC-384` | KAT 日志（sha256 `5536f26fe0a5df5e…`） | `kat/kem-20/MAMBA-Frost-CC-384.log` |
| `MAMBA-Frost-CC-384` | 解封装计时 | `records/kem-20/MAMBA-Frost-CC-384__dec.json` |
| `MAMBA-Frost-CC-384` | 封装计时 | `records/kem-20/MAMBA-Frost-CC-384__enc.json` |
| `MAMBA-Frost-CC-384` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-CC-384__keygen.json` |
| `MAMBA-Frost-CC-384` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-384__dec.json` |
| `MAMBA-Frost-CC-384` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-384__enc.json` |
| `MAMBA-Frost-CC-384` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-384__keygen.json` |
| `MAMBA-Frost-CC-512` | KAT 日志（sha256 `e35e49091c3beb5f…`） | `kat/kem-20/MAMBA-Frost-CC-512.log` |
| `MAMBA-Frost-CC-512` | 解封装计时 | `records/kem-20/MAMBA-Frost-CC-512__dec.json` |
| `MAMBA-Frost-CC-512` | 封装计时 | `records/kem-20/MAMBA-Frost-CC-512__enc.json` |
| `MAMBA-Frost-CC-512` | 密钥生成计时 | `records/kem-20/MAMBA-Frost-CC-512__keygen.json` |
| `MAMBA-Frost-CC-512` | 解封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-512__dec.json` |
| `MAMBA-Frost-CC-512` | 封装哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-512__enc.json` |
| `MAMBA-Frost-CC-512` | 密钥生成哈希剖析 | `profile/kem-20/MAMBA-Frost-CC-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
