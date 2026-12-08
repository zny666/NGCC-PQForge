# kem-14 DTRU：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-14` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844682350592.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：DTRU
- 实测实现版本：参考实现
- 参数集：`DTRU-648`, `DTRU-648-PACK_PK`, `DTRU-768`, `DTRU-768-PACK_PK`, `DTRU-1024`, `DTRU-1024-PACK_PK`, `DTRU-1536`, `DTRU-1536-PACK_PK`, `DTRU-2048`, `DTRU-2048-PACK_PK`, `DTRU-Light`, `DTRU-Prime`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-14/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `DTRU-648` | 指南 | PASS |
| `DTRU-648-PACK_PK` | 指南 | PASS |
| `DTRU-768` | 指南 | PASS |
| `DTRU-768-PACK_PK` | 指南 | PASS |
| `DTRU-1024` | 指南 | PASS |
| `DTRU-1024-PACK_PK` | 指南 | PASS |
| `DTRU-1536` | 指南 | PASS |
| `DTRU-1536-PACK_PK` | 指南 | PASS |
| `DTRU-2048` | 指南 | PASS |
| `DTRU-2048-PACK_PK` | 指南 | PASS |
| `DTRU-Light` | 指南 | PASS |
| `DTRU-Prime` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `DTRU-648` | 密钥生成 | 241.9 k | 89.7 µs | 1.11e+04 | 89.7 µs | 26940 (5 × 5388) |
| `DTRU-648` | 封装 | 129.9 k | 48.2 µs | 2.07e+04 | 48.1 µs | 55365 (5 × 11073) |
| `DTRU-648` | 解封装 | 257.4 k | 95.5 µs | 1.05e+04 | 95.4 µs | 30655 (5 × 6131) |
| `DTRU-648-PACK_PK` | 密钥生成 | 245.3 k | 91 µs | 1.1e+04 | 91 µs | 31645 (5 × 6329) |
| `DTRU-648-PACK_PK` | 封装 | 140.5 k | 52.1 µs | 1.92e+04 | 52.1 µs | 57835 (5 × 11567) |
| `DTRU-648-PACK_PK` | 解封装 | 268.2 k | 99.5 µs | 1e+04 | 99.5 µs | 31190 (5 × 6238) |
| `DTRU-768` | 密钥生成 | 211.9 k | 78.6 µs | 1.27e+04 | 78.6 µs | 37210 (5 × 7442) |
| `DTRU-768` | 封装 | 150.1 k | 55.7 µs | 1.8e+04 | 55.7 µs | 54055 (5 × 10811) |
| `DTRU-768` | 解封装 | 282.4 k | 105 µs | 9.54e+03 | 104 µs | 29835 (5 × 5967) |
| `DTRU-768-PACK_PK` | 密钥生成 | 216.5 k | 80.4 µs | 1.24e+04 | 80.1 µs | 36530 (5 × 7306) |
| `DTRU-768-PACK_PK` | 封装 | 162.9 k | 60.4 µs | 1.65e+04 | 60.4 µs | 49385 (5 × 9877) |
| `DTRU-768-PACK_PK` | 解封装 | 294.4 k | 109 µs | 9.16e+03 | 109 µs | 28305 (5 × 5661) |
| `DTRU-1024` | 密钥生成 | 256.9 k | 95.3 µs | 1.05e+04 | 94.8 µs | 30365 (5 × 6073) |
| `DTRU-1024` | 封装 | 175.8 k | 65.3 µs | 1.53e+04 | 65.2 µs | 47105 (5 × 9421) |
| `DTRU-1024` | 解封装 | 341.4 k | 127 µs | 7.89e+03 | 127 µs | 24695 (5 × 4939) |
| `DTRU-1024-PACK_PK` | 密钥生成 | 261.5 k | 97 µs | 1.03e+04 | 97.1 µs | 29685 (5 × 5937) |
| `DTRU-1024-PACK_PK` | 封装 | 192.5 k | 71.4 µs | 1.4e+04 | 71.5 µs | 42405 (5 × 8481) |
| `DTRU-1024-PACK_PK` | 解封装 | 358.2 k | 133 µs | 7.52e+03 | 133 µs | 23520 (5 × 4704) |
| `DTRU-1536` | 密钥生成 | 341.5 k | 127 µs | 7.89e+03 | 126 µs | 23580 (5 × 4716) |
| `DTRU-1536` | 封装 | 297.4 k | 110 µs | 9.06e+03 | 110 µs | 28005 (5 × 5601) |
| `DTRU-1536` | 解封装 | 564.2 k | 209 µs | 4.78e+03 | 209 µs | 14930 (5 × 2986) |
| `DTRU-1536-PACK_PK` | 密钥生成 | 349.6 k | 130 µs | 7.71e+03 | 129 µs | 22515 (5 × 4503) |
| `DTRU-1536-PACK_PK` | 封装 | 322.1 k | 120 µs | 8.36e+03 | 120 µs | 24100 (5 × 4820) |
| `DTRU-1536-PACK_PK` | 解封装 | 589.7 k | 219 µs | 4.57e+03 | 219 µs | 14305 (5 × 2861) |
| `DTRU-2048` | 密钥生成 | 583.0 k | 216 µs | 4.62e+03 | 216 µs | 13550 (5 × 2710) |
| `DTRU-2048` | 封装 | 405.7 k | 151 µs | 6.64e+03 | 151 µs | 20360 (5 × 4072) |
| `DTRU-2048` | 解封装 | 775.2 k | 288 µs | 3.48e+03 | 287 µs | 10885 (5 × 2177) |
| `DTRU-2048-PACK_PK` | 密钥生成 | 595.0 k | 221 µs | 4.53e+03 | 220 µs | 13180 (5 × 2636) |
| `DTRU-2048-PACK_PK` | 封装 | 439.3 k | 163 µs | 6.13e+03 | 163 µs | 19165 (5 × 3833) |
| `DTRU-2048-PACK_PK` | 解封装 | 806.2 k | 299 µs | 3.34e+03 | 299 µs | 10215 (5 × 2043) |
| `DTRU-Light` | 密钥生成 | 91.1 k | 33.8 µs | 2.96e+04 | 33.7 µs | 81635 (5 × 16327) |
| `DTRU-Light` | 封装 | 75.3 k | 28 µs | 3.58e+04 | 27.9 µs | 100000 (5 × 20000) |
| `DTRU-Light` | 解封装 | 149.5 k | 55.5 µs | 1.8e+04 | 55.5 µs | 54985 (5 × 10997) |
| `DTRU-Prime` | 密钥生成 | 92.29 M | 34.2 ms | 29.2 | 34.2 ms | 100 (5 × 20) |
| `DTRU-Prime` | 封装 | 264.6 k | 98.2 µs | 1.02e+04 | 98.2 µs | 31455 (5 × 6291) |
| `DTRU-Prime` | 解封装 | 546.7 k | 203 µs | 4.93e+03 | 202 µs | 15470 (5 × 3094) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `DTRU-648` | 密钥生成 | 28620 | 1420 KiB | 1488 KiB |
| `DTRU-648` | 封装 | 28620 | 1424 KiB | 1488 KiB |
| `DTRU-648` | 解封装 | 28620 | 1432 KiB | 1496 KiB |
| `DTRU-648-PACK_PK` | 密钥生成 | 30516 | 1420 KiB | 1496 KiB |
| `DTRU-648-PACK_PK` | 封装 | 30516 | 1436 KiB | 1500 KiB |
| `DTRU-648-PACK_PK` | 解封装 | 30516 | 1440 KiB | 1504 KiB |
| `DTRU-768` | 密钥生成 | 27204 | 1416 KiB | 1484 KiB |
| `DTRU-768` | 封装 | 27204 | 1420 KiB | 1488 KiB |
| `DTRU-768` | 解封装 | 27204 | 1428 KiB | 1492 KiB |
| `DTRU-768-PACK_PK` | 密钥生成 | 29116 | 1420 KiB | 1496 KiB |
| `DTRU-768-PACK_PK` | 封装 | 29116 | 1440 KiB | 1508 KiB |
| `DTRU-768-PACK_PK` | 解封装 | 29116 | 1444 KiB | 1508 KiB |
| `DTRU-1024` | 密钥生成 | 29204 | 1424 KiB | 1496 KiB |
| `DTRU-1024` | 封装 | 29204 | 1432 KiB | 1496 KiB |
| `DTRU-1024` | 解封装 | 29204 | 1436 KiB | 1500 KiB |
| `DTRU-1024-PACK_PK` | 密钥生成 | 31100 | 1428 KiB | 1508 KiB |
| `DTRU-1024-PACK_PK` | 封装 | 31100 | 1452 KiB | 1516 KiB |
| `DTRU-1024-PACK_PK` | 解封装 | 31100 | 1456 KiB | 1520 KiB |
| `DTRU-1536` | 密钥生成 | 30092 | 1424 KiB | 1500 KiB |
| `DTRU-1536` | 封装 | 30092 | 1436 KiB | 1504 KiB |
| `DTRU-1536` | 解封装 | 30092 | 1444 KiB | 1512 KiB |
| `DTRU-1536-PACK_PK` | 密钥生成 | 32020 | 1424 KiB | 1512 KiB |
| `DTRU-1536-PACK_PK` | 封装 | 32020 | 3500 KiB | 3564 KiB |
| `DTRU-1536-PACK_PK` | 解封装 | 32020 | 1464 KiB | 1532 KiB |
| `DTRU-2048` | 密钥生成 | 36508 | 1436 KiB | 1520 KiB |
| `DTRU-2048` | 封装 | 36508 | 1460 KiB | 1524 KiB |
| `DTRU-2048` | 解封装 | 36508 | 1460 KiB | 1528 KiB |
| `DTRU-2048-PACK_PK` | 密钥生成 | 38404 | 1436 KiB | 1536 KiB |
| `DTRU-2048-PACK_PK` | 封装 | 38404 | 1488 KiB | 1552 KiB |
| `DTRU-2048-PACK_PK` | 解封装 | 38404 | 1492 KiB | 1560 KiB |
| `DTRU-Light` | 密钥生成 | 29404 | 1420 KiB | 1484 KiB |
| `DTRU-Light` | 封装 | 29404 | 1424 KiB | 1488 KiB |
| `DTRU-Light` | 解封装 | 29404 | 1424 KiB | 1488 KiB |
| `DTRU-Prime` | 密钥生成 | 32932 | 1428 KiB | 1528 KiB |
| `DTRU-Prime` | 封装 | 32932 | 3484 KiB | 3548 KiB |
| `DTRU-Prime` | 解封装 | 32932 | 1464 KiB | 1528 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `DTRU-648` | 972 | 1328 | 729 | 32 |
| `DTRU-648-PACK_PK` | 954 | 1310 | 729 | 32 |
| `DTRU-768` | 1152 | 1568 | 960 | 32 |
| `DTRU-768-PACK_PK` | 1130 | 1546 | 960 | 32 |
| `DTRU-1024` | 1536 | 2080 | 1280 | 32 |
| `DTRU-1024-PACK_PK` | 1506 | 2050 | 1280 | 32 |
| `DTRU-1536` | 2304 | 3136 | 1920 | 64 |
| `DTRU-1536-PACK_PK` | 2259 | 3091 | 1920 | 64 |
| `DTRU-2048` | 3072 | 3904 | 2560 | 64 |
| `DTRU-2048-PACK_PK` | 3012 | 3844 | 2560 | 64 |
| `DTRU-Light` | 640 | 864 | 512 | 32 |
| `DTRU-Prime` | 1495 | 1935 | 1359 | 32 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `DTRU-648` | 密钥生成 | 0.0% | 35% | drng 2 |
| `DTRU-648` | 封装 | 30% | 3.3% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-648` | 解封装 | 31% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-648-PACK_PK` | 密钥生成 | 0.0% | 34% | drng 2 |
| `DTRU-648-PACK_PK` | 封装 | 28% | 3.2% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-648-PACK_PK` | 解封装 | 29% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-768` | 密钥生成 | 0.0% | 30% | drng 2 |
| `DTRU-768` | 封装 | 41% | 2.8% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-768` | 解封装 | 39% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-768-PACK_PK` | 密钥生成 | 0.0% | 30% | drng 2 |
| `DTRU-768-PACK_PK` | 封装 | 38% | 2.6% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-768-PACK_PK` | 解封装 | 37% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-1024` | 密钥生成 | 0.0% | 33% | drng 2 |
| `DTRU-1024` | 封装 | 40% | 2.4% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-1024` | 解封装 | 37% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-1024-PACK_PK` | 密钥生成 | 0.0% | 32% | drng 2 |
| `DTRU-1024-PACK_PK` | 封装 | 35% | 2.2% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-1024-PACK_PK` | 解封装 | 36% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-1536` | 密钥生成 | 0.0% | 27% | drng 2 |
| `DTRU-1536` | 封装 | 40% | 1.9% | drng 1, pseudoXOF 1, pseudohash 2 |
| `DTRU-1536` | 解封装 | 37% | 0.0% | pseudoXOF 1, pseudohash 3 |
| `DTRU-1536-PACK_PK` | 密钥生成 | 0.0% | 26% | drng 2 |
| `DTRU-1536-PACK_PK` | 封装 | 37% | 1.8% | drng 1, pseudoXOF 1, pseudohash 2 |
| `DTRU-1536-PACK_PK` | 解封装 | 35% | 0.0% | pseudoXOF 1, pseudohash 3 |
| `DTRU-2048` | 密钥生成 | 0.0% | 24% | drng 2 |
| `DTRU-2048` | 封装 | 39% | 1.4% | drng 1, pseudoXOF 1, pseudohash 2 |
| `DTRU-2048` | 解封装 | 35% | 0.0% | pseudoXOF 1, pseudohash 3 |
| `DTRU-2048-PACK_PK` | 密钥生成 | 0.0% | 24% | drng 2 |
| `DTRU-2048-PACK_PK` | 封装 | 36% | 1.3% | drng 1, pseudoXOF 1, pseudohash 2 |
| `DTRU-2048-PACK_PK` | 解封装 | 33% | 0.0% | pseudoXOF 1, pseudohash 3 |
| `DTRU-Light` | 密钥生成 | 0.0% | 26% | drng 2 |
| `DTRU-Light` | 封装 | 35% | 5.7% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-Light` | 解封装 | 38% | 0.0% | pseudoXOF 1, pseudohash 2 |
| `DTRU-Prime` | 密钥生成 | 0.0% | 0.0% | drng 2 |
| `DTRU-Prime` | 封装 | 18% | 1.6% | drng 1, pseudoXOF 1, pseudohash 1 |
| `DTRU-Prime` | 解封装 | 20% | 0.0% | pseudoXOF 1, pseudohash 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `DTRU-648` | KAT 日志（sha256 `aeec76d8d2e84461…`） | `kat/kem-14/DTRU-648.log` |
| `DTRU-648` | 解封装计时 | `records/kem-14/DTRU-648__dec.json` |
| `DTRU-648` | 封装计时 | `records/kem-14/DTRU-648__enc.json` |
| `DTRU-648` | 密钥生成计时 | `records/kem-14/DTRU-648__keygen.json` |
| `DTRU-648` | 解封装哈希剖析 | `profile/kem-14/DTRU-648__dec.json` |
| `DTRU-648` | 封装哈希剖析 | `profile/kem-14/DTRU-648__enc.json` |
| `DTRU-648` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-648__keygen.json` |
| `DTRU-648-PACK_PK` | KAT 日志（sha256 `d4d9fc462d803add…`） | `kat/kem-14/DTRU-648-PACK_PK.log` |
| `DTRU-648-PACK_PK` | 解封装计时 | `records/kem-14/DTRU-648-PACK_PK__dec.json` |
| `DTRU-648-PACK_PK` | 封装计时 | `records/kem-14/DTRU-648-PACK_PK__enc.json` |
| `DTRU-648-PACK_PK` | 密钥生成计时 | `records/kem-14/DTRU-648-PACK_PK__keygen.json` |
| `DTRU-648-PACK_PK` | 解封装哈希剖析 | `profile/kem-14/DTRU-648-PACK_PK__dec.json` |
| `DTRU-648-PACK_PK` | 封装哈希剖析 | `profile/kem-14/DTRU-648-PACK_PK__enc.json` |
| `DTRU-648-PACK_PK` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-648-PACK_PK__keygen.json` |
| `DTRU-768` | KAT 日志（sha256 `3aa38e441ebe4ebd…`） | `kat/kem-14/DTRU-768.log` |
| `DTRU-768` | 解封装计时 | `records/kem-14/DTRU-768__dec.json` |
| `DTRU-768` | 封装计时 | `records/kem-14/DTRU-768__enc.json` |
| `DTRU-768` | 密钥生成计时 | `records/kem-14/DTRU-768__keygen.json` |
| `DTRU-768` | 解封装哈希剖析 | `profile/kem-14/DTRU-768__dec.json` |
| `DTRU-768` | 封装哈希剖析 | `profile/kem-14/DTRU-768__enc.json` |
| `DTRU-768` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-768__keygen.json` |
| `DTRU-768-PACK_PK` | KAT 日志（sha256 `4bf33b245a17e05c…`） | `kat/kem-14/DTRU-768-PACK_PK.log` |
| `DTRU-768-PACK_PK` | 解封装计时 | `records/kem-14/DTRU-768-PACK_PK__dec.json` |
| `DTRU-768-PACK_PK` | 封装计时 | `records/kem-14/DTRU-768-PACK_PK__enc.json` |
| `DTRU-768-PACK_PK` | 密钥生成计时 | `records/kem-14/DTRU-768-PACK_PK__keygen.json` |
| `DTRU-768-PACK_PK` | 解封装哈希剖析 | `profile/kem-14/DTRU-768-PACK_PK__dec.json` |
| `DTRU-768-PACK_PK` | 封装哈希剖析 | `profile/kem-14/DTRU-768-PACK_PK__enc.json` |
| `DTRU-768-PACK_PK` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-768-PACK_PK__keygen.json` |
| `DTRU-1024` | KAT 日志（sha256 `52d45fddf07db848…`） | `kat/kem-14/DTRU-1024.log` |
| `DTRU-1024` | 解封装计时 | `records/kem-14/DTRU-1024__dec.json` |
| `DTRU-1024` | 封装计时 | `records/kem-14/DTRU-1024__enc.json` |
| `DTRU-1024` | 密钥生成计时 | `records/kem-14/DTRU-1024__keygen.json` |
| `DTRU-1024` | 解封装哈希剖析 | `profile/kem-14/DTRU-1024__dec.json` |
| `DTRU-1024` | 封装哈希剖析 | `profile/kem-14/DTRU-1024__enc.json` |
| `DTRU-1024` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-1024__keygen.json` |
| `DTRU-1024-PACK_PK` | KAT 日志（sha256 `d63ebc264ba63e3b…`） | `kat/kem-14/DTRU-1024-PACK_PK.log` |
| `DTRU-1024-PACK_PK` | 解封装计时 | `records/kem-14/DTRU-1024-PACK_PK__dec.json` |
| `DTRU-1024-PACK_PK` | 封装计时 | `records/kem-14/DTRU-1024-PACK_PK__enc.json` |
| `DTRU-1024-PACK_PK` | 密钥生成计时 | `records/kem-14/DTRU-1024-PACK_PK__keygen.json` |
| `DTRU-1024-PACK_PK` | 解封装哈希剖析 | `profile/kem-14/DTRU-1024-PACK_PK__dec.json` |
| `DTRU-1024-PACK_PK` | 封装哈希剖析 | `profile/kem-14/DTRU-1024-PACK_PK__enc.json` |
| `DTRU-1024-PACK_PK` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-1024-PACK_PK__keygen.json` |
| `DTRU-1536` | KAT 日志（sha256 `30f3d16cfee917da…`） | `kat/kem-14/DTRU-1536.log` |
| `DTRU-1536` | 解封装计时 | `records/kem-14/DTRU-1536__dec.json` |
| `DTRU-1536` | 封装计时 | `records/kem-14/DTRU-1536__enc.json` |
| `DTRU-1536` | 密钥生成计时 | `records/kem-14/DTRU-1536__keygen.json` |
| `DTRU-1536` | 解封装哈希剖析 | `profile/kem-14/DTRU-1536__dec.json` |
| `DTRU-1536` | 封装哈希剖析 | `profile/kem-14/DTRU-1536__enc.json` |
| `DTRU-1536` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-1536__keygen.json` |
| `DTRU-1536-PACK_PK` | KAT 日志（sha256 `bd51dde08cf71945…`） | `kat/kem-14/DTRU-1536-PACK_PK.log` |
| `DTRU-1536-PACK_PK` | 解封装计时 | `records/kem-14/DTRU-1536-PACK_PK__dec.json` |
| `DTRU-1536-PACK_PK` | 封装计时 | `records/kem-14/DTRU-1536-PACK_PK__enc.json` |
| `DTRU-1536-PACK_PK` | 密钥生成计时 | `records/kem-14/DTRU-1536-PACK_PK__keygen.json` |
| `DTRU-1536-PACK_PK` | 解封装哈希剖析 | `profile/kem-14/DTRU-1536-PACK_PK__dec.json` |
| `DTRU-1536-PACK_PK` | 封装哈希剖析 | `profile/kem-14/DTRU-1536-PACK_PK__enc.json` |
| `DTRU-1536-PACK_PK` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-1536-PACK_PK__keygen.json` |
| `DTRU-2048` | KAT 日志（sha256 `71a81edc9fcd566a…`） | `kat/kem-14/DTRU-2048.log` |
| `DTRU-2048` | 解封装计时 | `records/kem-14/DTRU-2048__dec.json` |
| `DTRU-2048` | 封装计时 | `records/kem-14/DTRU-2048__enc.json` |
| `DTRU-2048` | 密钥生成计时 | `records/kem-14/DTRU-2048__keygen.json` |
| `DTRU-2048` | 解封装哈希剖析 | `profile/kem-14/DTRU-2048__dec.json` |
| `DTRU-2048` | 封装哈希剖析 | `profile/kem-14/DTRU-2048__enc.json` |
| `DTRU-2048` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-2048__keygen.json` |
| `DTRU-2048-PACK_PK` | KAT 日志（sha256 `dfd43290bfab0cb1…`） | `kat/kem-14/DTRU-2048-PACK_PK.log` |
| `DTRU-2048-PACK_PK` | 解封装计时 | `records/kem-14/DTRU-2048-PACK_PK__dec.json` |
| `DTRU-2048-PACK_PK` | 封装计时 | `records/kem-14/DTRU-2048-PACK_PK__enc.json` |
| `DTRU-2048-PACK_PK` | 密钥生成计时 | `records/kem-14/DTRU-2048-PACK_PK__keygen.json` |
| `DTRU-2048-PACK_PK` | 解封装哈希剖析 | `profile/kem-14/DTRU-2048-PACK_PK__dec.json` |
| `DTRU-2048-PACK_PK` | 封装哈希剖析 | `profile/kem-14/DTRU-2048-PACK_PK__enc.json` |
| `DTRU-2048-PACK_PK` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-2048-PACK_PK__keygen.json` |
| `DTRU-Light` | KAT 日志（sha256 `64a7aad61a11dbbd…`） | `kat/kem-14/DTRU-Light.log` |
| `DTRU-Light` | 解封装计时 | `records/kem-14/DTRU-Light__dec.json` |
| `DTRU-Light` | 封装计时 | `records/kem-14/DTRU-Light__enc.json` |
| `DTRU-Light` | 密钥生成计时 | `records/kem-14/DTRU-Light__keygen.json` |
| `DTRU-Light` | 解封装哈希剖析 | `profile/kem-14/DTRU-Light__dec.json` |
| `DTRU-Light` | 封装哈希剖析 | `profile/kem-14/DTRU-Light__enc.json` |
| `DTRU-Light` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-Light__keygen.json` |
| `DTRU-Prime` | KAT 日志（sha256 `f4235f064790c004…`） | `kat/kem-14/DTRU-Prime.log` |
| `DTRU-Prime` | 解封装计时 | `records/kem-14/DTRU-Prime__dec.json` |
| `DTRU-Prime` | 封装计时 | `records/kem-14/DTRU-Prime__enc.json` |
| `DTRU-Prime` | 密钥生成计时 | `records/kem-14/DTRU-Prime__keygen.json` |
| `DTRU-Prime` | 解封装哈希剖析 | `profile/kem-14/DTRU-Prime__dec.json` |
| `DTRU-Prime` | 封装哈希剖析 | `profile/kem-14/DTRU-Prime__enc.json` |
| `DTRU-Prime` | 密钥生成哈希剖析 | `profile/kem-14/DTRU-Prime__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
