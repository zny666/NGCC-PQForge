# kem-12 CTL Algorithm：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-12` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844426498048.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：CTL Algorithm
- 测量的实现版本：参考实现
- 参数集：`CTL-257-512`, `CTL-769-1024`, `CTL-3329-2048`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 频率 | 固定 2.71 GHz（调速器为 performance，最低 = 最高），关闭 boost，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 测量活动开始 / 结束（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-12/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `CTL-257-512` | 指南 | PASS |
| `CTL-769-1024` | 指南 | PASS |
| `CTL-3329-2048` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `CTL-257-512` | keygen | 14.17 M | 5.26 ms | 190 | 5.26 ms | 475 (5 × 95) |
| `CTL-257-512` | enc | 49.2 k | 18.2 µs | 5.48e+04 | 18.2 µs | 100000 (5 × 20000) |
| `CTL-257-512` | dec | 265.8 k | 98.6 µs | 1.01e+04 | 98.6 µs | 24565 (5 × 4913) |
| `CTL-769-1024` | keygen | 70.49 M | 26.2 ms | 38.2 | 26.2 ms | 120 (5 × 24) |
| `CTL-769-1024` | enc | 87.0 k | 32.3 µs | 3.1e+04 | 32.3 µs | 59705 (5 × 11941) |
| `CTL-769-1024` | dec | 539.7 k | 200 µs | 4.99e+03 | 200 µs | 11860 (5 × 2372) |
| `CTL-3329-2048` | keygen | 2.82 G | 1.05 s | 0.954 | 1.04 s | 100 (5 × 20) |
| `CTL-3329-2048` | enc | 9.01 M | 3.34 ms | 299 | 3.34 ms | 745 (5 × 149) |
| `CTL-3329-2048` | dec | 75.43 M | 28 ms | 35.7 | 28 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CTL-257-512` | keygen | 348024 | 1796 KiB | 2312 KiB |
| `CTL-257-512` | enc | 348024 | 2232 KiB | 2296 KiB |
| `CTL-257-512` | dec | 348024 | 2240 KiB | 2304 KiB |
| `CTL-769-1024` | keygen | 352504 | 1804 KiB | 2360 KiB |
| `CTL-769-1024` | enc | 352504 | 2280 KiB | 2344 KiB |
| `CTL-769-1024` | dec | 352504 | 2284 KiB | 2352 KiB |
| `CTL-3329-2048` | keygen | 348592 | 3860 KiB | 8236 KiB |
| `CTL-3329-2048` | enc | 348592 | 5780 KiB | 6232 KiB |
| `CTL-3329-2048` | dec | 348592 | 6180 KiB | 6244 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `CTL-257-512` | 521 | 2953 | 473 | 16 |
| `CTL-769-1024` | 1230 | 6030 | 1006 | 32 |
| `CTL-3329-2048` | 3009 | 15617 | 2353 | 48 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only** — sha3.c 包装函数没有置换，且未被使用

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `CTL-257-512` | keygen | 10% | 0.0% | drng 1, pseudoXOF 266 |
| `CTL-257-512` | enc | 14% | 12% | drng 1, pseudoXOF 3 |
| `CTL-257-512` | dec | 7.6% | 0.0% | pseudoXOF 4 |
| `CTL-769-1024` | keygen | 2.9% | 0.0% | drng 1, pseudoXOF 342 |
| `CTL-769-1024` | enc | 13% | 4.9% | drng 1, pseudoXOF 2, sm3hash 1 |
| `CTL-769-1024` | dec | 6.4% | 0.0% | pseudoXOF 3, sm3hash 1 |
| `CTL-3329-2048` | keygen | 0.1% | 0.0% | drng 1, pseudoXOF 260 |
| `CTL-3329-2048` | enc | 0.4% | 0.1% | drng 1, pseudoXOF 3 |
| `CTL-3329-2048` | dec | 0.3% | 0.0% | pseudoXOF 4 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CTL-257-512` | KAT 日志（sha256 `1898ce8c54d0ab69…`） | `kat/kem-12/CTL-257-512.log` |
| `CTL-257-512` | 解封装计时 | `records/kem-12/CTL-257-512__dec.json` |
| `CTL-257-512` | 封装计时 | `records/kem-12/CTL-257-512__enc.json` |
| `CTL-257-512` | 密钥生成计时 | `records/kem-12/CTL-257-512__keygen.json` |
| `CTL-257-512` | 解封装哈希剖析 | `profile/kem-12/CTL-257-512__dec.json` |
| `CTL-257-512` | 封装哈希剖析 | `profile/kem-12/CTL-257-512__enc.json` |
| `CTL-257-512` | 密钥生成哈希剖析 | `profile/kem-12/CTL-257-512__keygen.json` |
| `CTL-769-1024` | KAT 日志（sha256 `e3752c5c8a065cce…`） | `kat/kem-12/CTL-769-1024.log` |
| `CTL-769-1024` | 解封装计时 | `records/kem-12/CTL-769-1024__dec.json` |
| `CTL-769-1024` | 封装计时 | `records/kem-12/CTL-769-1024__enc.json` |
| `CTL-769-1024` | 密钥生成计时 | `records/kem-12/CTL-769-1024__keygen.json` |
| `CTL-769-1024` | 解封装哈希剖析 | `profile/kem-12/CTL-769-1024__dec.json` |
| `CTL-769-1024` | 封装哈希剖析 | `profile/kem-12/CTL-769-1024__enc.json` |
| `CTL-769-1024` | 密钥生成哈希剖析 | `profile/kem-12/CTL-769-1024__keygen.json` |
| `CTL-3329-2048` | KAT 日志（sha256 `568dfa032b2af9b2…`） | `kat/kem-12/CTL-3329-2048.log` |
| `CTL-3329-2048` | 解封装计时 | `records/kem-12/CTL-3329-2048__dec.json` |
| `CTL-3329-2048` | 封装计时 | `records/kem-12/CTL-3329-2048__enc.json` |
| `CTL-3329-2048` | 密钥生成计时 | `records/kem-12/CTL-3329-2048__keygen.json` |
| `CTL-3329-2048` | 解封装哈希剖析 | `profile/kem-12/CTL-3329-2048__dec.json` |
| `CTL-3329-2048` | 封装哈希剖析 | `profile/kem-12/CTL-3329-2048__enc.json` |
| `CTL-3329-2048` | 密钥生成哈希剖析 | `profile/kem-12/CTL-3329-2048__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
