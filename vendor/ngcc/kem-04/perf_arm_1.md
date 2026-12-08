# kem-04 BAG-Piglet：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-04` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560843373727744.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：BAG-Piglet
- 实测实现版本：参考实现
- 参数集：`bag_piglet_128`, `bag_piglet_256`, `bag_piglet_384`, `bag_piglet_512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-04/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `bag_piglet_128` | 指南 | PASS |
| `bag_piglet_256` | 指南 | PASS |
| `bag_piglet_384` | 指南 | PASS |
| `bag_piglet_512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `bag_piglet_128` | 密钥生成 | 1.47 M | 546 µs | 1.83e+03 | 547 µs | 5510 (5 × 1102) |
| `bag_piglet_128` | 封装 | 3.12 M | 1.16 ms | 864 | 1.15 ms | 2730 (5 × 546) |
| `bag_piglet_128` | 解封装 | 10.84 M | 4.02 ms | 249 | 4.02 ms | 750 (5 × 150) |
| `bag_piglet_256` | 密钥生成 | 7.00 M | 2.6 ms | 385 | 2.6 ms | 1045 (5 × 209) |
| `bag_piglet_256` | 封装 | 22.44 M | 8.32 ms | 120 | 8.32 ms | 385 (5 × 77) |
| `bag_piglet_256` | 解封装 | 78.47 M | 29.1 ms | 34.4 | 29.1 ms | 105 (5 × 21) |
| `bag_piglet_384` | 密钥生成 | 19.41 M | 7.2 ms | 139 | 7.21 ms | 440 (5 × 88) |
| `bag_piglet_384` | 封装 | 53.70 M | 19.9 ms | 50.2 | 20 ms | 155 (5 × 31) |
| `bag_piglet_384` | 解封装 | 207.37 M | 76.9 ms | 13 | 76.7 ms | 100 (5 × 20) |
| `bag_piglet_512` | 密钥生成 | 92.55 M | 34.3 ms | 29.1 | 34.3 ms | 100 (5 × 20) |
| `bag_piglet_512` | 封装 | 205.64 M | 76.3 ms | 13.1 | 76.3 ms | 100 (5 × 20) |
| `bag_piglet_512` | 解封装 | 690.75 M | 256 ms | 3.9 | 256 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `bag_piglet_128` | 密钥生成 | 65984 | 1456 KiB | 1564 KiB |
| `bag_piglet_128` | 封装 | 65984 | 1496 KiB | 1572 KiB |
| `bag_piglet_128` | 解封装 | 65984 | 1516 KiB | 1592 KiB |
| `bag_piglet_256` | 密钥生成 | 67416 | 1456 KiB | 1576 KiB |
| `bag_piglet_256` | 封装 | 67416 | 1512 KiB | 1580 KiB |
| `bag_piglet_256` | 解封装 | 67416 | 3616 KiB | 3680 KiB |
| `bag_piglet_384` | 密钥生成 | 71848 | 1460 KiB | 1684 KiB |
| `bag_piglet_384` | 封装 | 71848 | 3572 KiB | 3636 KiB |
| `bag_piglet_384` | 解封装 | 71848 | 1680 KiB | 1784 KiB |
| `bag_piglet_512` | 密钥生成 | 70592 | 1464 KiB | 3968 KiB |
| `bag_piglet_512` | 封装 | 70592 | 4040 KiB | 4104 KiB |
| `bag_piglet_512` | 解封装 | 70592 | 2296 KiB | 2360 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `bag_piglet_128` | 522 | 16 | 1027 | 16 |
| `bag_piglet_256` | 1573 | 32 | 3097 | 32 |
| `bag_piglet_384` | 2778 | 48 | 5475 | 48 |
| `bag_piglet_512` | 4158 | 64 | 8204 | 64 |

