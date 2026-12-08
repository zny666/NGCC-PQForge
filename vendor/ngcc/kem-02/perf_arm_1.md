# kem-02 Amoeba：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-02` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560843117875200.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Amoeba
- 实测实现版本：参考实现
- 参数集：`Amoeba128`, `Amoeba192`, `Amoeba256`, `Amoeba384`, `Amoeba512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-02/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Amoeba128` | 指南 | PASS |
| `Amoeba192` | 指南 | PASS |
| `Amoeba256` | 指南 | PASS |
| `Amoeba384` | 指南 | PASS |
| `Amoeba512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `Amoeba128` | 密钥生成 | 329.5 k | 122 µs | 8.18e+03 | 122 µs | 24430 (5 × 4886) |
| `Amoeba128` | 封装 | 448.5 k | 166 µs | 6.01e+03 | 166 µs | 18630 (5 × 3726) |
| `Amoeba128` | 解封装 | 492.2 k | 183 µs | 5.48e+03 | 182 µs | 16990 (5 × 3398) |
| `Amoeba192` | 密钥生成 | 448.4 k | 166 µs | 6.01e+03 | 166 µs | 18100 (5 × 3620) |
| `Amoeba192` | 封装 | 622.2 k | 231 µs | 4.33e+03 | 231 µs | 13560 (5 × 2712) |
| `Amoeba192` | 解封装 | 689.0 k | 256 µs | 3.91e+03 | 255 µs | 12230 (5 × 2446) |
| `Amoeba256` | 密钥生成 | 541.3 k | 201 µs | 4.98e+03 | 199 µs | 14235 (5 × 2847) |
| `Amoeba256` | 封装 | 721.2 k | 268 µs | 3.74e+03 | 267 µs | 11700 (5 × 2340) |
| `Amoeba256` | 解封装 | 808.7 k | 300 µs | 3.33e+03 | 300 µs | 7865 (5 × 1573) |
| `Amoeba384` | 密钥生成 | 799.6 k | 297 µs | 3.37e+03 | 295 µs | 9950 (5 × 1990) |
| `Amoeba384` | 封装 | 1.07 M | 398 µs | 2.51e+03 | 397 µs | 7830 (5 × 1566) |
| `Amoeba384` | 解封装 | 1.21 M | 447 µs | 2.24e+03 | 447 µs | 6890 (5 × 1378) |
| `Amoeba512` | 密钥生成 | 1.05 M | 388 µs | 2.58e+03 | 388 µs | 7770 (5 × 1554) |
| `Amoeba512` | 封装 | 1.40 M | 520 µs | 1.92e+03 | 519 µs | 5820 (5 × 1164) |
| `Amoeba512` | 解封装 | 1.59 M | 589 µs | 1.7e+03 | 589 µs | 5310 (5 × 1062) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Amoeba128` | 密钥生成 | 46780 | 1436 KiB | 1508 KiB |
| `Amoeba128` | 封装 | 46780 | 1448 KiB | 1516 KiB |
| `Amoeba128` | 解封装 | 46780 | 1452 KiB | 1520 KiB |
| `Amoeba192` | 密钥生成 | 46956 | 1440 KiB | 1512 KiB |
| `Amoeba192` | 封装 | 46956 | 1460 KiB | 1524 KiB |
| `Amoeba192` | 解封装 | 46956 | 1460 KiB | 1524 KiB |
| `Amoeba256` | 密钥生成 | 46940 | 1440 KiB | 1520 KiB |
| `Amoeba256` | 封装 | 46940 | 1468 KiB | 1536 KiB |
| `Amoeba256` | 解封装 | 46940 | 1468 KiB | 1536 KiB |
| `Amoeba384` | 密钥生成 | 47100 | 1444 KiB | 1532 KiB |
| `Amoeba384` | 封装 | 47100 | 1484 KiB | 1552 KiB |
| `Amoeba384` | 解封装 | 47100 | 1488 KiB | 1556 KiB |
| `Amoeba512` | 密钥生成 | 47148 | 1448 KiB | 1544 KiB |
| `Amoeba512` | 封装 | 47148 | 1504 KiB | 1572 KiB |
| `Amoeba512` | 解封装 | 47148 | 1508 KiB | 1576 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `Amoeba128` | 784 | 1712 | 1047 | 64 |
| `Amoeba192` | 1144 | 2504 | 1581 | 64 |
| `Amoeba256` | 1648 | 3440 | 1833 | 64 |
| `Amoeba384` | 2440 | 5096 | 2769 | 64 |
| `Amoeba512` | 3520 | 7040 | 3914 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `Amoeba128` | 密钥生成 | 81% | 3.4% | drng 2, pseudoXOF 20.5 |
| `Amoeba128` | 封装 | 79% | 1.2% | drng 1, pseudoXOF 23, sm3hash 4 |
| `Amoeba128` | 解封装 | 73% | 0.0% | pseudoXOF 23, sm3hash 4 |
| `Amoeba192` | 密钥生成 | 80% | 2.5% | drng 2, pseudoXOF 23.5 |
| `Amoeba192` | 封装 | 79% | 0.9% | drng 1, pseudoXOF 26, sm3hash 4 |
| `Amoeba192` | 解封装 | 71% | 0.0% | pseudoXOF 26, sm3hash 4 |
| `Amoeba256` | 密钥生成 | 79% | 2.0% | drng 2, pseudoXOF 26.5 |
| `Amoeba256` | 封装 | 76% | 0.8% | drng 1, pseudoXOF 28, sm3hash 4 |
| `Amoeba256` | 解封装 | 68% | 0.0% | pseudoXOF 28, sm3hash 4 |
| `Amoeba384` | 密钥生成 | 79% | 1.4% | drng 2, pseudoXOF 36.5 |
| `Amoeba384` | 封装 | 76% | 0.5% | drng 1, pseudoXOF 38, sm3hash 4 |
| `Amoeba384` | 解封装 | 67% | 0.0% | pseudoXOF 38, sm3hash 4 |
| `Amoeba512` | 密钥生成 | 78% | 1.1% | drng 2, pseudoXOF 46.6 |
| `Amoeba512` | 封装 | 75% | 0.4% | drng 1, pseudoXOF 47, sm3hash 4 |
| `Amoeba512` | 解封装 | 66% | 0.0% | pseudoXOF 47, sm3hash 4 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Amoeba128` | KAT 日志（sha256 `c069c1acff6568af…`） | `kat/kem-02/Amoeba128.log` |
| `Amoeba128` | 解封装计时 | `records/kem-02/Amoeba128__dec.json` |
| `Amoeba128` | 封装计时 | `records/kem-02/Amoeba128__enc.json` |
| `Amoeba128` | 密钥生成计时 | `records/kem-02/Amoeba128__keygen.json` |
| `Amoeba128` | 解封装哈希剖析 | `profile/kem-02/Amoeba128__dec.json` |
| `Amoeba128` | 封装哈希剖析 | `profile/kem-02/Amoeba128__enc.json` |
| `Amoeba128` | 密钥生成哈希剖析 | `profile/kem-02/Amoeba128__keygen.json` |
| `Amoeba192` | KAT 日志（sha256 `ac9ab896ac650fc9…`） | `kat/kem-02/Amoeba192.log` |
| `Amoeba192` | 解封装计时 | `records/kem-02/Amoeba192__dec.json` |
| `Amoeba192` | 封装计时 | `records/kem-02/Amoeba192__enc.json` |
| `Amoeba192` | 密钥生成计时 | `records/kem-02/Amoeba192__keygen.json` |
| `Amoeba192` | 解封装哈希剖析 | `profile/kem-02/Amoeba192__dec.json` |
| `Amoeba192` | 封装哈希剖析 | `profile/kem-02/Amoeba192__enc.json` |
| `Amoeba192` | 密钥生成哈希剖析 | `profile/kem-02/Amoeba192__keygen.json` |
| `Amoeba256` | KAT 日志（sha256 `11335a6ea68b71c8…`） | `kat/kem-02/Amoeba256.log` |
| `Amoeba256` | 解封装计时 | `records/kem-02/Amoeba256__dec.json` |
| `Amoeba256` | 封装计时 | `records/kem-02/Amoeba256__enc.json` |
| `Amoeba256` | 密钥生成计时 | `records/kem-02/Amoeba256__keygen.json` |
| `Amoeba256` | 解封装哈希剖析 | `profile/kem-02/Amoeba256__dec.json` |
| `Amoeba256` | 封装哈希剖析 | `profile/kem-02/Amoeba256__enc.json` |
| `Amoeba256` | 密钥生成哈希剖析 | `profile/kem-02/Amoeba256__keygen.json` |
| `Amoeba384` | KAT 日志（sha256 `e13fb3e66bab01a0…`） | `kat/kem-02/Amoeba384.log` |
| `Amoeba384` | 解封装计时 | `records/kem-02/Amoeba384__dec.json` |
| `Amoeba384` | 封装计时 | `records/kem-02/Amoeba384__enc.json` |
| `Amoeba384` | 密钥生成计时 | `records/kem-02/Amoeba384__keygen.json` |
| `Amoeba384` | 解封装哈希剖析 | `profile/kem-02/Amoeba384__dec.json` |
| `Amoeba384` | 封装哈希剖析 | `profile/kem-02/Amoeba384__enc.json` |
| `Amoeba384` | 密钥生成哈希剖析 | `profile/kem-02/Amoeba384__keygen.json` |
| `Amoeba512` | KAT 日志（sha256 `4aeac966c6f66723…`） | `kat/kem-02/Amoeba512.log` |
| `Amoeba512` | 解封装计时 | `records/kem-02/Amoeba512__dec.json` |
| `Amoeba512` | 封装计时 | `records/kem-02/Amoeba512__enc.json` |
| `Amoeba512` | 密钥生成计时 | `records/kem-02/Amoeba512__keygen.json` |
| `Amoeba512` | 解封装哈希剖析 | `profile/kem-02/Amoeba512__dec.json` |
| `Amoeba512` | 封装哈希剖析 | `profile/kem-02/Amoeba512__enc.json` |
| `Amoeba512` | 密钥生成哈希剖析 | `profile/kem-02/Amoeba512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
