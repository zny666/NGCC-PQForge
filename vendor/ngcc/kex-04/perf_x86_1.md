# kex-04 DKEX (Ding Key Exchange)：x86-64 性能（系统 x86_1）

[English](<perf_x86_1-en.md>)

x86_1 性能 (`../performance/summary_x86_1.md`) › `kex-04` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560625651601408.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：DKEX (Ding Key Exchange)
- 测量的实现版本：参考实现
- 参数集：`DKEX-128`, `DKEX-256`, `DKEX-512`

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

计时前，每个库均使用提交的 KAT 向量完成核验（SHA-256 清单位于测试框架的 `kex-04/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `DKEX-128` | 按指南 | 通过 |
| `DKEX-256` | 按指南 | 通过 |
| `DKEX-512` | 按指南 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作次数/秒 | 试次中位耗时 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `DKEX-128` | exchange | 3.84 M | 1.84 ms | 544 | 1.84 ms | 3000 (5 × 600) |
| `DKEX-128` | init_a | 267.8 k | 132 µs | 7.58e+03 | 128 µs | 3000 (5 × 600) |
| `DKEX-128` | init_b | 267.3 k | 128 µs | 7.84e+03 | 127 µs | 3000 (5 × 600) |
| `DKEX-128` | pass1 | 203.3 k | 97 µs | 1.03e+04 | 97 µs | 3000 (5 × 600) |
| `DKEX-128` | pass2 | 1.39 M | 662 µs | 1.51e+03 | 662 µs | 3000 (5 × 600) |
| `DKEX-128` | pass3 | 1.48 M | 718 µs | 1.39e+03 | 705 µs | 3000 (5 × 600) |
| `DKEX-128` | derive_a | 3243 | 1.49 µs | 6.69e+05 | 1.44 µs | 3000 (5 × 600) |
| `DKEX-128` | derive_b | 287.6 k | 137 µs | 7.28e+03 | 137 µs | 3000 (5 × 600) |
| `DKEX-256` | exchange | 8.70 M | 4.16 ms | 240 | 4.16 ms | 1030 (5 × 206) |
| `DKEX-256` | init_a | 717.9 k | 343 µs | 2.92e+03 | 343 µs | 1030 (5 × 206) |
| `DKEX-256` | init_b | 724.7 k | 346 µs | 2.89e+03 | 346 µs | 1030 (5 × 206) |
| `DKEX-256` | pass1 | 604.8 k | 289 µs | 3.46e+03 | 289 µs | 1030 (5 × 206) |
| `DKEX-256` | pass2 | 2.90 M | 1.39 ms | 721 | 1.39 ms | 1030 (5 × 206) |
| `DKEX-256` | pass3 | 3.02 M | 1.44 ms | 693 | 1.44 ms | 1030 (5 × 206) |
| `DKEX-256` | derive_a | 3242 | 1.44 µs | 6.95e+05 | 1.44 µs | 1030 (5 × 206) |
| `DKEX-256` | derive_b | 752.3 k | 359 µs | 2.78e+03 | 359 µs | 1030 (5 × 206) |
| `DKEX-512` | exchange | 12.24 M | 5.85 ms | 171 | 5.85 ms | 890 (5 × 178) |
| `DKEX-512` | init_a | 730.9 k | 349 µs | 2.86e+03 | 349 µs | 890 (5 × 178) |
| `DKEX-512` | init_b | 734.3 k | 351 µs | 2.85e+03 | 350 µs | 890 (5 × 178) |
| `DKEX-512` | pass1 | 2.06 M | 1.01 ms | 991 | 984 µs | 890 (5 × 178) |
| `DKEX-512` | pass2 | 4.71 M | 2.25 ms | 444 | 2.25 ms | 890 (5 × 178) |
| `DKEX-512` | pass3 | 3.28 M | 1.57 ms | 637 | 1.57 ms | 890 (5 × 178) |
| `DKEX-512` | derive_a | 9114 | 4.24 µs | 2.36e+05 | 4.25 µs | 890 (5 × 178) |
| `DKEX-512` | derive_b | 768.0 k | 367 µs | 2.73e+03 | 367 µs | 890 (5 × 178) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `DKEX-128` | exchange | 57265 | 1896 KiB | 1960 KiB |
| `DKEX-128` | init_a | 57265 | 1884 KiB | 1948 KiB |
| `DKEX-128` | init_b | 57265 | 1888 KiB | 1952 KiB |
| `DKEX-128` | pass1 | 57265 | 1900 KiB | 1980 KiB |
| `DKEX-128` | pass2 | 57265 | 1876 KiB | 1984 KiB |
| `DKEX-128` | pass3 | 57265 | 1896 KiB | 1960 KiB |
| `DKEX-128` | derive_a | 57265 | 1892 KiB | 1956 KiB |
| `DKEX-128` | derive_b | 57265 | 1876 KiB | 1964 KiB |
| `DKEX-256` | exchange | 58249 | 2068 KiB | 2132 KiB |
| `DKEX-256` | init_a | 58249 | 2056 KiB | 2120 KiB |
| `DKEX-256` | init_b | 58249 | 2072 KiB | 2144 KiB |
| `DKEX-256` | pass1 | 58249 | 2064 KiB | 2128 KiB |
| `DKEX-256` | pass2 | 58249 | 2048 KiB | 2112 KiB |
| `DKEX-256` | pass3 | 58249 | 2044 KiB | 2140 KiB |
| `DKEX-256` | derive_a | 58249 | 2048 KiB | 2112 KiB |
| `DKEX-256` | derive_b | 58249 | 1980 KiB | 2108 KiB |
| `DKEX-512` | exchange | 59281 | 2124 KiB | 2200 KiB |
| `DKEX-512` | init_a | 59281 | 2108 KiB | 2212 KiB |
| `DKEX-512` | init_b | 59281 | 2132 KiB | 2212 KiB |
| `DKEX-512` | pass1 | 59281 | 2104 KiB | 2232 KiB |
| `DKEX-512` | pass2 | 59281 | 2104 KiB | 2212 KiB |
| `DKEX-512` | pass3 | 59281 | 2124 KiB | 2200 KiB |
| `DKEX-512` | derive_a | 59281 | 2124 KiB | 2212 KiB |
| `DKEX-512` | derive_b | 59281 | 2124 KiB | 2200 KiB |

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
| `DKEX-128` | exchange | 12% | 0.5% | drng 4, pseudoXOF 1, sm3hash 186 |
| `DKEX-256` | exchange | 14% | 0.2% | drng 4, pseudoXOF 1, sm3hash 585 |
| `DKEX-512` | exchange | 36% | 0.2% | drng 4, pseudoXOF 5, sm3hash 1.23e+03 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `DKEX-128` | KAT 日志 (sha256 `7159b0d28cca8ce6…`) | `kat/kex-04/DKEX-128.log` |
| `DKEX-128` | derive_a 计时 | `records/kex-04/DKEX-128__derive_a.json` |
| `DKEX-128` | derive_b 计时 | `records/kex-04/DKEX-128__derive_b.json` |
| `DKEX-128` | exchange 计时 | `records/kex-04/DKEX-128__exchange.json` |
| `DKEX-128` | init_a 计时 | `records/kex-04/DKEX-128__init_a.json` |
| `DKEX-128` | init_b 计时 | `records/kex-04/DKEX-128__init_b.json` |
| `DKEX-128` | pass1 计时 | `records/kex-04/DKEX-128__pass1.json` |
| `DKEX-128` | pass2 计时 | `records/kex-04/DKEX-128__pass2.json` |
| `DKEX-128` | pass3 计时 | `records/kex-04/DKEX-128__pass3.json` |
| `DKEX-128` | exchange 哈希性能剖析 | `profile/kex-04/DKEX-128__exchange.json` |
| `DKEX-256` | KAT 日志 (sha256 `0edc6b7375877b75…`) | `kat/kex-04/DKEX-256.log` |
| `DKEX-256` | derive_a 计时 | `records/kex-04/DKEX-256__derive_a.json` |
| `DKEX-256` | derive_b 计时 | `records/kex-04/DKEX-256__derive_b.json` |
| `DKEX-256` | exchange 计时 | `records/kex-04/DKEX-256__exchange.json` |
| `DKEX-256` | init_a 计时 | `records/kex-04/DKEX-256__init_a.json` |
| `DKEX-256` | init_b 计时 | `records/kex-04/DKEX-256__init_b.json` |
| `DKEX-256` | pass1 计时 | `records/kex-04/DKEX-256__pass1.json` |
| `DKEX-256` | pass2 计时 | `records/kex-04/DKEX-256__pass2.json` |
| `DKEX-256` | pass3 计时 | `records/kex-04/DKEX-256__pass3.json` |
| `DKEX-256` | exchange 哈希性能剖析 | `profile/kex-04/DKEX-256__exchange.json` |
| `DKEX-512` | KAT 日志 (sha256 `1fe8edad8396601a…`) | `kat/kex-04/DKEX-512.log` |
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