## 对称密码原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；`*_using_shake` 名称实际解析 pseudoXOF 输出；AES-256-CTR 不可达；DRNG 仅在 -DBAG_PIGLET_KAT 下使用

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `bag_piglet_128` | 密钥生成 | 54% | 0.3% | drng 1, pseudoXOF 4 |
| `bag_piglet_128` | 封装 | 18% | 0.6% | drng 4, pseudoXOF 5 |
| `bag_piglet_128` | 解封装 | 15% | 0.0% | pseudoXOF 10 |
| `bag_piglet_256` | 密钥生成 | 23% | 0.1% | drng 1, pseudoXOF 4 |
| `bag_piglet_256` | 封装 | 5.2% | 0.1% | drng 5, pseudoXOF 5 |
| `bag_piglet_256` | 解封装 | 4.2% | 0.0% | pseudoXOF 10 |
| `bag_piglet_384` | 密钥生成 | 33% | 0.0% | drng 1, pseudoXOF 4 |
| `bag_piglet_384` | 封装 | 8.7% | 0.0% | drng 5, pseudoXOF 5 |
| `bag_piglet_384` | 解封装 | 6.4% | 0.0% | pseudoXOF 10 |
| `bag_piglet_512` | 密钥生成 | 53% | 0.0% | drng 1, pseudoXOF 4 |
| `bag_piglet_512` | 封装 | 16% | 0.0% | drng 5, pseudoXOF 5 |
| `bag_piglet_512` | 解封装 | 14% | 0.0% | pseudoXOF 10 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `bag_piglet_128` | KAT 日志（sha256 `d578dd0c28ef010d…`） | `kat/kem-04/bag_piglet_128.log` |
| `bag_piglet_128` | 解封装计时 | `records/kem-04/bag_piglet_128__dec.json` |
| `bag_piglet_128` | 封装计时 | `records/kem-04/bag_piglet_128__enc.json` |
| `bag_piglet_128` | 密钥生成计时 | `records/kem-04/bag_piglet_128__keygen.json` |
| `bag_piglet_128` | 解封装哈希剖析 | `profile/kem-04/bag_piglet_128__dec.json` |
| `bag_piglet_128` | 封装哈希剖析 | `profile/kem-04/bag_piglet_128__enc.json` |
| `bag_piglet_128` | 密钥生成哈希剖析 | `profile/kem-04/bag_piglet_128__keygen.json` |
| `bag_piglet_256` | KAT 日志（sha256 `d6120009f7d2f065…`） | `kat/kem-04/bag_piglet_256.log` |
| `bag_piglet_256` | 解封装计时 | `records/kem-04/bag_piglet_256__dec.json` |
| `bag_piglet_256` | 封装计时 | `records/kem-04/bag_piglet_256__enc.json` |
| `bag_piglet_256` | 密钥生成计时 | `records/kem-04/bag_piglet_256__keygen.json` |
| `bag_piglet_256` | 解封装哈希剖析 | `profile/kem-04/bag_piglet_256__dec.json` |
| `bag_piglet_256` | 封装哈希剖析 | `profile/kem-04/bag_piglet_256__enc.json` |
| `bag_piglet_256` | 密钥生成哈希剖析 | `profile/kem-04/bag_piglet_256__keygen.json` |
| `bag_piglet_384` | KAT 日志（sha256 `36f552ecddbeb3ca…`） | `kat/kem-04/bag_piglet_384.log` |
| `bag_piglet_384` | 解封装计时 | `records/kem-04/bag_piglet_384__dec.json` |
| `bag_piglet_384` | 封装计时 | `records/kem-04/bag_piglet_384__enc.json` |
| `bag_piglet_384` | 密钥生成计时 | `records/kem-04/bag_piglet_384__keygen.json` |
| `bag_piglet_384` | 解封装哈希剖析 | `profile/kem-04/bag_piglet_384__dec.json` |
| `bag_piglet_384` | 封装哈希剖析 | `profile/kem-04/bag_piglet_384__enc.json` |
| `bag_piglet_384` | 密钥生成哈希剖析 | `profile/kem-04/bag_piglet_384__keygen.json` |
| `bag_piglet_512` | KAT 日志（sha256 `4b5a94e407d287a8…`） | `kat/kem-04/bag_piglet_512.log` |
| `bag_piglet_512` | 解封装计时 | `records/kem-04/bag_piglet_512__dec.json` |
| `bag_piglet_512` | 封装计时 | `records/kem-04/bag_piglet_512__enc.json` |
| `bag_piglet_512` | 密钥生成计时 | `records/kem-04/bag_piglet_512__keygen.json` |
| `bag_piglet_512` | 解封装哈希剖析 | `profile/kem-04/bag_piglet_512__dec.json` |
| `bag_piglet_512` | 封装哈希剖析 | `profile/kem-04/bag_piglet_512__enc.json` |
| `bag_piglet_512` | 密钥生成哈希剖析 | `profile/kem-04/bag_piglet_512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
