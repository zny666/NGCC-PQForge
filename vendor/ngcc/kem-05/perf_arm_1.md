# kem-05 BIKE-MLThre：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-05` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560843495362560.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：BIKE-MLThre
- 实测实现版本：参考实现
- 参数集：`BIKE_v2_128`, `BIKE_v2_256`, `BIKE_v2_512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 时钟 | 固定 2.71 GHz（调频策略为 performance，最低频率 = 最高频率），关闭加速，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 评测开始 / 结束时间（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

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
| `BIKE_v2_128` | 密钥生成 | 1.04 G | 385 ms | 2.6 | 385 ms | 100 (5 × 20) |
| `BIKE_v2_128` | 封装 | 9.17 M | 3.4 ms | 294 | 3.47 ms | 895 (5 × 179) |
| `BIKE_v2_128` | 解封装 | 51.48 M | 19.1 ms | 52.4 | 19.1 ms | 165 (5 × 33) |
| `BIKE_v2_256` | 密钥生成 | 11.94 G | 4.43 s | 0.226 | 4.43 s | 85 (5 × 17) |
| `BIKE_v2_256` | 封装 | 65.07 M | 24.1 ms | 41.4 | 24.2 ms | 135 (5 × 27) |
| `BIKE_v2_256` | 解封装 | 361.68 M | 134 ms | 7.45 | 134 ms | 100 (5 × 20) |
| `BIKE_v2_512` | 密钥生成 | 160.30 G | 59.5 s | 0.0168 | 59.5 s | 5 (5 × 1) |
| `BIKE_v2_512` | 封装 | 476.64 M | 177 ms | 5.66 | 177 ms | 100 (5 × 20) |
| `BIKE_v2_512` | 解封装 | 2.58 G | 956 ms | 1.05 | 956 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `BIKE_v2_128` | 密钥生成 | 67564 | 3300 KiB | 6188 KiB |
| `BIKE_v2_128` | 封装 | 67564 | 8120 KiB | 8184 KiB |
| `BIKE_v2_128` | 解封装 | 67564 | 8072 KiB | 8136 KiB |
| `BIKE_v2_256` | 密钥生成 | 125188 | 3312 KiB | 8216 KiB |
| `BIKE_v2_256` | 封装 | 125188 | 8188 KiB | 8252 KiB |
| `BIKE_v2_256` | 解封装 | 125188 | 6608 KiB | 6672 KiB |
| `BIKE_v2_512` | 密钥生成 | 343756 | 3368 KiB | 6380 KiB |
| `BIKE_v2_512` | 封装 | 343756 | 8064 KiB | 8128 KiB |
| `BIKE_v2_512` | 解封装 | 343756 | 10380 KiB | 10444 KiB |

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
| `BIKE_v2_128` | 封装 | 1.3% | 0.1% | drng 1, pseudoXOF 1, sm3hash 2 |
| `BIKE_v2_128` | 解封装 | 0.2% | 0.0% | pseudoXOF 1, sm3hash 2 |
| `BIKE_v2_256` | 密钥生成 | 0.0% | 0.0% | drng 1, pseudoXOF 1 |
| `BIKE_v2_256` | 封装 | 0.6% | 0.0% | drng 1, pseudoXOF 1, sm3hash 2 |
| `BIKE_v2_256` | 解封装 | 0.1% | 0.0% | pseudoXOF 1, sm3hash 2 |
| `BIKE_v2_512` | 密钥生成 | 0.0% | 0.0% | drng 1, pseudoXOF 1 |
| `BIKE_v2_512` | 封装 | 0.5% | 0.0% | drng 1, pseudoXOF 1, pseudohash 2 |
| `BIKE_v2_512` | 解封装 | 0.1% | 0.0% | pseudoXOF 1, pseudohash 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `BIKE_v2_128` | KAT 日志（sha256 `78d3649e557ea9da…`） | `kat/kem-05/BIKE_v2_128.log` |
| `BIKE_v2_128` | 解封装计时 | `records/kem-05/BIKE_v2_128__dec.json` |
| `BIKE_v2_128` | 封装计时 | `records/kem-05/BIKE_v2_128__enc.json` |
| `BIKE_v2_128` | 密钥生成计时 | `records/kem-05/BIKE_v2_128__keygen.json` |
| `BIKE_v2_128` | 解封装哈希剖析 | `profile/kem-05/BIKE_v2_128__dec.json` |
| `BIKE_v2_128` | 封装哈希剖析 | `profile/kem-05/BIKE_v2_128__enc.json` |
| `BIKE_v2_128` | 密钥生成哈希剖析 | `profile/kem-05/BIKE_v2_128__keygen.json` |
| `BIKE_v2_256` | KAT 日志（sha256 `42c0169c38aae801…`） | `kat/kem-05/BIKE_v2_256.log` |
| `BIKE_v2_256` | 解封装计时 | `records/kem-05/BIKE_v2_256__dec.json` |
| `BIKE_v2_256` | 封装计时 | `records/kem-05/BIKE_v2_256__enc.json` |
| `BIKE_v2_256` | 密钥生成计时 | `records/kem-05/BIKE_v2_256__keygen.json` |
| `BIKE_v2_256` | 解封装哈希剖析 | `profile/kem-05/BIKE_v2_256__dec.json` |
| `BIKE_v2_256` | 封装哈希剖析 | `profile/kem-05/BIKE_v2_256__enc.json` |
| `BIKE_v2_256` | 密钥生成哈希剖析 | `profile/kem-05/BIKE_v2_256__keygen.json` |
| `BIKE_v2_512` | KAT 日志（sha256 `6c32a470a4783776…`） | `kat/kem-05/BIKE_v2_512.log` |
| `BIKE_v2_512` | 解封装计时 | `records/kem-05/BIKE_v2_512__dec.json` |
| `BIKE_v2_512` | 封装计时 | `records/kem-05/BIKE_v2_512__enc.json` |
| `BIKE_v2_512` | 密钥生成计时 | `records/kem-05/BIKE_v2_512__keygen.json` |
| `BIKE_v2_512` | 解封装哈希剖析 | `profile/kem-05/BIKE_v2_512__dec.json` |
| `BIKE_v2_512` | 封装哈希剖析 | `profile/kem-05/BIKE_v2_512__enc.json` |
| `BIKE_v2_512` | 密钥生成哈希剖析 | `profile/kem-05/BIKE_v2_512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
