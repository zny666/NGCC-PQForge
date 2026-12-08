# kex-05 Loom：AArch64 性能（系统 arm_1）

[English](<perf_arm_1-en.md>)

arm_1 性能 (`../performance/summary_arm_1.md`) › `kex-05` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560625773236224.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：Loom
- 测量的实现版本：参考实现
- 参数集：`LoomKEX-128`, `LoomKEX-256`, `LoomKEX-512`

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

计时前，每个库均使用提交的 KAT 向量完成核验（SHA-256 清单位于测试框架的 `kex-05/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `LoomKEX-128` | 按指南 | 通过 |
| `LoomKEX-256` | 按指南 | 通过 |
| `LoomKEX-512` | 按指南 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作次数/秒 | 试次中位耗时 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `LoomKEX-128` | exchange | 29.95 M | 11.1 ms | 90 | 11.1 ms | 195 (5 × 39) |
| `LoomKEX-128` | init_a | 8.15 M | 3.03 ms | 331 | 3.02 ms | 195 (5 × 39) |
| `LoomKEX-128` | init_b | 9.66 M | 3.59 ms | 279 | 3.58 ms | 195 (5 × 39) |
| `LoomKEX-128` | pass1 | 503.8 k | 187 µs | 5.35e+03 | 185 µs | 195 (5 × 39) |
| `LoomKEX-128` | pass2 | 566.8 k | 210 µs | 4.76e+03 | 207 µs | 195 (5 × 39) |
| `LoomKEX-128` | pass3 | 4.40 M | 1.63 ms | 612 | 1.63 ms | 195 (5 × 39) |
| `LoomKEX-128` | pass4 | 5.50 M | 2.04 ms | 490 | 2.04 ms | 195 (5 × 39) |
| `LoomKEX-128` | derive_a | 1.13 M | 420 µs | 2.38e+03 | 420 µs | 195 (5 × 39) |
| `LoomKEX-128` | derive_b | 6479 | 2.34 µs | 4.27e+05 | 2.34 µs | 195 (5 × 39) |
| `LoomKEX-256` | exchange | 37.19 M | 13.8 ms | 72.5 | 13.8 ms | 150 (5 × 30) |
| `LoomKEX-256` | init_a | 8.85 M | 3.28 ms | 304 | 3.28 ms | 150 (5 × 30) |
| `LoomKEX-256` | init_b | 9.57 M | 3.55 ms | 282 | 3.55 ms | 150 (5 × 30) |
| `LoomKEX-256` | pass1 | 698.1 k | 259 µs | 3.86e+03 | 257 µs | 150 (5 × 30) |
| `LoomKEX-256` | pass2 | 777.4 k | 288 µs | 3.47e+03 | 288 µs | 150 (5 × 30) |
| `LoomKEX-256` | pass3 | 7.12 M | 2.64 ms | 379 | 2.64 ms | 150 (5 × 30) |
| `LoomKEX-256` | pass4 | 8.59 M | 3.19 ms | 314 | 3.17 ms | 150 (5 × 30) |
| `LoomKEX-256` | derive_a | 1.57 M | 582 µs | 1.72e+03 | 581 µs | 150 (5 × 30) |
| `LoomKEX-256` | derive_b | 10.6 k | 3.94 µs | 2.54e+05 | 3.88 µs | 150 (5 × 30) |
| `LoomKEX-512` | exchange | 79.08 M | 29.3 ms | 34.1 | 29.3 ms | 110 (5 × 22) |
| `LoomKEX-512` | init_a | 18.31 M | 6.79 ms | 147 | 6.79 ms | 110 (5 × 22) |
| `LoomKEX-512` | init_b | 20.50 M | 7.6 ms | 131 | 7.61 ms | 110 (5 × 22) |
| `LoomKEX-512` | pass1 | 2.38 M | 881 µs | 1.13e+03 | 881 µs | 110 (5 × 22) |
| `LoomKEX-512` | pass2 | 2.88 M | 1.07 ms | 937 | 1.07 ms | 110 (5 × 22) |
| `LoomKEX-512` | pass3 | 14.77 M | 5.48 ms | 182 | 5.48 ms | 110 (5 × 22) |
| `LoomKEX-512` | pass4 | 17.32 M | 6.43 ms | 156 | 6.43 ms | 110 (5 × 22) |
| `LoomKEX-512` | derive_a | 2.89 M | 1.07 ms | 931 | 1.07 ms | 110 (5 × 22) |
| `LoomKEX-512` | derive_b | 21.6 k | 7.94 µs | 1.26e+05 | 7.95 µs | 110 (5 × 22) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `LoomKEX-128` | exchange | 103320 | 1672 KiB | 1740 KiB |
| `LoomKEX-128` | init_a | 103320 | 1672 KiB | 1740 KiB |
| `LoomKEX-128` | init_b | 103320 | 1672 KiB | 1740 KiB |
| `LoomKEX-128` | pass1 | 103320 | 3668 KiB | 3732 KiB |
| `LoomKEX-128` | pass2 | 103320 | 1672 KiB | 1740 KiB |
| `LoomKEX-128` | pass3 | 103320 | 1672 KiB | 1740 KiB |
| `LoomKEX-128` | pass4 | 103320 | 1672 KiB | 1740 KiB |
| `LoomKEX-128` | derive_a | 103320 | 1672 KiB | 1740 KiB |
| `LoomKEX-128` | derive_b | 103320 | 3652 KiB | 3716 KiB |
| `LoomKEX-256` | exchange | 107924 | 1816 KiB | 1884 KiB |
| `LoomKEX-256` | init_a | 107924 | 3716 KiB | 3780 KiB |
| `LoomKEX-256` | init_b | 107924 | 3832 KiB | 3896 KiB |
| `LoomKEX-256` | pass1 | 107924 | 1816 KiB | 1884 KiB |
| `LoomKEX-256` | pass2 | 107924 | 1816 KiB | 1884 KiB |
| `LoomKEX-256` | pass3 | 107924 | 3836 KiB | 3900 KiB |
| `LoomKEX-256` | pass4 | 107924 | 1816 KiB | 1884 KiB |
| `LoomKEX-256` | derive_a | 107924 | 3728 KiB | 3792 KiB |
| `LoomKEX-256` | derive_b | 107924 | 1816 KiB | 1884 KiB |
| `LoomKEX-512` | exchange | 112288 | 2148 KiB | 2224 KiB |
| `LoomKEX-512` | init_a | 112288 | 4036 KiB | 4100 KiB |
| `LoomKEX-512` | init_b | 112288 | 2148 KiB | 2224 KiB |
| `LoomKEX-512` | pass1 | 112288 | 4152 KiB | 4216 KiB |
| `LoomKEX-512` | pass2 | 112288 | 3968 KiB | 4032 KiB |
| `LoomKEX-512` | pass3 | 112288 | 4024 KiB | 4088 KiB |
| `LoomKEX-512` | pass4 | 112288 | 3920 KiB | 3984 KiB |
| `LoomKEX-512` | derive_a | 112288 | 3968 KiB | 4032 KiB |
| `LoomKEX-512` | derive_b | 112288 | 4132 KiB | 4196 KiB |

## 6. 传输与存储开销

带宽开销统计规范中的全部协议消息，并将每个必需公钥计入一次。公钥也属于传输字节；证书和传输层封装不计入。已发布的原始计时记录保持不变。

| 实例 | 交互轮数 | 消息（字节；原始 API） | 协议消息字节数 | 公钥 A / B | 带宽开销（字节） | 长期 sk（API 容量） | 共享秘密 |
|---|---|---|---|---|---|---|---|
| `LoomKEX-128` | 4 | 792 / 776 / 1235 / 1235 | 4038 | 1264 / 1264 | 6566 | 2288 | 16 |
| `LoomKEX-256` | 4 | 1352 / 1384 / 2485 / 2485 | 7706 | 1952 / 1952 | 11610 | 3680 | 32 |
| `LoomKEX-512` | 4 | 2952 / 3016 / 5101 / 5101 | 16170 | 3648 / 3648 | 23466 | 7104 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**仅使用 ICCS**：grep 搜索到的 AES/Keccak/OpenSSL 代码在构建后的库中不可达

每次操作中用于 ICCS 占位哈希函数和 ICCS DRNG 的时间占比（参考构建，在同一次测量中使用链接期包装函数采集）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `LoomKEX-128` | exchange | 3.2% | 70% | drng 808, pseudoXOF 84 |
| `LoomKEX-256` | exchange | 3.6% | 68% | drng 912, pseudoXOF 63 |
| `LoomKEX-512` | exchange | 6.1% | 66% | drng 1.77e+03, pseudoXOF 67 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `LoomKEX-128` | KAT 日志 (sha256 `ca6cdab8b040f619…`) | `kat/kex-05/LoomKEX-128.log` |
| `LoomKEX-128` | derive_a 计时 | `records/kex-05/LoomKEX-128__derive_a.json` |
| `LoomKEX-128` | derive_b 计时 | `records/kex-05/LoomKEX-128__derive_b.json` |
| `LoomKEX-128` | exchange 计时 | `records/kex-05/LoomKEX-128__exchange.json` |
| `LoomKEX-128` | init_a 计时 | `records/kex-05/LoomKEX-128__init_a.json` |
| `LoomKEX-128` | init_b 计时 | `records/kex-05/LoomKEX-128__init_b.json` |
| `LoomKEX-128` | pass1 计时 | `records/kex-05/LoomKEX-128__pass1.json` |
| `LoomKEX-128` | pass2 计时 | `records/kex-05/LoomKEX-128__pass2.json` |
| `LoomKEX-128` | pass3 计时 | `records/kex-05/LoomKEX-128__pass3.json` |
| `LoomKEX-128` | pass4 计时 | `records/kex-05/LoomKEX-128__pass4.json` |
| `LoomKEX-128` | exchange 哈希性能剖析 | `profile/kex-05/LoomKEX-128__exchange.json` |
| `LoomKEX-256` | KAT 日志 (sha256 `1fd101fa673ee4df…`) | `kat/kex-05/LoomKEX-256.log` |
| `LoomKEX-256` | derive_a 计时 | `records/kex-05/LoomKEX-256__derive_a.json` |
| `LoomKEX-256` | derive_b 计时 | `records/kex-05/LoomKEX-256__derive_b.json` |
| `LoomKEX-256` | exchange 计时 | `records/kex-05/LoomKEX-256__exchange.json` |
| `LoomKEX-256` | init_a 计时 | `records/kex-05/LoomKEX-256__init_a.json` |
| `LoomKEX-256` | init_b 计时 | `records/kex-05/LoomKEX-256__init_b.json` |
| `LoomKEX-256` | pass1 计时 | `records/kex-05/LoomKEX-256__pass1.json` |
| `LoomKEX-256` | pass2 计时 | `records/kex-05/LoomKEX-256__pass2.json` |
| `LoomKEX-256` | pass3 计时 | `records/kex-05/LoomKEX-256__pass3.json` |
| `LoomKEX-256` | pass4 计时 | `records/kex-05/LoomKEX-256__pass4.json` |
| `LoomKEX-256` | exchange 哈希性能剖析 | `profile/kex-05/LoomKEX-256__exchange.json` |
| `LoomKEX-512` | KAT 日志 (sha256 `4222b89ae0c2d697…`) | `kat/kex-05/LoomKEX-512.log` |
| `LoomKEX-512` | derive_a 计时 | `records/kex-05/LoomKEX-512__derive_a.json` |
| `LoomKEX-512` | derive_b 计时 | `records/kex-05/LoomKEX-512__derive_b.json` |
| `LoomKEX-512` | exchange 计时 | `records/kex-05/LoomKEX-512__exchange.json` |
| `LoomKEX-512` | init_a 计时 | `records/kex-05/LoomKEX-512__init_a.json` |
| `LoomKEX-512` | init_b 计时 | `records/kex-05/LoomKEX-512__init_b.json` |
| `LoomKEX-512` | pass1 计时 | `records/kex-05/LoomKEX-512__pass1.json` |
| `LoomKEX-512` | pass2 计时 | `records/kex-05/LoomKEX-512__pass2.json` |
| `LoomKEX-512` | pass3 计时 | `records/kex-05/LoomKEX-512__pass3.json` |
| `LoomKEX-512` | pass4 计时 | `records/kex-05/LoomKEX-512__pass4.json` |
| `LoomKEX-512` | exchange 哈希性能剖析 | `profile/kex-05/LoomKEX-512__exchange.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
