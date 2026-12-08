# kex-01 ADKEX (Authenticated Ding Key Exchange)：AArch64 性能（系统 arm_1）

[English](<perf_arm_1-en.md>)

arm_1 性能 (`../performance/summary_arm_1.md`) › `kex-01` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560625202810880.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：ADKEX (Authenticated Ding Key Exchange)
- 测量的实现版本：参考实现
- 参数集：`ADKEX-128`, `ADKEX-256`, `ADKEX-512`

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

计时前，每个库均使用提交的 KAT 向量完成核验（SHA-256 清单位于测试框架的 `kex-01/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `ADKEX-128` | 按指南 | 通过 |
| `ADKEX-256` | 按指南 | 通过 |
| `ADKEX-512` | 按指南 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作次数/秒 | 试次中位耗时 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `ADKEX-128` | exchange | 1.33 M | 494 µs | 2.02e+03 | 494 µs | 6405 (5 × 1281) |
| `ADKEX-128` | init_a | 186 | 24.4 ns | 4.11e+07 | 24.5 ns | 6405 (5 × 1281) |
| `ADKEX-128` | init_b | 175.2 k | 65 µs | 1.54e+04 | 64.7 µs | 6405 (5 × 1281) |
| `ADKEX-128` | pass1 | 372.9 k | 138 µs | 7.23e+03 | 138 µs | 6405 (5 × 1281) |
| `ADKEX-128` | pass2 | 488.5 k | 181 µs | 5.52e+03 | 181 µs | 6405 (5 × 1281) |
| `ADKEX-128` | derive_a | 290.5 k | 108 µs | 9.28e+03 | 108 µs | 6405 (5 × 1281) |
| `ADKEX-128` | derive_b | 2845 | 1.01 µs | 9.94e+05 | 1.01 µs | 6405 (5 × 1281) |
| `ADKEX-256` | exchange | 3.64 M | 1.35 ms | 742 | 1.35 ms | 2285 (5 × 457) |
| `ADKEX-256` | init_a | 184 | 24.6 ns | 4.07e+07 | 23.7 ns | 2285 (5 × 457) |
| `ADKEX-256` | init_b | 532.7 k | 198 µs | 5.06e+03 | 198 µs | 2285 (5 × 457) |
| `ADKEX-256` | pass1 | 1.10 M | 407 µs | 2.46e+03 | 405 µs | 2285 (5 × 457) |
| `ADKEX-256` | pass2 | 1.29 M | 477 µs | 2.1e+03 | 476 µs | 2285 (5 × 457) |
| `ADKEX-256` | derive_a | 724.0 k | 269 µs | 3.72e+03 | 269 µs | 2285 (5 × 457) |
| `ADKEX-256` | derive_b | 2828 | 1 µs | 9.99e+05 | 999 ns | 2285 (5 × 457) |
| `ADKEX-512` | exchange | 12.84 M | 4.76 ms | 210 | 4.76 ms | 650 (5 × 130) |
| `ADKEX-512` | init_a | 191 | 27.6 ns | 3.63e+07 | 28.8 ns | 650 (5 × 130) |
| `ADKEX-512` | init_b | 1.87 M | 693 µs | 1.44e+03 | 693 µs | 650 (5 × 130) |
| `ADKEX-512` | pass1 | 3.84 M | 1.43 ms | 701 | 1.42 ms | 650 (5 × 130) |
| `ADKEX-512` | pass2 | 4.57 M | 1.69 ms | 590 | 1.68 ms | 650 (5 × 130) |
| `ADKEX-512` | derive_a | 2.60 M | 964 µs | 1.04e+03 | 960 µs | 650 (5 × 130) |
| `ADKEX-512` | derive_b | 10.6 k | 3.91 µs | 2.55e+05 | 3.89 µs | 650 (5 × 130) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `ADKEX-128` | exchange | 30100 | 1472 KiB | 1536 KiB |
| `ADKEX-128` | init_a | 30100 | 1472 KiB | 1536 KiB |
| `ADKEX-128` | init_b | 30100 | 1472 KiB | 1536 KiB |
| `ADKEX-128` | pass1 | 30100 | 1468 KiB | 1532 KiB |
| `ADKEX-128` | pass2 | 30100 | 1472 KiB | 1536 KiB |
| `ADKEX-128` | derive_a | 30100 | 1468 KiB | 1532 KiB |
| `ADKEX-128` | derive_b | 30100 | 1472 KiB | 1536 KiB |
| `ADKEX-256` | exchange | 30908 | 3572 KiB | 3636 KiB |
| `ADKEX-256` | init_a | 30908 | 1528 KiB | 1592 KiB |
| `ADKEX-256` | init_b | 30908 | 1528 KiB | 1592 KiB |
| `ADKEX-256` | pass1 | 30908 | 3564 KiB | 3628 KiB |
| `ADKEX-256` | pass2 | 30908 | 1528 KiB | 1592 KiB |
| `ADKEX-256` | derive_a | 30908 | 3532 KiB | 3596 KiB |
| `ADKEX-256` | derive_b | 30908 | 3556 KiB | 3620 KiB |
| `ADKEX-512` | exchange | 32092 | 3688 KiB | 3752 KiB |
| `ADKEX-512` | init_a | 32092 | 1652 KiB | 1728 KiB |
| `ADKEX-512` | init_b | 32092 | 3640 KiB | 3704 KiB |
| `ADKEX-512` | pass1 | 32092 | 3532 KiB | 3596 KiB |
| `ADKEX-512` | pass2 | 32092 | 3560 KiB | 3624 KiB |
| `ADKEX-512` | derive_a | 32092 | 1652 KiB | 1728 KiB |
| `ADKEX-512` | derive_b | 32092 | 1652 KiB | 1728 KiB |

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
| `ADKEX-128` | exchange | 69% | 1.2% | drng 3, pseudoXOF 6, sm3hash 563 |
| `ADKEX-256` | exchange | 73% | 0.4% | drng 3, pseudoXOF 6, sm3hash 1.76e+03 |
| `ADKEX-512` | exchange | 84% | 0.2% | drng 3, pseudoXOF 10, pseudohash 6, sm3hash 3.7e+03 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `ADKEX-128` | KAT 日志 (sha256 `c3c89d89e65aa8b9…`) | `kat/kex-01/ADKEX-128.log` |
| `ADKEX-128` | derive_a 计时 | `records/kex-01/ADKEX-128__derive_a.json` |
| `ADKEX-128` | derive_b 计时 | `records/kex-01/ADKEX-128__derive_b.json` |
| `ADKEX-128` | exchange 计时 | `records/kex-01/ADKEX-128__exchange.json` |
| `ADKEX-128` | init_a 计时 | `records/kex-01/ADKEX-128__init_a.json` |
| `ADKEX-128` | init_b 计时 | `records/kex-01/ADKEX-128__init_b.json` |
| `ADKEX-128` | pass1 计时 | `records/kex-01/ADKEX-128__pass1.json` |
| `ADKEX-128` | pass2 计时 | `records/kex-01/ADKEX-128__pass2.json` |
| `ADKEX-128` | exchange 哈希性能剖析 | `profile/kex-01/ADKEX-128__exchange.json` |
| `ADKEX-256` | KAT 日志 (sha256 `78e3512e964d6163…`) | `kat/kex-01/ADKEX-256.log` |
| `ADKEX-256` | derive_a 计时 | `records/kex-01/ADKEX-256__derive_a.json` |
| `ADKEX-256` | derive_b 计时 | `records/kex-01/ADKEX-256__derive_b.json` |
| `ADKEX-256` | exchange 计时 | `records/kex-01/ADKEX-256__exchange.json` |
| `ADKEX-256` | init_a 计时 | `records/kex-01/ADKEX-256__init_a.json` |
| `ADKEX-256` | init_b 计时 | `records/kex-01/ADKEX-256__init_b.json` |
| `ADKEX-256` | pass1 计时 | `records/kex-01/ADKEX-256__pass1.json` |
| `ADKEX-256` | pass2 计时 | `records/kex-01/ADKEX-256__pass2.json` |
| `ADKEX-256` | exchange 哈希性能剖析 | `profile/kex-01/ADKEX-256__exchange.json` |
| `ADKEX-512` | KAT 日志 (sha256 `6638a9c454b67760…`) | `kat/kex-01/ADKEX-512.log` |
| `ADKEX-512` | derive_a 计时 | `records/kex-01/ADKEX-512__derive_a.json` |
| `ADKEX-512` | derive_b 计时 | `records/kex-01/ADKEX-512__derive_b.json` |
| `ADKEX-512` | exchange 计时 | `records/kex-01/ADKEX-512__exchange.json` |
| `ADKEX-512` | init_a 计时 | `records/kex-01/ADKEX-512__init_a.json` |
| `ADKEX-512` | init_b 计时 | `records/kex-01/ADKEX-512__init_b.json` |
| `ADKEX-512` | pass1 计时 | `records/kex-01/ADKEX-512__pass1.json` |
| `ADKEX-512` | pass2 计时 | `records/kex-01/ADKEX-512__pass2.json` |
| `ADKEX-512` | exchange 哈希性能剖析 | `profile/kex-01/ADKEX-512__exchange.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
