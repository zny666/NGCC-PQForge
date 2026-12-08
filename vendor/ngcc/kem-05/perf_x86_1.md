# kem-05 BIKE-MLThre：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-05` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560843495362560.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：BIKE-MLThre
- 实测实现版本：参考实现
- 参数集：`BIKE_v2_128`, `BIKE_v2_256`, `BIKE_v2_512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | 第 12 代 Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 时钟 | 最高 2.10 GHz，调频策略为 performance，关闭睿频和 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 评测开始 / 结束时间（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

## 3. 功能测试（KAT）

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-05/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `BIKE_v2_128` | 指南 | PASS |
| `BIKE_v2_256` | 指南 | PASS |
| `BIKE_v2_512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `BIKE_v2_128` | 密钥生成 | 1.45 G | 691 ms | 1.45 | 691 ms | 100 (5 × 20) |
| `BIKE_v2_128` | 封装 | 13.48 M | 6.47 ms | 155 | 6.46 ms | 950 (5 × 190) |
| `BIKE_v2_128` | 解封装 | 88.85 M | 42.8 ms | 23.3 | 42.8 ms | 120 (5 × 24) |
| `BIKE_v2_256` | 密钥生成 | 15.62 G | 7.5 s | 0.133 | 7.5 s | 100 (5 × 20) |
| `BIKE_v2_256` | 封装 | 88.31 M | 42.2 ms | 23.7 | 42.4 ms | 130 (5 × 26) |
| `BIKE_v2_256` | 解封装 | 454.96 M | 218 ms | 4.59 | 218 ms | 100 (5 × 20) |
| `BIKE_v2_512` | 密钥生成 | 211.25 G | 101 s | 0.00986 | 101 s | 5 (5 × 1) |
| `BIKE_v2_512` | 封装 | 660.20 M | 317 ms | 3.16 | 315 ms | 100 (5 × 20) |
| `BIKE_v2_512` | 解封装 | 3.27 G | 1.57 s | 0.636 | 1.57 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `BIKE_v2_128` | 密钥生成 | 71313 | 3996 KiB | 6708 KiB |
| `BIKE_v2_128` | 封装 | 71313 | 6632 KiB | 6696 KiB |
| `BIKE_v2_128` | 解封装 | 71313 | 6780 KiB | 6872 KiB |
| `BIKE_v2_256` | 密钥生成 | 128497 | 4056 KiB | 6788 KiB |
| `BIKE_v2_256` | 封装 | 128497 | 6696 KiB | 6764 KiB |
| `BIKE_v2_256` | 解封装 | 128497 | 7148 KiB | 7224 KiB |
| `BIKE_v2_512` | 密钥生成 | 346521 | 4104 KiB | 6920 KiB |
| `BIKE_v2_512` | 封装 | 346521 | 6820 KiB | 6892 KiB |
| `BIKE_v2_512` | 解封装 | 346521 | 8688 KiB | 8824 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `BIKE_v2_128` | 1541 | 3114 | 1573 | 32 |
| `BIKE_v2_256` | 5122 | 10276 | 5154 | 32 |
| `BIKE_v2_512` | 18751 | 37566 | 18815 | 64 |

## 对称密码原语

调研 (`../performance/symmetric-survey.md`)结论：**混合**；哈希／XOF 通过 ICCS；仅在 -DNIST_RAND 下种子来自 NIST AES-256-CTR-DRBG（OpenSSL），否则使用 libc rand()

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `BIKE_v2_128` | 密钥生成 | 0.0% | 0.0% | drng 1, pseudoXOF 1 |
| `BIKE_v2_128` | 封装 | 1.2% | 0.1% | drng 1, pseudoXOF 1, sm3hash 2 |
| `BIKE_v2_128` | 解封装 | 0.2% | 0.0% | pseudoXOF 1, sm3hash 2 |
| `BIKE_v2_256` | 密钥生成 | 0.0% | 0.0% | drng 1, pseudoXOF 1 |
| `BIKE_v2_256` | 封装 | 0.5% | 0.0% | drng 1, pseudoXOF 1, sm3hash 2 |
| `BIKE_v2_256` | 解封装 | 0.1% | 0.0% | pseudoXOF 1, sm3hash 2 |
| `BIKE_v2_512` | 密钥生成 | 0.0% | 0.0% | drng 1, pseudoXOF 1 |
| `BIKE_v2_512` | 封装 | 0.4% | 0.0% | drng 1, pseudoXOF 1, pseudohash 2 |
| `BIKE_v2_512` | 解封装 | 0.1% | 0.0% | pseudoXOF 1, pseudohash 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `BIKE_v2_128` | KAT 日志（sha256 `eaf955d2d6739b44…`） | `kat/kem-05/BIKE_v2_128.log` |
| `BIKE_v2_128` | 解封装计时 | `records/kem-05/BIKE_v2_128__dec.json` |
| `BIKE_v2_128` | 封装计时 | `records/kem-05/BIKE_v2_128__enc.json` |
| `BIKE_v2_128` | 密钥生成计时 | `records/kem-05/BIKE_v2_128__keygen.json` |
| `BIKE_v2_128` | 解封装哈希剖析 | `profile/kem-05/BIKE_v2_128__dec.json` |
| `BIKE_v2_128` | 封装哈希剖析 | `profile/kem-05/BIKE_v2_128__enc.json` |
| `BIKE_v2_128` | 密钥生成哈希剖析 | `profile/kem-05/BIKE_v2_128__keygen.json` |
| `BIKE_v2_256` | KAT 日志（sha256 `e9a8fb8ee88cbd6f…`） | `kat/kem-05/BIKE_v2_256.log` |
| `BIKE_v2_256` | 解封装计时 | `records/kem-05/BIKE_v2_256__dec.json` |
| `BIKE_v2_256` | 封装计时 | `records/kem-05/BIKE_v2_256__enc.json` |
| `BIKE_v2_256` | 密钥生成计时 | `records/kem-05/BIKE_v2_256__keygen.json` |
| `BIKE_v2_256` | 解封装哈希剖析 | `profile/kem-05/BIKE_v2_256__dec.json` |
| `BIKE_v2_256` | 封装哈希剖析 | `profile/kem-05/BIKE_v2_256__enc.json` |
| `BIKE_v2_256` | 密钥生成哈希剖析 | `profile/kem-05/BIKE_v2_256__keygen.json` |
| `BIKE_v2_512` | KAT 日志（sha256 `16e22ef8d7848fd6…`） | `kat/kem-05/BIKE_v2_512.log` |
| `BIKE_v2_512` | 解封装计时 | `records/kem-05/BIKE_v2_512__dec.json` |
| `BIKE_v2_512` | 封装计时 | `records/kem-05/BIKE_v2_512__enc.json` |
| `BIKE_v2_512` | 密钥生成计时 | `records/kem-05/BIKE_v2_512__keygen.json` |
| `BIKE_v2_512` | 解封装哈希剖析 | `profile/kem-05/BIKE_v2_512__dec.json` |
| `BIKE_v2_512` | 封装哈希剖析 | `profile/kem-05/BIKE_v2_512__enc.json` |
| `BIKE_v2_512` | 密钥生成哈希剖析 | `profile/kem-05/BIKE_v2_512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
