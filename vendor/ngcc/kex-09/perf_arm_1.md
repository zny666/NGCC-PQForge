# kex-09 TriQ-KEX：AArch64 性能（系统 arm_1）

[English](<perf_arm_1-en.md>)

arm_1 性能 (`../performance/summary_arm_1.md`) › `kex-09` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560626335272960.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：TriQ-KEX
- 测量的实现版本：参考实现
- 参数集：`TriQ-KEX-128`, `TriQ-KEX-256`, `TriQ-KEX-384`, `TriQ-KEX-512`

## 2. 评估环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 时钟频率 | 固定为 2.71 GHz（调频策略为 performance，最低频率 = 最高频率），关闭加速，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 测量开始 / 结束时间（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，每个库均使用提交的 KAT 向量完成核验（SHA-256 清单位于测试框架的 `kex-09/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `TriQ-KEX-128` | 按指南 | 通过 |
| `TriQ-KEX-256` | 按指南 | 通过 |
| `TriQ-KEX-384` | 按指南 | 通过 |
| `TriQ-KEX-512` | 按指南 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作次数/秒 | 试次中位耗时 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `TriQ-KEX-128` | exchange | 37.66 M | 14 ms | 71.5 | 14 ms | 230 (5 × 46) |
| `TriQ-KEX-128` | init_a | 2.23 M | 827 µs | 1.21e+03 | 826 µs | 230 (5 × 46) |
| `TriQ-KEX-128` | init_b | 2.23 M | 826 µs | 1.21e+03 | 826 µs | 230 (5 × 46) |
| `TriQ-KEX-128` | pass1 | 6.60 M | 2.45 ms | 409 | 2.45 ms | 230 (5 × 46) |
| `TriQ-KEX-128` | pass2 | 15.46 M | 5.74 ms | 174 | 5.74 ms | 230 (5 × 46) |
| `TriQ-KEX-128` | derive_a | 10.06 M | 3.73 ms | 268 | 3.73 ms | 230 (5 × 46) |
| `TriQ-KEX-128` | derive_b | 1.11 M | 412 µs | 2.43e+03 | 412 µs | 230 (5 × 46) |
| `TriQ-KEX-256` | exchange | 217.58 M | 80.7 ms | 12.4 | 80.7 ms | 100 (5 × 20) |
| `TriQ-KEX-256` | init_a | 13.26 M | 4.92 ms | 203 | 4.92 ms | 100 (5 × 20) |
| `TriQ-KEX-256` | init_b | 13.25 M | 4.92 ms | 203 | 4.92 ms | 100 (5 × 20) |
| `TriQ-KEX-256` | pass1 | 39.63 M | 14.7 ms | 68 | 14.7 ms | 100 (5 × 20) |
| `TriQ-KEX-256` | pass2 | 92.24 M | 34.2 ms | 29.2 | 34.2 ms | 100 (5 × 20) |
| `TriQ-KEX-256` | derive_a | 55.80 M | 20.7 ms | 48.3 | 20.7 ms | 100 (5 × 20) |
| `TriQ-KEX-256` | derive_b | 3.39 M | 1.26 ms | 795 | 1.26 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | exchange | 602.41 M | 223 ms | 4.47 | 223 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | init_a | 36.09 M | 13.4 ms | 74.7 | 13.4 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | init_b | 36.09 M | 13.4 ms | 74.7 | 13.4 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | pass1 | 108.08 M | 40.1 ms | 24.9 | 40.1 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | pass2 | 252.06 M | 93.5 ms | 10.7 | 93.5 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | derive_a | 156.81 M | 58.2 ms | 17.2 | 58.1 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | derive_b | 13.13 M | 4.89 ms | 205 | 4.87 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | exchange | 1.28 G | 475 ms | 2.11 | 474 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | init_a | 77.98 M | 28.9 ms | 34.6 | 28.9 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | init_b | 78.04 M | 29 ms | 34.5 | 29 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | pass1 | 232.89 M | 86.4 ms | 11.6 | 86.4 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | pass2 | 540.80 M | 201 ms | 4.98 | 201 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | derive_a | 327.84 M | 122 ms | 8.22 | 122 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | derive_b | 21.19 M | 7.86 ms | 127 | 7.86 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `TriQ-KEX-128` | exchange | 44624 | 3836 KiB | 3900 KiB |
| `TriQ-KEX-128` | init_a | 44624 | 1796 KiB | 1876 KiB |
| `TriQ-KEX-128` | init_b | 44624 | 1796 KiB | 1876 KiB |
| `TriQ-KEX-128` | pass1 | 44624 | 3612 KiB | 3676 KiB |
| `TriQ-KEX-128` | pass2 | 44624 | 3728 KiB | 3792 KiB |
| `TriQ-KEX-128` | derive_a | 44624 | 3644 KiB | 3708 KiB |
| `TriQ-KEX-128` | derive_b | 44624 | 1796 KiB | 1876 KiB |
| `TriQ-KEX-256` | exchange | 47836 | 4476 KiB | 4540 KiB |
| `TriQ-KEX-256` | init_a | 47836 | 4380 KiB | 4444 KiB |
| `TriQ-KEX-256` | init_b | 47836 | 4356 KiB | 4420 KiB |
| `TriQ-KEX-256` | pass1 | 47836 | 4492 KiB | 4556 KiB |
| `TriQ-KEX-256` | pass2 | 47836 | 4280 KiB | 4344 KiB |
| `TriQ-KEX-256` | derive_a | 47836 | 4440 KiB | 4504 KiB |
| `TriQ-KEX-256` | derive_b | 47836 | 3788 KiB | 3852 KiB |
| `TriQ-KEX-384` | exchange | 58368 | 5132 KiB | 5196 KiB |
| `TriQ-KEX-384` | init_a | 58368 | 4476 KiB | 5584 KiB |
| `TriQ-KEX-384` | init_b | 58368 | 4848 KiB | 4912 KiB |
| `TriQ-KEX-384` | pass1 | 58368 | 5000 KiB | 5568 KiB |
| `TriQ-KEX-384` | pass2 | 58368 | 5328 KiB | 5392 KiB |
| `TriQ-KEX-384` | derive_a | 58368 | 5152 KiB | 5644 KiB |
| `TriQ-KEX-384` | derive_b | 58368 | 5384 KiB | 5636 KiB |
| `TriQ-KEX-512` | exchange | 64824 | 6284 KiB | 6348 KiB |
| `TriQ-KEX-512` | init_a | 64824 | 6320 KiB | 6384 KiB |
| `TriQ-KEX-512` | init_b | 64824 | 5960 KiB | 6024 KiB |
| `TriQ-KEX-512` | pass1 | 64824 | 5304 KiB | 5368 KiB |
| `TriQ-KEX-512` | pass2 | 64824 | 6064 KiB | 6128 KiB |
| `TriQ-KEX-512` | derive_a | 64824 | 5524 KiB | 5588 KiB |
| `TriQ-KEX-512` | derive_b | 64824 | 6012 KiB | 6076 KiB |

