# kex-01 ADKEX (Authenticated Ding Key Exchange)：x86-64 性能（系统 x86_1）

[English](<perf_x86_1-en.md>)

x86_1 性能 (`../performance/summary_x86_1.md`) › `kex-01` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560625202810880.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：ADKEX (Authenticated Ding Key Exchange)
- 测量的实现版本：参考实现
- 参数集：`ADKEX-128`, `ADKEX-256`, `ADKEX-512`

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

计时前，每个库均使用提交的 KAT 向量完成核验（SHA-256 清单位于测试框架的 `kex-01/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `ADKEX-128` | 按指南 | 通过 |
| `ADKEX-256` | 按指南 | 通过 |
| `ADKEX-512` | 按指南 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作次数/秒 | 试次中位耗时 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `ADKEX-128` | exchange | 1.52 M | 727 µs | 1.37e+03 | 728 µs | 6815 (5 × 1363) |
| `ADKEX-128` | init_a | 301 | 48.1 ns | 2.08e+07 | 48 ns | 6815 (5 × 1363) |
| `ADKEX-128` | init_b | 202.4 k | 96.6 µs | 1.04e+04 | 96.6 µs | 6815 (5 × 1363) |
| `ADKEX-128` | pass1 | 429.5 k | 205 µs | 4.88e+03 | 205 µs | 6815 (5 × 1363) |
| `ADKEX-128` | pass2 | 559.1 k | 267 µs | 3.75e+03 | 267 µs | 6815 (5 × 1363) |
| `ADKEX-128` | derive_a | 332.6 k | 159 µs | 6.3e+03 | 159 µs | 6815 (5 × 1363) |
| `ADKEX-128` | derive_b | 3110 | 1.39 µs | 7.2e+05 | 1.39 µs | 6815 (5 × 1363) |
| `ADKEX-256` | exchange | 4.05 M | 1.94 ms | 517 | 1.94 ms | 2565 (5 × 513) |
| `ADKEX-256` | init_a | 315 | 49.2 ns | 2.03e+07 | 49 ns | 2565 (5 × 513) |
| `ADKEX-256` | init_b | 603.1 k | 295 µs | 3.39e+03 | 288 µs | 2565 (5 × 513) |
| `ADKEX-256` | pass1 | 1.22 M | 584 µs | 1.71e+03 | 584 µs | 2565 (5 × 513) |
| `ADKEX-256` | pass2 | 1.43 M | 681 µs | 1.47e+03 | 681 µs | 2565 (5 × 513) |
| `ADKEX-256` | derive_a | 805.0 k | 384 µs | 2.6e+03 | 384 µs | 2565 (5 × 513) |
| `ADKEX-256` | derive_b | 3187 | 1.42 µs | 7.05e+05 | 1.42 µs | 2565 (5 × 513) |
| `ADKEX-512` | exchange | 13.97 M | 6.67 ms | 150 | 6.67 ms | 745 (5 × 149) |
| `ADKEX-512` | init_a | 327 | 50.3 ns | 1.99e+07 | 50.6 ns | 745 (5 × 149) |
| `ADKEX-512` | init_b | 2.04 M | 1.03 ms | 973 | 976 µs | 745 (5 × 149) |
| `ADKEX-512` | pass1 | 4.18 M | 1.99 ms | 501 | 1.99 ms | 745 (5 × 149) |
| `ADKEX-512` | pass2 | 4.94 M | 2.36 ms | 424 | 2.36 ms | 745 (5 × 149) |
| `ADKEX-512` | derive_a | 2.82 M | 1.39 ms | 717 | 1.35 ms | 745 (5 × 149) |
| `ADKEX-512` | derive_b | 11.8 k | 5.54 µs | 1.81e+05 | 5.53 µs | 745 (5 × 149) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `ADKEX-128` | exchange | 34525 | 1740 KiB | 1832 KiB |
| `ADKEX-128` | init_a | 34525 | 1764 KiB | 1836 KiB |
| `ADKEX-128` | init_b | 34525 | 1716 KiB | 1844 KiB |
| `ADKEX-128` | pass1 | 34525 | 1704 KiB | 1832 KiB |
| `ADKEX-128` | pass2 | 34525 | 1768 KiB | 1856 KiB |
| `ADKEX-128` | derive_a | 34525 | 1768 KiB | 1848 KiB |
| `ADKEX-128` | derive_b | 34525 | 1760 KiB | 1844 KiB |
| `ADKEX-256` | exchange | 35589 | 1788 KiB | 1912 KiB |
| `ADKEX-256` | init_a | 35589 | 1808 KiB | 1872 KiB |
| `ADKEX-256` | init_b | 35589 | 1820 KiB | 1884 KiB |
| `ADKEX-256` | pass1 | 35589 | 1824 KiB | 1888 KiB |
| `ADKEX-256` | pass2 | 35589 | 1804 KiB | 1868 KiB |
| `ADKEX-256` | derive_a | 35589 | 1812 KiB | 1908 KiB |
| `ADKEX-256` | derive_b | 35589 | 1824 KiB | 1908 KiB |
| `ADKEX-512` | exchange | 36957 | 1944 KiB | 2020 KiB |
| `ADKEX-512` | init_a | 36957 | 1948 KiB | 2024 KiB |
| `ADKEX-512` | init_b | 36957 | 1912 KiB | 2036 KiB |
| `ADKEX-512` | pass1 | 36957 | 1944 KiB | 2036 KiB |
| `ADKEX-512` | pass2 | 36957 | 1908 KiB | 2044 KiB |
| `ADKEX-512` | derive_a | 36957 | 1932 KiB | 2008 KiB |
| `ADKEX-512` | derive_b | 36957 | 1920 KiB | 2028 KiB |

## 6. 传输与存储开销

带宽开销统计规范中的全部协议消息，并将每个必需公钥计入一次。公钥也属于传输字节；证书和传输层封装不计入。已发布的原始计时记录保持不变。

只需要响应方的长期公钥；该交换不认证发起方，因此不具有双向认证协议中的发起方认证。

| 实例 | 交互轮数 | 消息（字节；原始 API） | 协议消息字节数 | 公钥 A / B | 带宽开销（字节） | 长期 sk（API 容量） | 共享秘密 |
|---|---|---|---|---|---|---|---|
| `ADKEX-128` | 2 | 1600 / 800 | 2400 | 0 / 800 | 3200 | 1600 | 32 |
| `ADKEX-256` | 2 | 3168 / 1600 | 4768 | 0 / 1568 | 6336 | 3136 | 32 |
| `ADKEX-512` | 2 | 6528 / 3136 | 9664 | 0 / 3392 | 13056 | 6784 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**仅使用 ICCS**：默认 DKE_HASH=0；自带 SM3/HMAC 虽已编译，但不可达；DKE_HASH=2 会切换为 SHAKE

每次操作中用于 ICCS 占位哈希函数和 ICCS DRNG 的时间占比（参考构建，在同一次测量中使用链接期包装函数采集）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `ADKEX-128` | exchange | 63% | 1.2% | drng 3, pseudoXOF 6, sm3hash 563 |
| `ADKEX-256` | exchange | 69% | 0.5% | drng 3, pseudoXOF 6, sm3hash 1.76e+03 |
| `ADKEX-512` | exchange | 81% | 0.2% | drng 3, pseudoXOF 10, pseudohash 6, sm3hash 3.7e+03 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `ADKEX-128` | KAT 日志 (sha256 `230169395b7403b6…`) | `kat/kex-01/ADKEX-128.log` |
| `ADKEX-128` | derive_a 计时 | `records/kex-01/ADKEX-128__derive_a.json` |
| `ADKEX-128` | derive_b 计时 | `records/kex-01/ADKEX-128__derive_b.json` |
| `ADKEX-128` | exchange 计时 | `records/kex-01/ADKEX-128__exchange.json` |
| `ADKEX-128` | init_a 计时 | `records/kex-01/ADKEX-128__init_a.json` |
| `ADKEX-128` | init_b 计时 | `records/kex-01/ADKEX-128__init_b.json` |
| `ADKEX-128` | pass1 计时 | `records/kex-01/ADKEX-128__pass1.json` |
| `ADKEX-128` | pass2 计时 | `records/kex-01/ADKEX-128__pass2.json` |
| `ADKEX-128` | exchange 哈希性能剖析 | `profile/kex-01/ADKEX-128__exchange.json` |
| `ADKEX-256` | KAT 日志 (sha256 `ccb2baf2aa90ea48…`) | `kat/kex-01/ADKEX-256.log` |
| `ADKEX-256` | derive_a 计时 | `records/kex-01/ADKEX-256__derive_a.json` |
| `ADKEX-256` | derive_b 计时 | `records/kex-01/ADKEX-256__derive_b.json` |
| `ADKEX-256` | exchange 计时 | `records/kex-01/ADKEX-256__exchange.json` |
| `ADKEX-256` | init_a 计时 | `records/kex-01/ADKEX-256__init_a.json` |
| `ADKEX-256` | init_b 计时 | `records/kex-01/ADKEX-256__init_b.json` |
| `ADKEX-256` | pass1 计时 | `records/kex-01/ADKEX-256__pass1.json` |
| `ADKEX-256` | pass2 计时 | `records/kex-01/ADKEX-256__pass2.json` |
| `ADKEX-256` | exchange 哈希性能剖析 | `profile/kex-01/ADKEX-256__exchange.json` |
| `ADKEX-512` | KAT 日志 (sha256 `437526980a75426f…`) | `kat/kex-01/ADKEX-512.log` |
| `ADKEX-512` | derive_a 计时 | `records/kex-01/ADKEX-512__derive_a.json` |
| `ADKEX-512` | derive_b 计时 | `records/kex-01/ADKEX-512__derive_b.json` |
| `ADKEX-512` | exchange 计时 | `records/kex-01/ADKEX-512__exchange.json` |
| `ADKEX-512` | init_a 计时 | `records/kex-01/ADKEX-512__init_a.json` |
| `ADKEX-512` | init_b 计时 | `records/kex-01/ADKEX-512__init_b.json` |
| `ADKEX-512` | pass1 计时 | `records/kex-01/ADKEX-512__pass1.json` |
| `ADKEX-512` | pass2 计时 | `records/kex-01/ADKEX-512__pass2.json` |
| `ADKEX-512` | exchange 哈希性能剖析 | `profile/kex-01/ADKEX-512__exchange.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
