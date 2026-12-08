# kem-08 BW-KEM：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-08` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560843877044224.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：BW-KEM
- 实测实现版本：参考实现
- 参数集：`BW_KEM_C128`, `BW_KEM_C256`, `BW_KEM_C512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-08/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `BW_KEM_C128` | 指南 | PASS |
| `BW_KEM_C256` | 指南 | PASS |
| `BW_KEM_C512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `BW_KEM_C128` | 密钥生成 | 219.7 k | 81.5 µs | 1.23e+04 | 81.1 µs | 35480 (5 × 7096) |
| `BW_KEM_C128` | 封装 | 248.0 k | 92 µs | 1.09e+04 | 91.8 µs | 33175 (5 × 6635) |
| `BW_KEM_C128` | 解封装 | 286.9 k | 106 µs | 9.39e+03 | 106 µs | 28990 (5 × 5798) |
| `BW_KEM_C256` | 密钥生成 | 559.9 k | 208 µs | 4.81e+03 | 208 µs | 13730 (5 × 2746) |
| `BW_KEM_C256` | 封装 | 570.2 k | 212 µs | 4.73e+03 | 211 µs | 14670 (5 × 2934) |
| `BW_KEM_C256` | 解封装 | 654.4 k | 243 µs | 4.12e+03 | 243 µs | 12730 (5 × 2546) |
| `BW_KEM_C512` | 密钥生成 | 1.94 M | 718 µs | 1.39e+03 | 716 µs | 4225 (5 × 845) |
| `BW_KEM_C512` | 封装 | 1.97 M | 730 µs | 1.37e+03 | 730 µs | 4255 (5 × 851) |
| `BW_KEM_C512` | 解封装 | 2.23 M | 828 µs | 1.21e+03 | 827 µs | 3810 (5 × 762) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `BW_KEM_C128` | 密钥生成 | 27136 | 1420 KiB | 1492 KiB |
| `BW_KEM_C128` | 封装 | 27136 | 1428 KiB | 1492 KiB |
| `BW_KEM_C128` | 解封装 | 27136 | 1428 KiB | 1492 KiB |
| `BW_KEM_C256` | 密钥生成 | 33472 | 1428 KiB | 1504 KiB |
| `BW_KEM_C256` | 封装 | 33472 | 1444 KiB | 1508 KiB |
| `BW_KEM_C256` | 解封装 | 33472 | 1444 KiB | 1512 KiB |
| `BW_KEM_C512` | 密钥生成 | 38936 | 1440 KiB | 1536 KiB |
| `BW_KEM_C512` | 封装 | 38936 | 3516 KiB | 3580 KiB |
| `BW_KEM_C512` | 解封装 | 38936 | 1480 KiB | 1544 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `BW_KEM_C128` | 784 | 1585 | 768 | 16 |
| `BW_KEM_C256` | 1568 | 3169 | 1440 | 32 |
| `BW_KEM_C512` | 3136 | 6337 | 2944 | 64 |

## 对称密码原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；优化 AVX2 auxfunc.c 增加了 SM3 计数器块快速路径

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `BW_KEM_C128` | 密钥生成 | 72% | 2.0% | drng 1, pseudoXOF 8.02, sm3hash 1 |
| `BW_KEM_C128` | 封装 | 69% | 1.8% | drng 1, pseudoXOF 9, sm3hash 1 |
| `BW_KEM_C128` | 解封装 | 66% | 0.0% | pseudoXOF 10, sm3hash 1 |
| `BW_KEM_C256` | 密钥生成 | 78% | 1.0% | drng 1, pseudoXOF 24.1, pseudohash 1 |
| `BW_KEM_C256` | 封装 | 78% | 0.7% | drng 1, pseudoXOF 25, pseudohash 1 |
| `BW_KEM_C256` | 解封装 | 72% | 0.0% | pseudoXOF 26, pseudohash 1 |
| `BW_KEM_C512` | 密钥生成 | 83% | 0.4% | drng 1, pseudoXOF 24, pseudohash 1 |
| `BW_KEM_C512` | 封装 | 83% | 0.3% | drng 1, pseudoXOF 25, pseudohash 1 |
| `BW_KEM_C512` | 解封装 | 78% | 0.0% | pseudoXOF 26, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `BW_KEM_C128` | KAT 日志（sha256 `8c140920e969690b…`） | `kat/kem-08/BW_KEM_C128.log` |
| `BW_KEM_C128` | 解封装计时 | `records/kem-08/BW_KEM_C128__dec.json` |
| `BW_KEM_C128` | 封装计时 | `records/kem-08/BW_KEM_C128__enc.json` |
| `BW_KEM_C128` | 密钥生成计时 | `records/kem-08/BW_KEM_C128__keygen.json` |
| `BW_KEM_C128` | 解封装哈希剖析 | `profile/kem-08/BW_KEM_C128__dec.json` |
| `BW_KEM_C128` | 封装哈希剖析 | `profile/kem-08/BW_KEM_C128__enc.json` |
| `BW_KEM_C128` | 密钥生成哈希剖析 | `profile/kem-08/BW_KEM_C128__keygen.json` |
| `BW_KEM_C256` | KAT 日志（sha256 `560e3227b48fc50a…`） | `kat/kem-08/BW_KEM_C256.log` |
| `BW_KEM_C256` | 解封装计时 | `records/kem-08/BW_KEM_C256__dec.json` |
| `BW_KEM_C256` | 封装计时 | `records/kem-08/BW_KEM_C256__enc.json` |
| `BW_KEM_C256` | 密钥生成计时 | `records/kem-08/BW_KEM_C256__keygen.json` |
| `BW_KEM_C256` | 解封装哈希剖析 | `profile/kem-08/BW_KEM_C256__dec.json` |
| `BW_KEM_C256` | 封装哈希剖析 | `profile/kem-08/BW_KEM_C256__enc.json` |
| `BW_KEM_C256` | 密钥生成哈希剖析 | `profile/kem-08/BW_KEM_C256__keygen.json` |
| `BW_KEM_C512` | KAT 日志（sha256 `d45e123027089069…`） | `kat/kem-08/BW_KEM_C512.log` |
| `BW_KEM_C512` | 解封装计时 | `records/kem-08/BW_KEM_C512__dec.json` |
| `BW_KEM_C512` | 封装计时 | `records/kem-08/BW_KEM_C512__enc.json` |
| `BW_KEM_C512` | 密钥生成计时 | `records/kem-08/BW_KEM_C512__keygen.json` |
| `BW_KEM_C512` | 解封装哈希剖析 | `profile/kem-08/BW_KEM_C512__dec.json` |
| `BW_KEM_C512` | 封装哈希剖析 | `profile/kem-08/BW_KEM_C512__enc.json` |
| `BW_KEM_C512` | 密钥生成哈希剖析 | `profile/kem-08/BW_KEM_C512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
