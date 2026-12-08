# kex-02 AFS-KEX：AArch64 性能（系统 arm_1）

[English](<perf_arm_1-en.md>)

arm_1 性能 (`../performance/summary_arm_1.md`) › `kex-02` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560625362194432.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：AFS-KEX
- 测量的实现版本：参考实现
- 参数集：`AFS_KEX_C128`, `AFS_KEX_C256`, `AFS_KEX_C512`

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

计时前，每个库均使用提交的 KAT 向量完成核验（SHA-256 清单位于测试框架的 `kex-02/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `AFS_KEX_C128` | 按指南 | 通过 |
| `AFS_KEX_C256` | 按指南 | 通过 |
| `AFS_KEX_C512` | 按指南 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作次数/秒 | 试次中位耗时 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `AFS_KEX_C128` | exchange | 2.38 M | 883 µs | 1.13e+03 | 884 µs | 3595 (5 × 719) |
| `AFS_KEX_C128` | init_a | 439.7 k | 163 µs | 6.13e+03 | 163 µs | 3595 (5 × 719) |
| `AFS_KEX_C128` | init_b | 441.8 k | 164 µs | 6.1e+03 | 164 µs | 3595 (5 × 719) |
| `AFS_KEX_C128` | pass1 | 246.6 k | 91.5 µs | 1.09e+04 | 91.5 µs | 3595 (5 × 719) |
| `AFS_KEX_C128` | pass2 | 537.4 k | 199 µs | 5.02e+03 | 199 µs | 3595 (5 × 719) |
| `AFS_KEX_C128` | pass3 | 503.7 k | 187 µs | 5.35e+03 | 187 µs | 3595 (5 × 719) |
| `AFS_KEX_C128` | pass4 | 212.2 k | 78.7 µs | 1.27e+04 | 78.4 µs | 3595 (5 × 719) |
| `AFS_KEX_C128` | derive_a | 197 | 24 ns | 4.17e+07 | 22.8 ns | 3595 (5 × 719) |
| `AFS_KEX_C128` | derive_b | 326 | 27.1 ns | 3.69e+07 | 28.3 ns | 3595 (5 × 719) |
| `AFS_KEX_C256` | exchange | 5.84 M | 2.17 ms | 462 | 2.16 ms | 1410 (5 × 282) |
| `AFS_KEX_C256` | init_a | 1.12 M | 417 µs | 2.4e+03 | 416 µs | 1410 (5 × 282) |
| `AFS_KEX_C256` | init_b | 1.13 M | 418 µs | 2.39e+03 | 415 µs | 1410 (5 × 282) |
| `AFS_KEX_C256` | pass1 | 579.9 k | 215 µs | 4.65e+03 | 215 µs | 1410 (5 × 282) |
| `AFS_KEX_C256` | pass2 | 1.26 M | 467 µs | 2.14e+03 | 466 µs | 1410 (5 × 282) |
| `AFS_KEX_C256` | pass3 | 1.21 M | 450 µs | 2.22e+03 | 449 µs | 1410 (5 × 282) |
| `AFS_KEX_C256` | pass4 | 537.9 k | 199 µs | 5.01e+03 | 199 µs | 1410 (5 × 282) |
| `AFS_KEX_C256` | derive_a | 190 | 23.9 ns | 4.19e+07 | 24 ns | 1410 (5 × 282) |
| `AFS_KEX_C256` | derive_b | 207 | 24.1 ns | 4.15e+07 | 24.4 ns | 1410 (5 × 282) |
| `AFS_KEX_C512` | exchange | 20.05 M | 7.44 ms | 134 | 7.44 ms | 425 (5 × 85) |
| `AFS_KEX_C512` | init_a | 3.85 M | 1.43 ms | 701 | 1.43 ms | 425 (5 × 85) |
| `AFS_KEX_C512` | init_b | 3.86 M | 1.43 ms | 699 | 1.43 ms | 425 (5 × 85) |
| `AFS_KEX_C512` | pass1 | 1.99 M | 739 µs | 1.35e+03 | 739 µs | 425 (5 × 85) |
| `AFS_KEX_C512` | pass2 | 4.29 M | 1.59 ms | 629 | 1.59 ms | 425 (5 × 85) |
| `AFS_KEX_C512` | pass3 | 4.19 M | 1.55 ms | 644 | 1.55 ms | 425 (5 × 85) |
| `AFS_KEX_C512` | pass4 | 1.88 M | 699 µs | 1.43e+03 | 699 µs | 425 (5 × 85) |
| `AFS_KEX_C512` | derive_a | 189 | 23.5 ns | 4.25e+07 | 21.4 ns | 425 (5 × 85) |
| `AFS_KEX_C512` | derive_b | 207 | 25.4 ns | 3.94e+07 | 27 ns | 425 (5 × 85) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `AFS_KEX_C128` | exchange | 29872 | 3484 KiB | 3548 KiB |
| `AFS_KEX_C128` | init_a | 29872 | 1468 KiB | 1532 KiB |
| `AFS_KEX_C128` | init_b | 29872 | 1472 KiB | 1536 KiB |
| `AFS_KEX_C128` | pass1 | 29872 | 1472 KiB | 1536 KiB |
| `AFS_KEX_C128` | pass2 | 29872 | 1472 KiB | 1536 KiB |
| `AFS_KEX_C128` | pass3 | 29872 | 1472 KiB | 1536 KiB |
| `AFS_KEX_C128` | pass4 | 29872 | 1472 KiB | 1536 KiB |
| `AFS_KEX_C128` | derive_a | 29872 | 1472 KiB | 1536 KiB |
| `AFS_KEX_C128` | derive_b | 29872 | 1472 KiB | 1536 KiB |
| `AFS_KEX_C256` | exchange | 36336 | 1528 KiB | 1596 KiB |
| `AFS_KEX_C256` | init_a | 36336 | 1528 KiB | 1596 KiB |
| `AFS_KEX_C256` | init_b | 36336 | 1528 KiB | 1596 KiB |
| `AFS_KEX_C256` | pass1 | 36336 | 1528 KiB | 1596 KiB |
| `AFS_KEX_C256` | pass2 | 36336 | 3568 KiB | 3632 KiB |
| `AFS_KEX_C256` | pass3 | 36336 | 1528 KiB | 1596 KiB |
| `AFS_KEX_C256` | pass4 | 36336 | 3520 KiB | 3584 KiB |
| `AFS_KEX_C256` | derive_a | 36336 | 1528 KiB | 1596 KiB |
| `AFS_KEX_C256` | derive_b | 36336 | 1528 KiB | 1596 KiB |
| `AFS_KEX_C512` | exchange | 37936 | 1636 KiB | 1704 KiB |
| `AFS_KEX_C512` | init_a | 37936 | 1636 KiB | 1704 KiB |
| `AFS_KEX_C512` | init_b | 37936 | 1636 KiB | 1704 KiB |
| `AFS_KEX_C512` | pass1 | 37936 | 3640 KiB | 3704 KiB |
| `AFS_KEX_C512` | pass2 | 37936 | 1636 KiB | 1704 KiB |
| `AFS_KEX_C512` | pass3 | 37936 | 1636 KiB | 1704 KiB |
| `AFS_KEX_C512` | pass4 | 37936 | 3540 KiB | 3604 KiB |
| `AFS_KEX_C512` | derive_a | 37936 | 1636 KiB | 1704 KiB |
| `AFS_KEX_C512` | derive_b | 37936 | 1636 KiB | 1704 KiB |

## 6. 传输与存储开销

带宽开销统计规范中的全部协议消息，并将每个必需公钥计入一次。公钥也属于传输字节；证书和传输层封装不计入。已发布的原始计时记录保持不变。

AFS-KEX 图 3 在第 1 和第 2 轮发送新生成的复合密钥。规范的协议消息总量为 3,136/6,080/12,288 字节；提交的 API 将这些密钥放在预分发的公钥缓冲区中，协议消息仅发送 1,568/2,944/6,016 字节。两种安排的总带宽开销相同。此外，提交实现的第 4 轮不输出消息，也未设置输出长度；基准测试将长度初始化为缓冲区容量，因而记录了一条不存在的原始消息。长度审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)解释了这种统计方式。

| 实例 | 交互轮数 | 消息（字节；原始 API） | 协议消息字节数 | 公钥 A / B | 带宽开销（字节） | 长期 sk（API 容量） | 共享秘密 |
|---|---|---|---|---|---|---|---|
| `AFS_KEX_C128` | 4 | 768 / 784 / 16 / 1568 | 3136 | 784 / 784 | 4704 | 3170 | 16 |
| `AFS_KEX_C256` | 4 | 1440 / 1472 / 32 / 2944 | 6080 | 1568 / 1568 | 9216 | 6338 | 32 |
| `AFS_KEX_C512` | 4 | 2944 / 3008 / 64 / 6016 | 12288 | 3136 / 3136 | 18560 | 12674 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**仅使用 ICCS**：优化版 AVX2 auxfunc.c 增加了 SM3 计数器块快速路径

每次操作中用于 ICCS 占位哈希函数和 ICCS DRNG 的时间占比（参考构建，在同一次测量中使用链接期包装函数采集）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `AFS_KEX_C128` | exchange | 69% | 1.1% | drng 6, pseudoXOF 88.3, sm3hash 6 |
| `AFS_KEX_C256` | exchange | 76% | 0.5% | drng 6, pseudoXOF 249, pseudohash 6 |
| `AFS_KEX_C512` | exchange | 81% | 0.2% | drng 6, pseudoXOF 248, pseudohash 6 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `AFS_KEX_C128` | KAT 日志 (sha256 `64aabe0de73942cc…`) | `kat/kex-02/AFS_KEX_C128.log` |
| `AFS_KEX_C128` | derive_a 计时 | `records/kex-02/AFS_KEX_C128__derive_a.json` |
| `AFS_KEX_C128` | derive_b 计时 | `records/kex-02/AFS_KEX_C128__derive_b.json` |
| `AFS_KEX_C128` | exchange 计时 | `records/kex-02/AFS_KEX_C128__exchange.json` |
| `AFS_KEX_C128` | init_a 计时 | `records/kex-02/AFS_KEX_C128__init_a.json` |
| `AFS_KEX_C128` | init_b 计时 | `records/kex-02/AFS_KEX_C128__init_b.json` |
| `AFS_KEX_C128` | pass1 计时 | `records/kex-02/AFS_KEX_C128__pass1.json` |
| `AFS_KEX_C128` | pass2 计时 | `records/kex-02/AFS_KEX_C128__pass2.json` |
| `AFS_KEX_C128` | pass3 计时 | `records/kex-02/AFS_KEX_C128__pass3.json` |
| `AFS_KEX_C128` | pass4 计时 | `records/kex-02/AFS_KEX_C128__pass4.json` |
| `AFS_KEX_C128` | exchange 哈希性能剖析 | `profile/kex-02/AFS_KEX_C128__exchange.json` |
| `AFS_KEX_C256` | KAT 日志 (sha256 `89e367f06ce79d34…`) | `kat/kex-02/AFS_KEX_C256.log` |
| `AFS_KEX_C256` | derive_a 计时 | `records/kex-02/AFS_KEX_C256__derive_a.json` |
| `AFS_KEX_C256` | derive_b 计时 | `records/kex-02/AFS_KEX_C256__derive_b.json` |
| `AFS_KEX_C256` | exchange 计时 | `records/kex-02/AFS_KEX_C256__exchange.json` |
| `AFS_KEX_C256` | init_a 计时 | `records/kex-02/AFS_KEX_C256__init_a.json` |
| `AFS_KEX_C256` | init_b 计时 | `records/kex-02/AFS_KEX_C256__init_b.json` |
| `AFS_KEX_C256` | pass1 计时 | `records/kex-02/AFS_KEX_C256__pass1.json` |
| `AFS_KEX_C256` | pass2 计时 | `records/kex-02/AFS_KEX_C256__pass2.json` |
| `AFS_KEX_C256` | pass3 计时 | `records/kex-02/AFS_KEX_C256__pass3.json` |
| `AFS_KEX_C256` | pass4 计时 | `records/kex-02/AFS_KEX_C256__pass4.json` |
| `AFS_KEX_C256` | exchange 哈希性能剖析 | `profile/kex-02/AFS_KEX_C256__exchange.json` |
| `AFS_KEX_C512` | KAT 日志 (sha256 `0d55876061394ba8…`) | `kat/kex-02/AFS_KEX_C512.log` |
| `AFS_KEX_C512` | derive_a 计时 | `records/kex-02/AFS_KEX_C512__derive_a.json` |
| `AFS_KEX_C512` | derive_b 计时 | `records/kex-02/AFS_KEX_C512__derive_b.json` |
| `AFS_KEX_C512` | exchange 计时 | `records/kex-02/AFS_KEX_C512__exchange.json` |
| `AFS_KEX_C512` | init_a 计时 | `records/kex-02/AFS_KEX_C512__init_a.json` |
| `AFS_KEX_C512` | init_b 计时 | `records/kex-02/AFS_KEX_C512__init_b.json` |
| `AFS_KEX_C512` | pass1 计时 | `records/kex-02/AFS_KEX_C512__pass1.json` |
| `AFS_KEX_C512` | pass2 计时 | `records/kex-02/AFS_KEX_C512__pass2.json` |
| `AFS_KEX_C512` | pass3 计时 | `records/kex-02/AFS_KEX_C512__pass3.json` |
| `AFS_KEX_C512` | pass4 计时 | `records/kex-02/AFS_KEX_C512__pass4.json` |
| `AFS_KEX_C512` | exchange 哈希性能剖析 | `profile/kex-02/AFS_KEX_C512__exchange.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