## 6. 传输与存储开销

带宽开销统计规范中的全部协议消息，并将每个必需公钥计入一次。公钥也属于传输字节；证书和传输层封装不计入。已发布的原始计时记录保持不变。

| 实例 | 交互轮数 | 消息（字节；原始 API） | 协议消息字节数 | 公钥 A / B | 带宽开销（字节） | 长期 sk（API 容量） | 共享秘密 |
|---|---|---|---|---|---|---|---|
| `TriQ-KEX-128` | 2 | 6148 / 8180 | 14328 | 2054 / 2054 | 18436 | 2134 | 16 |
| `TriQ-KEX-256` | 2 | 18808 / 24952 | 43760 | 6328 / 6328 | 56416 | 6488 | 32 |
| `TriQ-KEX-384` | 2 | 36598 / 48678 | 85276 | 12255 / 12255 | 109786 | 12495 | 48 |
| `TriQ-KEX-512` | 2 | 59096 / 78648 | 137744 | 19768 / 19768 | 177280 | 20088 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**仅使用 ICCS**

每次操作中用于 ICCS 占位哈希函数和 ICCS DRNG 的时间占比（参考构建，在同一次测量中使用链接期包装函数采集）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `TriQ-KEX-128` | exchange | 11% | 0.2% | drng 14, pseudoXOF 74.6 |
| `TriQ-KEX-256` | exchange | 5.3% | 0.0% | drng 14, pseudoXOF 65.9, pseudohash 9 |
| `TriQ-KEX-384` | exchange | 6.3% | 0.0% | drng 14, pseudoXOF 70.7, pseudohash 9 |
| `TriQ-KEX-512` | exchange | 5.6% | 0.0% | drng 14, pseudoXOF 63, pseudohash 17 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `TriQ-KEX-128` | KAT 日志 (sha256 `b53a7b6ac1262b30…`) | `kat/kex-09/TriQ-KEX-128.log` |
| `TriQ-KEX-128` | derive_a 计时 | `records/kex-09/TriQ-KEX-128__derive_a.json` |
| `TriQ-KEX-128` | derive_b 计时 | `records/kex-09/TriQ-KEX-128__derive_b.json` |
| `TriQ-KEX-128` | exchange 计时 | `records/kex-09/TriQ-KEX-128__exchange.json` |
| `TriQ-KEX-128` | init_a 计时 | `records/kex-09/TriQ-KEX-128__init_a.json` |
| `TriQ-KEX-128` | init_b 计时 | `records/kex-09/TriQ-KEX-128__init_b.json` |
| `TriQ-KEX-128` | pass1 计时 | `records/kex-09/TriQ-KEX-128__pass1.json` |
| `TriQ-KEX-128` | pass2 计时 | `records/kex-09/TriQ-KEX-128__pass2.json` |
| `TriQ-KEX-128` | exchange 哈希性能剖析 | `profile/kex-09/TriQ-KEX-128__exchange.json` |
| `TriQ-KEX-256` | KAT 日志 (sha256 `ff3859812595cf76…`) | `kat/kex-09/TriQ-KEX-256.log` |
| `TriQ-KEX-256` | derive_a 计时 | `records/kex-09/TriQ-KEX-256__derive_a.json` |
| `TriQ-KEX-256` | derive_b 计时 | `records/kex-09/TriQ-KEX-256__derive_b.json` |
| `TriQ-KEX-256` | exchange 计时 | `records/kex-09/TriQ-KEX-256__exchange.json` |
| `TriQ-KEX-256` | init_a 计时 | `records/kex-09/TriQ-KEX-256__init_a.json` |
| `TriQ-KEX-256` | init_b 计时 | `records/kex-09/TriQ-KEX-256__init_b.json` |
| `TriQ-KEX-256` | pass1 计时 | `records/kex-09/TriQ-KEX-256__pass1.json` |
| `TriQ-KEX-256` | pass2 计时 | `records/kex-09/TriQ-KEX-256__pass2.json` |
| `TriQ-KEX-256` | exchange 哈希性能剖析 | `profile/kex-09/TriQ-KEX-256__exchange.json` |
| `TriQ-KEX-384` | KAT 日志 (sha256 `bb396809c1d4bb7c…`) | `kat/kex-09/TriQ-KEX-384.log` |
| `TriQ-KEX-384` | derive_a 计时 | `records/kex-09/TriQ-KEX-384__derive_a.json` |
| `TriQ-KEX-384` | derive_b 计时 | `records/kex-09/TriQ-KEX-384__derive_b.json` |
| `TriQ-KEX-384` | exchange 计时 | `records/kex-09/TriQ-KEX-384__exchange.json` |
| `TriQ-KEX-384` | init_a 计时 | `records/kex-09/TriQ-KEX-384__init_a.json` |
| `TriQ-KEX-384` | init_b 计时 | `records/kex-09/TriQ-KEX-384__init_b.json` |
| `TriQ-KEX-384` | pass1 计时 | `records/kex-09/TriQ-KEX-384__pass1.json` |
| `TriQ-KEX-384` | pass2 计时 | `records/kex-09/TriQ-KEX-384__pass2.json` |
| `TriQ-KEX-384` | exchange 哈希性能剖析 | `profile/kex-09/TriQ-KEX-384__exchange.json` |
| `TriQ-KEX-512` | KAT 日志 (sha256 `2b6807a92bffa604…`) | `kat/kex-09/TriQ-KEX-512.log` |
| `TriQ-KEX-512` | derive_a 计时 | `records/kex-09/TriQ-KEX-512__derive_a.json` |
| `TriQ-KEX-512` | derive_b 计时 | `records/kex-09/TriQ-KEX-512__derive_b.json` |
| `TriQ-KEX-512` | exchange 计时 | `records/kex-09/TriQ-KEX-512__exchange.json` |
| `TriQ-KEX-512` | init_a 计时 | `records/kex-09/TriQ-KEX-512__init_a.json` |
| `TriQ-KEX-512` | init_b 计时 | `records/kex-09/TriQ-KEX-512__init_b.json` |
| `TriQ-KEX-512` | pass1 计时 | `records/kex-09/TriQ-KEX-512__pass1.json` |
| `TriQ-KEX-512` | pass2 计时 | `records/kex-09/TriQ-KEX-512__pass2.json` |
| `TriQ-KEX-512` | exchange 哈希性能剖析 | `profile/kex-09/TriQ-KEX-512__exchange.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
