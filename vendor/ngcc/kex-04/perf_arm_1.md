# kex-04 DKEX (Ding Key Exchange)：AArch64 性能（系统 arm_1）

[English](<perf_arm_1-en.md>)

arm_1 性能 (`../performance/summary_arm_1.md`) › `kex-04` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560625651601408.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：DKEX (Ding Key Exchange)
- 测量的实现版本：参考实现
- 参数集：`DKEX-128`, `DKEX-256`, `DKEX-512`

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

计时前，每个库均使用提交的 KAT 向量完成核验（SHA-256 清单位于测试框架的 `kex-04/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `DKEX-128` | 按指南 | 通过 |
| `DKEX-256` | 按指南 | 通过 |
| `DKEX-512` | 按指南 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作次数/秒 | 试次中位耗时 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `DKEX-128` | exchange | 3.17 M | 1.18 ms | 849 | 1.18 ms | 3040 (5 × 608) |
| `DKEX-128` | init_a | 215.5 k | 79.9 µs | 1.25e+04 | 80 µs | 3040 (5 × 608) |
| `DKEX-128` | init_b | 216.1 k | 80.1 µs | 1.25e+04 | 80 µs | 3040 (5 × 608) |
| `DKEX-128` | pass1 | 173.4 k | 64.3 µs | 1.56e+04 | 64.1 µs | 3040 (5 × 608) |
| `DKEX-128` | pass2 | 1.13 M | 420 µs | 2.38e+03 | 419 µs | 3040 (5 × 608) |
| `DKEX-128` | pass3 | 1.20 M | 447 µs | 2.24e+03 | 447 µs | 3040 (5 × 608) |
| `DKEX-128` | derive_a | 2854 | 1.01 µs | 9.91e+05 | 1.01 µs | 3040 (5 × 608) |
| `DKEX-128` | derive_b | 234.6 k | 87 µs | 1.15e+04 | 87 µs | 3040 (5 × 608) |
| `DKEX-256` | exchange | 7.27 M | 2.7 ms | 371 | 2.7 ms | 1015 (5 × 203) |
| `DKEX-256` | init_a | 600.4 k | 223 µs | 4.49e+03 | 223 µs | 1015 (5 × 203) |
| `DKEX-256` | init_b | 599.8 k | 223 µs | 4.49e+03 | 223 µs | 1015 (5 × 203) |
| `DKEX-256` | pass1 | 532.4 k | 197 µs | 5.06e+03 | 197 µs | 1015 (5 × 203) |
| `DKEX-256` | pass2 | 2.40 M | 892 µs | 1.12e+03 | 891 µs | 1015 (5 × 203) |
| `DKEX-256` | pass3 | 2.51 M | 930 µs | 1.07e+03 | 930 µs | 1015 (5 × 203) |
| `DKEX-256` | derive_a | 2856 | 1.01 µs | 9.92e+05 | 1.01 µs | 1015 (5 × 203) |
| `DKEX-256` | derive_b | 625.3 k | 232 µs | 4.31e+03 | 232 µs | 1015 (5 × 203) |
| `DKEX-512` | exchange | 10.57 M | 3.92 ms | 255 | 3.92 ms | 840 (5 × 168) |
| `DKEX-512` | init_a | 600.9 k | 223 µs | 4.49e+03 | 223 µs | 840 (5 × 168) |
| `DKEX-512` | init_b | 600.4 k | 223 µs | 4.49e+03 | 223 µs | 840 (5 × 168) |
| `DKEX-512` | pass1 | 1.86 M | 691 µs | 1.45e+03 | 691 µs | 840 (5 × 168) |
| `DKEX-512` | pass2 | 4.09 M | 1.52 ms | 659 | 1.52 ms | 840 (5 × 168) |
| `DKEX-512` | pass3 | 2.77 M | 1.03 ms | 972 | 1.03 ms | 840 (5 × 168) |
| `DKEX-512` | derive_a | 8226 | 3.02 µs | 3.31e+05 | 3.02 µs | 840 (5 × 168) |
| `DKEX-512` | derive_b | 630.8 k | 234 µs | 4.27e+03 | 234 µs | 840 (5 × 168) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `DKEX-128` | exchange | 51892 | 3620 KiB | 3684 KiB |
| `DKEX-128` | init_a | 51892 | 1604 KiB | 1668 KiB |
| `DKEX-128` | init_b | 51892 | 1604 KiB | 1668 KiB |
| `DKEX-128` | pass1 | 51892 | 1604 KiB | 1668 KiB |
| `DKEX-128` | pass2 | 51892 | 3544 KiB | 3608 KiB |
| `DKEX-128` | pass3 | 51892 | 1604 KiB | 1668 KiB |
| `DKEX-128` | derive_a | 51892 | 3620 KiB | 3684 KiB |
| `DKEX-128` | derive_b | 51892 | 1604 KiB | 1668 KiB |
| `DKEX-256` | exchange | 52748 | 1780 KiB | 1844 KiB |
| `DKEX-256` | init_a | 52748 | 1780 KiB | 1844 KiB |
| `DKEX-256` | init_b | 52748 | 1776 KiB | 1840 KiB |
| `DKEX-256` | pass1 | 52748 | 1780 KiB | 1844 KiB |
| `DKEX-256` | pass2 | 52748 | 1776 KiB | 1840 KiB |
| `DKEX-256` | pass3 | 52748 | 3692 KiB | 3756 KiB |
| `DKEX-256` | derive_a | 52748 | 1780 KiB | 1844 KiB |
| `DKEX-256` | derive_b | 52748 | 1780 KiB | 1844 KiB |
| `DKEX-512` | exchange | 53740 | 3864 KiB | 3928 KiB |
| `DKEX-512` | init_a | 53740 | 3616 KiB | 3680 KiB |
| `DKEX-512` | init_b | 53740 | 1836 KiB | 1912 KiB |
| `DKEX-512` | pass1 | 53740 | 1840 KiB | 1916 KiB |
| `DKEX-512` | pass2 | 53740 | 1840 KiB | 1916 KiB |
| `DKEX-512` | pass3 | 53740 | 3712 KiB | 3776 KiB |
| `DKEX-512` | derive_a | 53740 | 1840 KiB | 1916 KiB |
| `DKEX-512` | derive_b | 53740 | 3716 KiB | 3780 KiB |

## 6. 传输与存储开销

带宽开销统计规范中的全部协议消息，并将每个必需公钥计入一次。公钥也属于传输字节；证书和传输层封装不计入。已发布的原始计时记录保持不变。

| 实例 | 交互轮数 | 消息（字节；原始 API） | 协议消息字节数 | 公钥 A / B | 带宽开销（字节） | 长期 sk（API 容量） | 共享秘密 |
|---|---|---|---|---|---|---|---|
| `DKEX-128` | 3 | 800 / 3188 / 2420 | 6408 | 1312 / 1312 | 9032 | 2560 | 32 |
| `DKEX-256` | 3 | 1568 / 6195 / 4627 | 12390 | 2592 / 2592 | 17574 | 4896 | 32 |
| `DKEX-512` | 3 | 3392 / 7699 / 4627 | 15718 | 2592 / 2592 | 20902 | 4896 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**混合使用**：KEX 核心通过 ICCS 调用；内嵌 ML-DSA 使用自带的 SHAKE

每次操作中用于 ICCS 占位哈希函数和 ICCS DRNG 的时间占比（参考构建，在同一次测量中使用链接期包装函数采集）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `DKEX-128` | exchange | 14% | 0.6% | drng 4, pseudoXOF 1, sm3hash 186 |
| `DKEX-256` | exchange | 16% | 0.3% | drng 4, pseudoXOF 1, sm3hash 585 |
| `DKEX-512` | exchange | 40% | 0.2% | drng 4, pseudoXOF 5, sm3hash 1.23e+03 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `DKEX-128` | KAT 日志 (sha256 `6de87a5477330449…`) | `kat/kex-04/DKEX-128.log` |
| `DKEX-128` | derive_a 计时 | `records/kex-04/DKEX-128__derive_a.json` |
| `DKEX-128` | derive_b 计时 | `records/kex-04/DKEX-128__derive_b.json` |
| `DKEX-128` | exchange 计时 | `records/kex-04/DKEX-128__exchange.json` |
| `DKEX-128` | init_a 计时 | `records/kex-04/DKEX-128__init_a.json` |
| `DKEX-128` | init_b 计时 | `records/kex-04/DKEX-128__init_b.json` |
| `DKEX-128` | pass1 计时 | `records/kex-04/DKEX-128__pass1.json` |
| `DKEX-128` | pass2 计时 | `records/kex-04/DKEX-128__pass2.json` |
| `DKEX-128` | pass3 计时 | `records/kex-04/DKEX-128__pass3.json` |
| `DKEX-128` | exchange 哈希性能剖析 | `profile/kex-04/DKEX-128__exchange.json` |
| `DKEX-256` | KAT 日志 (sha256 `46c525733f5ec01c…`) | `kat/kex-04/DKEX-256.log` |
| `DKEX-256` | derive_a 计时 | `records/kex-04/DKEX-256__derive_a.json` |
| `DKEX-256` | derive_b 计时 | `records/kex-04/DKEX-256__derive_b.json` |
| `DKEX-256` | exchange 计时 | `records/kex-04/DKEX-256__exchange.json` |
| `DKEX-256` | init_a 计时 | `records/kex-04/DKEX-256__init_a.json` |
| `DKEX-256` | init_b 计时 | `records/kex-04/DKEX-256__init_b.json` |
| `DKEX-256` | pass1 计时 | `records/kex-04/DKEX-256__pass1.json` |
| `DKEX-256` | pass2 计时 | `records/kex-04/DKEX-256__pass2.json` |
| `DKEX-256` | pass3 计时 | `records/kex-04/DKEX-256__pass3.json` |
| `DKEX-256` | exchange 哈希性能剖析 | `profile/kex-04/DKEX-256__exchange.json` |
| `DKEX-512` | KAT 日志 (sha256 `b1fcb3f7d7440d71…`) | `kat/kex-04/DKEX-512.log` |
| `DKEX-512` | derive_a 计时 | `records/kex-04/DKEX-512__derive_a.json` |
| `DKEX-512` | derive_b 计时 | `records/kex-04/DKEX-512__derive_b.json` |
| `DKEX-512` | exchange 计时 | `records/kex-04/DKEX-512__exchange.json` |
| `DKEX-512` | init_a 计时 | `records/kex-04/DKEX-512__init_a.json` |
| `DKEX-512` | init_b 计时 | `records/kex-04/DKEX-512__init_b.json` |
| `DKEX-512` | pass1 计时 | `records/kex-04/DKEX-512__pass1.json` |
| `DKEX-512` | pass2 计时 | `records/kex-04/DKEX-512__pass2.json` |
| `DKEX-512` | pass3 计时 | `records/kex-04/DKEX-512__pass3.json` |
| `DKEX-512` | exchange 哈希性能剖析 | `profile/kex-04/DKEX-512__exchange.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
