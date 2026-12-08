# kex-05 Loom：x86-64 性能（系统 x86_1）

[English](<perf_x86_1-en.md>)

x86_1 性能 (`../performance/summary_x86_1.md`) › `kex-05` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560625773236224.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：Loom
- 测量的实现版本：参考实现
- 参数集：`LoomKEX-128`, `LoomKEX-256`, `LoomKEX-512`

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

计时前，每个库均使用提交的 KAT 向量完成核验（SHA-256 清单位于测试框架的 `kex-05/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `LoomKEX-128` | 按指南 | 通过 |
| `LoomKEX-256` | 按指南 | 通过 |
| `LoomKEX-512` | 按指南 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作次数/秒 | 试次中位耗时 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `LoomKEX-128` | exchange | 30.90 M | 14.8 ms | 67.8 | 14.8 ms | 230 (5 × 46) |
| `LoomKEX-128` | init_a | 8.60 M | 4.11 ms | 243 | 4.11 ms | 230 (5 × 46) |
| `LoomKEX-128` | init_b | 9.51 M | 4.54 ms | 220 | 4.54 ms | 230 (5 × 46) |
| `LoomKEX-128` | pass1 | 549.6 k | 262 µs | 3.81e+03 | 262 µs | 230 (5 × 46) |
| `LoomKEX-128` | pass2 | 621.9 k | 297 µs | 3.37e+03 | 297 µs | 230 (5 × 46) |
| `LoomKEX-128` | pass3 | 4.63 M | 2.21 ms | 452 | 2.21 ms | 230 (5 × 46) |
| `LoomKEX-128` | pass4 | 5.79 M | 2.76 ms | 362 | 2.76 ms | 230 (5 × 46) |
| `LoomKEX-128` | derive_a | 1.21 M | 576 µs | 1.74e+03 | 576 µs | 230 (5 × 46) |
| `LoomKEX-128` | derive_b | 4246 | 1.86 µs | 5.39e+05 | 1.84 µs | 230 (5 × 46) |
| `LoomKEX-256` | exchange | 38.83 M | 18.5 ms | 53.9 | 18.5 ms | 175 (5 × 35) |
| `LoomKEX-256` | init_a | 8.81 M | 4.21 ms | 238 | 4.21 ms | 175 (5 × 35) |
| `LoomKEX-256` | init_b | 10.35 M | 4.94 ms | 202 | 4.94 ms | 175 (5 × 35) |
| `LoomKEX-256` | pass1 | 764.7 k | 365 µs | 2.74e+03 | 365 µs | 175 (5 × 35) |
| `LoomKEX-256` | pass2 | 881.8 k | 421 µs | 2.38e+03 | 421 µs | 175 (5 × 35) |
| `LoomKEX-256` | pass3 | 7.42 M | 3.55 ms | 282 | 3.54 ms | 175 (5 × 35) |
| `LoomKEX-256` | pass4 | 8.93 M | 4.26 ms | 234 | 4.26 ms | 175 (5 × 35) |
| `LoomKEX-256` | derive_a | 1.67 M | 795 µs | 1.26e+03 | 795 µs | 175 (5 × 35) |
| `LoomKEX-256` | derive_b | 6333 | 2.85 µs | 3.51e+05 | 2.85 µs | 175 (5 × 35) |
| `LoomKEX-512` | exchange | 81.64 M | 39 ms | 25.6 | 39 ms | 125 (5 × 25) |
| `LoomKEX-512` | init_a | 19.24 M | 9.19 ms | 109 | 9.19 ms | 125 (5 × 25) |
| `LoomKEX-512` | init_b | 20.27 M | 9.69 ms | 103 | 9.69 ms | 125 (5 × 25) |
| `LoomKEX-512` | pass1 | 2.53 M | 1.22 ms | 819 | 1.22 ms | 125 (5 × 25) |
| `LoomKEX-512` | pass2 | 3.09 M | 1.48 ms | 677 | 1.48 ms | 125 (5 × 25) |
| `LoomKEX-512` | pass3 | 15.28 M | 7.31 ms | 137 | 7.31 ms | 125 (5 × 25) |
| `LoomKEX-512` | pass4 | 18.04 M | 8.64 ms | 116 | 8.63 ms | 125 (5 × 25) |
| `LoomKEX-512` | derive_a | 3.15 M | 1.5 ms | 665 | 1.5 ms | 125 (5 × 25) |
| `LoomKEX-512` | derive_b | 11.6 k | 5.43 µs | 1.84e+05 | 5.43 µs | 125 (5 × 25) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `LoomKEX-128` | exchange | 108105 | 1944 KiB | 2044 KiB |
| `LoomKEX-128` | init_a | 108105 | 1936 KiB | 2052 KiB |
| `LoomKEX-128` | init_b | 108105 | 1948 KiB | 2056 KiB |
| `LoomKEX-128` | pass1 | 108105 | 1968 KiB | 2060 KiB |
| `LoomKEX-128` | pass2 | 108105 | 1964 KiB | 2036 KiB |
| `LoomKEX-128` | pass3 | 108105 | 1964 KiB | 2036 KiB |
| `LoomKEX-128` | pass4 | 108105 | 1960 KiB | 2032 KiB |
| `LoomKEX-128` | derive_a | 108105 | 1948 KiB | 2020 KiB |
| `LoomKEX-128` | derive_b | 108105 | 1940 KiB | 2052 KiB |
| `LoomKEX-256` | exchange | 113917 | 2080 KiB | 2152 KiB |
| `LoomKEX-256` | init_a | 113917 | 2072 KiB | 2172 KiB |
| `LoomKEX-256` | init_b | 113917 | 2076 KiB | 2172 KiB |
| `LoomKEX-256` | pass1 | 113917 | 2084 KiB | 2156 KiB |
| `LoomKEX-256` | pass2 | 113917 | 2048 KiB | 2184 KiB |
| `LoomKEX-256` | pass3 | 113917 | 2088 KiB | 2196 KiB |
| `LoomKEX-256` | pass4 | 113917 | 2068 KiB | 2200 KiB |
| `LoomKEX-256` | derive_a | 113917 | 2100 KiB | 2172 KiB |
| `LoomKEX-256` | derive_b | 113917 | 2060 KiB | 2192 KiB |
| `LoomKEX-512` | exchange | 119277 | 2428 KiB | 2504 KiB |
| `LoomKEX-512` | init_a | 119277 | 2400 KiB | 2528 KiB |
| `LoomKEX-512` | init_b | 119277 | 2416 KiB | 2492 KiB |
| `LoomKEX-512` | pass1 | 119277 | 2404 KiB | 2520 KiB |
| `LoomKEX-512` | pass2 | 119277 | 2428 KiB | 2504 KiB |
| `LoomKEX-512` | pass3 | 119277 | 2424 KiB | 2516 KiB |
| `LoomKEX-512` | pass4 | 119277 | 2404 KiB | 2480 KiB |
| `LoomKEX-512` | derive_a | 119277 | 2416 KiB | 2532 KiB |
| `LoomKEX-512` | derive_b | 119277 | 2404 KiB | 2528 KiB |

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
| `LoomKEX-128` | exchange | 3.1% | 71% | drng 833, pseudoXOF 84 |
| `LoomKEX-256` | exchange | 3.4% | 69% | drng 939, pseudoXOF 63 |
| `LoomKEX-512` | exchange | 6.2% | 67% | drng 1.75e+03, pseudoXOF 67 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `LoomKEX-128` | KAT 日志 (sha256 `5ee8305db770e4cb…`) | `kat/kex-05/LoomKEX-128.log` |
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
| `LoomKEX-256` | KAT 日志 (sha256 `1246b71c4a1f2b2d…`) | `kat/kex-05/LoomKEX-256.log` |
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
| `LoomKEX-512` | KAT 日志 (sha256 `43b12c64434096a8…`) | `kat/kex-05/LoomKEX-512.log` |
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
