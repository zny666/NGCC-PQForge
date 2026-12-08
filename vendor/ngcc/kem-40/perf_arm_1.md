# kem-40 YuanYang.KEM：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-40` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560890442207232.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：YuanYang.KEM
- 实测实现版本：参考实现
- 参数集：`yuanyang-512`, `yuanyang-1024`, `yuanyang-2048`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-40/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `yuanyang-512` | 指南 | PASS |
| `yuanyang-1024` | 指南 | PASS |
| `yuanyang-2048` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `yuanyang-512` | 密钥生成 | 405.7 k | 151 µs | 6.64e+03 | 151 µs | 15795 (5 × 3159) |
| `yuanyang-512` | 封装 | 239.7 k | 89 µs | 1.12e+04 | 88.9 µs | 34860 (5 × 6972) |
| `yuanyang-512` | 解封装 | 325.0 k | 121 µs | 8.29e+03 | 121 µs | 25710 (5 × 5142) |
| `yuanyang-1024` | 密钥生成 | 867.0 k | 322 µs | 3.11e+03 | 322 µs | 8960 (5 × 1792) |
| `yuanyang-1024` | 封装 | 411.7 k | 153 µs | 6.55e+03 | 153 µs | 20255 (5 × 4051) |
| `yuanyang-1024` | 解封装 | 603.2 k | 224 µs | 4.47e+03 | 223 µs | 13905 (5 × 2781) |
| `yuanyang-2048` | 密钥生成 | 1.63 M | 605 µs | 1.65e+03 | 605 µs | 4270 (5 × 854) |
| `yuanyang-2048` | 封装 | 805.3 k | 299 µs | 3.35e+03 | 299 µs | 10485 (5 × 2097) |
| `yuanyang-2048` | 解封装 | 1.23 M | 457 µs | 2.19e+03 | 457 µs | 6770 (5 × 1354) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `yuanyang-512` | 密钥生成 | 42256 | 1508 KiB | 1704 KiB |
| `yuanyang-512` | 封装 | 42256 | 1648 KiB | 1712 KiB |
| `yuanyang-512` | 解封装 | 42256 | 3688 KiB | 3752 KiB |
| `yuanyang-1024` | 密钥生成 | 47240 | 1516 KiB | 1724 KiB |
| `yuanyang-1024` | 封装 | 47240 | 1664 KiB | 1732 KiB |
| `yuanyang-1024` | 解封装 | 47240 | 1684 KiB | 1748 KiB |
| `yuanyang-2048` | 密钥生成 | 55928 | 3560 KiB | 3780 KiB |
| `yuanyang-2048` | 封装 | 55928 | 1696 KiB | 1764 KiB |
| `yuanyang-2048` | 解封装 | 55928 | 1732 KiB | 1800 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `yuanyang-512` | 736 | 1536 | 656 | 16 |
| `yuanyang-1024` | 1568 | 3168 | 1344 | 32 |
| `yuanyang-2048` | 3328 | 6528 | 2880 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `yuanyang-512` | 密钥生成 | 9.2% | 27% | drng 2.35, pseudohash 1 |
| `yuanyang-512` | 封装 | 47% | 23% | drng 3, pseudohash 4 |
| `yuanyang-512` | 解封装 | 26% | 16% | drng 2, pseudohash 4 |
| `yuanyang-1024` | 密钥生成 | 8.2% | 22% | drng 4, pseudohash 1 |
| `yuanyang-1024` | 封装 | 43% | 25% | drng 4, pseudohash 4 |
| `yuanyang-1024` | 解封装 | 19% | 16% | drng 3, pseudohash 4 |
| `yuanyang-2048` | 密钥生成 | 8.6% | 20% | drng 6.88, pseudohash 1 |
| `yuanyang-2048` | 封装 | 39% | 25% | drng 6, pseudohash 4 |
| `yuanyang-2048` | 解封装 | 15% | 16% | drng 5, pseudohash 4 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `yuanyang-512` | KAT 日志（sha256 `dc41ee1af227da4f…`） | `kat/kem-40/yuanyang-512.log` |
| `yuanyang-512` | 解封装计时 | `records/kem-40/yuanyang-512__dec.json` |
| `yuanyang-512` | 封装计时 | `records/kem-40/yuanyang-512__enc.json` |
| `yuanyang-512` | 密钥生成计时 | `records/kem-40/yuanyang-512__keygen.json` |
| `yuanyang-512` | 解封装哈希剖析 | `profile/kem-40/yuanyang-512__dec.json` |
| `yuanyang-512` | 封装哈希剖析 | `profile/kem-40/yuanyang-512__enc.json` |
| `yuanyang-512` | 密钥生成哈希剖析 | `profile/kem-40/yuanyang-512__keygen.json` |
| `yuanyang-1024` | KAT 日志（sha256 `583ffabb0bbcfc5f…`） | `kat/kem-40/yuanyang-1024.log` |
| `yuanyang-1024` | 解封装计时 | `records/kem-40/yuanyang-1024__dec.json` |
| `yuanyang-1024` | 封装计时 | `records/kem-40/yuanyang-1024__enc.json` |
| `yuanyang-1024` | 密钥生成计时 | `records/kem-40/yuanyang-1024__keygen.json` |
| `yuanyang-1024` | 解封装哈希剖析 | `profile/kem-40/yuanyang-1024__dec.json` |
| `yuanyang-1024` | 封装哈希剖析 | `profile/kem-40/yuanyang-1024__enc.json` |
| `yuanyang-1024` | 密钥生成哈希剖析 | `profile/kem-40/yuanyang-1024__keygen.json` |
| `yuanyang-2048` | KAT 日志（sha256 `e622a8d320cb8bf0…`） | `kat/kem-40/yuanyang-2048.log` |
| `yuanyang-2048` | 解封装计时 | `records/kem-40/yuanyang-2048__dec.json` |
| `yuanyang-2048` | 封装计时 | `records/kem-40/yuanyang-2048__enc.json` |
| `yuanyang-2048` | 密钥生成计时 | `records/kem-40/yuanyang-2048__keygen.json` |
| `yuanyang-2048` | 解封装哈希剖析 | `profile/kem-40/yuanyang-2048__dec.json` |
| `yuanyang-2048` | 封装哈希剖析 | `profile/kem-40/yuanyang-2048__enc.json` |
| `yuanyang-2048` | 密钥生成哈希剖析 | `profile/kem-40/yuanyang-2048__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
