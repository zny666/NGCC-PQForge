# kex-09 TriQ-KEX：x86-64 性能（系统 x86_1）

[English](<perf_x86_1-en.md>)

x86_1 性能 (`../performance/summary_x86_1.md`) › `kex-09` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560626335272960.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：TriQ-KEX
- 测量的实现版本：参考实现
- 参数集：`TriQ-KEX-128`, `TriQ-KEX-256`, `TriQ-KEX-384`, `TriQ-KEX-512`

## 2. 评估环境

| 项目 | 值 |
|---|---|
| 处理器 | 第 12 代 Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 时钟频率 | 最高 2.10 GHz，调频策略为 performance，关闭睿频，关闭 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 测量开始 / 结束时间（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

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
| `TriQ-KEX-128` | exchange | 60.66 M | 29 ms | 34.5 | 29 ms | 175 (5 × 35) |
| `TriQ-KEX-128` | init_a | 3.61 M | 1.73 ms | 579 | 1.73 ms | 175 (5 × 35) |
| `TriQ-KEX-128` | init_b | 3.62 M | 1.73 ms | 578 | 1.73 ms | 175 (5 × 35) |
| `TriQ-KEX-128` | pass1 | 10.80 M | 5.17 ms | 194 | 5.16 ms | 175 (5 × 35) |
| `TriQ-KEX-128` | pass2 | 25.42 M | 12.1 ms | 82.4 | 12.1 ms | 175 (5 × 35) |
| `TriQ-KEX-128` | derive_a | 15.99 M | 7.64 ms | 131 | 7.64 ms | 175 (5 × 35) |
| `TriQ-KEX-128` | derive_b | 1.17 M | 577 µs | 1.73e+03 | 562 µs | 175 (5 × 35) |
| `TriQ-KEX-256` | exchange | 343.23 M | 165 ms | 6.05 | 164 ms | 100 (5 × 20) |
| `TriQ-KEX-256` | init_a | 21.00 M | 10.2 ms | 98.5 | 10 ms | 100 (5 × 20) |
| `TriQ-KEX-256` | init_b | 21.00 M | 10 ms | 99.6 | 10 ms | 100 (5 × 20) |
| `TriQ-KEX-256` | pass1 | 62.90 M | 30.1 ms | 33.3 | 30.1 ms | 100 (5 × 20) |
| `TriQ-KEX-256` | pass2 | 146.90 M | 70.8 ms | 14.1 | 70.2 ms | 100 (5 × 20) |
| `TriQ-KEX-256` | derive_a | 87.77 M | 42.4 ms | 23.6 | 42 ms | 100 (5 × 20) |
| `TriQ-KEX-256` | derive_b | 3.64 M | 1.76 ms | 568 | 1.76 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | exchange | 934.75 M | 450 ms | 2.22 | 447 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | init_a | 56.52 M | 27 ms | 37 | 27 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | init_b | 56.52 M | 27 ms | 37 | 27 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | pass1 | 169.54 M | 81.6 ms | 12.3 | 81 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | pass2 | 396.78 M | 191 ms | 5.25 | 190 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | derive_a | 241.64 M | 116 ms | 8.64 | 116 ms | 100 (5 × 20) |
| `TriQ-KEX-384` | derive_b | 14.14 M | 6.94 ms | 144 | 6.92 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | exchange | 1.96 G | 943 ms | 1.06 | 945 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | init_a | 120.15 M | 57.6 ms | 17.4 | 57.4 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | init_b | 120.27 M | 57.5 ms | 17.4 | 57.4 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | pass1 | 359.70 M | 172 ms | 5.82 | 172 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | pass2 | 838.72 M | 403 ms | 2.48 | 401 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | derive_a | 502.09 M | 243 ms | 4.12 | 240 ms | 100 (5 × 20) |
| `TriQ-KEX-512` | derive_b | 22.91 M | 11.2 ms | 89.4 | 11.2 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `TriQ-KEX-128` | exchange | 47069 | 2080 KiB | 2188 KiB |
| `TriQ-KEX-128` | init_a | 47069 | 2056 KiB | 2176 KiB |
| `TriQ-KEX-128` | init_b | 47069 | 2068 KiB | 2148 KiB |
| `TriQ-KEX-128` | pass1 | 47069 | 2064 KiB | 2144 KiB |
| `TriQ-KEX-128` | pass2 | 47069 | 2056 KiB | 2184 KiB |
| `TriQ-KEX-128` | derive_a | 47069 | 2056 KiB | 2136 KiB |
| `TriQ-KEX-128` | derive_b | 47069 | 2052 KiB | 2132 KiB |
| `TriQ-KEX-256` | exchange | 50677 | 2660 KiB | 2792 KiB |
| `TriQ-KEX-256` | init_a | 50677 | 2684 KiB | 2800 KiB |
| `TriQ-KEX-256` | init_b | 50677 | 2712 KiB | 2804 KiB |
| `TriQ-KEX-256` | pass1 | 50677 | 2684 KiB | 2752 KiB |
| `TriQ-KEX-256` | pass2 | 50677 | 2588 KiB | 2716 KiB |
| `TriQ-KEX-256` | derive_a | 50677 | 2684 KiB | 2800 KiB |
| `TriQ-KEX-256` | derive_b | 50677 | 2708 KiB | 2776 KiB |
| `TriQ-KEX-384` | exchange | 59797 | 3432 KiB | 3592 KiB |
| `TriQ-KEX-384` | init_a | 59797 | 3440 KiB | 3600 KiB |
| `TriQ-KEX-384` | init_b | 59797 | 3424 KiB | 3580 KiB |
| `TriQ-KEX-384` | pass1 | 59797 | 3416 KiB | 3552 KiB |
| `TriQ-KEX-384` | pass2 | 59797 | 3440 KiB | 3604 KiB |
| `TriQ-KEX-384` | derive_a | 59797 | 3444 KiB | 3600 KiB |
| `TriQ-KEX-384` | derive_b | 59797 | 3428 KiB | 3520 KiB |
| `TriQ-KEX-512` | exchange | 67393 | 3008 KiB | 3140 KiB |
| `TriQ-KEX-512` | init_a | 67393 | 3028 KiB | 3220 KiB |
| `TriQ-KEX-512` | init_b | 67393 | 3008 KiB | 3200 KiB |
| `TriQ-KEX-512` | pass1 | 67393 | 3008 KiB | 3216 KiB |
| `TriQ-KEX-512` | pass2 | 67393 | 2992 KiB | 3224 KiB |
| `TriQ-KEX-512` | derive_a | 67393 | 2996 KiB | 3152 KiB |
| `TriQ-KEX-512` | derive_b | 67393 | 3020 KiB | 3236 KiB |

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
| `TriQ-KEX-128` | exchange | 7.0% | 0.1% | drng 14, pseudoXOF 74.8 |
| `TriQ-KEX-256` | exchange | 3.6% | 0.0% | drng 14, pseudoXOF 65.4, pseudohash 9 |
| `TriQ-KEX-384` | exchange | 4.4% | 0.0% | drng 14, pseudoXOF 70.7, pseudohash 9 |
| `TriQ-KEX-512` | exchange | 3.8% | 0.0% | drng 14, pseudoXOF 63, pseudohash 17 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `TriQ-KEX-128` | KAT 日志 (sha256 `5b85598ad4855dd5…`) | `kat/kex-09/TriQ-KEX-128.log` |
| `TriQ-KEX-128` | derive_a 计时 | `records/kex-09/TriQ-KEX-128__derive_a.json` |
| `TriQ-KEX-128` | derive_b 计时 | `records/kex-09/TriQ-KEX-128__derive_b.json` |
| `TriQ-KEX-128` | exchange 计时 | `records/kex-09/TriQ-KEX-128__exchange.json` |
| `TriQ-KEX-128` | init_a 计时 | `records/kex-09/TriQ-KEX-128__init_a.json` |
| `TriQ-KEX-128` | init_b 计时 | `records/kex-09/TriQ-KEX-128__init_b.json` |
| `TriQ-KEX-128` | pass1 计时 | `records/kex-09/TriQ-KEX-128__pass1.json` |
| `TriQ-KEX-128` | pass2 计时 | `records/kex-09/TriQ-KEX-128__pass2.json` |
| `TriQ-KEX-128` | exchange 哈希性能剖析 | `profile/kex-09/TriQ-KEX-128__exchange.json` |
| `TriQ-KEX-256` | KAT 日志 (sha256 `671cd82218afaac3…`) | `kat/kex-09/TriQ-KEX-256.log` |
| `TriQ-KEX-256` | derive_a 计时 | `records/kex-09/TriQ-KEX-256__derive_a.json` |
| `TriQ-KEX-256` | derive_b 计时 | `records/kex-09/TriQ-KEX-256__derive_b.json` |
| `TriQ-KEX-256` | exchange 计时 | `records/kex-09/TriQ-KEX-256__exchange.json` |
| `TriQ-KEX-256` | init_a 计时 | `records/kex-09/TriQ-KEX-256__init_a.json` |
| `TriQ-KEX-256` | init_b 计时 | `records/kex-09/TriQ-KEX-256__init_b.json` |
| `TriQ-KEX-256` | pass1 计时 | `records/kex-09/TriQ-KEX-256__pass1.json` |
| `TriQ-KEX-256` | pass2 计时 | `records/kex-09/TriQ-KEX-256__pass2.json` |
| `TriQ-KEX-256` | exchange 哈希性能剖析 | `profile/kex-09/TriQ-KEX-256__exchange.json` |
| `TriQ-KEX-384` | KAT 日志 (sha256 `6ec4d0ea4abfe2cc…`) | `kat/kex-09/TriQ-KEX-384.log` |
| `TriQ-KEX-384` | derive_a 计时 | `records/kex-09/TriQ-KEX-384__derive_a.json` |
| `TriQ-KEX-384` | derive_b 计时 | `records/kex-09/TriQ-KEX-384__derive_b.json` |
| `TriQ-KEX-384` | exchange 计时 | `records/kex-09/TriQ-KEX-384__exchange.json` |
| `TriQ-KEX-384` | init_a 计时 | `records/kex-09/TriQ-KEX-384__init_a.json` |
| `TriQ-KEX-384` | init_b 计时 | `records/kex-09/TriQ-KEX-384__init_b.json` |
| `TriQ-KEX-384` | pass1 计时 | `records/kex-09/TriQ-KEX-384__pass1.json` |
| `TriQ-KEX-384` | pass2 计时 | `records/kex-09/TriQ-KEX-384__pass2.json` |
| `TriQ-KEX-384` | exchange 哈希性能剖析 | `profile/kex-09/TriQ-KEX-384__exchange.json` |
| `TriQ-KEX-512` | KAT 日志 (sha256 `e61678802e93fa99…`) | `kat/kex-09/TriQ-KEX-512.log` |
| `TriQ-KEX-512` | derive_a 计时 | `records/kex-09/TriQ-KEX-512__derive_a.json` |
| `TriQ-KEX-512` | derive_b 计时 | `records/kex-09/TriQ-KEX-512__derive_b.json` |
| `TriQ-KEX-512` | exchange 计时 | `records/kex-09/TriQ-KEX-512__exchange.json` |
| `TriQ-KEX-512` | init_a 计时 | `records/kex-09/TriQ-KEX-512__init_a.json` |
| `TriQ-KEX-512` | init_b 计时 | `records/kex-09/TriQ-KEX-512__init_b.json` |
| `TriQ-KEX-512` | pass1 计时 | `records/kex-09/TriQ-KEX-512__pass1.json` |
| `TriQ-KEX-512` | pass2 计时 | `records/kex-09/TriQ-KEX-512__pass2.json` |
| `TriQ-KEX-512` | exchange 哈希性能剖析 | `profile/kex-09/TriQ-KEX-512__exchange.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
