# kex-06 MAMBA-NIKE：x86-64 性能（系统 x86_1）

[English](<perf_x86_1-en.md>)

x86_1 性能 (`../performance/summary_x86_1.md`) › `kex-06` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560625907453952.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：MAMBA-NIKE
- 测量的实现版本：参考实现
- 参数集：`MAMBA-NIKE-128`, `MAMBA-NIKE-192`, `MAMBA-NIKE-256`, `MAMBA-NIKE-384`, `MAMBA-NIKE-512`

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

计时前，每个库均使用提交的 KAT 向量完成核验（SHA-256 清单位于测试框架的 `kex-06/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `MAMBA-NIKE-128` | 按指南 | 通过 |
| `MAMBA-NIKE-192` | 按指南 | 通过 |
| `MAMBA-NIKE-256` | 按指南 | 通过 |
| `MAMBA-NIKE-384` | 按指南 | 通过 |
| `MAMBA-NIKE-512` | 按指南 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作次数/秒 | 试次中位耗时 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `MAMBA-NIKE-128` | exchange | 6.09 M | 2.92 ms | 343 | 2.92 ms | 1760 (5 × 352) |
| `MAMBA-NIKE-128` | init_a | 1.29 M | 617 µs | 1.62e+03 | 616 µs | 1760 (5 × 352) |
| `MAMBA-NIKE-128` | init_b | 1.28 M | 615 µs | 1.63e+03 | 614 µs | 1760 (5 × 352) |
| `MAMBA-NIKE-128` | pass1 | 2.49 M | 1.19 ms | 837 | 1.19 ms | 1760 (5 × 352) |
| `MAMBA-NIKE-128` | derive_a | 4276 | 1.94 µs | 5.16e+05 | 1.95 µs | 1760 (5 × 352) |
| `MAMBA-NIKE-128` | derive_b | 1.30 M | 622 µs | 1.61e+03 | 621 µs | 1760 (5 × 352) |
| `MAMBA-NIKE-192` | exchange | 6.14 M | 2.94 ms | 340 | 2.93 ms | 1680 (5 × 336) |
| `MAMBA-NIKE-192` | init_a | 1.30 M | 622 µs | 1.61e+03 | 622 µs | 1680 (5 × 336) |
| `MAMBA-NIKE-192` | init_b | 1.29 M | 620 µs | 1.61e+03 | 620 µs | 1680 (5 × 336) |
| `MAMBA-NIKE-192` | pass1 | 2.53 M | 1.21 ms | 826 | 1.21 ms | 1680 (5 × 336) |
| `MAMBA-NIKE-192` | derive_a | 4231 | 1.92 µs | 5.2e+05 | 1.94 µs | 1680 (5 × 336) |
| `MAMBA-NIKE-192` | derive_b | 1.29 M | 619 µs | 1.61e+03 | 621 µs | 1680 (5 × 336) |
| `MAMBA-NIKE-256` | exchange | 6.20 M | 2.97 ms | 337 | 2.96 ms | 1785 (5 × 357) |
| `MAMBA-NIKE-256` | init_a | 1.31 M | 658 µs | 1.52e+03 | 628 µs | 1785 (5 × 357) |
| `MAMBA-NIKE-256` | init_b | 1.32 M | 633 µs | 1.58e+03 | 633 µs | 1785 (5 × 357) |
| `MAMBA-NIKE-256` | pass1 | 2.54 M | 1.22 ms | 821 | 1.22 ms | 1785 (5 × 357) |
| `MAMBA-NIKE-256` | derive_a | 4196 | 1.9 µs | 5.25e+05 | 1.9 µs | 1785 (5 × 357) |
| `MAMBA-NIKE-256` | derive_b | 1.30 M | 623 µs | 1.61e+03 | 622 µs | 1785 (5 × 357) |
| `MAMBA-NIKE-384` | exchange | 12.94 M | 6.2 ms | 161 | 6.19 ms | 810 (5 × 162) |
| `MAMBA-NIKE-384` | init_a | 2.62 M | 1.25 ms | 797 | 1.26 ms | 810 (5 × 162) |
| `MAMBA-NIKE-384` | init_b | 2.67 M | 1.28 ms | 781 | 1.28 ms | 810 (5 × 162) |
| `MAMBA-NIKE-384` | pass1 | 5.31 M | 2.54 ms | 393 | 2.55 ms | 810 (5 × 162) |
| `MAMBA-NIKE-384` | derive_a | 7858 | 3.61 µs | 2.77e+05 | 3.63 µs | 810 (5 × 162) |
| `MAMBA-NIKE-384` | derive_b | 2.74 M | 1.35 ms | 741 | 1.31 ms | 810 (5 × 162) |
| `MAMBA-NIKE-512` | exchange | 13.11 M | 6.28 ms | 159 | 6.29 ms | 800 (5 × 160) |
| `MAMBA-NIKE-512` | init_a | 2.73 M | 1.31 ms | 764 | 1.31 ms | 800 (5 × 160) |
| `MAMBA-NIKE-512` | init_b | 2.73 M | 1.31 ms | 764 | 1.31 ms | 800 (5 × 160) |
| `MAMBA-NIKE-512` | pass1 | 5.35 M | 2.56 ms | 390 | 2.56 ms | 800 (5 × 160) |
| `MAMBA-NIKE-512` | derive_a | 7819 | 3.6 µs | 2.78e+05 | 3.58 µs | 800 (5 × 160) |
| `MAMBA-NIKE-512` | derive_b | 2.74 M | 1.32 ms | 760 | 1.31 ms | 800 (5 × 160) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `MAMBA-NIKE-128` | exchange | 43901 | 2060 KiB | 2132 KiB |
| `MAMBA-NIKE-128` | init_a | 43901 | 2052 KiB | 2124 KiB |
| `MAMBA-NIKE-128` | init_b | 43901 | 2060 KiB | 2148 KiB |
| `MAMBA-NIKE-128` | pass1 | 43901 | 2048 KiB | 2148 KiB |
| `MAMBA-NIKE-128` | derive_a | 43901 | 2032 KiB | 2132 KiB |
| `MAMBA-NIKE-128` | derive_b | 43901 | 2060 KiB | 2144 KiB |
| `MAMBA-NIKE-192` | exchange | 43885 | 2028 KiB | 2156 KiB |
| `MAMBA-NIKE-192` | init_a | 43885 | 2052 KiB | 2136 KiB |
| `MAMBA-NIKE-192` | init_b | 43885 | 2040 KiB | 2136 KiB |
| `MAMBA-NIKE-192` | pass1 | 43885 | 2044 KiB | 2136 KiB |
| `MAMBA-NIKE-192` | derive_a | 43885 | 2044 KiB | 2156 KiB |
| `MAMBA-NIKE-192` | derive_b | 43885 | 2036 KiB | 2156 KiB |
| `MAMBA-NIKE-256` | exchange | 43949 | 2044 KiB | 2112 KiB |
| `MAMBA-NIKE-256` | init_a | 43949 | 2048 KiB | 2116 KiB |
| `MAMBA-NIKE-256` | init_b | 43949 | 2064 KiB | 2148 KiB |
| `MAMBA-NIKE-256` | pass1 | 43949 | 2048 KiB | 2136 KiB |
| `MAMBA-NIKE-256` | derive_a | 43949 | 2056 KiB | 2124 KiB |
| `MAMBA-NIKE-256` | derive_b | 43949 | 2040 KiB | 2144 KiB |
| `MAMBA-NIKE-384` | exchange | 43885 | 2408 KiB | 2480 KiB |
| `MAMBA-NIKE-384` | init_a | 43885 | 2392 KiB | 2500 KiB |
| `MAMBA-NIKE-384` | init_b | 43885 | 2400 KiB | 2484 KiB |
| `MAMBA-NIKE-384` | pass1 | 43885 | 2408 KiB | 2492 KiB |
| `MAMBA-NIKE-384` | derive_a | 43885 | 2404 KiB | 2492 KiB |
| `MAMBA-NIKE-384` | derive_b | 43885 | 2396 KiB | 2464 KiB |
| `MAMBA-NIKE-512` | exchange | 43949 | 2380 KiB | 2452 KiB |
| `MAMBA-NIKE-512` | init_a | 43949 | 2392 KiB | 2500 KiB |
| `MAMBA-NIKE-512` | init_b | 43949 | 2312 KiB | 2448 KiB |
| `MAMBA-NIKE-512` | pass1 | 43949 | 2408 KiB | 2496 KiB |
| `MAMBA-NIKE-512` | derive_a | 43949 | 2400 KiB | 2500 KiB |
| `MAMBA-NIKE-512` | derive_b | 43949 | 2388 KiB | 2508 KiB |

## 6. 传输与存储开销

带宽开销统计规范中的全部协议消息，并将每个必需公钥计入一次。公钥也属于传输字节；证书和传输层封装不计入。已发布的原始计时记录保持不变。

只需要响应方的长期公钥；该交换不认证发起方，因此不具有双向认证协议中的发起方认证。

| 实例 | 交互轮数 | 消息（字节；原始 API） | 协议消息字节数 | 公钥 A / B | 带宽开销（字节） | 长期 sk（API 容量） | 共享秘密 |
|---|---|---|---|---|---|---|---|
| `MAMBA-NIKE-128` | 1 | 1568 | 1568 | 0 / 1184 | 2752 | 3232 | 32 |
| `MAMBA-NIKE-192` | 1 | 1568 | 1568 | 0 / 1312 | 2880 | 3360 | 32 |
| `MAMBA-NIKE-256` | 1 | 1568 | 1568 | 0 / 1312 | 2880 | 3360 | 32 |
| `MAMBA-NIKE-384` | 1 | 3360 | 3360 | 0 / 2848 | 6208 | 6944 | 48 |
| `MAMBA-NIKE-512` | 1 | 3360 | 3360 | 0 / 2848 | 6208 | 6944 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**绕过 ICCS**：使用 SHAKE128/256 + ChaCha20；仅在 -DKAT_BUILD 下使用 DRNG，否则使用 /dev/urandom

每次操作中用于 ICCS 占位哈希函数和 ICCS DRNG 的时间占比（参考构建，在同一次测量中使用链接期包装函数采集）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `MAMBA-NIKE-128` | exchange | 0.0% | 0.5% | drng 6 |
| `MAMBA-NIKE-192` | exchange | 0.0% | 0.5% | drng 6 |
| `MAMBA-NIKE-256` | exchange | 0.0% | 0.5% | drng 6 |
| `MAMBA-NIKE-384` | exchange | 0.0% | 0.2% | drng 6 |
| `MAMBA-NIKE-512` | exchange | 0.0% | 0.2% | drng 6 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `MAMBA-NIKE-128` | KAT 日志 (sha256 `0228be5a1b75f7e7…`) | `kat/kex-06/MAMBA-NIKE-128.log` |
| `MAMBA-NIKE-128` | derive_a 计时 | `records/kex-06/MAMBA-NIKE-128__derive_a.json` |
| `MAMBA-NIKE-128` | derive_b 计时 | `records/kex-06/MAMBA-NIKE-128__derive_b.json` |
| `MAMBA-NIKE-128` | exchange 计时 | `records/kex-06/MAMBA-NIKE-128__exchange.json` |
| `MAMBA-NIKE-128` | init_a 计时 | `records/kex-06/MAMBA-NIKE-128__init_a.json` |
| `MAMBA-NIKE-128` | init_b 计时 | `records/kex-06/MAMBA-NIKE-128__init_b.json` |
| `MAMBA-NIKE-128` | pass1 计时 | `records/kex-06/MAMBA-NIKE-128__pass1.json` |
| `MAMBA-NIKE-128` | exchange 哈希性能剖析 | `profile/kex-06/MAMBA-NIKE-128__exchange.json` |
| `MAMBA-NIKE-192` | KAT 日志 (sha256 `c0ca4648299977a1…`) | `kat/kex-06/MAMBA-NIKE-192.log` |
| `MAMBA-NIKE-192` | derive_a 计时 | `records/kex-06/MAMBA-NIKE-192__derive_a.json` |
| `MAMBA-NIKE-192` | derive_b 计时 | `records/kex-06/MAMBA-NIKE-192__derive_b.json` |
| `MAMBA-NIKE-192` | exchange 计时 | `records/kex-06/MAMBA-NIKE-192__exchange.json` |
| `MAMBA-NIKE-192` | init_a 计时 | `records/kex-06/MAMBA-NIKE-192__init_a.json` |
| `MAMBA-NIKE-192` | init_b 计时 | `records/kex-06/MAMBA-NIKE-192__init_b.json` |
| `MAMBA-NIKE-192` | pass1 计时 | `records/kex-06/MAMBA-NIKE-192__pass1.json` |
| `MAMBA-NIKE-192` | exchange 哈希性能剖析 | `profile/kex-06/MAMBA-NIKE-192__exchange.json` |
| `MAMBA-NIKE-256` | KAT 日志 (sha256 `f92ef0f1f12d2904…`) | `kat/kex-06/MAMBA-NIKE-256.log` |
| `MAMBA-NIKE-256` | derive_a 计时 | `records/kex-06/MAMBA-NIKE-256__derive_a.json` |
| `MAMBA-NIKE-256` | derive_b 计时 | `records/kex-06/MAMBA-NIKE-256__derive_b.json` |
| `MAMBA-NIKE-256` | exchange 计时 | `records/kex-06/MAMBA-NIKE-256__exchange.json` |
| `MAMBA-NIKE-256` | init_a 计时 | `records/kex-06/MAMBA-NIKE-256__init_a.json` |
| `MAMBA-NIKE-256` | init_b 计时 | `records/kex-06/MAMBA-NIKE-256__init_b.json` |
| `MAMBA-NIKE-256` | pass1 计时 | `records/kex-06/MAMBA-NIKE-256__pass1.json` |
| `MAMBA-NIKE-256` | exchange 哈希性能剖析 | `profile/kex-06/MAMBA-NIKE-256__exchange.json` |
| `MAMBA-NIKE-384` | KAT 日志 (sha256 `a543699cc51547e8…`) | `kat/kex-06/MAMBA-NIKE-384.log` |
| `MAMBA-NIKE-384` | derive_a 计时 | `records/kex-06/MAMBA-NIKE-384__derive_a.json` |
| `MAMBA-NIKE-384` | derive_b 计时 | `records/kex-06/MAMBA-NIKE-384__derive_b.json` |
| `MAMBA-NIKE-384` | exchange 计时 | `records/kex-06/MAMBA-NIKE-384__exchange.json` |
| `MAMBA-NIKE-384` | init_a 计时 | `records/kex-06/MAMBA-NIKE-384__init_a.json` |
| `MAMBA-NIKE-384` | init_b 计时 | `records/kex-06/MAMBA-NIKE-384__init_b.json` |
| `MAMBA-NIKE-384` | pass1 计时 | `records/kex-06/MAMBA-NIKE-384__pass1.json` |
| `MAMBA-NIKE-384` | exchange 哈希性能剖析 | `profile/kex-06/MAMBA-NIKE-384__exchange.json` |
| `MAMBA-NIKE-512` | KAT 日志 (sha256 `e5689c47200de2c0…`) | `kat/kex-06/MAMBA-NIKE-512.log` |
| `MAMBA-NIKE-512` | derive_a 计时 | `records/kex-06/MAMBA-NIKE-512__derive_a.json` |
| `MAMBA-NIKE-512` | derive_b 计时 | `records/kex-06/MAMBA-NIKE-512__derive_b.json` |
| `MAMBA-NIKE-512` | exchange 计时 | `records/kex-06/MAMBA-NIKE-512__exchange.json` |
| `MAMBA-NIKE-512` | init_a 计时 | `records/kex-06/MAMBA-NIKE-512__init_a.json` |
| `MAMBA-NIKE-512` | init_b 计时 | `records/kex-06/MAMBA-NIKE-512__init_b.json` |
| `MAMBA-NIKE-512` | pass1 计时 | `records/kex-06/MAMBA-NIKE-512__pass1.json` |
| `MAMBA-NIKE-512` | exchange 哈希性能剖析 | `profile/kex-06/MAMBA-NIKE-512__exchange.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
