# kex-02 AFS-KEX：x86-64 性能（系统 x86_1）

[English](<perf_x86_1-en.md>)

x86_1 性能 (`../performance/summary_x86_1.md`) › `kex-02` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560625362194432.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：AFS-KEX
- 测量的实现版本：参考实现
- 参数集：`AFS_KEX_C128`, `AFS_KEX_C256`, `AFS_KEX_C512`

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

计时前，每个库均使用提交的 KAT 向量完成核验（SHA-256 清单位于测试框架的 `kex-02/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `AFS_KEX_C128` | 按指南 | 通过 |
| `AFS_KEX_C256` | 按指南 | 通过 |
| `AFS_KEX_C512` | 按指南 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作次数/秒 | 试次中位耗时 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `AFS_KEX_C128` | exchange | 2.81 M | 1.34 ms | 744 | 1.34 ms | 3670 (5 × 734) |
| `AFS_KEX_C128` | init_a | 519.4 k | 248 µs | 4.03e+03 | 248 µs | 3670 (5 × 734) |
| `AFS_KEX_C128` | init_b | 519.7 k | 248 µs | 4.03e+03 | 248 µs | 3670 (5 × 734) |
| `AFS_KEX_C128` | pass1 | 291.9 k | 139 µs | 7.18e+03 | 139 µs | 3670 (5 × 734) |
| `AFS_KEX_C128` | pass2 | 640.0 k | 306 µs | 3.27e+03 | 306 µs | 3670 (5 × 734) |
| `AFS_KEX_C128` | pass3 | 599.7 k | 286 µs | 3.49e+03 | 287 µs | 3670 (5 × 734) |
| `AFS_KEX_C128` | pass4 | 250.4 k | 120 µs | 8.37e+03 | 120 µs | 3670 (5 × 734) |
| `AFS_KEX_C128` | derive_a | 317 | 50.2 ns | 1.99e+07 | 50.1 ns | 3670 (5 × 734) |
| `AFS_KEX_C128` | derive_b | 316 | 50.4 ns | 1.98e+07 | 50.3 ns | 3670 (5 × 734) |
| `AFS_KEX_C256` | exchange | 6.52 M | 3.11 ms | 321 | 3.11 ms | 1535 (5 × 307) |
| `AFS_KEX_C256` | init_a | 1.24 M | 594 µs | 1.68e+03 | 593 µs | 1535 (5 × 307) |
| `AFS_KEX_C256` | init_b | 1.25 M | 595 µs | 1.68e+03 | 594 µs | 1535 (5 × 307) |
| `AFS_KEX_C256` | pass1 | 645.4 k | 308 µs | 3.24e+03 | 308 µs | 1535 (5 × 307) |
| `AFS_KEX_C256` | pass2 | 1.42 M | 678 µs | 1.47e+03 | 678 µs | 1535 (5 × 307) |
| `AFS_KEX_C256` | pass3 | 1.37 M | 653 µs | 1.53e+03 | 653 µs | 1535 (5 × 307) |
| `AFS_KEX_C256` | pass4 | 596.3 k | 292 µs | 3.42e+03 | 285 µs | 1535 (5 × 307) |
| `AFS_KEX_C256` | derive_a | 338 | 55.8 ns | 1.79e+07 | 56.3 ns | 1535 (5 × 307) |
| `AFS_KEX_C256` | derive_b | 334 | 53.5 ns | 1.87e+07 | 53.7 ns | 1535 (5 × 307) |
| `AFS_KEX_C512` | exchange | 22.17 M | 10.6 ms | 94.4 | 10.6 ms | 475 (5 × 95) |
| `AFS_KEX_C512` | init_a | 4.26 M | 2.03 ms | 492 | 2.03 ms | 475 (5 × 95) |
| `AFS_KEX_C512` | init_b | 4.26 M | 2.03 ms | 492 | 2.03 ms | 475 (5 × 95) |
| `AFS_KEX_C512` | pass1 | 2.18 M | 1.04 ms | 959 | 1.04 ms | 475 (5 × 95) |
| `AFS_KEX_C512` | pass2 | 4.74 M | 2.26 ms | 442 | 2.26 ms | 475 (5 × 95) |
| `AFS_KEX_C512` | pass3 | 4.65 M | 2.22 ms | 451 | 2.22 ms | 475 (5 × 95) |
| `AFS_KEX_C512` | pass4 | 2.09 M | 999 µs | 1e+03 | 998 µs | 475 (5 × 95) |
| `AFS_KEX_C512` | derive_a | 351 | 59.7 ns | 1.68e+07 | 58.9 ns | 475 (5 × 95) |
| `AFS_KEX_C512` | derive_b | 340 | 55.7 ns | 1.79e+07 | 56 ns | 475 (5 × 95) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `AFS_KEX_C128` | exchange | 32053 | 1748 KiB | 1836 KiB |
| `AFS_KEX_C128` | init_a | 32053 | 1744 KiB | 1808 KiB |
| `AFS_KEX_C128` | init_b | 32053 | 1760 KiB | 1856 KiB |
| `AFS_KEX_C128` | pass1 | 32053 | 1764 KiB | 1828 KiB |
| `AFS_KEX_C128` | pass2 | 32053 | 1748 KiB | 1852 KiB |
| `AFS_KEX_C128` | pass3 | 32053 | 1740 KiB | 1856 KiB |
| `AFS_KEX_C128` | pass4 | 32053 | 1764 KiB | 1852 KiB |
| `AFS_KEX_C128` | derive_a | 32053 | 1744 KiB | 1852 KiB |
| `AFS_KEX_C128` | derive_b | 32053 | 1768 KiB | 1832 KiB |
| `AFS_KEX_C256` | exchange | 40345 | 1800 KiB | 1916 KiB |
| `AFS_KEX_C256` | init_a | 40345 | 1800 KiB | 1896 KiB |
| `AFS_KEX_C256` | init_b | 40345 | 1816 KiB | 1884 KiB |
| `AFS_KEX_C256` | pass1 | 40345 | 1812 KiB | 1912 KiB |
| `AFS_KEX_C256` | pass2 | 40345 | 1824 KiB | 1904 KiB |
| `AFS_KEX_C256` | pass3 | 40345 | 1824 KiB | 1908 KiB |
| `AFS_KEX_C256` | pass4 | 40345 | 1824 KiB | 1892 KiB |
| `AFS_KEX_C256` | derive_a | 40345 | 1820 KiB | 1888 KiB |
| `AFS_KEX_C256` | derive_b | 40345 | 1792 KiB | 1860 KiB |
| `AFS_KEX_C512` | exchange | 41277 | 1912 KiB | 1980 KiB |
| `AFS_KEX_C512` | init_a | 41277 | 1916 KiB | 2016 KiB |
| `AFS_KEX_C512` | init_b | 41277 | 1912 KiB | 1980 KiB |
| `AFS_KEX_C512` | pass1 | 41277 | 1920 KiB | 2012 KiB |
| `AFS_KEX_C512` | pass2 | 41277 | 1908 KiB | 1976 KiB |
| `AFS_KEX_C512` | pass3 | 41277 | 1916 KiB | 1984 KiB |
| `AFS_KEX_C512` | pass4 | 41277 | 1920 KiB | 1988 KiB |
| `AFS_KEX_C512` | derive_a | 41277 | 1908 KiB | 1976 KiB |
| `AFS_KEX_C512` | derive_b | 41277 | 1928 KiB | 1996 KiB |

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
| `AFS_KEX_C128` | exchange | 63% | 1.0% | drng 6, pseudoXOF 88.3, sm3hash 6 |
| `AFS_KEX_C256` | exchange | 73% | 0.5% | drng 6, pseudoXOF 249, pseudohash 6 |
| `AFS_KEX_C512` | exchange | 76% | 0.2% | drng 6, pseudoXOF 248, pseudohash 6 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `AFS_KEX_C128` | KAT 日志 (sha256 `44a7a639ded42986…`) | `kat/kex-02/AFS_KEX_C128.log` |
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
| `AFS_KEX_C256` | KAT 日志 (sha256 `5ad0fe3331e2a187…`) | `kat/kex-02/AFS_KEX_C256.log` |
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
| `AFS_KEX_C512` | KAT 日志 (sha256 `bfe24e66d2fb9898…`) | `kat/kex-02/AFS_KEX_C512.log` |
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
